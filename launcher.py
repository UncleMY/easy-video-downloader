# -*- coding: utf-8 -*-
"""安裝版（Windows .exe／macOS .app）的入口 / Entry point of the installed app.

- 啟動本機伺服器，自動開啟瀏覽器，並顯示一個小視窗，讓用戶可以開啟下載頁面或結束程式。
  Starts the local server, opens the browser and shows a small window with "Open" and "Quit".
- `程式 -m yt_dlp ...`：以子程序方式執行 yt-dlp（app.py 以 sys.executable -m yt_dlp 呼叫）。
  Runs yt-dlp when called as `<app> -m yt_dlp ...`.
- 優先載入用戶資料夾內已更新的 yt-dlp（~/.easy-video-downloader/yt-dlp/<版本>）。
  Prefers the updated yt-dlp kept in ~/.easy-video-downloader/yt-dlp/<version>.

環境變數（測試用）/ Environment variables (for tests):
  EVD_NO_GUI=1      不顯示視窗 / no window (server only)
  EVD_NO_BROWSER=1  不自動開啟瀏覽器 / do not open the browser
  EVD_PORT          指定埠 / port (default 8000)
"""
import os, sys

DATA_DIR = os.environ.get('EVD_DATA_DIR') or os.path.join(os.path.expanduser('~'), '.easy-video-downloader')
IS_WIN = sys.platform.startswith('win')


def _updated_ytdlp_path():
    p = os.environ.get('EVD_YTDLP_PATH')
    if p:
        return p
    base = os.path.join(DATA_DIR, 'yt-dlp')
    try:
        with open(os.path.join(base, 'current'), encoding='utf-8') as f:
            ver = f.read().strip()
    except OSError:
        return None
    p = os.path.join(base, ver)
    return p if ver and os.path.isfile(os.path.join(p, 'yt_dlp', '__init__.py')) else None


def _no_console_windows():
    # Windows：所有子程序（ffmpeg、yt-dlp、taskkill 等）都不彈出黑色命令視窗
    import subprocess
    flag = getattr(subprocess, 'CREATE_NO_WINDOW', 0x08000000)
    orig = subprocess.Popen.__init__

    def init(self, *a, **kw):
        kw['creationflags'] = (kw.get('creationflags') or 0) | flag
        orig(self, *a, **kw)
    subprocess.Popen.__init__ = init


def _fix_std_streams(log_path=None):
    # 沒有主控台的安裝版中 sys.stdout／stderr 可能是 None，改寫入記錄檔
    if sys.stdout is not None and sys.stderr is not None:
        return
    f = open(log_path or os.devnull, 'a', encoding='utf-8', errors='replace', buffering=1)
    if sys.stdout is None: sys.stdout = f
    if sys.stderr is None: sys.stderr = f


if getattr(sys, 'frozen', False):
    _p = _updated_ytdlp_path()
    if _p:
        sys.path.insert(0, _p)
if IS_WIN:
    _no_console_windows()

# ---------- 子程序模式：yt-dlp ----------
if len(sys.argv) >= 3 and sys.argv[1] == '-m' and sys.argv[2] == 'yt_dlp':
    _fix_std_streams()
    for _s in (sys.stdout, sys.stderr):
        try: _s.reconfigure(encoding='utf-8', errors='replace')
        except Exception: pass
    sys.argv = ['yt-dlp'] + sys.argv[3:]
    import yt_dlp
    sys.exit(yt_dlp.main())

import json, time, threading, urllib.request, webbrowser, socket, subprocess

os.makedirs(DATA_DIR, exist_ok=True)
LOG = os.path.join(DATA_DIR, 'app.log')
try:
    if os.path.getsize(LOG) > 2_000_000: os.remove(LOG)
except OSError:
    pass
_fix_std_streams(LOG)

