import os, re, json, time, threading, uuid, subprocess, urllib.request, urllib.parse, urllib.error, sys, shutil, signal, glob, hashlib, ssl

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

_OrigSSLContext = ssl.SSLContext   # truststore 取代 ssl.SSLContext 之前先保留原版，供 certifi 後備使用
import truststore; truststore.inject_into_ssl()
from flask import Flask, request, jsonify
import yt_dlp, imageio_ffmpeg
from opencc import OpenCC

APP_VERSION = '1.2.2'
APP_DIR = os.path.dirname(os.path.abspath(__file__))
# 安裝版（PyInstaller 打包）：程式檔案在唯讀的安裝資料夾，網頁檔在 _MEIPASS
FROZEN = bool(getattr(sys, 'frozen', False))
RES_DIR = getattr(sys, '_MEIPASS', APP_DIR)
DEFAULT_SAVE_DIR = os.environ.get('EVD_SAVE_DIR') or os.path.expanduser("~/Downloads/影片下載")
# 設定及下載歷史存放在用戶資料夾（不在程式資料夾），更新程式時不會遺失
DATA_DIR = os.environ.get('EVD_DATA_DIR') or os.path.join(os.path.expanduser('~'), '.easy-video-downloader')
SETTINGS_FILE = os.path.join(DATA_DIR, 'settings.json')
HISTORY_FILE = os.path.join(DATA_DIR, 'history.json')
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
S2T = OpenCC('s2hk')
MUA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'
DUA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
TTWID_FILE = os.path.join(DATA_DIR if FROZEN else APP_DIR, 'ttwid.txt')

# ---------- SSL 憑證 / SSL certificates ----------
# 本程式自己的連線用 truststore（系統憑證庫）。yt-dlp 在子程序中執行，用的是 Python 預設憑證；
# python.org 版 Python 在 macOS 上沒有安裝憑證時會出現 CERTIFICATE_VERIFY_FAILED，
# 所以啟動時把 SSL_CERT_FILE 等設為 certifi 憑證檔，子程序會繼承。
# Our own calls use truststore (OS store). yt-dlp runs in a child process with Python's default
# certificates, which are missing on python.org builds for macOS, so we point SSL_CERT_FILE and
# friends at certifi's bundle at start-up; child processes inherit it.
SYSTEM_CA_CANDIDATES = ('/etc/ssl/cert.pem', '/private/etc/ssl/cert.pem', '/etc/ssl/certs/ca-certificates.crt',
                        '/etc/pki/tls/certs/ca-bundle.crt')

def find_ca_file():
    try:
        import certifi
        p = certifi.where()
        if os.path.isfile(p): return p
    except Exception:
        pass
    for p in SYSTEM_CA_CANDIDATES:
        if os.path.isfile(p): return p
    return None

CA_FILE = find_ca_file()

def setup_certs(environ=None, ca_file=None):
    """把 SSL_CERT_FILE、REQUESTS_CA_BUNDLE、CURL_CA_BUNDLE 指向憑證檔（用戶已自行設定有效檔案時不覆蓋）。傳回使用的檔案。"""
    env = os.environ if environ is None else environ
    ca = ca_file or CA_FILE
    used = None
    for k in ('SSL_CERT_FILE', 'REQUESTS_CA_BUNDLE', 'CURL_CA_BUNDLE'):
        cur = env.get(k)
        if cur and os.path.isfile(cur):
            used = used or cur
        elif ca:
            env[k] = ca; used = used or ca
    return used

setup_certs()

def _certifi_context():
    c = _OrigSSLContext(ssl.PROTOCOL_TLS_CLIENT)
    c.check_hostname = True; c.verify_mode = ssl.CERT_REQUIRED
    c.load_verify_locations(cafile=CA_FILE)
    return c

def _is_cert_error(e):
    r = getattr(e, 'reason', e)
    return isinstance(r, ssl.SSLCertVerificationError) or 'CERTIFICATE_VERIFY_FAILED' in str(e)

def urlopen(req, timeout=30):
    """urllib.request.urlopen；系統憑證驗證失敗時，改用 certifi 憑證再試一次。"""
    try:
        return urllib.request.urlopen(req, timeout=timeout)
    except (urllib.error.URLError, ssl.SSLError) as e:
        if CA_FILE and _is_cert_error(e):
            return urllib.request.urlopen(req, timeout=timeout, context=_certifi_context())
        raise

def urlretrieve(url, dest):
    with urlopen(urllib.request.Request(url, headers={'User-Agent': DUA}), timeout=60) as r, open(dest, 'wb') as f:
        shutil.copyfileobj(r, f)
app = Flask(__name__)
jobs = {}
CTRL = {}            # 每個工作的控制資料（子程序、暫停／停止要求），不會傳到網頁
ttwid_lock = threading.Lock()
data_lock = threading.Lock()
SLOTS = threading.Semaphore(3)   # 最多同時下載 3 個
def current_os():
    s = sys.platform
    if s == 'darwin':
        return 'macos'
    if s.startswith('win'):
        return 'windows'
    return 'linux'

def browsers_for_os(osname=None):
    osname = osname or current_os()
    if osname == 'macos':
        return ('safari', 'chrome', 'firefox', 'edge', 'brave', 'opera', 'vivaldi', 'chromium')
    if osname == 'windows':
        return ('chrome', 'edge', 'firefox', 'brave', 'opera', 'vivaldi', 'chromium')
    return ('chrome', 'firefox', 'chromium', 'edge', 'brave', 'opera', 'vivaldi')

ALL_BROWSERS = ('safari', 'chrome', 'firefox', 'edge', 'brave', 'opera', 'vivaldi', 'chromium')
BNAME = {'safari':'Safari','chrome':'Chrome','firefox':'Firefox','edge':'Edge','brave':'Brave','opera':'Opera','vivaldi':'Vivaldi','chromium':'Chromium'}

def default_browser():
    return browsers_for_os()[0]

def ui_strings(osname=None):
    osname = osname or current_os()
    if osname == 'macos':
        return {
            'paste_hint': '未能讀取剪貼簿，請按 ⌘V 貼上。',
            'reveal_label': '在 Finder 中顯示',
            'step3': '按「開始下載」，完成後可直接播放或在 Finder 中顯示。',
        }
    return {
        'paste_hint': '未能讀取剪貼簿，請按 Ctrl+V 貼上。',
        'reveal_label': '在資料夾中顯示',
        'step3': '按「開始下載」，完成後可直接播放或在資料夾中顯示。',
    }

def login_tip_code(b):
    osname = current_os()
    if b == 'firefox': return 'tip_firefox'
    if osname == 'macos': return 'tip_safari_mac' if b == 'safari' else 'tip_mac_keychain'
    if osname == 'windows': return 'tip_win'
    return 'tip_linux'

def login_tip(b):
    osname = current_os()
    n = BNAME.get(b, b)
    if osname == 'macos':
        if b == 'safari':
            return '請在「系統設定 → 私隱與安全性 → 完全磁碟取用權限」剔選「終端機」，然後重新開啟影片下載器。'
        if b == 'firefox':
            return '請確認已在 Firefox 登入 X，並先完全關閉 Firefox 再試。'
        return f'請確認已在 {n} 登入 X。如 Mac 彈出視窗詢問是否允許讀取「鑰匙圈」，請按「允許」。'
    if osname == 'windows':
        if b == 'firefox':
            return '請確認已在 Firefox 登入 X，並先完全關閉 Firefox 再試。'
        return f'請確認已在 {n} 登入 X。如未能讀取登入資料，請先完全關閉 {n} 再試（Windows 會鎖住 cookie 資料庫）。'
    if b == 'firefox':
        return '請確認已在 Firefox 登入 X，並先完全關閉 Firefox 再試。'
    return f'請確認已在 {n} 登入 X。如系統詢問是否允許讀取鑰匙圈（keyring / libsecret），請按允許。若仍然失敗，請先關閉 {n} 再試。'

def _run_cmd(cmd, timeout=15):
    try:
        r = subprocess.run(cmd, timeout=timeout, capture_output=True)
    except FileNotFoundError:
        return False, f'找不到指令：{cmd[0]}'
    except subprocess.TimeoutExpired:
        return False, '開啟逾時。'
    except Exception as e:
        return False, str(e)
    if r.returncode != 0:
        err = (r.stderr or r.stdout or b'').decode('utf-8', 'ignore').strip()
        return False, err or f'{cmd[0]} 傳回錯誤代碼 {r.returncode}'
    return True, ''

def open_path(path):
    path = os.path.abspath(path)
    osname = current_os()
    if osname == 'macos':
        return _run_cmd(['open', path])
    if osname == 'windows':
        try:
            os.startfile(path)  # type: ignore[attr-defined]
            return True, ''
        except AttributeError:
            return False, '此系統不支援 os.startfile。'
        except OSError as e:
            return False, str(e)
    if not shutil.which('xdg-open'):
        return False, '找不到指令：xdg-open'
    return _run_cmd(['xdg-open', path])

def reveal_path(path):
    path = os.path.abspath(path)
    osname = current_os()
    if osname == 'macos':
        return _run_cmd(['open', '-R', path])
    if osname == 'windows':
        # explorer /select, often returns a non-zero code even when it succeeds
        try:
            subprocess.Popen(['explorer', '/select,' + path])
            return True, ''
        except FileNotFoundError:
            return False, '找不到指令：explorer'
        except Exception as e:
            return False, str(e)
    # Linux: prefer a file manager that can select the file, else open the folder
    folder = path if os.path.isdir(path) else os.path.dirname(path)
    select_cmds = []
    if shutil.which('nautilus'):
        select_cmds.append(['nautilus', '--select', path])
    if shutil.which('dolphin'):
        select_cmds.append(['dolphin', '--select', path])
    if shutil.which('nemo'):
        select_cmds.append(['nemo', path])
    if shutil.which('caja'):
        select_cmds.append(['caja', '--select', path])
    for cmd in select_cmds:
        ok, err = _run_cmd(cmd)
        if ok:
            return True, ''
    if not shutil.which('xdg-open'):
        return False, err if select_cmds else '找不到指令：xdg-open'
    return _run_cmd(['xdg-open', folder])

def find_url(text):
    m = re.search(r'https?://[^\s，。！？、\u4e00-\u9fff]+', text)
    return m.group(0) if m else None

def platform_of(url):
    if 'douyin' in url: return '抖音'
    if 'tiktok' in url: return 'TikTok'
    if 'youtu' in url: return 'YouTube'
    if re.search(r'(^|//|\.)(bilibili\.com|b23\.tv|bili2233\.cn)(/|$)', url): return 'Bilibili'
    if 'facebook.com' in url or 'fb.watch' in url or 'fb.com' in url: return 'Facebook'
    if re.search(r'(^|//|\.)(x|twitter)\.com/', url): return 'X'
    if re.search(r'(^|//|\.)pornhub(premium)?\.(com|net|org)(/|$)', url, re.I): return 'Pornhub'
    return '其他'

