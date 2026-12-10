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

# ---------- v1.2.1：連結整理、憑證、錯誤分類 ----------
USER_URL = ("https://www.bilibili.com/zh-Hans/video/BV1tK1Pz9EKR/?spm_id_from=333.788.videopod.sections"
            "&vd_source=11e662b8325d40ee6793e79c43c0752c")
N = app.normalize_url
check("normalize: the user's URL (locale + tracking params)", N(USER_URL) == "https://www.bilibili.com/video/BV1tK1Pz9EKR/")
check("normalize: user's URL is Bilibili", app.platform_of(N(USER_URL)) == "Bilibili")
check("normalize: zh-Hant", N("https://www.bilibili.com/zh-Hant/video/BV1tK1Pz9EKR") == "https://www.bilibili.com/video/BV1tK1Pz9EKR/")
check("normalize: en prefix", N("https://www.bilibili.com/en/video/BV1tK1Pz9EKR/?p=2&spm_id_from=x") == "https://www.bilibili.com/video/BV1tK1Pz9EKR/?p=2")
check("normalize: keeps p=1", N("https://www.bilibili.com/video/BV1tK1Pz9EKR/?p=1&vd_source=a") == "https://www.bilibili.com/video/BV1tK1Pz9EKR/?p=1")
check("normalize: mobile", N("https://m.bilibili.com/video/BV1tK1Pz9EKR?share_source=copy_web") == "https://www.bilibili.com/video/BV1tK1Pz9EKR/")
check("normalize: bare domain, no www", N("https://bilibili.com/video/BV1tK1Pz9EKR") == "https://www.bilibili.com/video/BV1tK1Pz9EKR/")
check("normalize: av number", N("https://www.bilibili.com/video/av170001/?t=30") == "https://www.bilibili.com/video/av170001/")
check("normalize: festival bvid", N("https://www.bilibili.com/festival/abc?bvid=BV1tK1Pz9EKR&spm=1") == "https://www.bilibili.com/video/BV1tK1Pz9EKR/")
check("normalize: list bvid", N("https://www.bilibili.com/list/ml123?bvid=BV1tK1Pz9EKR&oid=1") == "https://www.bilibili.com/video/BV1tK1Pz9EKR/")
check("normalize: bangumi", N("https://www.bilibili.com/zh-Hans/bangumi/play/ep267851/?from=x") == "https://www.bilibili.com/bangumi/play/ep267851")
check("normalize: short link kept without network", N("https://b23.tv/AbC123") == "https://b23.tv/AbC123")
check("normalize: other sites untouched", N("https://www.youtube.com/watch?v=x&list=PL1") == "https://www.youtube.com/watch?v=x&list=PL1")
check("normalize: lookalike host untouched", N("https://notbilibili.com.evil.example/zh-Hans/video/BV1tK1Pz9EKR") == "https://notbilibili.com.evil.example/zh-Hans/video/BV1tK1Pz9EKR")
check("bili_parse on the user's URL", app.bili_parse(USER_URL) == (("bvid", "BV1tK1Pz9EKR"), None))
check("bili_parse keeps part", app.bili_parse(USER_URL.replace("/?", "/?p=3&")) == (("bvid", "BV1tK1Pz9EKR"), 3))
check("new_job normalises the URL", app.new_job(USER_URL, "h264")["url"] == "https://www.bilibili.com/video/BV1tK1Pz9EKR/")
check("pornhub platform", app.platform_of("https://www.pornhub.com/view_video.php?viewkey=abc") == "Pornhub"
      and app.platform_of("https://uk.pornhub.com/view_video.php?viewkey=abc") == "Pornhub")
check("not pornhub lookalike", app.platform_of("https://notpornhub.com.example/x") != "Pornhub")

# certifi：憑證檔環境變數
import subprocess
import certifi
env = {}
used = app.setup_certs(env, certifi.where())
check("setup_certs sets SSL_CERT_FILE / REQUESTS_CA_BUNDLE / CURL_CA_BUNDLE",
      all(env.get(k) == certifi.where() for k in ("SSL_CERT_FILE", "REQUESTS_CA_BUNDLE", "CURL_CA_BUNDLE")) and used == certifi.where())
env2 = {"SSL_CERT_FILE": certifi.where() + ".missing"}
app.setup_certs(env2, certifi.where())
check("setup_certs replaces a broken path", env2["SSL_CERT_FILE"] == certifi.where())
mine = os.path.join(TMP, "mine.pem"); open(mine, "w").write("x")
env3 = {"SSL_CERT_FILE": mine}
app.setup_certs(env3, certifi.where())
check("setup_certs keeps a valid user-set file", env3["SSL_CERT_FILE"] == mine)
check("app process has SSL_CERT_FILE at start-up", os.path.isfile(os.environ.get("SSL_CERT_FILE", "")))
r = subprocess.run([sys.executable, "-c", "import ssl;print(ssl.create_default_context().cert_store_stats()['x509_ca'])"],
                   env=dict(os.environ, SSL_CERT_FILE=certifi.where(), SSL_CERT_DIR=os.path.join(TMP, "nodir")),
                   capture_output=True, text=True)
check("a plain child Python loads CA certificates from SSL_CERT_FILE", r.returncode == 0 and int(r.stdout.strip() or 0) > 50)

