@echo off
echo ========================================
echo Resume Ranker AI - Backend Setup
echo ========================================
echo.

echo [1/4] Creating virtual environment...
python -m venv .venv
if errorlevel 1 (
    echo ERROR: Failed to create virtual environment
    echo Make sure Python 3.11+ is installed
    pause
    exit /b 1
)
echo Virtual environment created successfully!
echo.

echo [2/4] Activating virtual environment...
call .venv\Scripts\activate.bat
echo Virtual environment activated!
echo.

echo [3/4] Installing Python dependencies...
pip install -r backend/requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo Dependencies installed successfully!
echo.

echo [4/4] Setup complete!
echo.
echo ========================================
echo Backend is ready to run!
echo ========================================
echo.
echo To start the backend server, run:
echo   python -m uvicorn backend.main:app --reload --port 8000
echo.
echo Press any key to exit...
pause >nul
