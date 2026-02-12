@echo off
REM Quick start script for Windows - Console Application

echo.
echo ================================
echo Multi-Agent Task System - Console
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

REM Run console application
echo.
echo Starting console application...
echo.
python -m src.console.main

pause
