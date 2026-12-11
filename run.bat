@echo off
cd /d "%~dp0"

echo ============================================
echo  Groq Context Window Chat Bot
echo ============================================
echo.

echo Checking Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found or not in PATH.
    echo Please install Python from https://python.org
    echo.
    pause
    exit /b 1
)
echo Python found.
echo.

echo Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies.
    echo.
    pause
    exit /b 1
)
echo Dependencies installed.
echo.

echo Checking .env file...
if not exist .env (
    echo ERROR: .env file not found!
    echo.
    pause
    exit /b 1
)
echo .env file found.
echo.

echo Starting chat bot...
echo.
python chatbot.py
echo.
echo Chat bot has ended.
pause