# ---------- 連結整理 / URL clean-up ----------
BILI_LOCALE_RE = re.compile(r'^/[a-z]{2,3}(?:-[A-Za-z]{2,4})?(?=/(?:video|bangumi|festival|list|medialist|cheese|s|opus|v|read)(?:/|$))')

def _bili_video_url(bvid=None, aid=None, p=None):
    ident = bvid or f'av{aid}'
    return f'https://www.bilibili.com/video/{ident}/' + (f'?p={p}' if p else '')

def normalize_bilibili(url):
    """整理 Bilibili 連結：去掉語言前綴（/zh-Hans/）、追蹤參數，手機版轉為網頁版，只保留分集 p。"""
    try:
        u = urllib.parse.urlsplit(url.strip())
    except ValueError:
        return url
    host = (u.hostname or '').lower()
    if not (host == 'bilibili.com' or host.endswith('.bilibili.com')):
        return url
    path = BILI_LOCALE_RE.sub('', u.path)
    path = re.sub(r'^/s/video/', '/video/', path)       # 分享連結 /s/video/BV…
    q = urllib.parse.parse_qs(u.query)
    p = None
    try:
        p = int((q.get('p') or [''])[0]) or None
    except ValueError:
        pass
    m = re.match(r'^/video/(BV[0-9A-Za-z]{10})(?:/|$)', path, re.I)
    if m: return _bili_video_url(bvid=m.group(1), p=p)
    m = re.match(r'^/video/av(\d+)(?:/|$)', path, re.I)
    if m: return _bili_video_url(aid=m.group(1), p=p)
    if re.match(r'^/(festival|list|medialist)(/|$)', path):   # 合集、活動頁、稍後再看：帶 bvid 參數
        b = (q.get('bvid') or [''])[0]
        if re.fullmatch(r'BV[0-9A-Za-z]{10}', b, re.I): return _bili_video_url(bvid=b, p=p)
    m = re.match(r'^/bangumi/play/((?:ep|ss)\d+)', path)
    if m: return f'https://www.bilibili.com/bangumi/play/{m.group(1)}'
    m = re.match(r'^/cheese/play/((?:ep|ss)\d+)', path)
    if m: return f'https://www.bilibili.com/cheese/play/{m.group(1)}'
    return url

def resolve_short_url(url):
    """b23.tv、bili2233.cn 短連結：跟隨轉址取得真正連結。"""
    if not re.search(r'//(b23\.tv|bili2233\.cn)/', url): return url
    try:
        return urlopen(urllib.request.Request(url, headers={'User-Agent': DUA}), timeout=30).geturl()
    except Exception:
        return url

def normalize_url(url, resolve=False):
    """整理用戶貼上的連結。resolve=True 時會連網展開短連結。"""
    url = (url or '').strip()
    if resolve: url = resolve_short_url(url)
    if platform_of(url) == 'Bilibili': return normalize_bilibili(url)
    return url

def clean_title(t, vid):
    t = S2T.convert(t or '')
    t = re.sub(r'#\S+', '', t)                 # 去掉話題標籤
    t = re.sub(r'\s+', ' ', t).strip()
    return t or vid

def safe_name(t):
    t = re.sub(r'[\\/:*?"<>|\n\r\t%]+', ' ', t)
    return t.strip().rstrip('.').strip()[:50].strip() or 'video'

def strip_ansi(err):
    return re.sub(r'\x1b\[[0-9;]*m', '', str(err))

# 錯誤訊息：保留中文 error 欄位（向後兼容），另加 error_code / error_params 供網頁翻譯
ERR_ZH = {
    'yt_bot': 'YouTube 暫時要求確認不是機械人，請稍後再試，或改用瀏覽器登入。',
    'private': '此影片為私密影片，無法下載。',
    'not_found': '影片不存在或已被刪除。',
    'login_required': '此影片需要登入帳戶才能觀看，暫不支援。',
    'unsupported': '暫不支援此連結，請確認是抖音、TikTok、YouTube、Bilibili、Facebook 或 X 的影片連結。',
    'no_bili_login': '在 {b} 找不到 Bilibili 的登入資料，請先在 {b} 登入 Bilibili，或在「設定」關閉 Bilibili 登入。',
    'bili_blocked': 'Bilibili 暫時拒絕連線（HTTP 412），請稍後再試。',
    'trash_failed': '未能把檔案移到垃圾桶。（技術資料：{detail}）',
    'busy': '此項目正在處理中，請稍後再試。',
    'not_found_job': '找不到此下載項目。',
    'bad_folder': '未能使用此資料夾：{detail}',
    'no_entries': '找不到可下載的集數。',
    'timeout': '網絡連線逾時，請稍後再試。',
    'ssl_cert': '電腦未能驗證網站的安全憑證（SSL），所以連線被中止。請更新本程式；如使用公司或學校網絡，或有防毒軟件監察網絡，請暫時關閉後再試。',
    'network': '連不上網站，請檢查網絡連線後再試。',
    'blocked': '網站暫時拒絕了這次連線（可能因為地區限制或請求太頻繁），請稍後再試。',
    'age_verify': '此網站要求登入或年齡驗證。如你已在瀏覽器完成登入或驗證，可以選擇該瀏覽器，讓本程式臨時讀取其登入資料再試（只用於這次下載，不會儲存或顯示）。',
    'douyin_token': '無法取得抖音訪客憑證，請稍後再試。',
    'generic': '下載失敗，請稍後再試。如問題持續，請按「詳情」查看技術資料。',
    'no_x_login': '在 {b} 找不到 X 的登入資料，請先在 {b} 登入 X 再試。',
    'x_sensitive': '此帖子被 X 標為敏感內容，需要登入才能下載。如果還要繼續下載，你的 X 帳號有機會被封。',
    'cookie_read': '未能讀取 {b} 的登入資料。{tip_text}（技術資料：{detail}）',
    'file_not_found': '找不到檔案。',
    'file_missing': '檔案不存在。',
    'unknown_action': '未知的操作。',
    'open_failed': '無法開啟。',
    'folder_failed': '無法開啟資料夾。',
    'bad_link': '未能識別連結，請貼上完整的影片網址或分享文字。',
}

def err_info(code, **params):
    zh = ERR_ZH[code].format(**params)
    params = {k: v for k, v in params.items() if k != 'tip_text'}
    return dict(error=zh, error_code=code, error_params=params)

SSL_NEEDLES = ('certificate_verify_failed', 'certificate verify failed', 'sslcertverificationerror',
               'unable to get local issuer certificate', 'self-signed certificate', 'self signed certificate')
NETWORK_NEEDLES = ('name or service not known', 'nodename nor servname', 'getaddrinfo failed', 'temporary failure in name resolution',
                   'network is unreachable', 'no route to host', 'connection refused', 'connection reset', 'connection aborted',
                   'remote end closed', 'failed to resolve', 'no address associated', 'unable to connect to proxy',
                   'errno 8]', 'errno 11001]', 'errno 101]', 'errno 111]', 'errno 104]', 'errno 54]', 'urlopen error')
BLOCKED_NEEDLES = ('http error 403', '403: forbidden', 'http error 429', 'too many requests', 'http error 451', 'http error 412',
                   '412: precondition')
GEO_NEEDLES = ('in your country', 'geo restrict', 'geo-restrict', 'geo-block', 'blocked it in your', 'blocked in your')
AGE_NEEDLES = ('age verification', 'verify your age', 'age-verification', 'verify you are', 'age gate', 'age-gate',
               'over 18', 'adults only', 'must be 18')

def classify_error(err):
    """把 yt-dlp／網絡錯誤文字歸類為錯誤代碼；傳回 (code, params)。"""
    err = strip_ansi(err)
    e = err.lower()
    if 'NO_BILI_LOGIN' in err: return 'no_bili_login', dict(b=err.split('NO_BILI_LOGIN:')[-1].strip()[:20] or 'Chrome')
    if any(k in e for k in SSL_NEEDLES): return 'ssl_cert', {}
    if 'confirm you' in e and 'not a bot' in e: return 'yt_bot', {}
    if 'DOUYIN_TOKEN' in err or '抖音訪客憑證' in err: return 'douyin_token', {}
    if '412' in err and 'bilibili' in e: return 'bili_blocked', {}
    if any(k in e for k in AGE_NEEDLES): return 'age_verify', {}
    if 'private' in e or '私密' in err: return 'private', {}
    if 'unsupported url' in e: return 'unsupported', {}
    if any(k in e for k in GEO_NEEDLES): return 'blocked', {}
    if 'not available' in e or 'unavailable' in e or 'removed' in e or '已刪除' in err: return 'not_found', {}
    if 'age-restricted' in e or 'age restricted' in e or 'confirm your age' in e: return 'login_required', {}
    if re.search(r'(please |you must |need(?:s|ed)? to )?(log ?in|sign in)( to (view|watch|continue|access))?', e) and 'bot' not in e:
        # only treat clear login walls, not every occurrence of "sign in"
        if any(k in e for k in ('please sign in', 'please log in', 'sign in to view', 'sign in to watch',
                                 'sign in to continue', 'sign in to access', 'login required',
                                 'log in required', 'you must sign in', 'you must log in',
                                 'need to sign in', 'need to log in', 'requires login', 'requires sign-in',
                                 'registered users', 'members only', 'premium')):
            return 'login_required', {}
    if 'timed out' in e or 'timeout' in e: return 'timeout', {}
    if any(k in e for k in NETWORK_NEEDLES): return 'network', {}
    if any(k in e for k in BLOCKED_NEEDLES): return 'blocked', {}
    return 'generic', dict(detail=err[:160])

def friendly_info(err):
    code, params = classify_error(err)
    return err_info(code, **params)

def friendly(err):
    return friendly_info(err)['error']

# ---------- 抖音 ----------
def get_ttwid(url, fresh=False):
    with ttwid_lock:
        if not fresh and os.path.exists(TTWID_FILE):
            with open(TTWID_FILE, encoding='utf-8') as _f:
                return _f.read().strip()
        tt = None
        try:
            body = json.dumps({"region":"cn","aid":1768,"needFid":False,"service":"www.ixigua.com","migrate_info":{"ticket":"","source":"node"},"cbUrlProtocol":"https","union":True}).encode()
            r = urlopen(urllib.request.Request('https://ttwid.bytedance.com/ttwid/union/register/', data=body, headers={'Content-Type':'application/json','User-Agent':MUA}), timeout=20)
            for h in r.headers.get_all('Set-Cookie') or []:
                m = re.match(r'ttwid=([^;]+)', h)
                if m: tt = m.group(1)
        except Exception:
            pass
        if not tt:
            try:
                from playwright.sync_api import sync_playwright
            except ImportError:   # 安裝版沒有附帶 Playwright
                raise Exception('DOUYIN_TOKEN 無法取得抖音訪客憑證，請稍後再試。')
            with sync_playwright() as p:
                b = p.chromium.launch(headless=True)
                c = b.new_context(user_agent='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36')
                pg = c.new_page()
                try: pg.goto(url, timeout=45000, wait_until='domcontentloaded')
                except Exception: pass
                time.sleep(6)
                v = [k['value'] for k in c.cookies() if k['name'] == 'ttwid']
                b.close()
            tt = v[0] if v else None
        if not tt: raise Exception('DOUYIN_TOKEN 無法取得抖音訪客憑證，請稍後再試。')
        os.makedirs(os.path.dirname(TTWID_FILE), exist_ok=True)
        with open(TTWID_FILE, 'w', encoding='utf-8') as _f:
            _f.write(tt)
        return tt