TEXT = {
    'zh-Hant': ('影片下載器', '影片下載器正在執行中。', '開啟下載頁面', '結束程式', '關閉此視窗即會結束程式。',
                '仍有下載進行中。結束程式會停止這些下載，確定結束嗎？', '無法啟動影片下載器', '詳情已寫入記錄檔：'),
    'zh-Hans': ('视频下载器', '视频下载器正在运行。', '打开下载页面', '退出程序', '关闭此窗口即会退出程序。',
                '仍有下载正在进行。退出程序会停止这些下载，确定退出吗？', '无法启动视频下载器', '详情已写入日志文件：'),
    'en': ('Easy Video Downloader', 'Easy Video Downloader is running.', 'Open download page', 'Quit',
           'Closing this window quits the program.', 'Downloads are still running. Quitting will stop them. Quit anyway?',
           'Could not start Easy Video Downloader', 'Details were written to the log file:'),
    'ja': ('動画ダウンローダー', '動画ダウンローダーを実行中です。', 'ダウンロード画面を開く', '終了',
           'このウィンドウを閉じるとプログラムが終了します。', 'ダウンロード中の項目があります。終了するとダウンロードは停止します。終了しますか？',
           '動画ダウンローダーを起動できませんでした', '詳細はログファイルに記録されています：'),
    'de': ('Video-Downloader', 'Der Video-Downloader läuft.', 'Download-Seite öffnen', 'Beenden',
           'Wenn Sie dieses Fenster schließen, wird das Programm beendet.', 'Es laufen noch Downloads. Beim Beenden werden sie abgebrochen. Trotzdem beenden?',
           'Der Video-Downloader konnte nicht gestartet werden', 'Details stehen in der Protokolldatei:'),
    'pt': ('Baixador de Vídeos', 'O Baixador de Vídeos está em execução.', 'Abrir página de download', 'Sair',
           'Fechar esta janela encerra o programa.', 'Ainda há downloads em andamento. Ao sair, eles serão interrompidos. Sair mesmo assim?',
           'Não foi possível iniciar o Baixador de Vídeos', 'Os detalhes foram gravados no arquivo de log:'),
    'hi': ('वीडियो डाउनलोडर', 'वीडियो डाउनलोडर चल रहा है।', 'डाउनलोड पेज खोलें', 'बंद करें',
           'यह विंडो बंद करने पर प्रोग्राम बंद हो जाएगा।', 'डाउनलोड अभी चल रहे हैं। बंद करने पर वे रुक जाएँगे। फिर भी बंद करें?',
           'वीडियो डाउनलोडर शुरू नहीं हो सका', 'विवरण लॉग फ़ाइल में लिखे गए हैं:'),
}


def ui_lang():
    langs = []
    try:
        if sys.platform == 'darwin':
            out = subprocess.run(['defaults', 'read', '-g', 'AppleLanguages'], capture_output=True, timeout=5).stdout.decode()
            langs = [x.strip(' "\n,()') for x in out.split('\n') if x.strip(' "\n,()')]
        elif IS_WIN:
            import ctypes, locale
            langs = [locale.windows_locale.get(ctypes.windll.kernel32.GetUserDefaultUILanguage(), '')]
    except Exception:
        pass
    langs.append(os.environ.get('LANG', ''))
    for l in langs:
        l = l.replace('_', '-').lower()
        if not l: continue
        if l.startswith('zh'):
            return 'zh-Hans' if ('hans' in l or l.endswith('-cn') or l.endswith('-sg')) else 'zh-Hant'
        for k in ('ja', 'de', 'pt', 'hi', 'en'):
            if l.startswith(k): return k
    return 'en'


def ours(port):
    try:
        r = urllib.request.urlopen(f'http://127.0.0.1:{port}/ping', timeout=2)
        return json.load(r).get('app') == 'easy-video-downloader'
    except Exception:
        return False


def port_free(port):
    s = socket.socket()
    try:
        s.bind(('127.0.0.1', port)); return True
    except OSError:
        return False
    finally:
        s.close()


def main():
    want = int(os.environ.get('EVD_PORT', '8000'))
    no_browser = bool(os.environ.get('EVD_NO_BROWSER'))
    # 已經開啟：只開啟瀏覽器 / Already running: just open the browser
    if ours(want):
        print(f'already running on port {want}', flush=True)
        if not no_browser: webbrowser.open(f'http://localhost:{want}')
        return 0
    port = next((p for p in [want] + list(range(want + 1, want + 20)) if port_free(p)), want)
    url = f'http://localhost:{port}'

    import logging
    logging.getLogger('werkzeug').setLevel(logging.WARNING)   # 不記錄每個網頁請求 / no per-request log lines
    import app as evd
    from werkzeug.serving import make_server
    srv = make_server('127.0.0.1', port, evd.app, threaded=True)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    print(f'EVD_SERVER_STARTED {url} (app {evd.APP_VERSION}, yt-dlp {evd.UPDATE.get("version")}, frozen={evd.FROZEN})', flush=True)
    if not no_browser:
        threading.Timer(0.8, lambda: webbrowser.open(url)).start()

    def quit_all():
        try: evd.stop_all()
        except Exception: pass
        try: srv.shutdown()
        except Exception: pass
        os._exit(0)

    if os.environ.get('EVD_NO_GUI'):
        try:
            while True: time.sleep(3600)
        except KeyboardInterrupt:
            quit_all()
        return 0
    try:
        gui(url, quit_all, evd)
    except Exception as e:
        # 沒有視窗也照樣運作 / keep working without a window
        print(f'GUI unavailable: {e!r}; running without a window', flush=True)
        while True: time.sleep(3600)
    quit_all()


