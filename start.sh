#!/usr/bin/env bash
cd "$(dirname "$0")"

# Stop anything already bound to port 8000
if command -v lsof >/dev/null 2>&1; then
  pids=$(lsof -ti tcp:8000 2>/dev/null || true)
  if [ -n "$pids" ]; then
    kill $pids >/dev/null 2>&1 || true
    sleep 0.5
    kill -9 $pids >/dev/null 2>&1 || true
  fi
elif command -v fuser >/dev/null 2>&1; then
  fuser -k 8000/tcp >/dev/null 2>&1 || true
fi

# Find Python 3.10 or later
find_python() {
  for c in python3 python3.14 python3.13 python3.12 python3.11 python3.10 python; do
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
    echo "找不到 Python 3.10 或更新版本。請先安裝 Python，然後再執行本程式。"
    echo "Python 3.10 or later was not found. Please install Python first, then run this again."
    echo ""
    echo "  Debian / Ubuntu:  sudo apt install python3 python3-venv python3-pip"
    echo "  Fedora:           sudo dnf install python3"
    echo "  https://www.python.org/downloads/"
    echo ""
    exit 1
  fi
  rm -rf venv
  if ! "$PY" -m venv venv; then
    echo ""
    echo "無法建立 Python 虛擬環境。Debian / Ubuntu 請先執行：sudo apt install python3-venv"
    echo "Could not create a Python virtual environment. On Debian / Ubuntu, run: sudo apt install python3-venv"
    echo ""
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
(sleep 2; xdg-open http://localhost:8000 >/dev/null 2>&1 || true) &
exec ./venv/bin/python app.py
