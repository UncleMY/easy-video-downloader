#!/usr/bin/env python3
"""Fast offline checks for helper functions (no network needed)."""
import os
import sys
import tempfile

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

TMP = tempfile.mkdtemp(prefix="evd_unit_")
os.environ["EVD_NO_UPDATE"] = "1"
os.environ["EVD_DATA_DIR"] = os.path.join(TMP, "data")
os.environ["EVD_SAVE_DIR"] = os.path.join(TMP, "dl")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import app  # noqa: E402

failures = []


def check(name, cond):
    print(("ok   " if cond else "FAIL ") + name)
    if not cond:
        failures.append(name)


P = app.platform_of
check("bilibili video", P("https://www.bilibili.com/video/BV1uPCvzzEGC") == "Bilibili")
check("bilibili mobile", P("https://m.bilibili.com/video/BV1uPCvzzEGC?p=2") == "Bilibili")
check("bilibili short link", P("https://b23.tv/AbC123") == "Bilibili")
check("douyin", P("https://v.douyin.com/abc/") == "抖音")
check("youtube", P("https://youtu.be/jNQXAC9IVRw") == "YouTube")
check("x", P("https://x.com/a/status/1") == "X")
check("not bilibili", P("https://notbilibili.com.evil.example/video/BV1") != "Bilibili")
check("find_url in share text", app.find_url("【哔哩哔哩】 https://b23.tv/AbC123 看看") == "https://b23.tv/AbC123")

check("youtube watch is single", app.is_single_url("https://www.youtube.com/watch?v=x&list=PL1", "YouTube"))
check("youtube playlist is not single", not app.is_single_url("https://www.youtube.com/playlist?list=PL1", "YouTube"))
check("bilibili parse p", app.bili_parse("https://www.bilibili.com/video/BV15dCizXEmN?p=3") == (("bvid", "BV15dCizXEmN"), 3))

check("format cap 720", "[height<=720]" in app.fmt_for("h264", "720"))
check("format best has no cap", "height" not in app.fmt_for("best", "best"))
check("safe_name strips % and slashes", "%" not in app.safe_name("50% a/b") and "/" not in app.safe_name("50% a/b"))

d = os.path.join(TMP, "dl")
os.makedirs(d, exist_ok=True)
base = app.unique_base(d, "clip", "id1")
open(base + ".mp4", "w").close()
base2 = app.unique_base(d, "clip", "id1")
check("unique_base adds (2)", base2.endswith("(2)"))
open(base2 + ".f137.mp4.part", "w").close()
job = {"_base": base2, "_pre": []}
app.cleanup_temp(job)
check("cleanup removes temp of this job only", os.path.exists(base + ".mp4") and not os.path.exists(base2 + ".f137.mp4.part"))
# same disk as the home folder, like the default save folder
tf = os.path.join(tempfile.mkdtemp(prefix="evd_trash_", dir=os.path.expanduser("~")), "trash me 測試.txt")
with open(tf, "w", encoding="utf-8") as fh:
    fh.write("x")
try:
    app.to_trash(tf)
    check("move file to trash", not os.path.exists(tf))
    os.rmdir(os.path.dirname(tf))
except Exception as e:  # noqa: BLE001
    print("trash error:", e)
    check("move file to trash", False)
check("srt time", app._srt_t(3661.5) == "01:01:01,500")

print("")
if failures:
    raise SystemExit(f"{len(failures)} unit check(s) failed: {failures}")
print("All unit checks passed.")
