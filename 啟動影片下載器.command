#!/bin/bash
cd "$(dirname "$0")"

# 關閉已在 8000 埠運行的舊程式 / Stop anything already on port 8000
if command -v lsof >/dev/null 2>&1; then
  pids=$(lsof -ti tcp:8000 2>/dev/null || true)
  if [ -n "$pids" ]; then
    kill $pids >/dev/null 2>&1 || true
    sleep 0.5
    kill -9 $pids >/dev/null 2>&1 || true
  fi
fi

# 尋找 Python 3.10 或更新版本 / Find Python 3.10 or later
# 注意：macOS 內建的 python3（Xcode 指令列工具）通常是 3.9，版本太舊。
find_python() {
  for c in python3 python3.14 python3.13 python3.12 python3.11 python3.10; do
    if command -v "$c" >/dev/null 2>&1 && \
       "$c" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)' >/dev/null 2>&1; then
      echo "$c"; return 0
    fi
  done
  return 1
}

if [ ! -x venv/bin/python ]; then
  PY=$(find_python)
  if [ -z "$PY" ]; then
    echo ""
    echo "找不到 Python 3.10 或更新版本。請先從以下網址下載並安裝 Python，然後再按兩下本檔案。"
    echo "Python 3.10 or later was not found. Please download and install Python from the link below, then double-click this file again."
    echo ""
    echo "  https://www.python.org/downloads/macos/"
    echo ""
    [ -z "$CI" ] && open "https://www.python.org/downloads/macos/" >/dev/null 2>&1
    exit 1
  fi
  rm -rf venv
  if ! "$PY" -m venv venv; then
    echo "無法建立 Python 虛擬環境。/ Could not create a Python virtual environment."
    rm -rf venv
    exit 1
  fi
fi
if ! ./venv/bin/pip install -q -r requirements.txt; then
  echo "安裝所需元件失敗，請檢查網絡連線後再試。"
  echo "Failed to install the required components. Please check your internet connection and try again."
  exit 1
fi
# yt-dlp 會在程式啟動後於背景自動更新 / yt-dlp is updated automatically in the background after start
(sleep 2; open http://localhost:8000) &
exec ./venv/bin/python app.py
