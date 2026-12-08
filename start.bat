@echo off
chcp 65001 >nul
cd /d "%~dp0"

echo ============================================
echo   FINORBIT - starting local environment
echo ============================================

REM ---- 1. 前端依赖 ----
if not exist "frontend\node_modules" (
  echo [1/4] Installing frontend dependencies...
  cd /d "%~dp0frontend"
  call npm install --no-audit --no-fund
  if errorlevel 1 goto :fail
) else (
  echo [1/4] Frontend dependencies already installed.
)

REM ---- 2. 构建前端 ----
echo [2/4] Building frontend...
cd /d "%~dp0frontend"
call npm run build
if errorlevel 1 goto :fail

REM ---- 3. Python 虚拟环境 ----
if not exist "backend\.venv\Scripts\python.exe" (
  echo [3/4] Creating Python virtual environment...
  cd /d "%~dp0backend"
  python -m venv .venv
  if errorlevel 1 goto :fail
  echo       Installing Python dependencies...
  ".venv\Scripts\python.exe" -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements.txt
  if errorlevel 1 goto :fail
) else (
  echo [3/4] Python virtual environment already exists.
)

REM ---- 4. 启动服务 ----
echo [4/4] Starting server at http://127.0.0.1:8000/
cd /d "%~dp0backend"
".venv\Scripts\python.exe" -m uvicorn app:app --host 127.0.0.1 --port 8000
goto :end

:fail
echo.
echo [ERROR] Setup failed. Check messages above.
pause

:end
