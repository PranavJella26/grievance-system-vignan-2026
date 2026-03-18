# HEROKU DEPLOYMENT GUIDE

## Step-by-Step Instructions

### STEP 1: Install Git
If you don't have Git, download from: https://git-scm.com/download/win

Verify installation:
```bash
git --version
```

---

### STEP 2: Install Heroku CLI
Download from: https://devcenter.heroku.com/articles/heroku-cli

Verify installation:
```bash
heroku --version
```

---

### STEP 3: Create Heroku Account
Go to https://www.heroku.com and sign up (free account works)

---

### STEP 4: Initialize Git Repository

Open PowerShell in your project directory:
```bash
cd "c:\Users\Pranav\OneDrive\Desktop\final project\grievance_project"
```

Initialize git:
```bash
git init
```

Add all files:
```bash
git add .
```

Commit:
```bash
git commit -m "Initial commit - Grievance Management System"
```

---

### STEP 5: Login to Heroku

In PowerShell:
```bash
heroku login
```

This will open a browser window. Login with your Heroku account.

---

### STEP 6: Create Heroku App

Choose a unique app name (e.g., grievance-system-2026):
```bash
heroku create grievance-system-2026
```

Replace "grievance-system-2026" with your preferred name.

---

### STEP 7: Deploy to Heroku

```bash
git push heroku master
```

Wait for deployment to complete (2-5 minutes)

---

### STEP 8: Open Your App

```bash
heroku open
```

Or visit: https://grievance-system-2026.herokuapp.com

---

## Common Issues & Solutions

**Issue: "Git not recognized"**
- Install Git from https://git-scm.com

**Issue: "Heroku not recognized"**
- Install Heroku CLI and restart PowerShell

**Issue: "Git repository already exists"**
Remove existing .git folder:
```bash
rm -r .git
git init
git add .
git commit -m "Initial commit"
```

**Issue: "Authentication failed"**
Run:
```bash
heroku logout
heroku login
```

**Issue: Build fails**
Check logs:
```bash
heroku logs --tail
```

---

## After Deployment

### View Logs
```bash
heroku logs --tail
```

### Scale App
```bash
heroku ps:scale web=1
```

### App Dashboard
Visit: https://dashboard.heroku.com/apps

Click your app name and manage from there.

---

## Common Commands

| Command | Purpose |
|---------|---------|
| `heroku login` | Login to Heroku |
| `heroku create app-name` | Create new app |
| `git push heroku master` | Deploy code |
| `heroku logs --tail` | View live logs |
| `heroku restart` | Restart app |
| `heroku open` | Open app in browser |
| `heroku config:set KEY=VALUE` | Set environment variable |
| `heroku buildpacks` | Show buildpacks |

---

## Database Note

The app uses SQLite which stores data in memory on Heroku. For persistent storage, use:
- PostgreSQL (recommended for Heroku)
- MongoDB Atlas
- AWS RDS

For now, data refreshes when the app restarts.

---

## Your App URL

Once deployed, your app will be available at:
```
https://grievance-system-2026.herokuapp.com
```

(Replace grievance-system-2026 with your actual app name)

---

Need help? Check: https://devcenter.heroku.com