def find_x_profile(b):
    # 只檢查 cookie 名稱（不解密、不讀取內容），找出哪個瀏覽器用戶登入了 X
    import sqlite3, tempfile, glob
    from yt_dlp.cookies import _get_chromium_based_browser_settings
    root = _get_chromium_based_browser_settings(b)['browser_dir']
    found = []
    for db in glob.glob(os.path.join(root, '*', 'Cookies')) + glob.glob(os.path.join(root, '*', 'Network', 'Cookies')):
        prof = os.path.relpath(db, root).split(os.sep)[0]
        try:
            with tempfile.TemporaryDirectory() as t:
                c = os.path.join(t, 'c'); shutil.copy(db, c)
                con = sqlite3.connect(c)
                n = con.execute("SELECT COUNT(*) FROM cookies WHERE name='auth_token' AND (host_key LIKE '%x.com' OR host_key LIKE '%twitter.com')").fetchone()[0]
                con.close()
            if n: found.append((os.path.getmtime(db), prof))
        except Exception:
            pass
    if not found: raise Exception('NO_X_LOGIN')
    return max(found)[1]


# ---------- 設定及下載歷史 ----------
RESOLUTIONS = ('best', '2160', '1440', '1080', '720', '480')

def _read_json(path, default):
    try:
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return default

def _write_json(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    os.replace(tmp, path)

def default_settings():
    return dict(save_dir=DEFAULT_SAVE_DIR, resolution='best', subs=False,
                bili_login=False, bili_browser=default_browser())

def load_settings():
    s = default_settings()
    saved = _read_json(SETTINGS_FILE, {})
    if isinstance(saved, dict):
        s.update({k: v for k, v in saved.items() if k in s})
    if s['resolution'] not in RESOLUTIONS: s['resolution'] = 'best'
    if s['bili_browser'] not in browsers_for_os(): s['bili_browser'] = default_browser()
    s['subs'] = bool(s['subs']); s['bili_login'] = bool(s['bili_login'])
    if not isinstance(s['save_dir'], str) or not s['save_dir'].strip(): s['save_dir'] = DEFAULT_SAVE_DIR
    return s

SETTINGS = load_settings()

def save_dir():
    d = SETTINGS['save_dir']
    try:
        os.makedirs(d, exist_ok=True)
        return d
    except OSError:
        os.makedirs(DEFAULT_SAVE_DIR, exist_ok=True)
        return DEFAULT_SAVE_DIR

save_dir()

def history():
    h = _read_json(HISTORY_FILE, {})
    return h if isinstance(h, dict) else {}

def history_add(job):
    key = job.get('key')
    if not key or not job.get('file'): return
    with data_lock:
        h = history()
        h[key] = dict(file=job['file'], title=job.get('title'), url=job.get('url'), time=time.time())
        _write_json(HISTORY_FILE, h)

def history_remove_file(path):
    with data_lock:
        h = history()
        n = {k: v for k, v in h.items() if v.get('file') != path}
        if len(n) != len(h): _write_json(HISTORY_FILE, n)

def history_find(key):
    if not key: return None
    rec = history().get(key)
    if rec and rec.get('file') and os.path.exists(rec['file']):
        return rec
    return None

# ---------- 子程序控制（停止／暫停） ----------
class Interrupted(Exception):
    pass

IS_WIN = sys.platform.startswith('win')

def popen(cmd, **kw):
    env = dict(os.environ, PYTHONIOENCODING='utf-8', PYTHONUTF8='1')
    opts = dict(stdin=subprocess.DEVNULL, env=env)
    if IS_WIN:
        opts['creationflags'] = getattr(subprocess, 'CREATE_NEW_PROCESS_GROUP', 0) | getattr(subprocess, 'CREATE_NO_WINDOW', 0)
    else:
        opts['start_new_session'] = True
    opts.update(kw)
    return subprocess.Popen(cmd, **opts)

def kill_tree(p):
    if p is None or p.poll() is not None: return
    try:
        if IS_WIN:
            subprocess.run(['taskkill', '/PID', str(p.pid), '/T', '/F'], capture_output=True, timeout=15)
        else:
            try: os.killpg(p.pid, signal.SIGTERM)
            except ProcessLookupError: return
            try: p.wait(timeout=4)
            except subprocess.TimeoutExpired:
                os.killpg(p.pid, signal.SIGKILL)
    except Exception:
        try: p.kill()
        except Exception: pass
    try: p.wait(timeout=5)
    except Exception: pass

def ctrl(jid):
    return CTRL.setdefault(jid, {'proc': None, 'act': None})

def check_ctrl(jid):
    act = ctrl(jid).get('act')
    if act in ('pause', 'stop'): raise Interrupted(act)

def run_proc(jid, cmd, on_line=None, timeout=None):
    """執行子程序並逐行讀取輸出；可被暫停／停止中斷。傳回 (returncode, 全部輸出)。"""
    check_ctrl(jid)
    p = popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    c = ctrl(jid); c['proc'] = p
    out = []
    t0 = time.time()
    try:
        for raw in iter(p.stdout.readline, b''):
            line = raw.decode('utf-8', 'replace').rstrip('\r\n')
            out.append(line)
            if len(out) > 4000: del out[:2000]
            if on_line: on_line(line)
            if timeout and time.time() - t0 > timeout:
                kill_tree(p); break
        p.wait()
    finally:
        c['proc'] = None
    check_ctrl(jid)
    return p.returncode, '\n'.join(out)

def error_lines(text):
    """取出 yt-dlp 輸出中的 ERROR 行。行內可能夾有 \\r（str.splitlines 會把它當作換行，令錯誤文字被截斷），所以只用 \\n 分行。"""
    return [l.replace('\r', ' ').strip() for l in text.split('\n') if 'ERROR' in l]

def run_json(jid, cmd, timeout=180, keep=None):
    """執行 yt-dlp -J，stdout 為 JSON，stderr 為錯誤。"""
    check_ctrl(jid)
    p = popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    c = ctrl(jid); c['proc'] = p
    try:
        try:
            so, se = p.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            kill_tree(p); so, se = p.communicate()
            raise Exception('timed out')
    finally:
        c['proc'] = None
    check_ctrl(jid)
    err = se.decode('utf-8', 'replace')
    txt = so.decode('utf-8', 'replace').strip()
    if p.returncode != 0 or not txt:
        lines = error_lines(err) or err.strip().splitlines()[-3:]
        raise Exception('\n'.join(lines) or f'yt-dlp exit {p.returncode}')
    # yt-dlp 可能在 JSON 之前輸出其他文字
    txt = txt[txt.index('{'):]
    info = json.loads(txt)
    if keep is not None and info.get('_type') != 'playlist':
        # 保存影片資料，下載時直接使用，避免再讀取一次網頁（減少被 YouTube 要求驗證）
        try:
            d = os.path.join(DATA_DIR, 'tmp'); os.makedirs(d, exist_ok=True)
            f = os.path.join(d, keep['id'] + '.info.json')
            with open(f, 'w', encoding='utf-8') as fh: fh.write(txt)
            keep['_info_file'] = f; keep['_info_time'] = time.time()
        except OSError:
            pass
    return info

# ---------- yt-dlp 自動更新（背景執行，不阻礙下載） ----------
UPDATE = {'state': 'pending', 'version': getattr(getattr(yt_dlp, 'version', None), '__version__', ''), 'latest': None}
UPDATE_DONE = threading.Event()

def _ver_tuple(v):
    return tuple(int(x) for x in re.findall(r'\d+', v or '')[:4])

def _installed_ytdlp_version():
    try:
        r = subprocess.run([sys.executable, '-m', 'yt_dlp', '--version'], capture_output=True, timeout=60)
        return r.stdout.decode().strip() or UPDATE['version']
    except Exception:
        return UPDATE['version']

YTDLP_DIR = os.path.join(DATA_DIR, 'yt-dlp')   # 安裝版：更新後的 yt-dlp 放在這裏

def frozen_update(latest, info):
    """安裝版不能用 pip，改為下載 yt-dlp 官方 wheel（純 Python），驗證 SHA-256 後解壓到用戶資料夾。
    下次啟動 yt-dlp 時，launcher.py 會優先載入這個版本。"""
    import zipfile, tempfile
    whl = next((u for u in info.get('urls', []) if u.get('packagetype') == 'bdist_wheel'
                and u.get('filename', '').endswith('-py3-none-any.whl')), None)
    if not whl: return False
    os.makedirs(YTDLP_DIR, exist_ok=True)
    target = os.path.join(YTDLP_DIR, latest)
    tmp = tempfile.mkdtemp(prefix='new-', dir=YTDLP_DIR)
    try:
        r = urlopen(urllib.request.Request(whl['url'], headers={'User-Agent': 'easy-video-downloader'}), timeout=120)
        data = r.read()
        if hashlib.sha256(data).hexdigest() != (whl.get('digests') or {}).get('sha256'): return False
        fn = os.path.join(tmp, 'w.whl')
        with open(fn, 'wb') as f: f.write(data)
        with zipfile.ZipFile(fn) as z:
            names = [n for n in z.namelist() if n.startswith('yt_dlp/')]
            for n in names:
                if '..' in n or n.startswith('/'): return False
            z.extractall(os.path.join(tmp, 'lib'), members=names)
        lib = os.path.join(tmp, 'lib')
        r2 = subprocess.run([sys.executable, '-m', 'yt_dlp', '--version'], capture_output=True, timeout=120,
                            env=dict(os.environ, EVD_YTDLP_PATH=lib))
        if r2.returncode != 0 or _ver_tuple(r2.stdout.decode('utf-8', 'ignore')) != _ver_tuple(latest): return False
        shutil.rmtree(target, ignore_errors=True)
        os.replace(lib, target)
        with open(os.path.join(YTDLP_DIR, 'current.tmp'), 'w', encoding='utf-8') as f: f.write(latest)
        os.replace(os.path.join(YTDLP_DIR, 'current.tmp'), os.path.join(YTDLP_DIR, 'current'))
        for d in os.listdir(YTDLP_DIR):   # 只保留目前版本
            p = os.path.join(YTDLP_DIR, d)
            if os.path.isdir(p) and d != latest and not p.startswith(tmp):
                shutil.rmtree(p, ignore_errors=True)
        return True
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

def auto_update():
    try:
        in_venv = sys.prefix != getattr(sys, 'base_prefix', sys.prefix)
        if os.environ.get('EVD_NO_UPDATE') or not (in_venv or FROZEN):
            UPDATE['state'] = 'skipped'; return
        UPDATE['state'] = 'checking'
        r = urlopen(urllib.request.Request('https://pypi.org/pypi/yt-dlp/json', headers={'User-Agent': 'easy-video-downloader'}), timeout=20)
        info = json.load(r)
        latest = info['info']['version']
        UPDATE['latest'] = latest
        # EVD_TEST_UPDATE_FROM 只供測試：假裝目前版本較舊，以測試更新流程
        if _ver_tuple(latest) <= _ver_tuple(os.environ.get('EVD_TEST_UPDATE_FROM') or UPDATE['version']):
            UPDATE['state'] = 'latest'; return
        if FROZEN:
            # 新版下載及測試完成後才切換，下載中的工作不受影響
            UPDATE['state'] = 'updating'
            ok = frozen_update(latest, info)
            UPDATE['version'] = _installed_ytdlp_version()
            UPDATE['state'] = 'updated' if ok and _ver_tuple(UPDATE['version']) >= _ver_tuple(latest) else 'failed'
            return
        UPDATE['state'] = 'updating'
        res = subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', '--disable-pip-version-check', '--upgrade', 'yt-dlp'],
                             capture_output=True, timeout=300)
        UPDATE['version'] = _installed_ytdlp_version()
        UPDATE['state'] = 'updated' if res.returncode == 0 and _ver_tuple(UPDATE['version']) >= _ver_tuple(latest) else 'failed'
    except Exception:
        UPDATE['state'] = 'failed'
    finally:
        UPDATE_DONE.set()

