#!/bin/bash
# 製作 macOS 安裝磁碟映像（拖到「應用程式」）/ Build the macOS disk image (drag to Applications)
# 用法 / Usage: packaging/mac/make_dmg.sh dist/easy-video-downloader-mac.dmg
set -euo pipefail
cd "$(dirname "$0")/../.."
OUT="${1:-dist/easy-video-downloader-mac.dmg}"
APP="dist/Easy Video Downloader.app"
VOL="Easy Video Downloader"
[ -d "$APP" ] || { echo "missing $APP"; exit 1; }
rm -f "$OUT"
SRC=build/dmg-src; rm -rf "$SRC"; mkdir -p "$SRC"
cp -R "$APP" "$SRC/"
BG=build/dmg-bg.tiff
tiffutil -cathidpicheck packaging/mac/dmg-background.png packaging/mac/dmg-background@2x.png -out "$BG" >/dev/null 2>&1 || cp packaging/mac/dmg-background.png "$BG"
if command -v create-dmg >/dev/null 2>&1 && create-dmg \
    --volname "$VOL" --volicon packaging/icon.icns --background "$BG" \
    --window-pos 200 120 --window-size 640 420 --icon-size 112 \
    --icon "Easy Video Downloader.app" 160 190 --hide-extension "Easy Video Downloader.app" \
    --app-drop-link 480 190 --no-internet-enable "$OUT" "$SRC"; then
  echo "create-dmg ok"
else
  # 後備：簡單的磁碟映像 / fallback: plain image with an Applications link
  echo "create-dmg failed, using hdiutil"
  rm -f "$OUT"; ln -s /Applications "$SRC/Applications"
  hdiutil create -volname "$VOL" -srcfolder "$SRC" -ov -format UDZO "$OUT"
fi
ls -la "$OUT"
