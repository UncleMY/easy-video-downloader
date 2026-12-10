"""用 PyInstaller 打包安裝版 / Build the installed app with PyInstaller.

用法 / Usage:  python packaging/build.py
輸出 / Output: dist/EasyVideoDownloader/ (Windows, Linux) 或 dist/Easy Video Downloader.app (macOS)
"""
import os, sys, shutil, subprocess, plistlib, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PK = os.path.join(ROOT, 'packaging')
os.chdir(ROOT)
VERSION = re.search(r"APP_VERSION = '([^']+)'", open('app.py', encoding='utf-8').read()).group(1)
MAC = sys.platform == 'darwin'
WIN = sys.platform.startswith('win')
NAME = 'Easy Video Downloader' if MAC else 'EasyVideoDownloader'
SEP = os.pathsep

res = os.path.join('build', 'res')
os.makedirs(res, exist_ok=True)
shutil.copy(os.path.join(PK, 'icon-256.png'), os.path.join(res, 'icon.png'))

cmd = [sys.executable, '-m', 'PyInstaller', '--noconfirm', '--clean', '--windowed', '--name', NAME,
       '--add-data', f'index.html{SEP}.', '--add-data', f'{os.path.join(res, "icon.png")}{SEP}.',
       '--exclude-module', 'playwright',
       '--collect-data', 'opencc', '--collect-data', 'certifi', '--collect-binaries', 'imageio_ffmpeg',
       '--collect-submodules', 'send2trash', '--hidden-import', 'app']
if MAC:
    cmd += ['--icon', os.path.join(PK, 'icon.icns'), '--osx-bundle-identifier', 'io.github.unclemy.easy-video-downloader']
elif WIN:
    cmd += ['--icon', os.path.join(PK, 'icon.ico')]
cmd.append('launcher.py')
print(' '.join(cmd), flush=True)
subprocess.check_call(cmd)

if MAC:
    app = os.path.join('dist', NAME + '.app')
    pl = os.path.join(app, 'Contents', 'Info.plist')
    with open(pl, 'rb') as f: info = plistlib.load(f)
    info.update({
        'CFBundleDisplayName': NAME,
        'CFBundleShortVersionString': VERSION,
        'CFBundleVersion': VERSION,
        'LSApplicationCategoryType': 'public.app-category.utilities',
        'NSHumanReadableCopyright': 'MIT License',
        'NSHighResolutionCapable': True,
        'LSMinimumSystemVersion': '11.0',
    })
    with open(pl, 'wb') as f: plistlib.dump(info, f)
    # 沒有付費簽署：只做 ad-hoc 簽署 / no paid signing: ad-hoc signature only
    subprocess.check_call(['codesign', '--force', '--deep', '--sign', '-', app])
    subprocess.check_call(['codesign', '--verify', '--deep', '--strict', app])
print('built', VERSION)