def wait_for_update():
    # 更新期間 pip 會暫時移除舊版，等它完成（最多 90 秒）才啟動 yt-dlp
    if UPDATE['state'] == 'updating' and not FROZEN:
        UPDATE_DONE.wait(90)

# ---------- 檔案 ----------
def unique_base(folder, name, vid):
    base = os.path.join(folder, f'{name} [{vid}]')
    exts = ('.mp4', '.mp3', '.mkv', '.webm', '.m4a')
    def taken(b):
        return os.path.isdir(b) or any(os.path.exists(b + e) for e in exts)
    if not taken(base): return base
    n = 2
    while taken(f'{base} ({n})'): n += 1
    return f'{base} ({n})'

def files_with_prefix(base):
    folder, stem = os.path.split(base)
    try:
        names = os.listdir(folder)
    except OSError:
        return []
    out = []
    for n in names:
        if n.startswith(stem):
            rest = n[len(stem):]
            # 只配對「base.xxx」或「base.f123.mp4.part」之類，避免誤配「base (2).mp4」
            if rest == '' or rest.startswith('.'):
                out.append(os.path.join(folder, n))
    return out

def cleanup_temp(job):
    """停止下載後刪除未完成的暫存檔（只刪今次下載產生的檔案）。"""
    base = job.get('_base')
    if not base: return 0
    keep = set(job.get('_pre') or [])
    n = 0
    for f in files_with_prefix(base):
        if f in keep: continue
        try:
            if os.path.isdir(f): shutil.rmtree(f)
            else: os.remove(f)
            n += 1
        except OSError:
            pass
    return n

def job_files(job):
    fs = []
    if job.get('file'): fs.append(job['file'])
    fs += [f for f in job.get('subs_files') or [] if f not in fs]
    return [f for f in fs if os.path.exists(f)]

def to_trash(path):
    from send2trash import send2trash
    send2trash(os.path.abspath(path))

def disk_free(folder):
    if os.environ.get('EVD_TEST_FREE_BYTES'):   # 只供測試「空間不足」提示
        return int(os.environ['EVD_TEST_FREE_BYTES'])
    try:
        return shutil.disk_usage(folder).free
    except Exception:
        return None

def set_progress(job, done, total, speed=None, eta=None):
    if total:
        job['progress'] = max(0.0, min(99.9, round(done * 100 / total, 1)))
        job['total'] = int(total)
    job['downloaded'] = int(done or 0)
    job['speed'] = float(speed) if speed else None
    if eta is None and speed and total:
        eta = max(0, (total - done) / speed)
    job['eta'] = int(eta) if eta is not None else None

# ---------- 抖音 ----------
def stream_to(url, fn, job, headers, size_check=True, offset=0, overall=0):
    """下載到 fn.part，支援暫停後由 .part 繼續（HTTP Range）。"""
    part = fn + '.part'
    have = os.path.getsize(part) if os.path.exists(part) else 0
    h = dict(headers)
    h['Range'] = f'bytes={have}-'   # 部分伺服器（例如 Bilibili）一定要有 Range
    urls = url if isinstance(url, (list, tuple)) else [url]
    r = None; last = None
    for u in urls:
        try:
            r = urlopen(urllib.request.Request(u, headers=h), timeout=60); break
        except Exception as e:
            last = e
    if r is None: raise last
    if have and r.status != 206:
        have = 0   # 伺服器不支援續傳，重新下載
    total = int(r.headers.get('Content-Length') or 0) + have
    if total:
        job['est_size'] = total
        if size_check and not job.get('skip_disk'):
            free = disk_free(os.path.dirname(fn))
            if free is not None and total - have > free * 0.98:
                r.close()
                raise NeedConfirm('disk', need=total - have, free=free)
    got = have; t0 = time.time(); g0 = got; last = 0
    with open(part, 'ab' if have else 'wb') as f:
        while True:
            check_ctrl(job['id'])
            chunk = r.read(1 << 16)
            if not chunk: break
            f.write(chunk); got += len(chunk)
            now = time.time()
            if now - last > 0.5:
                sp = (got - g0) / max(now - t0, 0.001)
                set_progress(job, offset + got, max(overall, offset + total), sp); last = now
    os.replace(part, fn)
    return got

class NeedConfirm(Exception):
    def __init__(self, kind, **info):
        super().__init__(kind); self.kind = kind; self.info = info

def douyin_info(url):
    if not re.search(r'/(video|note|slides)/\d+', url) and 'modal_id' not in url:
        url = urlopen(urllib.request.Request(url, headers={'User-Agent': MUA}), timeout=30).geturl()
    m = re.search(r'/(video|note|slides)/(\d+)', url) or re.search(r'modal_id=(\d+)', url)
    if not m: raise Exception('Unsupported URL')
    vid = m.groups()[-1]; kind = 'note' if ('note' in url or 'slides' in url) else 'video'
    for fresh in (False, True):
        tt = get_ttwid(url, fresh)
        req = urllib.request.Request(f'https://www.iesdouyin.com/share/{kind}/{vid}/', headers={'User-Agent': MUA, 'Cookie': 'ttwid=' + tt})
        html = urlopen(req, timeout=30).read().decode('utf8', 'ignore')
        mm = re.search(r'window\._ROUTER_DATA\s*=\s*(\{.*?\})</script>', html, re.S)
        if mm:
            d = json.loads(mm.group(1))
            lst = [v for v in d['loaderData'].values() if v and isinstance(v, dict) and 'videoInfoRes' in v]
            if lst and lst[0]['videoInfoRes'].get('item_list'):
                return vid, lst[0]['videoInfoRes']['item_list'][0]
    raise Exception('影片不存在或已被刪除 not available')

def douyin_probe(job):
    vid, it = douyin_info(job['url'])
    v = it.get('video') or {}
    cover = ((v.get('cover') or {}).get('url_list') or [None])[0]
    job.update(title=clean_title(it.get('desc'), vid), thumb=cover, duration=round((v.get('duration') or 0) / 1000),
               vid=vid, key=f'douyin:{vid}')
    job['_name'] = safe_name(job['title'])

def douyin_download(job):
    jid = job['id']; mode = job['mode']
    vid, it = douyin_info(job['url'])
    v = it.get('video') or {}
    base = job['_base']
    imgs = it.get('images') or []
    job['status'] = 'downloading'
    if imgs:
        os.makedirs(base, exist_ok=True)
        for k, im in enumerate(imgs):
            check_ctrl(jid)
            out = os.path.join(base, f'{k+1:02d}.jpg')
            if not os.path.exists(out):
                urlretrieve(im['url_list'][0], out + '.part'); os.replace(out + '.part', out)
            set_progress(job, k + 1, len(imgs))
        job.update(status='done', file=base, kind='圖集', kind_code='album', note=f'共 {len(imgs)} 張圖片', image_count=len(imgs), progress=100); return
    vurl = v['play_addr']['url_list'][0].replace('playwm', 'play')
    fn = base + '.mp4'
    stream_to(vurl, fn, job, {'User-Agent': MUA})
    if mode == 'audio':
        job['status'] = 'converting'
        rc, out = run_proc(jid, [FFMPEG, '-y', '-loglevel', 'error', '-i', fn, '-vn', '-q:a', '2', base + '.mp3'])
        if rc != 0: raise Exception('ffmpeg: ' + out[-200:])
        os.remove(fn); fn = base + '.mp3'
    job.update(status='done', file=fn, kind='音訊' if mode == 'audio' else '影片', kind_code='audio' if mode == 'audio' else 'video', progress=100)

# ---------- Bilibili（yt-dlp 被拒時改用官方網頁介面） ----------
BILI_QN = {'2160': 120, '1440': 116, '1080': 80, '720': 64, '480': 32}
_bili_buvid = {}

def bili_cookie_header(job):
    """訪客 buvid3；如用戶在設定開啟登入，再加入瀏覽器中 bilibili.com 的 cookie（只在記憶體中使用，不會儲存或顯示）。"""
    parts = {}
    if not _bili_buvid.get('b3'):
        try:
            r = urlopen(urllib.request.Request('https://api.bilibili.com/x/frontend/finger/spi', headers={'User-Agent': DUA}), timeout=20)
            d = json.load(r)['data']; _bili_buvid['b3'] = d['b_3']; _bili_buvid['b4'] = d['b_4']
        except Exception:
            pass
    if _bili_buvid.get('b3'):
        parts['buvid3'] = _bili_buvid['b3']; parts['buvid4'] = _bili_buvid.get('b4', '')
    if job.get('bili_login'):
        b = job.get('browser') or SETTINGS['bili_browser']
        try:
            from yt_dlp.cookies import extract_cookies_from_browser
            jar = extract_cookies_from_browser(b)
        except Exception as e:
            raise Exception(f'cookie {e}')
        got = {c.name: c.value for c in jar if c.domain.endswith('bilibili.com')}
        if 'SESSDATA' not in got:
            raise Exception('NO_BILI_LOGIN:' + BNAME.get(b, b))
        parts.update(got)
    return '; '.join(f'{k}={v}' for k, v in parts.items() if v)

