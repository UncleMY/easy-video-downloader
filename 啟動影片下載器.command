#!/bin/bash
cd "$(dirname "$0")"

# 關閉已在 8000 埠運行的舊程式
if command -v lsof >/dev/null 2>&1; then
  pids=$(lsof -ti tcp:8000 2>/dev/null || true)
  if [ -n "$pids" ]; then
    kill $pids >/dev/null 2>&1 || true
    sleep 0.5
    kill -9 $pids >/dev/null 2>&1 || true
  fi
fi

if [ ! -d venv ]; then
  python3 -m venv venv
fi
./venv/bin/pip install -q -r requirements.txt && ./venv/bin/pip install -q --upgrade yt-dlp
(sleep 2; open http://localhost:8000) &
exec ./venv/bin/python app.py