def gui(url, quit_all, evd):
    import tkinter as tk
    from tkinter import messagebox
    t = TEXT[ui_lang()]
    root = tk.Tk()
    root.title(t[0])
    root.resizable(False, False)
    try:
        ico = os.path.join(getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__))), 'icon.png')
        if os.path.exists(ico):
            root.iconphoto(True, tk.PhotoImage(file=ico))
    except Exception:
        pass
    pad = dict(padx=22)
    tk.Label(root, text=t[1], font=('', 15, 'bold')).pack(pady=(20, 4), **pad)
    tk.Label(root, text=url, fg='#666').pack(pady=(0, 14), **pad)
    row = tk.Frame(root); row.pack(pady=(0, 10), **pad)
    tk.Button(row, text=t[2], width=18, command=lambda: webbrowser.open(url), default='active').pack(side='left', padx=6)

    def ask_quit():
        if evd.active_jobs() and not messagebox.askyesno(t[0], t[5], parent=root):
            return
        root.destroy()
    tk.Button(row, text=t[3], width=12, command=ask_quit).pack(side='left', padx=6)
    tk.Label(root, text=t[4], fg='#888', font=('', 11)).pack(pady=(0, 18), **pad)
    root.protocol('WM_DELETE_WINDOW', ask_quit)
    if sys.platform == 'darwin':
        try:
            root.createcommand('tk::mac::Quit', ask_quit)
            root.createcommand('tk::mac::ReopenApplication', lambda: (root.deiconify(), webbrowser.open(url)))
        except Exception:
            pass
    root.update_idletasks()
    w, h = root.winfo_width(), root.winfo_height()
    root.geometry(f'+{(root.winfo_screenwidth() - w) // 2}+{(root.winfo_screenheight() - h) // 3}')
    root.lift(); root.attributes('-topmost', True); root.after(800, lambda: root.attributes('-topmost', False))
    print('EVD_GUI_SHOWN', flush=True)
    root.mainloop()


def selftest():
    """CI 用：檢查打包內容 / for CI: check the bundle."""
    import app as evd
    ok = True
    print('app', evd.APP_VERSION, 'frozen', evd.FROZEN, 'res', evd.RES_DIR)
    print('index.html bytes', len(evd.PAGE))
    r = subprocess.run([evd.FFMPEG, '-version'], capture_output=True, timeout=60)
    print('ffmpeg', evd.FFMPEG, 'rc', r.returncode, r.stdout.decode('utf-8', 'ignore').split('\n')[0])
    ok &= r.returncode == 0
    r = subprocess.run(evd.YTDLP + ['--version'], capture_output=True, timeout=120)
    print('yt-dlp subprocess rc', r.returncode, r.stdout.decode().strip(), r.stderr.decode('utf-8', 'ignore')[-300:])
    ok &= r.returncode == 0 and bool(r.stdout.strip())
    ca = os.environ.get('SSL_CERT_FILE')
    print('SSL_CERT_FILE', ca)
    ok &= bool(ca) and os.path.isfile(ca)   # yt-dlp 子程序用這個憑證檔驗證 HTTPS
    try:
        import tkinter
        print('tkinter', tkinter.TkVersion)
    except Exception as e:
        print('tkinter missing', e); ok = False
    print('SELFTEST_OK' if ok else 'SELFTEST_FAILED', flush=True)
    return 0 if ok else 1


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        sys.exit(selftest())
    try:
        sys.exit(main())
    except SystemExit:
        raise
    except Exception:
        import traceback
        traceback.print_exc()
        try:
            import tkinter as tk
            from tkinter import messagebox
            r = tk.Tk(); r.withdraw()
            t = TEXT[ui_lang()]
            messagebox.showerror(t[0], f'{t[6]}\n\n{t[7]}\n{LOG}')
        except Exception:
            pass
        sys.exit(1)