def bili_api(path, job, params):
    q = urllib.parse.urlencode(params)
    if not job.get('_bili_cookie'): job['_bili_cookie'] = bili_cookie_header(job)   # 只讀取一次
    h = {'User-Agent': DUA, 'Referer': 'https://www.bilibili.com/', 'Cookie': job['_bili_cookie']}
    r = urlopen(urllib.request.Request(f'https://api.bilibili.com{path}?{q}', headers=h), timeout=30)
    d = json.load(r)
    if d.get('code') != 0:
        if d.get('code') in (-404, 62002, 62004): raise Exception('not available')
        raise Exception(f'bilibili api {d.get("code")} {d.get("message")}')
    return d['data']

def bili_parse(url):
    url = normalize_url(url, resolve=True)
    m = re.search(r'(BV[0-9A-Za-z]{10})', url)
    a = re.search(r'/video/av(\d+)', url)
    if not m and not a: raise Exception('Unsupported URL')
    p = re.search(r'[?&]p=(\d+)', url)
    key = ('bvid', m.group(1)) if m else ('aid', a.group(1))
    return key, (int(p.group(1)) if p else None)

def bili_name_parts(job, pl):
    """yt-dlp 的 Bilibili 分集清單沒有集名及長度；用官方網頁介面補上（失敗時維持原樣）。"""
    try:
        key, _ = bili_parse(job['url'])
        pages = {pg['page']: pg for pg in (bili_api('/x/web-interface/view', job, {key[0]: key[1]}).get('pages') or [])}
        for e in pl['entries']:
            m = re.search(r'[?&]p=(\d+)', e.get('url') or '')
            pg = pages.get(int(m.group(1))) if m else None
            if pg:
                e['title'] = clean_title(pg.get('part'), e.get('title') or f'P{pg["page"]}')
                e['duration'] = pg.get('duration') or e.get('duration')
    except Exception:
        pass

def bili_probe_api(job):
    key, page = bili_parse(job['url'])
    d = bili_api('/x/web-interface/view', job, {key[0]: key[1]})
    bvid = d['bvid']; pages = d.get('pages') or []
    if len(pages) > 1 and page is None and not job.get('single'):
        return dict(_type='playlist', title=d.get('title'), thumb=(d.get('pic') or '').replace('http://', 'https://'), entries=[
            dict(url=f'https://www.bilibili.com/video/{bvid}?p={pg["page"]}', title=clean_title(pg.get('part'), f'P{pg["page"]}'),
                 duration=pg.get('duration')) for pg in pages])
    pg = next((x for x in pages if x['page'] == (page or 1)), pages[0] if pages else {'cid': d['cid'], 'page': 1, 'part': d['title']})
    part = pg.get('part') or ''
    if len(pages) <= 1: title = d['title']
    elif d['title'] in part: title = part
    else: title = f'{d["title"]} P{pg["page"]} {part}'.strip()
    vid = bvid if len(pages) <= 1 else f'{bvid}_p{pg["page"]}'
    job['_bili'] = dict(bvid=bvid, cid=pg['cid'])
    job.update(title=clean_title(title, vid), thumb=(d.get('pic') or '').replace('http://', 'https://'),
               duration=pg.get('duration') or d.get('duration') or 0, vid=vid, key=f'bilibili:{vid}')
    job['_name'] = safe_name(job['title'])
    streams = bili_pick_streams(job)
    job['est_size'] = streams['est']
    return None

def bili_pick_streams(job):
    b = job['_bili']; mode = job['mode']; res = job.get('resolution', 'best')
    d = bili_api('/x/player/playurl', job, dict(bvid=b['bvid'], cid=b['cid'], qn=127, fnval=4048, fourk=1, fnver=0))
    dash = d.get('dash') or {}
    vids = dash.get('video') or []; auds = (dash.get('audio') or []) + ((dash.get('flac') or {}).get('audio') and [dash['flac']['audio']] or [])
    if not auds and not vids: raise Exception('not available')
    cap = BILI_QN.get(res)
    pool = [v for v in vids if not cap or v['id'] <= cap] or vids
    if mode == 'h264':
        pool = [v for v in pool if str(v.get('codecs', '')).startswith('avc')] or pool
    v = max(pool, key=lambda x: (x['id'], str(x.get('codecs', '')).startswith('avc'), x.get('bandwidth', 0))) if pool and mode != 'audio' else None
    a = max(auds, key=lambda x: x.get('bandwidth', 0)) if auds else None
    dur = d.get('timelength', 0) / 1000 or job.get('duration') or 0
    est = int(((v or {}).get('bandwidth', 0) + (a or {}).get('bandwidth', 0)) / 8 * dur) or None
    url_of = lambda s: s and [u for u in [s.get('baseUrl') or s.get('base_url')] + list(s.get('backupUrl') or s.get('backup_url') or []) if u]
    return dict(v=url_of(v), a=url_of(a), est=est, height=(v or {}).get('height'))

def bili_download_api(job):
    jid = job['id']; base = job['_base']; mode = job['mode']
    st = bili_pick_streams(job)
    h = {'User-Agent': DUA, 'Referer': 'https://www.bilibili.com/'}
    job['status'] = 'downloading'
    parts = []
    total = st['est'] or 0
    done_before = 0
    for tag, u in (('video', st['v']), ('audio', st['a'])):
        if not u: continue
        fn = f'{base}.{tag}.m4s'
        if not os.path.exists(fn):
            stream_to(u, fn, job, h, size_check=False, offset=done_before, overall=total)
        done_before += os.path.getsize(fn)
        parts.append(fn)
    job['status'] = 'converting'
    if mode == 'audio':
        out = base + '.mp3'
        cmd = [FFMPEG, '-y', '-loglevel', 'error', '-i', parts[-1], '-vn', '-q:a', '2', out]
    else:
        out = base + '.mp4'
        cmd = [FFMPEG, '-y', '-loglevel', 'error'] + sum((['-i', p] for p in parts), []) + ['-c', 'copy', '-movflags', '+faststart', out]
    rc, txt = run_proc(jid, cmd)
    if rc != 0 or not os.path.exists(out): raise Exception('ffmpeg: ' + txt[-200:])
    for p in parts:
        try: os.remove(p)
        except OSError: pass
    job.update(status='done', file=out, kind='音訊' if mode == 'audio' else '影片', kind_code='audio' if mode == 'audio' else 'video', progress=100)

def bili_subs_api(job):
    b = job.get('_bili')
    if not b: return []
    try:
        d = bili_api('/x/player/v2', job, dict(bvid=b['bvid'], cid=b['cid']))
    except Exception:
        return []
    out = []
    for s in ((d.get('subtitle') or {}).get('subtitles') or [])[:4]:
        u = s.get('subtitle_url') or ''
        if not u: continue
        if u.startswith('//'): u = 'https:' + u
        try:
            body = json.load(urlopen(urllib.request.Request(u, headers={'User-Agent': DUA, 'Referer': 'https://www.bilibili.com/'}), timeout=30)).get('body') or []
        except Exception:
            continue
        fn = f'{job["_base"]}.{s.get("lan") or "sub"}.srt'
        with open(fn, 'w', encoding='utf-8') as f:
            for i, x in enumerate(body, 1):
                f.write(f'{i}\n{_srt_t(x["from"])} --> {_srt_t(x["to"])}\n{x.get("content", "")}\n\n')
        out.append(fn)
    return out

