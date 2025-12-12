@echo off
echo ========================================
echo Starting IndiaMART Voice Agent Server
echo ========================================
echo.

echo Checking environment...
if not exist .env (
    echo ERROR: .env file not found!
    echo Please run setup.bat first or create .env file manually.
    pause
    exit /b 1
)

echo Starting server...
echo.
echo Server will be available at: http://localhost:5000
echo Press Ctrl+C to stop the server
echo.

python app.py
