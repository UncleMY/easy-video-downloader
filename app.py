import os, re, json, time, threading, uuid, subprocess, urllib.request, sys, shutil

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

import truststore; truststore.inject_into_ssl()
from flask import Flask, request, jsonify
import yt_dlp, imageio_ffmpeg
from opencc import OpenCC

APP_DIR = os.path.dirname(os.path.abspath(__file__))
SAVE_DIR = os.path.expanduser("~/Downloads/影片下載")
os.makedirs(SAVE_DIR, exist_ok=True)
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
S2T = OpenCC('s2hk')
MUA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'
TTWID_FILE = os.path.join(APP_DIR, 'ttwid.txt')
app = Flask(__name__)
jobs = {}
ttwid_lock = threading.Lock()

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
    if 'facebook.com' in url or 'fb.watch' in url or 'fb.com' in url: return 'Facebook'
    if re.search(r'(^|//|\.)(x|twitter)\.com/', url): return 'X'
    return '其他'

def clean_title(t, vid):
    t = S2T.convert(t or '')
    t = re.sub(r'#\S+', '', t)                 # 去掉話題標籤
    t = re.sub(r'\s+', ' ', t).strip()
    return t or vid

def safe_name(t):
    return re.sub(r'[\\/:*?"<>|\n\r]+', ' ', t).strip()[:50].strip() or 'video'

def strip_ansi(err):
    return re.sub(r'\x1b\[[0-9;]*m', '', str(err))

# 錯誤訊息：保留中文 error 欄位（向後兼容），另加 error_code / error_params 供網頁翻譯
ERR_ZH = {
    'yt_bot': 'YouTube 暫時要求確認不是機械人，請稍後再試，或改用瀏覽器登入。',
    'private': '此影片為私密影片，無法下載。',
    'not_found': '影片不存在或已被刪除。',
    'login_required': '此影片需要登入帳戶才能觀看，暫不支援。',
    'unsupported': '暫不支援此連結，請確認是抖音、TikTok、YouTube、Facebook 或 X 的影片連結。',
    'timeout': '網絡連線逾時，請稍後再試。',
    'douyin_token': '無法取得抖音訪客憑證，請稍後再試。',
    'generic': '下載失敗，請稍後再試。（技術資料：{detail}）',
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

def friendly_info(err):
    err = strip_ansi(err)
    e = err.lower()
    if 'confirm you' in e and 'not a bot' in e:
        return err_info('yt_bot')
    if 'private' in e or '私密' in err: return err_info('private')
    if 'not available' in e or 'unavailable' in e or 'removed' in e or '已刪除' in err: return err_info('not_found')
    if 'age-restricted' in e or 'age restricted' in e or 'confirm your age' in e:
        return err_info('login_required')
    if re.search(r'(please |you must |need(?:s|ed)? to )?(log ?in|sign in)( to (view|watch|continue|access))?', e) and 'bot' not in e:
        # only treat clear login walls, not every occurrence of "sign in"
        if any(k in e for k in ('please sign in', 'please log in', 'sign in to view', 'sign in to watch',
                                 'sign in to continue', 'sign in to access', 'login required',
                                 'log in required', 'you must sign in', 'you must log in',
                                 'need to sign in', 'need to log in', 'requires login', 'requires sign-in')):
            return err_info('login_required')
    if 'DOUYIN_TOKEN' in err or '抖音訪客憑證' in err: return err_info('douyin_token')
    if 'unsupported url' in e: return err_info('unsupported')
    if 'timed out' in e or 'timeout' in e or 'urlopen' in e: return err_info('timeout')
    return err_info('generic', detail=err[:160])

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
            r = urllib.request.urlopen(urllib.request.Request('https://ttwid.bytedance.com/ttwid/union/register/', data=body, headers={'Content-Type':'application/json','User-Agent':MUA}), timeout=20)
            for h in r.headers.get_all('Set-Cookie') or []:
                m = re.match(r'ttwid=([^;]+)', h)
                if m: tt = m.group(1)
        except Exception:
            pass
        if not tt:
            from playwright.sync_api import sync_playwright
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
        os.makedirs(APP_DIR, exist_ok=True)
        with open(TTWID_FILE, 'w', encoding='utf-8') as _f:
            _f.write(tt)
        return tt

def stream_to(url, fn, job, headers):
    r = urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60)
    total = int(r.headers.get('Content-Length') or 0); got = 0
    with open(fn + '.part', 'wb') as f:
        while True:
            chunk = r.read(1 << 16)
            if not chunk: break
            f.write(chunk); got += len(chunk)
            if total: job['progress'] = round(got * 100 / total, 1)
    os.rename(fn + '.part', fn)
    job['size'] = got

