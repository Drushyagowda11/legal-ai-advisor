@echo off
setlocal EnableExtensions EnableDelayedExpansion

cd /d "%~dp0"

set "PYTHON_BIN="
set "PYTHON_ARGS="

where py >nul 2>nul
if %errorlevel%==0 (
  set "PYTHON_BIN=py"
  set "PYTHON_ARGS=-3"
)

if not defined PYTHON_BIN (
  where python >nul 2>nul
  if %errorlevel%==0 (
    set "PYTHON_BIN=python"
  )
)

if not defined PYTHON_BIN (
  where python3 >nul 2>nul
  if %errorlevel%==0 (
    set "PYTHON_BIN=python3"
  )
)

if not defined PYTHON_BIN (
  for /d %%P in ("%LocalAppData%\Programs\Python\Python*") do (
    if exist "%%~fP\python.exe" (
      set "PYTHON_BIN=%%~fP\python.exe"
      set "PYTHON_ARGS="
    )
  )
)

if not defined PYTHON_BIN (
  echo Python was not found on this computer.
  echo.
  echo Install Python for Windows first, then run this file again.
  echo Download: https://www.python.org/downloads/windows/
  echo Important: enable "Add python.exe to PATH" during install.
  echo.
  pause
  exit /b 1
)

if not exist "backend\.env" (
  copy /Y "backend\.env.example" "backend\.env" >nul
  echo Created backend\.env
  echo.
  echo You can add your ANTHROPIC_API_KEY later. The app can still run in local mode.
  echo.
)

echo Installing dependencies...
call "%PYTHON_BIN%" %PYTHON_ARGS% -m pip install -r "backend\requirements.txt"
if errorlevel 1 (
  echo.
  echo Dependency installation failed.
  pause
  exit /b 1
)

echo.
echo Starting Public Defender AI at http://localhost:8000
echo Leave this window open while the server is running.
echo.

start "" powershell -NoProfile -WindowStyle Hidden -Command "Start-Sleep -Seconds 3; Start-Process 'http://localhost:8000'"

call "%PYTHON_BIN%" %PYTHON_ARGS% -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload

echo.
echo The server stopped.
pause
