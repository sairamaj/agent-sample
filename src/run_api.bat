@echo off
REM Quick start script for Windows - Flask API

echo.
echo ================================
echo Multi-Agent Task System - API
echo ================================
echo.

REM Check if virtual environment exists
if not exist "venv\Scripts\activate.bat" (
    echo Virtual environment not found. Creating...
    python -m venv venv
    echo.
    echo Installing dependencies...
    call venv\Scripts\activate.bat
    pip install -r requirements.txt
) else (
    call venv\Scripts\activate.bat
)

REM Check if .env exists
if not exist ".env" (
    echo.
    echo WARNING: .env file not found!
    echo Please copy .env.example to .env and configure your Azure OpenAI credentials.
    echo.
    pause
    exit /b 1
)

REM Run Flask API
echo.
echo Starting Flask API...
echo API will be available at http://localhost:5000
echo.
python -m src.api.app