def douyin_download(job, url, mode):
    if not re.search(r'/(video|note|slides)/\d+', url) and 'modal_id' not in url:
        url = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': MUA}), timeout=30).geturl()
    m = re.search(r'/(video|note|slides)/(\d+)', url) or re.search(r'modal_id=(\d+)', url)
    if not m: raise Exception('Unsupported URL')
    vid = m.groups()[-1]; kind = 'note' if ('note' in url or 'slides' in url) else 'video'
    it = None
    for fresh in (False, True):
        tt = get_ttwid(url, fresh)
        req = urllib.request.Request(f'https://www.iesdouyin.com/share/{kind}/{vid}/', headers={'User-Agent': MUA, 'Cookie': 'ttwid=' + tt})
        html = urllib.request.urlopen(req, timeout=30).read().decode('utf8', 'ignore')
        mm = re.search(r'window\._ROUTER_DATA\s*=\s*(\{.*?\})</script>', html, re.S)
        if mm:
            d = json.loads(mm.group(1))
            lst = [v for v in d['loaderData'].values() if v and isinstance(v, dict) and 'videoInfoRes' in v]
            if lst and lst[0]['videoInfoRes'].get('item_list'):
                it = lst[0]['videoInfoRes']['item_list'][0]; break
    if not it: raise Exception('影片不存在或已被刪除 not available')
    title = clean_title(it.get('desc'), vid)
    v = it.get('video') or {}
    cover = ((v.get('cover') or {}).get('url_list') or [None])[0]
    job.update(title=title, thumb=cover, duration=round((v.get('duration') or 0) / 1000), status='downloading')
    base = os.path.join(SAVE_DIR, f'{safe_name(title)} [{vid}]')
    imgs = it.get('images') or []
    if imgs:
        os.makedirs(base, exist_ok=True)
        for k, im in enumerate(imgs):
            urllib.request.urlretrieve(im['url_list'][0], os.path.join(base, f'{k+1:02d}.jpg'))
            job['progress'] = round((k + 1) * 100 / len(imgs), 1)
        job.update(status='done', file=base, kind='圖集', kind_code='album', note=f'共 {len(imgs)} 張圖片', image_count=len(imgs), progress=100); return
    vurl = v['play_addr']['url_list'][0].replace('playwm', 'play')
    stream_to(vurl, base + '.mp4', job, {'User-Agent': MUA})
    fn = base + '.mp4'
    if mode == 'audio':
        job['status'] = 'converting'
        subprocess.run([FFMPEG, '-y', '-loglevel', 'error', '-i', fn, '-vn', '-q:a', '2', base + '.mp3'], check=True)
        os.remove(fn); fn = base + '.mp3'
    job.update(status='done', file=fn, kind='音訊' if mode == 'audio' else '影片', kind_code='audio' if mode == 'audio' else 'video', progress=100)

# ---------- YouTube / TikTok ----------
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

def ytdlp_download(job, url, mode, use_login=False):
    def hook(d):
        if d['status'] == 'downloading':
            job['status'] = 'downloading'
            total = d.get('total_bytes') or d.get('total_bytes_estimate') or 0
            if total: job['progress'] = round(d.get('downloaded_bytes', 0) * 100 / total, 1)
        elif d['status'] == 'finished':
            job['status'] = 'converting'
    fmt = {'best': 'bv*[ext=mp4]+ba[ext=m4a]/bv*+ba/b',
           '720': 'bv*[height<=720][ext=mp4]+ba[ext=m4a]/b[height<=720]/bv*[height<=720]+ba/b',
           'h264': 'bv*[vcodec^=avc1]+ba[ext=m4a]/b[vcodec^=avc1]/bv*[ext=mp4]+ba[ext=m4a]/b',
           'audio': 'ba/b'}[mode]
    opts = {'format': fmt, 'merge_output_format': 'mp4', 'ffmpeg_location': FFMPEG,
            'noplaylist': True, 'progress_hooks': [hook], 'quiet': True, 'no_warnings': True}
    base_opts = {'quiet': True, 'no_warnings': True, 'noplaylist': True}
    if use_login:
        allowed = browsers_for_os()
        b = job.get('browser') if job.get('browser') in allowed else default_browser()
        prof = find_x_profile(b) if b not in ('safari', 'firefox') else None
        base_opts['cookiesfrombrowser'] = (b, prof)
        opts['cookiesfrombrowser'] = (b, prof)
    with yt_dlp.YoutubeDL(base_opts) as y:
        info = y.extract_info(url, download=False)
    title = clean_title(info.get('title'), info.get('id', 'video'))
    job.update(title=title, thumb=info.get('thumbnail'), duration=info.get('duration') or 0, status='downloading')
    opts['outtmpl'] = os.path.join(SAVE_DIR, f'{safe_name(title)} [{info.get("id")}].%(ext)s')
    if mode == 'audio':
        opts['postprocessors'] = [{'key': 'FFmpegExtractAudio', 'preferredcodec': 'mp3', 'preferredquality': '192'}]
    with yt_dlp.YoutubeDL(opts) as ydl:
        info2 = ydl.extract_info(url, download=True)
        fn = os.path.splitext(ydl.prepare_filename(info2))[0] + ('.mp3' if mode == 'audio' else '.mp4')
    job.update(status='done', file=fn, kind='音訊' if mode == 'audio' else '影片', kind_code='audio' if mode == 'audio' else 'video', progress=100)