# 錯誤分類
C = lambda t: app.classify_error(t)[0]
check("error: SSL cert (the user's error)", C("ERROR: [generic] ?spm_id_from=333.788.videopod: Unable to download webpage: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1002)") == "ssl_cert")
check("error: DNS / network", C("ERROR: Unable to download webpage: <urlopen error [Errno 8] nodename nor servname provided, or not known>") == "network")
check("error: connection refused", C("ERROR: unable to download: [Errno 111] Connection refused") == "network")
check("error: timeout stays timeout", C("ERROR: Unable to download webpage: The read operation timed out") == "timeout")
check("error: HTTP 403 blocked", C("ERROR: [PornHub] x: Unable to download webpage: HTTP Error 403: Forbidden") == "blocked")
check("error: HTTP 429 blocked", C("ERROR: HTTP Error 429: Too Many Requests") == "blocked")
check("error: geo blocked", C("ERROR: [youtube] x: The uploader has not made this video available in your country") == "blocked")
check("error: bilibili 412", C("ERROR: [BiliBili] 1tK: Unable to download webpage: HTTP Error 412: Precondition Failed") == "bili_blocked")
check("error: login required", C("ERROR: [Youtube] x: Please sign in to view this video") == "login_required")
check("error: age verification", C("ERROR: This site requires age verification") == "age_verify")
check("error: unsupported", C("ERROR: Unsupported URL: https://example.com/x") == "unsupported")
check("error: private", C("ERROR: [youtube] x: Private video. Sign in if you've been granted access") == "private")
check("error: not found", C("ERROR: [youtube] x: Video unavailable") == "not_found")
check("error: unknown stays generic", C("ERROR: something odd") == "generic")
check("friendly_info generic has no inline technical text", "something odd" not in app.friendly_info("ERROR: something odd")["error"])
j = app.new_job("https://www.pornhub.com/view_video.php?viewkey=abc", "h264")
app.handle_error(j, Exception("ERROR: [PornHub] abc: This site requires age verification"))
check("pornhub age error offers browser login", j.get("need_login") is True and j["error_code"] == "age_verify" and "age verification" in j["error_tech"])
j2 = app.new_job("https://www.pornhub.com/view_video.php?viewkey=abc", "h264", use_login=True, browser="chrome")
app.handle_error(j2, Exception("ERROR: [PornHub] abc: This site requires age verification"))
check("no repeated login offer after trying login", not j2.get("need_login"))
j3 = app.new_job(USER_URL, "h264")
app.handle_error(j3, Exception("ERROR: [BiliBili] x: Unable to download webpage: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed"))
check("failed job: code, tech text kept, no title", j3["error_code"] == "ssl_cert" and "CERTIFICATE_VERIFY_FAILED" in j3["error_tech"] and not j3.get("title"))
check("error_tech is public (shown behind Details)", "error_tech" in app.public(j3))

# yt-dlp 路線的 Bilibili 分集清單：用網頁介面補上集名及長度
_orig_bili_api = app.bili_api
app.bili_api = lambda path, job, params: {"pages": [{"page": 1, "part": "第一季", "duration": 18858}, {"page": 2, "part": "第二季", "duration": 12935}, {"page": 3, "part": "第三季", "duration": 7496}]}
_pl = {"entries": [{"url": "https://www.bilibili.com/video/BV1tK1Pz9EKR?p=%d" % i, "title": "#%d" % i, "duration": None} for i in (1, 2, 3)]}
app.bili_name_parts({"url": USER_URL, "id": "x"}, _pl)
check("bili_name_parts fills part titles and durations",
      [e["title"] for e in _pl["entries"]] == ["第一季", "第二季", "第三季"] and [e["duration"] for e in _pl["entries"]] == [18858, 12935, 7496])
app.bili_api = _orig_bili_api

check("Bilibili CDN rejection (HTTP 567 / 403) triggers the web-api fallback",
      all(app.BILI_CDN_REJECT.search(x) for x in ("ERROR: [download] Got error: HTTP Error 567: Unknown Status. Giving up after 10 retries",
                                                  "ERROR: unable to download video data: HTTP Error 403: Forbidden"))
      and not app.BILI_CDN_REJECT.search("ERROR: ffmpeg not found"))

check("error_lines keeps text after an embedded carriage return",
      app.error_lines("ERROR: \r[download] Got error: HTTP Error 567: Unknown Status. Giving up\nok") == ["ERROR:  [download] Got error: HTTP Error 567: Unknown Status. Giving up"])

# 網頁：每種語言都有新的錯誤訊息
import re as _re, json as _json
_html = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "index.html"), encoding="utf-8").read()
_i18n = _html[_html.index("const I18N={"):_html.index("const LANGS=")]
_langs = _re.findall(r'^ "([A-Za-z-]+)": \{', _i18n, _re.M)
check("7 UI languages", _langs == ["zh-Hant", "zh-Hans", "en", "ja", "de", "pt", "hi"])
_need = ["e_ssl_cert", "e_network", "e_blocked", "e_age_verify", "e_generic", "e_login_required", "e_unsupported", "e_timeout", "details", "fetch_failed", "retry_login_site"]
_blocks = _re.split(r'^ "[A-Za-z-]+": \{', _i18n, flags=_re.M)[1:]
check("each language has every new message", all(all(('"%s":' % k) in b for k in _need) for b in _blocks))
check("generic message has no {detail} placeholder", all("{detail}" not in _re.search(r'"e_generic": "([^"]*)"', b).group(1) for b in _blocks))
_codes_missing = [c for c in app.ERR_ZH if ('"e_%s":' % c) not in _blocks[0]]
check("no error code missing a translation (%s)" % _codes_missing, not _codes_missing)

print("")
if failures:
    raise SystemExit(f"{len(failures)} unit check(s) failed: {failures}")
print("All unit checks passed.")
