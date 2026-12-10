#!/usr/bin/env python3
"""Cross-platform smoke test for the video downloader.

Required: the local app returns 200, GET /browsers matches this OS (Safari
only on macOS), and GET /jobs responds. Downloads are tried in order
(Douyin, TikTok, YouTube H.264). The test passes if any job finishes with a
file larger than 100 KB. If every download fails only because the site
blocked the runner, the test exits 0 and prints DOWNLOAD_BLOCKED_BY_SITE.
"""
from __future__ import annotations

import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

BASE = os.environ.get("APP_URL", "http://127.0.0.1:8000").rstrip("/")
SERVER_WAIT = int(os.environ.get("SMOKE_SERVER_WAIT", "180"))
JOB_WAIT = int(os.environ.get("SMOKE_JOB_WAIT", "180"))
MIN_BYTES = 100 * 1024

# Public clips previously verified from the Linux test box.
DOUYIN = ("https://www.douyin.com/video/6961737553342991651", "best")
TIKTOK = ("https://www.tiktok.com/@scout2015/video/6718335390845095173", "best")
YOUTUBE = ("https://www.youtube.com/watch?v=jNQXAC9IVRw", "h264")
DOWNLOADS = [DOUYIN, TIKTOK, YOUTUBE]

# Site-blocking / bot-check patterns (compared case-insensitively, except CJK).
BLOCK_NEEDLES_CI = (
    "not a bot",
    "confirm you",
    "unexpected response from webpage",
    "http error 403",
    "http 403",
    "status code 403",
    "error 403",
    "http error 429",
    "http 429",
    "status code 429",
    "error 429",
    "too many requests",
    "rate-limit",
    "rate limit",
    "login required",
    "sign in to confirm",
    "access denied",
    "forbidden",
)
BLOCK_NEEDLES_EXACT = (
    "確認不是機械人",
)


def _sys_os():
    plat = sys.platform
    if plat == "darwin":
        return "macos"
    if plat.startswith("win"):
        return "windows"
    return "linux"


def is_site_block(err):
    text = str(err or "")
    if any(n in text for n in BLOCK_NEEDLES_EXACT):
        return True
    lowered = text.lower()
    return any(n in lowered for n in BLOCK_NEEDLES_CI)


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


def check_jobs_endpoint():
    status, data = request("GET", "/jobs")
    if status != 200:
        raise SystemExit(f"GET /jobs failed: HTTP {status}")
    if not isinstance(data, list):
        raise SystemExit(f"GET /jobs did not return a list: {type(data).__name__}")
    print(f"GET /jobs ok ({len(data)} existing job(s))")


def start_download(url, mode):
    status, data = request("POST", "/download", {"text": url, "mode": mode})
    if status != 200 or not isinstance(data, dict) or not data.get("id"):
        print(f"POST /download failed for {url} ({mode}): HTTP {status} {data}")
        return None, f"HTTP {status} {data}"
    print(f"Queued {mode} {url} -> {data['id']}")
    return data["id"], None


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


def wait_one(jid, deadline):
    last = None
    while time.time() < deadline:
        current = next((j for j in jobs() if j.get("id") == jid), None)
        last = current
        if current is not None:
            size = job_size(current)
            print(
                f"  {current['id']} {current.get('platform')} {current.get('mode')} "
                f"{current.get('status')} size={size} err={current.get('error') or ''}"
            )
            if current.get("status") == "done" and size > MIN_BYTES:
                return "ok", current
            if current.get("status") == "error":
                return "error", current
            if current.get("status") == "confirm":
                # already downloaded before / low disk: answer "download anyway"
                request("POST", f"/confirm/{jid}", {"choice": "go"})
        time.sleep(3)
    return "timeout", last


def run_downloads():
    failures = []
    deadline = time.time() + JOB_WAIT
    for url, mode in DOWNLOADS:
        if time.time() >= deadline:
            failures.append((url, "timeout before this download could start"))
            break
        jid, queue_err = start_download(url, mode)
        if not jid:
            failures.append((url, queue_err or "could not queue"))
            continue
        kind, job = wait_one(jid, deadline)
        if kind == "ok":
            size = job_size(job)
            print(f"PASS: {job['id']} done with {size} bytes ({job.get('file')})")
            return True
        if kind == "timeout":
            failures.append((url, f"timeout status={(job or {}).get('status')}"))
            continue
        failures.append((url, (job or {}).get("error") or "error"))
    details = "; ".join(f"{u}: {e}" for u, e in failures) or "no job data"
    if failures and all(is_site_block(err) for _, err in failures):
        msg = (
            "DOWNLOAD_BLOCKED_BY_SITE: every download failed because the platform "
            f"blocked this runner or asked for a bot check ({details})"
        )
        print(msg)
        print(f"::warning::{msg}")
        return False  # still exit 0 from main, but distinguish from a real pass
    raise SystemExit(
        "No download reached status=done with a file larger than 100 KB. " + details
    )


