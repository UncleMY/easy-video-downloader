#!/usr/bin/env python3
"""Cross-platform smoke test for the video downloader.

Waits for the local app, checks GET /browsers, then downloads a short public
video (YouTube H.264, with a TikTok fallback) and passes if at least one job
finishes with a file larger than 100 KB.
"""
from __future__ import annotations

import json
import os
import sys
import time
import urllib.error
import urllib.request

BASE = os.environ.get("APP_URL", "http://127.0.0.1:8000").rstrip("/")
SERVER_WAIT = int(os.environ.get("SMOKE_SERVER_WAIT", "180"))
JOB_WAIT = int(os.environ.get("SMOKE_JOB_WAIT", "180"))
MIN_BYTES = 100 * 1024

YOUTUBE = ("https://www.youtube.com/watch?v=jNQXAC9IVRw", "h264")
TIKTOK = ("https://www.tiktok.com/@scout2015/video/6718335390845095173", "best")


def _sys_os():
    plat = sys.platform
    if plat == "darwin":
        return "macos"
    if plat.startswith("win"):
        return "windows"
    return "linux"



def _decode_body(resp):
    raw = resp.read() if hasattr(resp, "read") else b""
    if not raw:
        return None
    ctype = ""
    try:
        ctype = resp.headers.get("Content-Type", "") or ""
    except Exception:
        pass
    text = raw.decode("utf-8", "replace")
    if "json" in ctype.lower() or text.lstrip()[:1] in "{[":
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            return text
    return text

def request(method, path, data=None, timeout=30):
    url = BASE + path
    body = None
    headers = {}
    if data is not None:
        body = json.dumps(data).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=body, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, _decode_body(resp)
    except urllib.error.HTTPError as e:
        return e.code, _decode_body(e)


def wait_for_server():
    deadline = time.time() + SERVER_WAIT
    last = None
    while time.time() < deadline:
        try:
            status, _ = request("GET", "/", timeout=5)
            if status == 200:
                print(f"Server is up at {BASE}")
                return
            last = f"HTTP {status}"
        except Exception as e:
            last = str(e)
        time.sleep(1)
    raise SystemExit(f"Server did not become ready at {BASE} within {SERVER_WAIT}s ({last})")


def check_browsers():
    status, data = request("GET", "/browsers")
    if status != 200 or not isinstance(data, dict):
        raise SystemExit(f"GET /browsers failed: HTTP {status} {data}")
    expected = _sys_os()
    got = data.get("os")
    if got != expected:
        raise SystemExit(f"GET /browsers os mismatch: expected {expected}, got {got}")
    ids = [b.get("id") for b in data.get("browsers") or []]
    if expected == "macos":
        if "safari" not in ids:
            raise SystemExit(f"Safari missing from macOS browser list: {ids}")
        if ids and ids[0] != "safari":
            raise SystemExit(f"Safari should be first on macOS, got {ids}")
    elif "safari" in ids:
        raise SystemExit(f"Safari should not appear on {expected}, got {ids}")
    print(f"GET /browsers ok: os={got} default={data.get('default')} browsers={ids}")


def start_download(url, mode):
    status, data = request("POST", "/download", {"text": url, "mode": mode})
    if status != 200 or not isinstance(data, dict) or not data.get("id"):
        print(f"POST /download failed for {url} ({mode}): HTTP {status} {data}")
        return None
    print(f"Queued {mode} {url} -> {data['id']}")
    return data["id"]


def jobs():
    status, data = request("GET", "/jobs")
    if status != 200 or not isinstance(data, list):
        raise RuntimeError(f"GET /jobs failed: HTTP {status} {data}")
    return data


def job_size(job):
    size = job.get("size")
    if isinstance(size, int) and size > 0:
        return size
    path = job.get("file")
    if path and os.path.isfile(path):
        return os.path.getsize(path)
    return 0


def wait_for_success(ids):
    wanted = set(i for i in ids if i)
    deadline = time.time() + JOB_WAIT
    last = {}
    while time.time() < deadline:
        current = {j["id"]: j for j in jobs() if j.get("id") in wanted}
        last = current
        for j in current.values():
            size = job_size(j)
            print(
                f"  {j['id']} {j.get('platform')} {j.get('mode')} "
                f"{j.get('status')} size={size} err={j.get('error') or ''}"
            )
            if j.get("status") == "done" and size > MIN_BYTES:
                print(f"PASS: {j['id']} done with {size} bytes ({j.get('file')})")
                return j
        if current and all(j.get("status") in ("done", "error") for j in current.values()):
            break
        time.sleep(3)
    details = []
    for jid, j in last.items():
        details.append(
            f"{jid} status={j.get('status')} size={job_size(j)} error={j.get('error')}"
        )
    raise SystemExit(
        "No download reached status=done with a file larger than 100 KB. "
        + ("; ".join(details) or "no job data")
    )


def main():
    print(f"Smoke test against {BASE} (platform={sys.platform})")
    wait_for_server()
    # Confirm the index really is HTML/200 already done; /jobs should also work.
    status, _ = request("GET", "/jobs")
    if status != 200:
        raise SystemExit(f"GET /jobs failed: HTTP {status}")
    check_browsers()
    ids = [
        start_download(*YOUTUBE),
        start_download(*TIKTOK),
    ]
    if not any(ids):
        raise SystemExit("Could not queue any downloads.")
    wait_for_success(ids)
    print("Smoke test passed.")


if __name__ == "__main__":
    main()
