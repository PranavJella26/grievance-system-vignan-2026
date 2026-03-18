@echo off
echo ========================================
echo Grievance Management System - Railway Deployment
echo ========================================
echo.

echo Step 1: Checking if Git is initialized...
if not exist .git (
    echo Initializing Git repository...
    git init
    git add .
    git commit -m "Initial commit - Grievance Management System"
) else (
    echo Git repository already exists.
)

echo.
echo Step 2: Please create a GitHub repository named 'grievance-system-vignan-2026'
echo Go to: https://github.com/new
echo Repository name: grievance-system-vignan-2026
echo Make it PUBLIC
echo.
pause

echo.
echo Step 3: Pushing to GitHub...
echo Please enter your GitHub username:
set /p username=
git remote add origin https://github.com/%username%/grievance-system-vignan-2026.git 2>nul
git branch -M main
git push -u origin main

echo.
echo Step 4: Deploy to Railway...
echo Go to: https://railway.app
echo 1. Click "Start New Project"
echo 2. Click "Deploy from GitHub"
echo 3. Connect your GitHub account
echo 4. Select repository: grievance-system-vignan-2026
echo 5. Click "Deploy"
echo.
echo Your live URL will be: https://grievance-system-vignan-2026.up.railway.app
echo.
pause