def check_settings_and_detect():
    status, data = request("GET", "/settings")
    if status != 200 or not isinstance(data, dict) or "save_dir" not in data:
        raise SystemExit(f"GET /settings failed: HTTP {status} {data}")
    status, data = request("GET", "/detect?text=" + urllib.parse.quote("看看 https://b23.tv/AbC123"))
    if status != 200 or (data or {}).get("platform") != "Bilibili":
        raise SystemExit(f"Bilibili link detection failed: HTTP {status} {data}")
    print("GET /settings and /detect ok")


def check_stop_and_delete():
    """Queue a download, stop it at once, then delete it from the list."""
    jid, err = start_download(DOUYIN[0], "best")
    if not jid:
        raise SystemExit(f"could not queue download for stop test: {err}")
    status, data = request("POST", f"/ctl/{jid}/stop")
    if status != 200:
        raise SystemExit(f"POST /ctl/<id>/stop failed: HTTP {status} {data}")
    deadline = time.time() + 60
    st = None
    while time.time() < deadline:
        cur = next((j for j in jobs() if j.get("id") == jid), None)
        st = (cur or {}).get("status")
        if st in ("stopped", "error", "done", "confirm"):
            break
        time.sleep(1)
    if st not in ("stopped", "error", "done", "confirm"):
        raise SystemExit(f"job did not stop, status={st}")
    status, data = request("POST", f"/delete/{jid}", {"file": False})
    if status != 200:
        raise SystemExit(f"POST /delete/<id> failed: HTTP {status} {data}")
    if any(j.get("id") == jid for j in jobs()):
        raise SystemExit("deleted job is still listed")
    status, _ = request("POST", "/delete/doesnotexist", {"file": True})
    if status != 404:
        raise SystemExit(f"deleting an unknown job should return 404, got {status}")
    print(f"stop + delete ok (status after stop: {st})")


# Short public Bilibili video. Bilibili often blocks cloud runners, so a failure
# here is only a warning, like the existing site-block handling.
BILIBILI = ("https://www.bilibili.com/video/BV1BxCvzsEfU", "h264")


def check_bilibili():
    jid, err = start_download(*BILIBILI)
    if not jid:
        print(f"::warning::Bilibili download could not be queued: {err}")
        return
    kind, job = wait_one(jid, time.time() + 150)
    route = (job or {}).get("route")
    if kind == "ok":
        print(f"BILIBILI_OK route={route} size={job_size(job)}")
    else:
        msg = f"BILIBILI_NOT_DOWNLOADED ({kind}, route={route}): {(job or {}).get('error')}"
        print(msg)
        print(f"::warning::{msg}")


# v1.2.1：用戶回報的 Bilibili 連結（有語言前綴 /zh-Hans/ 及追蹤參數、共 3 集）。
# 只讀取影片資料（不下載）：應整理成標準連結並列出 3 集。網站拒絕連線只算警告；
# 憑證錯誤（ssl_cert）或沒有整理連結（走了 [generic]）則算失敗。
BILI_USER_URL = ("https://www.bilibili.com/zh-Hans/video/BV1tK1Pz9EKR/?spm_id_from=333.788.videopod.sections"
                 "&vd_source=11e662b8325d40ee6793e79c43c0752c")
BILI_USER_CANON = "https://www.bilibili.com/video/BV1tK1Pz9EKR/"


def check_bilibili_user_url():
    jid, err = start_download(BILI_USER_URL, "h264")
    if not jid:
        print(f"::warning::Bilibili user URL could not be queued: {err}")
        return
    job = None
    deadline = time.time() + 150
    while time.time() < deadline:
        job = next((j for j in jobs() if j.get("id") == jid), None)
        if job and job.get("status") in ("pick", "error", "done", "confirm"):
            break
        time.sleep(3)
    if not job:
        raise SystemExit("Bilibili user URL job disappeared")
    status = job.get("status")
    print(f"  user URL -> status={status} url={job.get('url')} route={job.get('route')} code={job.get('error_code')}")
    if job.get("url") != BILI_USER_CANON and "bilibili.com/video/BV1tK1Pz9EKR" not in (job.get("url") or ""):
        raise SystemExit(f"URL was not normalised: {job.get('url')}")
    if status == "error":
        tech = (job.get("error_tech") or "")
        if job.get("error_code") == "ssl_cert" or "certificate" in tech.lower():
            raise SystemExit(f"SSL certificate problem: {tech}")
        if "[generic]" in tech:
            raise SystemExit(f"Bilibili URL fell through to the generic extractor: {tech}")
        print(f"::warning::BILI_USER_URL_NOT_READ code={job.get('error_code')}: {tech[:200]}")
        return
    if status == "pick":
        n = len(job.get("entries") or [])
        print(f"BILI_PARTS_OK parts={n} route={job.get('route')}")
        if n != 3:
            print(f"::warning::expected 3 parts, got {n}")
        request("POST", f"/pick/{jid}", {"indices": []})   # 不下載，移除這一項
        return
    if status == "done":
        print("BILI_USER_URL_DONE")
        return
    request("POST", f"/ctl/{jid}/stop")
    print(f"::warning::BILI_USER_URL status {status}")


