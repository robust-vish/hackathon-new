@echo off
echo ========================================
echo IndiaMART Voice Agent - Setup Script
echo ========================================
echo.

echo [1/4] Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)
echo Python found!
echo.

echo [2/4] Installing required packages...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install packages
    pause
    exit /b 1
)
echo Packages installed successfully!
echo.

echo [3/4] Checking for .env file...
if not exist .env (
    echo .env file not found. Creating from template...
    copy .env.example .env
    echo.
    echo IMPORTANT: Please edit .env file and add your credentials:
    echo   - GOOGLE_APPLICATION_CREDENTIALS
    echo   - GEMINI_API_KEY
    echo.
    echo Opening .env file in notepad...
    notepad .env
) else (
    echo .env file already exists!
)
echo.

echo [4/4] Creating necessary directories...
if not exist templates mkdir templates
if not exist "static\css" mkdir "static\css"
if not exist "static\js" mkdir "static\js"
echo Directories created!
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Make sure you have added your credentials to .env file
echo 2. Run: python app.py
echo 3. Open browser: http://localhost:5000
echo.
echo For detailed instructions, see README.md
echo.
pause
