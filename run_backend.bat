@echo off
echo ========================================
echo Resume Ranker AI - Starting Backend
echo ========================================
echo.

if not exist .venv (
    echo ERROR: Virtual environment not found!
    echo Please run setup_backend.bat first
    pause
    exit /b 1
)

echo Activating virtual environment...
call .venv\Scripts\activate.bat

echo Starting FastAPI backend server...
echo Backend will run on http://localhost:8000
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

python -m uvicorn backend.main:app --reload --port 8000
