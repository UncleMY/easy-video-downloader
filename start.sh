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

if [ ! -d venv ]; then
  python3 -m venv venv
fi
./venv/bin/pip install -q -r requirements.txt && ./venv/bin/pip install -q --upgrade yt-dlp
(sleep 2; xdg-open http://localhost:8000 >/dev/null 2>&1 || true) &
exec ./venv/bin/python app.py
