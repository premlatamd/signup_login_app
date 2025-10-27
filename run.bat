@echo off
REM SecureAuth - Quick Start Script for Windows

echo =========================================
echo   SecureAuth - Starting Application
echo =========================================
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    echo Virtual environment created
    echo.
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
echo Virtual environment activated
echo.

REM Install dependencies
echo Installing dependencies...
pip install -q -r requirements.txt
echo Dependencies installed
echo.

REM Run the application
echo =========================================
echo   Starting Flask Application
echo =========================================
echo.
echo Application will be available at:
echo   http://127.0.0.1:5000
echo.
echo Press CTRL+C to stop the server
echo.

python app.py