def run_job(jid):
    job = jobs[jid]
    try:
        if job['platform'] == '抖音': douyin_download(job, job['url'], job['mode'])
        else: ytdlp_download(job, job['url'], job['mode'], job.get('use_login', False))
        if job.get('file') and os.path.isfile(job['file']): job['size'] = os.path.getsize(job['file'])
    except Exception as e:
        err = strip_ansi(e); el = err.lower()
        if 'NO_X_LOGIN' in err:
            n = BNAME.get(job.get('browser'), job.get('browser'))
            job.update(status='error', **err_info('no_x_login', b=n)); return
        if job['platform'] == 'X' and not job.get('use_login') and ('no video could be found' in el or 'nsfw' in el or 'sensitive' in el or 'age-restricted' in el or 'login' in el):
            job.update(status='error', need_login=True, **err_info('x_sensitive'))
        elif job.get('use_login') and ('operation not permitted' in el or 'permission' in el or 'cookie' in el or 'keychain' in el or 'could not find' in el or 'locked' in el or 'being used' in el):
            b = job.get('browser') if job.get('browser') in ALL_BROWSERS else default_browser()
            n = BNAME.get(b, b)
            job.update(status='error', **err_info('cookie_read', b=n, tip=login_tip_code(b), tip_text=login_tip(b), detail=err[:120]))
        else:
            job.update(status='error', **friendly_info(err))

PAGE = open(os.path.join(APP_DIR, 'index.html'), encoding='utf-8').read()

def render_page():
    osname = current_os()
    ui = ui_strings(osname)
    br_js = json.dumps([[b, BNAME[b]] for b in browsers_for_os(osname)], ensure_ascii=False)
    return (PAGE
        .replace('{{SAVE_DIR_JSON}}', json.dumps(SAVE_DIR, ensure_ascii=False))
        .replace('{{SAVE_DIR}}', SAVE_DIR)
        .replace('{{OS}}', osname)
        .replace('{{BROWSERS_JSON}}', br_js)
        .replace('{{PASTE_HINT_JSON}}', json.dumps(ui['paste_hint'], ensure_ascii=False))
        .replace('{{REVEAL_LABEL_JSON}}', json.dumps(ui['reveal_label'], ensure_ascii=False))
        .replace('{{STEP3}}', ui['step3']))

@app.route('/')
def index():
    return render_page()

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

@app.route('/download', methods=['POST'])
def download():
    data = request.json or {}
    url = find_url(data.get('text', ''))
    if not url: return jsonify(**err_info('bad_link')), 400
    mode = data.get('mode') if data.get('mode') in ('best', 'h264', '720', 'audio') else 'best'
    jid = uuid.uuid4().hex[:8]
    jobs[jid] = dict(id=jid, url=url, platform=platform_of(url), mode=mode, status='queued', progress=0, created=time.time())
    threading.Thread(target=run_job, args=(jid,), daemon=True).start()
    return jsonify(id=jid)

@app.route('/retry_login/<jid>', methods=['POST'])
def retry_login(jid):
    old = jobs.get(jid)
    if not old or old.get('platform') != 'X': return 'no', 404
    old['need_login'] = False
    allowed = browsers_for_os()
    b = (request.json or {}).get('browser') if request.is_json else None
    if b not in allowed: b = default_browser()
    nid = uuid.uuid4().hex[:8]
    jobs[nid] = dict(id=nid, url=old['url'], platform='X', mode=old['mode'], use_login=True, browser=b, status='queued', progress=0, created=time.time())
    threading.Thread(target=run_job, args=(nid,), daemon=True).start()
    return jsonify(id=nid)

@app.route('/jobs')
def list_jobs():
    return jsonify(sorted(jobs.values(), key=lambda j: -j['created']))

@app.route('/clear', methods=['POST'])
def clear():
    for k in [k for k, j in jobs.items() if j['status'] in ('done', 'error')]: jobs.pop(k)
    return 'ok'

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
    os.makedirs(SAVE_DIR, exist_ok=True)
    ok, err = open_path(SAVE_DIR)
    if not ok:
        return jsonify(ok=False, error=err or '無法開啟資料夾。', error_code='folder_failed', error_params={'detail': err or ''}), 500
    return jsonify(ok=True)

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8000, threaded=True)
