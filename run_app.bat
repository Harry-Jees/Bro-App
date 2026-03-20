j@echo off
echo ========================================
echo    Bro App - Setup and Launch Script
echo ========================================
echo.

echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found in PATH
    echo Please install Python 3.11+ and add to PATH
    pause
    exit /b 1
)
echo ✅ Python found
echo.

echo Installing/updating dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ❌ Failed to install dependencies
    pause
    exit /b 1
)
echo ✅ Dependencies installed
echo.

echo Checking MySQL service...
net start | findstr /i mysql >nul 2>&1
if errorlevel 1 (
    echo ⚠️  MySQL service not running
    echo Please start MySQL service manually:
    echo 1. Open services.msc
    echo 2. Find 'MySQL' service
    echo 3. Right-click -^> Start
    echo.
    echo Or run as Administrator: net start mysql
    echo.
    echo Press any key to continue anyway...
    pause
) else (
    echo ✅ MySQL service is running
)
echo.

echo Starting Bro App...
echo (Close this window to stop the app)
echo.
python bro_app.py

echo.
echo App closed.
pause