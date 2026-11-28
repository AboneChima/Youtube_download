@echo off
cls
echo.
echo ╔══════════════════════════════════════════════════════════╗
echo ║                                                          ║
echo ║          ORACLE DOWNLOAD - GITHUB DEPLOYMENT             ║
echo ║                                                          ║
echo ╚══════════════════════════════════════════════════════════╝
echo.
echo This will push your app to GitHub
echo.
pause

echo.
echo [1/6] Initializing Git repository...
git init
if errorlevel 1 (
    echo.
    echo Git already initialized or error occurred
)

echo.
echo [2/6] Adding all files...
git add .

echo.
echo [3/6] Creating commit...
git commit -m "Oracle Download v1.0 - Clean minimal video downloader with PWA support"

echo.
echo [4/6] Setting up main branch...
git branch -M main

echo.
echo [5/6] Ready to add remote...
echo.
echo Please provide your GitHub repository URL:
echo Example: https://github.com/username/oracle-download.git
echo.
set /p REPO_URL="Repository URL: "

if "%REPO_URL%"=="" (
    echo.
    echo Error: No repository URL provided
    pause
    exit /b 1
)

echo.
echo Adding remote origin...
git remote remove origin 2>nul
git remote add origin %REPO_URL%

echo.
echo [6/6] Pushing to GitHub...
echo.
echo You'll need to authenticate with your GitHub token
echo.
git push -u origin main

echo.
echo ═══════════════════════════════════════════════════════════
echo.
if errorlevel 0 (
    echo ✓ Successfully pushed to GitHub!
    echo.
    echo Next steps:
    echo 1. Go to https://railway.app/
    echo 2. Sign up with GitHub
    echo 3. Click "New Project"
    echo 4. Select "Deploy from GitHub repo"
    echo 5. Choose your repository
    echo 6. Deploy!
) else (
    echo ✗ Push failed. Common issues:
    echo   - Wrong repository URL
    echo   - Invalid credentials
    echo   - Repository doesn't exist
    echo.
    echo Create repository first at: https://github.com/new
)
echo.
echo ═══════════════════════════════════════════════════════════
echo.
pause
