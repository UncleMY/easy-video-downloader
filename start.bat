@echo off
setlocal
chcp 65001 >nul
set PYTHONUTF8=1
set PYTHONIOENCODING=utf-8
cd /d "%~dp0"

REM Stop anything already bound to port 8000
for /f "tokens=5" %%P in ('netstat -ano ^| findstr /R /C:":8000 .*LISTENING"') do (
  taskkill /F /PID %%P >nul 2>&1
)

if not exist "venv\Scripts\python.exe" (
  python -m venv venv
  if errorlevel 1 (
    echo 找不到 Python，請先安裝 Python 3 並勾選 Add python.exe to PATH。
    pause
    exit /b 1
  )
)
call venv\Scripts\pip.exe install -q -r requirements.txt
call venv\Scripts\pip.exe install -q --upgrade yt-dlp
start "" cmd /c "timeout /t 2 /nobreak >nul && start http://localhost:8000"
venv\Scripts\python.exe app.py
