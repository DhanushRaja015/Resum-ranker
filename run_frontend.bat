@echo off
echo ========================================
echo Resume Ranker AI - Starting Frontend
echo ========================================
echo.

if not exist frontend\node_modules (
    echo ERROR: Node modules not found!
    echo Please run setup_frontend.bat first
    pause
    exit /b 1
)

echo Starting Vite development server...
echo Frontend will run on http://localhost:5173
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

cd frontend
npm run dev
