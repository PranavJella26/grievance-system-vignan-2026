# DEPLOYMENT SCRIPT FOR HEROKU
# Run these commands in PowerShell in the project directory

# Navigate to project folder
cd "c:\Users\Pranav\OneDrive\Desktop\final project\grievance_project"

# Initialize git repository (only needed first time)
git init

# Add all files
git add .

# Commit
git commit -m "Deploy Grievance Management System"

# Login to Heroku (opens browser)
heroku login

# Create app with specific name
heroku create grievance-system-vignan-2026

# Deploy to Heroku
git push heroku master

# Open the deployed app
heroku open

# View logs (if needed)
heroku logs --tail