def _srt_t(t):
    ms = int(round(float(t) * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f'{h:02d}:{m:02d}:{s:02d},{ms:03d}'

# ---------- yt-dlp（YouTube、TikTok、Bilibili、Facebook、X 等） ----------
YTDLP = [sys.executable, '-m', 'yt_dlp']

def fmt_for(mode, res):
    hf = f'[height<={res}]' if res and res != 'best' else ''
    if mode == 'audio':
        return 'ba/b'
    if mode == 'h264':
        return (f'bv*[vcodec^=avc1]{hf}+ba[ext=m4a]/bv*[vcodec^=avc1]{hf}+ba/b[vcodec^=avc1]{hf}/'
                f'bv*{hf}[ext=mp4]+ba[ext=m4a]/b{hf}/bv*{hf}+ba/b')
    return f'bv*{hf}[ext=mp4]+ba[ext=m4a]/bv*{hf}+ba/b{hf}/b'

# YouTube 自動產生的清單（合輯 RD…、稍後觀看 WL、喜歡的影片 LL 等）不當作播放清單
# Auto-generated YouTube lists (mixes RD…, Watch later WL, Liked LL, …) are not treated as playlists
YT_AUTO_LIST = re.compile(r'^(RD|UL|TL|LL$|WL$|LM$|FL$)')

def _yt_host(url):
    try:
        h = (urllib.parse.urlsplit(url.strip()).hostname or '').lower()
    except ValueError:
        return ''
    return h if (h in ('youtube.com', 'youtu.be') or h.endswith('.youtube.com')) else ''

def youtube_list_id(url):
    """YouTube 連結中的播放清單 ID（list=）；自動產生的清單傳回 None。"""
    if not _yt_host(url): return None
    q = urllib.parse.parse_qs(urllib.parse.urlsplit(url.strip()).query)
    lid = (q.get('list') or [''])[0].strip()
    if not re.fullmatch(r'[A-Za-z0-9_-]{2,64}', lid) or YT_AUTO_LIST.match(lid): return None
    return lid

def youtube_video_id(url):
    """YouTube 連結中的影片 ID（watch?v=、youtu.be/、shorts/）。"""
    h = _yt_host(url)
    if not h: return None
    u = urllib.parse.urlsplit(url.strip())
    v = (urllib.parse.parse_qs(u.query).get('v') or [''])[0]
    if not v and h == 'youtu.be': v = u.path.strip('/').split('/')[0]
    if not v:
        m = re.match(r'^/(?:shorts|live|embed)/([A-Za-z0-9_-]{11})', u.path)
        v = m.group(1) if m else ''
    return v if re.fullmatch(r'[A-Za-z0-9_-]{11}', v or '') else None

def is_single_url(url, platform):
    if platform == 'YouTube':
        # 有播放清單（list=，不包括合輯等自動清單）時顯示選集；否則 watch?v=… 只下載這一條
        if youtube_list_id(url): return False
        return not re.search(r'youtube\.com/(playlist|@|channel/|c/|user/)', url) or 'watch?' in url
    return False

YT_HIDDEN_TITLES = ('[Private video]', '[Deleted video]', '[Unavailable video]')

def usable_entry(e):
    """略過私人、已刪除的影片。"""
    if not e or not (e.get('url') or e.get('webpage_url')): return False
    if (e.get('title') or '').strip() in YT_HIDDEN_TITLES: return False
    if e.get('availability') in ('private', 'needs_auth', 'subscriber_only', 'premium_only'): return False
    return True

AUDIO_BPS = 192000 / 8   # 轉為 192 kbps MP3

def size_from_info(info, mode='h264'):
    """由 yt-dlp -J 資料估計檔案大小。傳回 (位元組, 是否估計)；無法得知時傳回 (None, False)。"""
    d = info.get('duration') or 0
    if mode == 'audio':
        return (int(AUDIO_BPS * d), True) if d else (None, False)
    rf = info.get('requested_formats') or [info]
    total = 0; approx = False
    for f in rf:
        if f.get('filesize'):
            total += f['filesize']
        elif f.get('filesize_approx'):
            total += f['filesize_approx']; approx = True
        elif f.get('tbr') and d:
            total += f['tbr'] * 1000 / 8 * d; approx = True
        else:
            return None, False
    return (int(total), approx) if total > 0 else (None, False)

def cookie_args(job):
    if job.get('use_login'):
        allowed = browsers_for_os()
        b = job.get('browser') if job.get('browser') in allowed else default_browser()
        prof = find_x_profile(b) if (b not in ('safari', 'firefox') and job.get('platform') == 'X') else None
        return ['--cookies-from-browser', b + (f':{prof}' if prof else '')]
    if job.get('bili_login'):
        b = job.get('browser') or SETTINGS['bili_browser']
        return ['--cookies-from-browser', b]
    return []

def ytdlp_probe(job):
    url = job['url']
    cmd = YTDLP + ['-J', '--no-warnings', '--no-color', '-f', fmt_for(job['mode'], job.get('resolution'))]
    single = job.get('single') or is_single_url(url, job['platform'])
    yt_list = None if single or job['platform'] != 'YouTube' else youtube_list_id(url)
    yt_vid = youtube_video_id(url) if yt_list else None
    if single:
        cmd.append('--no-playlist')
    else:
        cmd.append('--flat-playlist')
    # watch?v=…&list=…：讀取整個播放清單（較快、不受 index 影響）
    target = f'https://www.youtube.com/playlist?list={yt_list}' if yt_list else url
    cmd += cookie_args(job) + ['--', target]
    wait_for_update()
    try:
        info = run_json(job['id'], cmd, keep=job)
    except Interrupted:
        raise
    except Exception:
        if not yt_vid: raise
        # 播放清單讀取失敗（例如私人清單）：改為只下載貼上的這一條
        job['url'] = f'https://www.youtube.com/watch?v={yt_vid}'; job['single'] = True
        return ytdlp_probe(job)
    if info.get('_type') == 'playlist':
        raw = [e for e in (info.get('entries') or []) if e]
        ents = [e for e in raw if usable_entry(e)]
        if len(ents) == 1:
            job['url'] = ents[0].get('url') or ents[0].get('webpage_url'); job['single'] = True
            return ytdlp_probe(job)
        if not ents and yt_vid:
            job['url'] = f'https://www.youtube.com/watch?v={yt_vid}'; job['single'] = True
            return ytdlp_probe(job)
        th = info.get('thumbnail') or next((t.get('url') for t in reversed(info.get('thumbnails') or []) if t.get('url')), None)
        out = [dict(url=e.get('url') or e.get('webpage_url'), title=clean_title(e.get('title'), e.get('id') or f'#{i+1}'),
                    duration=e.get('duration'), id=e.get('id')) for i, e in enumerate(ents)]
        cur = next((i for i, e in enumerate(out) if yt_vid and e.get('id') == yt_vid), None)
        return dict(_type='playlist', title=info.get('title'), thumb=th, entries=out, current=cur, skipped=len(raw) - len(ents))
    vid = str(info.get('id') or hashlib.md5(url.encode()).hexdigest()[:10])
    job.update(title=clean_title(info.get('title'), vid), thumb=info.get('thumbnail'), duration=info.get('duration') or 0,
               vid=vid, key=f'{(info.get("extractor_key") or job["platform"]).lower()}:{vid}')
    job['_name'] = safe_name(job['title'])
    rf = info.get('requested_formats') or [info]
    est = sum((f.get('filesize') or f.get('filesize_approx') or 0) for f in rf)
    if not est and info.get('filesize_approx'): est = info['filesize_approx']
    job['est_size'] = int(est) or None
    job['_merged'] = len(rf) > 1
    job['_has_subs'] = bool(info.get('subtitles') or info.get('automatic_captions'))
    return None

PROG_RE = re.compile(r'^EVDP (\S+) (\S+) (\S+) (\S+) (\S+) (\S+)$')

def _num(x):
    try: return float(x)
    except (TypeError, ValueError): return None

def ytdlp_download(job):
    jid = job['id']; base = job['_base']; mode = job['mode']
    outtmpl = base.replace('%', '%%') + '.%(ext)s'
    cmd = YTDLP + ['--newline', '--no-warnings', '--no-color', '--progress', '--no-simulate',
                   '-f', fmt_for(mode, job.get('resolution')), '--ffmpeg-location', FFMPEG,
                   '-o', outtmpl, '--no-mtime',
                   '--progress-template', 'download:EVDP %(progress.downloaded_bytes)s %(progress.total_bytes)s %(progress.total_bytes_estimate)s %(progress.speed)s %(progress.eta)s %(progress.status)s',
                   '--print', 'after_move:EVDFILE %(filepath)s']
    cmd.append('--no-playlist')
    if mode == 'audio':
        cmd += ['-x', '--audio-format', 'mp3', '--audio-quality', '192K']
    else:
        cmd += ['--merge-output-format', 'mp4']
    if wants_subs(job):
        # 字幕與影片同一次下載（只讀取一次網頁）；--ignore-errors 令字幕失敗不影響影片
        langs = SUB_LANGS.get(job.get('lang') or 'zh-Hant', SUB_LANGS['zh-Hant'])
        cmd += ['--write-subs', '--write-auto-subs', '--sub-langs', langs, '--convert-subs', 'srt', '--ignore-errors']
    inf = job.get('_info_file')
    if inf and os.path.exists(inf) and time.time() - job.get('_info_time', 0) < 3 * 3600:
        cmd += cookie_args(job) + ['--load-info-json', inf]
    else:
        cmd += cookie_args(job) + ['--', job['url']]
    st = {'done': 0, 'cur_total': 0}
    # 續傳時，已完成的分段（例如影片部分）計入進度
    for f in files_with_prefix(base):
        if re.search(r'\.f[\w-]+\.\w+$', f) and not f.endswith('.part'):
            st['done'] += os.path.getsize(f)
    final = {}
    def on_line(line):
        m = PROG_RE.match(line.strip())
        if m:
            dl, tb, te, sp, eta, status = m.groups()
            dl = _num(dl) or 0; tot = _num(tb) or _num(te) or 0
            if status == 'finished':
                st['done'] += tot or dl; st['cur_total'] = 0
                job['status'] = 'downloading'
                return
            job['status'] = 'downloading'
            st['cur_total'] = tot
            est = job.get('est_size') or 0
            overall_total = max(est, st['done'] + tot)
            set_progress(job, st['done'] + dl, overall_total, _num(sp))
        elif line.startswith('EVDFILE '):
            final['file'] = line[8:].strip()
        elif line.startswith('[Merger]') or line.startswith('[ExtractAudio]') or line.startswith('[FixupM'):
            job['status'] = 'converting'
    wait_for_update()
    job['status'] = 'downloading'
    rc, out = run_proc(jid, cmd, on_line)
    fn = final.get('file')
    if not fn or not os.path.exists(fn):
        errs = error_lines(out)
        raise Exception('\n'.join(errs[-3:]) or out[-300:] or f'yt-dlp exit {rc}')
    job.update(status='done', file=fn, kind='音訊' if mode == 'audio' else '影片', kind_code='audio' if mode == 'audio' else 'video', progress=100)

SUB_LANGS = {
    'zh-Hant': 'zh-Hant,zh-TW,zh-HK,zh-Hans,zh-CN,zh,ai-zh,en,en-US,en-GB',
    'zh-Hans': 'zh-Hans,zh-CN,zh,ai-zh,zh-Hant,zh-TW,en,en-US,en-GB',
    'en': 'en,en-US,en-GB', 'ja': 'ja,en,en-US', 'de': 'de,en,en-US', 'pt': 'pt,pt-BR,pt-PT,en,en-US', 'hi': 'hi,en,en-US',
}

def wants_subs(job):
    return bool(job.get('subs')) and job.get('mode') != 'audio' and job['platform'] in ('YouTube', 'Bilibili')

def sub_files(job):
    return sorted(f for f in files_with_prefix(job['_base']) if f.endswith('.srt') and f not in set(job.get('_pre') or []))

# ---------- 工作流程 ----------
PUBLIC_SKIP = ('_',)

def drop_info(job):
    f = job.pop('_info_file', None)
    if f:
        try: os.remove(f)
        except OSError: pass

def public(job):
    return {k: v for k, v in job.items() if not k.startswith('_')}

def new_job(url, mode, **extra):
    jid = uuid.uuid4().hex[:8]
    url = normalize_url(url)
    plat = platform_of(url)
    j = dict(id=jid, url=url, platform=plat, mode=mode, status='queued', progress=0, created=time.time(),
             resolution=SETTINGS['resolution'], subs=SETTINGS['subs'])
    if plat == 'Bilibili' and SETTINGS['bili_login']:
        j['bili_login'] = True; j['browser'] = SETTINGS['bili_browser']
    j.update(extra)
    jobs[jid] = j
    return j

def start(jid):
    c = ctrl(jid); c['act'] = None
    c['gen'] = c.get('gen', 0) + 1
    threading.Thread(target=run_job, args=(jid, c['gen']), daemon=True).start()

def probe(job):
    if job['platform'] == 'Bilibili' and re.search(r'//(b23\.tv|bili2233\.cn)/', job['url']):
        job['url'] = normalize_url(job['url'], resolve=True)   # 短連結先展開
    if job['platform'] == 'Bilibili':
        job['route'] = 'web-api' if job.get('_bili_api') else 'yt-dlp'   # 供測試記錄使用的下載方式
    if job['platform'] == '抖音':
        douyin_probe(job); return None
    if job['platform'] == 'Bilibili' and job.get('_bili_api'):
        return bili_probe_api(job)
    try:
        pl = ytdlp_probe(job)
        if pl and job['platform'] == 'Bilibili':
            bili_name_parts(job, pl)
        return pl
    except Interrupted:
        raise
    except Exception as e:
        if job['platform'] == 'Bilibili' and ('412' in str(e) or 'Precondition' in str(e)):
            job['_bili_api'] = True; job['route'] = 'web-api'
            return bili_probe_api(job)
        raise

BILI_CDN_REJECT = re.compile(r'HTTP Error (4\d\d|5\d\d)|Unknown Status', re.I)

def run_job(jid, gen=None):
    job = jobs.get(jid)
    if not job: return
    with SLOTS:
        if jid not in jobs: return
        if gen is not None and ctrl(jid).get('gen') != gen: return   # 已被較新的重試取代
        if ctrl(jid).get('act') == 'stop':
            cleanup_temp(job); job.update(status='stopped', progress=0); return
        try:
            _run(job)
        except Interrupted as e:
            if str(e) == 'pause':
                job.update(status='paused', speed=None, eta=None)
            else:
                cleanup_temp(job)
                job.update(status='stopped', speed=None, eta=None, progress=0)
        except NeedConfirm as e:
            job.update(status='confirm', confirm=dict(type=e.kind, **e.info), speed=None, eta=None)
        except Exception as e:
            handle_error(job, e)

def _run(job):
    jid = job['id']
    job.pop('confirm', None)
    check_ctrl(jid)
    if not job.get('_probed'):
        job['status'] = 'probing'
        pl = probe(job)
        check_ctrl(jid)
        if pl:
            ents = [e for e in pl['entries'] if e.get('url')]
            if not ents: raise Exception('NO_ENTRIES')
            job.update(status='pick', title=clean_title(pl.get('title'), 'playlist'), entries=ents, thumb=pl.get('thumb'),
                       current=pl.get('current'), skipped=pl.get('skipped') or 0)
            return
        job['_probed'] = True
    if job.get('mode') == 'audio' and job.get('key') and not job['key'].endswith(':audio'):
        job['key'] += ':audio'   # 音訊與影片分開記錄
    # 重複下載提示
    if not job.get('force'):
        rec = history_find(job.get('key'))
        if rec:
            raise NeedConfirm('dup', when=rec.get('time'), file=rec.get('file'))
    folder = save_dir()
    if not job.get('_base'):
        job['_base'] = unique_base(folder, job.get('_name') or 'video', job.get('vid') or jid)
        job['_pre'] = files_with_prefix(job['_base'])
    # 儲存空間檢查（合併影音時暫時需要約兩倍空間）
    est = job.get('est_size')
    if est and not job.get('skip_disk'):
        need = int(est * (2 if job.get('_merged') or job['platform'] == 'Bilibili' else 1) * 1.05)
        free = disk_free(folder)
        if free is not None and need > free:
            raise NeedConfirm('disk', need=need, free=free)
    if est: job['skip_disk'] = True   # 已檢查或已確認，續傳時不再問
    job['force'] = True
    check_ctrl(jid)
    job['status'] = 'downloading'
    if job['platform'] == '抖音':
        douyin_download(job)
    elif job.get('_bili_api'):
        bili_download_api(job)
    else:
        try:
            ytdlp_download(job)
        except (Interrupted, NeedConfirm):
            raise
        except Exception as e:
            # Bilibili 的下載伺服器有時會拒絕 yt-dlp（HTTP 567、403 等），改用官方網頁介面下載
            if job['platform'] == 'Bilibili' and BILI_CDN_REJECT.search(strip_ansi(e)):
                cleanup_temp(job); drop_info(job)
                job['_bili_api'] = True; job['route'] = 'web-api'
                check_ctrl(jid)
                if bili_probe_api(job): raise Exception('NO_ENTRIES')
                job['status'] = 'downloading'; job['progress'] = 0
                bili_download_api(job)
            else:
                raise
    if job.get('file') and os.path.isfile(job['file']): job['size'] = os.path.getsize(job['file'])
    for k in ('speed', 'eta'): job[k] = None
    # 字幕
    if wants_subs(job):
        if job.get('_bili_api'):
            job['status'] = 'subs'
            try: bili_subs_api(job)
            except Exception: pass
            job['status'] = 'done'
        subs = sub_files(job)
        job['subs_files'] = subs
        job['subs_result'] = 'ok' if subs else 'none'
    drop_info(job)
    history_add(job)

LOGIN_SITES = ('X', 'Pornhub')   # 可讓用戶選擇「使用瀏覽器登入資料」重試的網站

def handle_error(job, e):
    _handle_error(job, e)
    if job.get('status') == 'error':
        t = strip_ansi(e).strip()
        job['error_tech'] = t[:600]   # 網頁只在「詳情」中顯示

def _handle_error(job, e):
    err = strip_ansi(e); el = err.lower()
    job.update(speed=None, eta=None)
    if 'NO_ENTRIES' in err:
        job.update(status='error', **err_info('no_entries')); return
    if 'NO_X_LOGIN' in err:
        n = BNAME.get(job.get('browser'), job.get('browser'))
        job.update(status='error', **err_info('no_x_login', b=n)); return
    if 'NO_BILI_LOGIN' in err:
        job.update(status='error', **err_info('no_bili_login', b=err.split('NO_BILI_LOGIN:')[-1].strip()[:20])); return
    if job['platform'] == 'X' and not job.get('use_login') and ('no video could be found' in el or 'nsfw' in el or 'sensitive' in el or 'age-restricted' in el or 'login' in el):
        job.update(status='error', need_login=True, **err_info('x_sensitive'))
    elif (job.get('use_login') or job.get('bili_login')) and ('operation not permitted' in el or 'permission' in el or 'cookie' in el or 'keychain' in el or 'could not find' in el or 'locked' in el or 'being used' in el):
        b = job.get('browser') if job.get('browser') in ALL_BROWSERS else default_browser()
        n = BNAME.get(b, b)
        if job.get('bili_login'):
            job.update(status='error', **err_info('cookie_read', b=n, tip='', tip_text='', detail=err[:120])); return
        job.update(status='error', **err_info('cookie_read', b=n, tip=login_tip_code(b), tip_text=login_tip(b), detail=err[:120]))
    elif job['platform'] == 'Pornhub' and not job.get('use_login') and classify_error(err)[0] in ('age_verify', 'login_required', 'blocked'):
        job.update(status='error', need_login=True, **err_info('age_verify'))
    else:
        job.update(status='error', **friendly_info(err))

PAGE = open(os.path.join(RES_DIR, 'index.html'), encoding='utf-8').read()

def render_page():
    osname = current_os()
    ui = ui_strings(osname)
    br_js = json.dumps([[b, BNAME[b]] for b in browsers_for_os(osname)], ensure_ascii=False)
    return (PAGE
        .replace('{{SAVE_DIR_JSON}}', json.dumps(save_dir(), ensure_ascii=False))
        .replace('{{SAVE_DIR}}', save_dir())
        .replace('{{OS}}', osname)
        .replace('{{BROWSERS_JSON}}', br_js)
        .replace('{{PASTE_HINT_JSON}}', json.dumps(ui['paste_hint'], ensure_ascii=False))
        .replace('{{REVEAL_LABEL_JSON}}', json.dumps(ui['reveal_label'], ensure_ascii=False))
        .replace('{{STEP3}}', ui['step3']))

@app.route('/')
def index():
    return render_page()

@app.route('/ping')
def ping():
    # 讓 launcher 判斷 8000 埠上的是否本程式
    return jsonify(app='easy-video-downloader', version=APP_VERSION)

def active_jobs():
    return [j for j in jobs.values() if j.get('status') in ('queued', 'probing', 'downloading', 'converting', 'subs')]

def stop_all():
    """結束程式前停止所有下載，並刪除未完成的暫存檔。"""
    for jid, job in list(jobs.items()):
        c = CTRL.get(jid)
        if not c: continue
        c['act'] = 'stop'
        kill_tree(c.get('proc'))
        try: cleanup_temp(job)
        except Exception: pass

@app.route('/browsers')
def list_browsers():
    osname = current_os()
    br = browsers_for_os(osname)
    return jsonify({
        'os': osname,
        'browsers': [{'id': b, 'name': BNAME[b]} for b in br],
        'default': br[0],
        'ui': ui_strings(osname),
    })

@app.route('/detect')
def detect():
    url = find_url(request.args.get('text', ''))
    return jsonify(url=url, platform=platform_of(url) if url else None)

def settings_payload():
    d = dict(SETTINGS)
    d['save_dir'] = save_dir()
    d['default_save_dir'] = DEFAULT_SAVE_DIR
    d['free'] = disk_free(d['save_dir'])
    d['update'] = dict(UPDATE)
    d['version'] = APP_VERSION
    return d

@app.route('/settings', methods=['GET', 'POST'])
def settings_route():
    if request.method == 'POST':
        data = request.json or {}
        if 'resolution' in data and data['resolution'] in RESOLUTIONS: SETTINGS['resolution'] = data['resolution']
        if 'subs' in data: SETTINGS['subs'] = bool(data['subs'])
        if 'bili_login' in data: SETTINGS['bili_login'] = bool(data['bili_login'])
        if data.get('bili_browser') in browsers_for_os(): SETTINGS['bili_browser'] = data['bili_browser']
        if 'save_dir' in data:
            p = data['save_dir'] or DEFAULT_SAVE_DIR
            p = os.path.abspath(os.path.expanduser(str(p).strip()))
            try:
                os.makedirs(p, exist_ok=True)
                test = os.path.join(p, '.evd_write_test')
                with open(test, 'w') as f: f.write('ok')
                os.remove(test)
            except Exception as e:
                return jsonify(ok=False, **err_info('bad_folder', detail=str(e)[:120])), 400
            SETTINGS['save_dir'] = p
        with data_lock:
            _write_json(SETTINGS_FILE, SETTINGS)
    return jsonify(settings_payload())

def pick_folder_dialog(start):
    """開啟系統的「選擇資料夾」視窗。傳回 (路徑或 None, 是否支援)。"""
    osname = current_os()
    try:
        if osname == 'macos':
            script = ('tell application "System Events"\nactivate\nset f to choose folder default location (POSIX file "%s")\nend tell\nPOSIX path of f'
                      % start.replace('\\', '\\\\').replace('"', '\\"'))
            r = subprocess.run(['osascript', '-e', script], capture_output=True, timeout=600)
            if r.returncode != 0: return None, True
            return r.stdout.decode('utf-8').strip(), True
        if osname == 'windows':
            ps = ("Add-Type -AssemblyName System.Windows.Forms;"
                  "[Console]::OutputEncoding=[Text.Encoding]::UTF8;"
                  "$f=New-Object System.Windows.Forms.Form -Property @{TopMost=$true};"
                  "$d=New-Object System.Windows.Forms.FolderBrowserDialog;"
                  "$d.SelectedPath=$env:EVD_START;"
                  "if($d.ShowDialog($f) -eq 'OK'){Write-Output $d.SelectedPath}")
            r = subprocess.run(['powershell', '-NoProfile', '-STA', '-Command', ps], capture_output=True, timeout=600,
                               env=dict(os.environ, EVD_START=start), creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
            out = r.stdout.decode('utf-8', 'replace').strip()
            return (out or None), True
        for cmd in (['zenity', '--file-selection', '--directory', '--filename', start.rstrip('/') + '/'],
                    ['kdialog', '--getexistingdirectory', start]):
            if shutil.which(cmd[0]) and os.environ.get('DISPLAY') or (shutil.which(cmd[0]) and os.environ.get('WAYLAND_DISPLAY')):
                r = subprocess.run(cmd, capture_output=True, timeout=600)
                out = r.stdout.decode('utf-8', 'replace').strip()
                return (out or None), True
    except FileNotFoundError:
        pass
    except Exception:
        return None, True
    return None, False

@app.route('/pick_folder', methods=['POST'])
def pick_folder():
    path, supported = pick_folder_dialog(save_dir())
    if not supported:
        return jsonify(ok=False, manual=True)
    if not path:
        return jsonify(ok=False, cancelled=True)
    return jsonify(ok=True, path=path)

@app.route('/download', methods=['POST'])
def download():
    data = request.json or {}
    url = find_url(data.get('text', ''))
    if not url: return jsonify(**err_info('bad_link')), 400
    mode = data.get('mode') if data.get('mode') in ('best', 'h264', '720', 'audio') else 'h264'
    extra = {}
    if mode == '720':   # 舊版選項：等同 H.264 最高 720p
        mode = 'h264'; extra['resolution'] = '720'
    if data.get('lang'): extra['lang'] = str(data['lang'])[:10]
    j = new_job(url, mode, **extra)
    start(j['id'])
    return jsonify(id=j['id'])

@app.route('/retry_login/<jid>', methods=['POST'])
def retry_login(jid):
    old = jobs.get(jid)
    if not old or old.get('platform') not in LOGIN_SITES: return 'no', 404
    old['need_login'] = False
    allowed = browsers_for_os()
    b = (request.json or {}).get('browser') if request.is_json else None
    if b not in allowed: b = default_browser()
    j = new_job(old['url'], old['mode'], use_login=True, browser=b, lang=old.get('lang'))
    j['platform'] = old['platform']
    start(j['id'])
    return jsonify(id=j['id'])

@app.route('/jobs')
def list_jobs():
    return jsonify(sorted((public(j) for j in list(jobs.values())), key=lambda j: -j['created']))

@app.route('/clear', methods=['POST'])
def clear():
    for k in [k for k, j in list(jobs.items()) if j['status'] in ('done', 'error', 'stopped')]:
        jobs.pop(k, None); CTRL.pop(k, None)
    return 'ok'

ACTIVE = ('queued', 'probing', 'downloading', 'converting', 'subs')

def _halt(job, act):
    """要求暫停或停止，並等候工作執行緒結束。"""
    c = ctrl(job['id']); c['act'] = act
    kill_tree(c.get('proc'))
    for _ in range(100):
        if job['status'] not in ACTIVE: break
        time.sleep(0.1)

@app.route('/ctl/<jid>/<act>', methods=['POST'])
def control(jid, act):
    job = jobs.get(jid)
    if not job: return jsonify(ok=False, **err_info('not_found_job')), 404
    st = job['status']
    if act == 'pause':
        if st in ('downloading',):
            _halt(job, 'pause')
        return jsonify(ok=True, status=job['status'])
    if act == 'resume':
        if st == 'paused':
            job['status'] = 'queued'; start(jid)
        return jsonify(ok=True, status=job['status'])
    if act == 'stop':
        if st == 'queued':
            ctrl(jid)['act'] = 'stop'
            job.update(status='stopped', progress=0)
        if st in ACTIVE and st != 'queued':
            _halt(job, 'stop')
        if job['status'] in ('paused', 'confirm', 'pick'):
            cleanup_temp(job)
            job.update(status='stopped', progress=0, speed=None, eta=None)
        if job['status'] == 'stopped':
            cleanup_temp(job)
        return jsonify(ok=True, status=job['status'])
    if act == 'retry':
        if st in ('error', 'stopped'):
            for k in ('error', 'error_code', 'error_params', 'need_login', 'confirm', 'speed', 'eta', 'downloaded', 'total'):
                job.pop(k, None)
            job.update(status='queued', progress=0)
            job['_probed'] = False; job.pop('_bili_cookie', None); drop_info(job)
            if job['platform'] == 'Bilibili':   # 使用最新的設定（例如剛關閉／開啟 Bilibili 登入）
                job['bili_login'] = SETTINGS['bili_login']; job['browser'] = SETTINGS['bili_browser']
            start(jid)
        return jsonify(ok=True, status=job['status'])
    return jsonify(ok=False, **err_info('unknown_action')), 400

@app.route('/confirm/<jid>', methods=['POST'])
def confirm(jid):
    job = jobs.get(jid)
    if not job or job['status'] != 'confirm': return jsonify(ok=False, **err_info('not_found_job')), 404
    choice = (request.json or {}).get('choice')
    kind = (job.get('confirm') or {}).get('type')
    if choice == 'go':
        if kind == 'dup': job['force'] = True
        if kind == 'disk': job['skip_disk'] = True
        job.pop('confirm', None); job['status'] = 'queued'; start(jid)
    else:
        cleanup_temp(job)
        jobs.pop(jid, None); CTRL.pop(jid, None)
    return jsonify(ok=True)

# ---------- 選集：逐集計算大小（背景、限制同時數量） ----------
SIZE_SEM = threading.Semaphore(2)

def bili_entry_size(job, e):
    """Bilibili 分集大小：用官方網頁介面的位元率 × 長度估計。"""
    key, p = bili_parse(e['url'])
    v = job.get('_bili_view') or bili_api('/x/web-interface/view', job, {key[0]: key[1]})
    job['_bili_view'] = v
    pages = v.get('pages') or []
    pg = next((x for x in pages if x['page'] == (p or 1)), None)
    if not pg: return None, False
    if job['mode'] == 'audio':
        d = pg.get('duration') or 0
        return (int(AUDIO_BPS * d), True) if d else (None, False)
    tmp = dict(_bili=dict(bvid=v['bvid'], cid=pg['cid']), mode=job['mode'], resolution=job.get('resolution'),
               duration=pg.get('duration'), _bili_cookie=job.get('_bili_cookie') or bili_cookie_header(job))
    job['_bili_cookie'] = tmp['_bili_cookie']
    est = bili_pick_streams(tmp)['est']
    return (est, True) if est else (None, False)

def ytdlp_entry_size(job, e):
    cmd = YTDLP + ['-J', '--no-warnings', '--no-color', '--no-playlist', '-f', fmt_for(job['mode'], job.get('resolution'))]
    cmd += cookie_args(job) + ['--', e['url']]
    p = popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    try:
        so, _ = p.communicate(timeout=90)
    except subprocess.TimeoutExpired:
        kill_tree(p); return None, False
    txt = so.decode('utf-8', 'replace').strip()
    if p.returncode != 0 or '{' not in txt: return None, False
    info = json.loads(txt[txt.index('{'):])
    if not e.get('duration') and info.get('duration'): e['duration'] = info['duration']
    return size_from_info(info, job['mode'])

def entry_size(job, e):
    if 'size_state' in e: return
    with SIZE_SEM:
        if 'size_state' in e: return
        n, approx = None, False
        try:
            if job['platform'] == 'Bilibili':
                try:
                    n, approx = bili_entry_size(job, e)
                except Exception:
                    n = None
            if not n and not job.get('_bili_api'):
                n, approx = ytdlp_entry_size(job, e)
        except Exception:
            n = None
        e['size'] = n; e['size_approx'] = bool(n and approx)
        e['size_state'] = 'ok' if n else 'unknown'

@app.route('/entry_size/<jid>/<int:i>')
def entry_size_route(jid, i):
    job = jobs.get(jid)
    if not job or job.get('status') != 'pick': return jsonify(ok=False, **err_info('not_found_job')), 404
    ents = job.get('entries') or []
    if not 0 <= i < len(ents): return jsonify(ok=False, **err_info('not_found_job')), 404
    e = ents[i]
    entry_size(job, e)
    return jsonify(ok=True, size=e.get('size'), approx=e.get('size_approx', False), state=e.get('size_state'), duration=e.get('duration'))

@app.route('/pick/<jid>', methods=['POST'])
def pick(jid):
    job = jobs.get(jid)
    if not job or job['status'] != 'pick': return jsonify(ok=False, **err_info('not_found_job')), 404
    idx = (request.json or {}).get('indices')
    ents = job.get('entries') or []
    created = []
    if isinstance(idx, list):
        base_t = job['created']
        for n, i in enumerate(sorted(set(int(x) for x in idx if str(x).lstrip('-').isdigit()))):
            if 0 <= i < len(ents):
                e = ents[i]
                c = new_job(e['url'], job['mode'], single=True, lang=job.get('lang'), title=e.get('title'), duration=e.get('duration'),
                            resolution=job.get('resolution'), subs=job.get('subs'))
                if job.get('_bili_api'): c['_bili_api'] = True
                c['created'] = base_t - n * 0.001   # 保持原本次序
                start(c['id']); created.append(c['id'])
    jobs.pop(jid, None); CTRL.pop(jid, None)
    return jsonify(ok=True, ids=created)

@app.route('/delete/<jid>', methods=['POST'])
def delete(jid):
    job = jobs.get(jid)
    if not job: return jsonify(ok=False, **err_info('not_found_job')), 404
    with_file = bool((request.json or {}).get('file')) if request.is_json else False
    if job['status'] in ACTIVE:
        _halt(job, 'stop')
    if job['status'] != 'done':
        cleanup_temp(job)
    permanent = bool((request.json or {}).get('permanent')) if request.is_json else False
    if with_file and job['status'] == 'done':
        for f in job_files(job):
            try:
                if permanent:
                    shutil.rmtree(f) if os.path.isdir(f) else os.remove(f)
                else:
                    to_trash(f)
            except Exception as e:
                # 例如外置硬碟沒有垃圾桶：讓網頁詢問是否永久刪除
                return jsonify(ok=False, can_force=not permanent, **err_info('trash_failed', detail=str(e)[:120])), 500
        if job.get('file'): history_remove_file(job['file'])
    drop_info(job)
    jobs.pop(jid, None); CTRL.pop(jid, None)
    return jsonify(ok=True)

@app.route('/action/<jid>/<act>', methods=['POST'])
def action(jid, act):
    j = jobs.get(jid)
    if not j or not j.get('file'):
        return jsonify(ok=False, **err_info('file_not_found')), 404
    path = j['file']
    if not os.path.exists(path):
        return jsonify(ok=False, **err_info('file_missing')), 404
    if act == 'open':
        ok, err = open_path(path)
    elif act == 'reveal':
        ok, err = reveal_path(path)
    else:
        return jsonify(ok=False, **err_info('unknown_action')), 400
    if not ok:
        return jsonify(ok=False, error=err or '無法開啟。', error_code='open_failed', error_params={'detail': err or ''}), 500
    return jsonify(ok=True)

@app.route('/open')
def open_folder():
    d = save_dir()
    ok, err = open_path(d)
    if not ok:
        return jsonify(ok=False, error=err or '無法開啟資料夾。', error_code='folder_failed', error_params={'detail': err or ''}), 500
    return jsonify(ok=True)

threading.Thread(target=auto_update, daemon=True).start()

if __name__ == '__main__':
    port = int(os.environ.get('EVD_PORT', '8000'))
    app.run(host='127.0.0.1', port=port, threaded=True)
