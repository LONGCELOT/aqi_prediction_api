@echo off
REM FastAPI AQI Prediction Setup Script for Windows
REM This script helps set up and run the AQI prediction API

echo ========================================
echo   AQI Prediction API Setup Script
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)

echo ✅ Python is installed
python --version

echo.
echo 📦 Installing dependencies...
pip install -r requirements.txt

if errorlevel 1 (
    echo ❌ Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo ✅ Dependencies installed successfully!

echo.
echo 🤖 Creating mock models for testing...
python create_mock_models.py

echo.
echo 🚀 Starting FastAPI server...
echo.
echo The API will be available at:
echo   - Main URL: http://127.0.0.1:8000
echo   - API Docs: http://127.0.0.1:8000/docs
echo   - Health Check: http://127.0.0.1:8000/health
echo.
echo Press Ctrl+C to stop the server
echo.

python main.py
