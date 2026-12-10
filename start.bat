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

if exist "venv\Scripts\python.exe" goto install

REM Find Python 3.10 or later ("python" may be the Microsoft Store shortcut, which is not a real Python)
set "PY="
python -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)" >nul 2>&1 && set "PY=python"
if not defined PY py -3 -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)" >nul 2>&1 && set "PY=py -3"
if not defined PY goto nopython

%PY% -m venv venv
if errorlevel 1 goto novenv

:install
call venv\Scripts\pip.exe install -q -r requirements.txt
if errorlevel 1 goto noinstall
rem yt-dlp is updated automatically in the background after the app starts
start "" cmd /c "timeout /t 2 /nobreak >nul && start http://localhost:8000"
venv\Scripts\python.exe app.py
goto :eof

:nopython
echo.
echo 找不到 Python 3.10 或更新版本。請先安裝 Python，然後再按兩下 start.bat。
echo 安裝時，請務必勾選「Add python.exe to PATH」。
echo.
echo Python 3.10 or later was not found. Please install Python, then double-click start.bat again.
echo During setup, make sure to tick "Add python.exe to PATH".
echo.
echo   https://www.python.org/downloads/windows/
echo.
if not defined CI start "" "https://www.python.org/downloads/windows/"
pause
exit /b 1

:novenv
echo 無法建立 Python 虛擬環境，請重新安裝 Python 後再試。
echo Could not create a Python virtual environment. Please reinstall Python and try again.
if exist venv rmdir /s /q venv
pause
exit /b 1

:noinstall
echo 安裝所需元件失敗，請檢查網絡連線後再試。
echo Failed to install the required components. Please check your internet connection and try again.
pause
exit /b 1