# v1.2.2：YouTube 播放清單（watch?v=…&list=…）應開啟選集視窗並列出 7 集，及逐集計算大小；
# 合輯（list=RD…）則照舊只下載單一影片。網站拒絕連線只算警告。
YT_LIST_URL = "https://www.youtube.com/watch?v=OjW7wFbsYSU&list=PLEsDi80DB70k&index=1"


def _wait_status(jid, deadline):
    job = None
    while time.time() < deadline:
        job = next((j for j in jobs() if j.get("id") == jid), None)
        if job and job.get("status") not in ("queued", "probing"):
            return job
        time.sleep(2)
    return job


def check_youtube_playlist():
    jid, err = start_download(YT_LIST_URL, "h264")
    if not jid:
        print(f"::warning::YouTube playlist could not be queued: {err}")
        return
    job = _wait_status(jid, time.time() + 120)
    status = (job or {}).get("status")
    if status != "pick":
        if status in ("downloading", "converting", "done"):
            request("POST", f"/ctl/{jid}/stop")
            raise SystemExit("YouTube watch?v=…&list=… link did not open the picker")
        print(f"::warning::YT_PLAYLIST_NOT_READ status={status} code={(job or {}).get('error_code')}: {((job or {}).get('error_tech') or '')[:200]}")
        if status not in ("error",):
            request("POST", f"/ctl/{jid}/stop")
        return
    ents = job.get("entries") or []
    print(f"YT_PLAYLIST_OK items={len(ents)} current={job.get('current')} skipped={job.get('skipped')}")
    if job.get("current") != 0:
        raise SystemExit(f"pasted video should be item 0, got {job.get('current')}")
    code, d = request("GET", f"/entry_size/{jid}/0", timeout=120)
    print(f"  entry 0 size -> {code} {d}")
    if code != 200 or not isinstance(d, dict) or d.get("state") not in ("ok", "unknown"):
        raise SystemExit(f"/entry_size failed: {code} {d}")
    if d.get("state") != "ok":
        print("::warning::size unknown for entry 0 (site may block size lookups)")
    request("POST", f"/pick/{jid}", {"indices": []})
    # 合輯：只下載單一影片，不應開啟選集
    jid2, _ = start_download("https://www.youtube.com/watch?v=OjW7wFbsYSU&list=RDOjW7wFbsYSU", "h264")
    if jid2:
        j2 = _wait_status(jid2, time.time() + 120)
        st2 = (j2 or {}).get("status")
        print(f"  mix link -> status={st2}")
        if j2 and j2.get("status") not in ("error",):
            request("POST", f"/ctl/{jid2}/stop")
        request("POST", f"/delete/{jid2}", {"file": True, "permanent": True})
        if st2 == "pick":
            raise SystemExit("mix (list=RD…) should not open the picker")


# Installer CI: also make sure the bundled yt-dlp + ffmpeg path works (TikTok,
# then YouTube). Site blocks are only warnings; errors that point at a broken
# bundle (missing module, crash) fail the test.
BROKEN_NEEDLES = ("no module named", "traceback", "modulenotfounderror", "importerror",
                  "ffmpeg not found", "ffmpeg: ", "is not recognized", "permission denied")


def check_ytdlp():
    for url, mode in (TIKTOK, ("https://www.youtube.com/watch?v=jNQXAC9IVRw", "h264")):
        jid, err = start_download(url, mode)
        if not jid:
            print(f"::warning::yt-dlp download could not be queued: {err}")
            continue
        kind, job = wait_one(jid, time.time() + 180)
        if kind == "ok":
            print(f"YTDLP_OK {url} size={job_size(job)}")
            return
        e = ((job or {}).get("error") or "").lower()
        if any(n in e for n in BROKEN_NEEDLES):
            raise SystemExit(f"yt-dlp path looks broken for {url}: {(job or {}).get('error')}")
        print(f"::warning::YTDLP_NOT_DOWNLOADED {url} ({kind}): {(job or {}).get('error')}")


def main():
    print(f"Smoke test against {BASE} (platform={sys.platform})")
    wait_for_server()
    check_jobs_endpoint()
    check_browsers()
    check_settings_and_detect()
    check_stop_and_delete()
    downloaded = run_downloads()
    check_bilibili()
    check_bilibili_user_url()
    check_youtube_playlist()
    if os.environ.get("SMOKE_YTDLP"):
        check_ytdlp()
    if downloaded:
        print("Smoke test passed.")
    else:
        print("Smoke test passed (required checks ok; downloads blocked by the site).")


if __name__ == "__main__":
    main()
