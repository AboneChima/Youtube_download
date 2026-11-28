@echo off
cls
echo ============================================================
echo Universal Video Downloader
echo ============================================================
echo.
echo Starting server at http://localhost:5000
echo.
echo The app will open in your browser automatically.
echo Press Ctrl+C to stop the server.
echo.
echo ============================================================
echo.

:: Open browser after a short delay
start http://localhost:5000

:: Start the Flask app
py app.py

pause
