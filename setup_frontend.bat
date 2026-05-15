@echo off
echo ========================================
echo Resume Ranker AI - Frontend Setup
echo ========================================
echo.

echo [1/2] Installing Node.js dependencies...
cd frontend
npm install
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    echo Make sure Node.js 18+ is installed
    pause
    exit /b 1
)
echo Dependencies installed successfully!
echo.

echo [2/2] Setup complete!
echo.
echo ========================================
echo Frontend is ready to run!
echo ========================================
echo.
echo To start the frontend server, run:
echo   cd frontend
echo   npm run dev
echo.
echo Press any key to exit...
pause >nul
