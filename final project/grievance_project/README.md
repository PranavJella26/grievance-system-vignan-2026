# Grievance Management System

A Flask-based web application for managing citizen grievances with ML-powered automatic classification.

## Features

- 🎯 **Automatic Classification**: ML model categorizes grievances into 4 categories
- 📊 **Dashboard**: View all grievances with statistics
- 💾 **JSON Storage**: Simple file-based storage (no database needed)
- 🎨 **Responsive UI**: Clean, modern web interface
- 🤖 **100K Training Data**: Trained on 100,000 labeled grievances

## Local Installation

### Prerequisites
- Python 3.11+
- pip

### Setup

1. Clone or download the project
```bash
cd grievance_project
```

2. Install dependencies
```bash
pip install -r requirements.txt
```

3. Train the ML model (optional, already trained)
```bash
python model/train_model.py
```

4. Run the application
```bash
python backend/app.py
```

5. Open browser and go to
```
http://localhost:5000
```

## 🚀 DEPLOYMENT TO RAILWAY.APP (RECOMMENDED)

### Prerequisites
- GitHub account (create at https://github.com)
- Railway account (create at https://railway.app)

### Step-by-Step Deployment

1. **Create GitHub Repository**
   - Go to https://github.com/new
   - Name: `grievance-system-vignan-2026`
   - Make it **Public**
   - Click "Create repository"

2. **Push Code to GitHub**
```bash
cd "c:\Users\Pranav\OneDrive\Desktop\final project\grievance_project"

# Add GitHub remote (replace YOUR-USERNAME)
git remote add origin https://github.com/YOUR-USERNAME/grievance-system-vignan-2026.git

# Push to main branch
git branch -M main
git push -u origin main
```

3. **Deploy on Railway**
   - Go to https://railway.app
   - Click "Start New Project"
   - Click "Deploy from GitHub"
   - Connect your GitHub account
   - Select repository: `grievance-system-vignan-2026`
   - Click "Deploy"

4. **Get Your Live URL**
   - Railway will show: `https://grievance-system-vignan-2026.up.railway.app`
   - **That's your permanent link!** 🎉

## Alternative: Deploy to Render.com

1. Go to https://render.com
2. Click "New +" → "Web Service"
3. Connect your GitHub repo
4. Configure:
   - **Runtime**: Python 3.11
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn --chdir backend app:app --bind 0.0.0.0:$PORT`
5. Click "Create Web Service"

## Project Structure

```
grievance_project/
├── backend/
│   └── app.py           # Flask application (JSON storage)
├── model/
│   ├── train_model.py   # Training script
│   ├── predict.py       # Prediction functions
│   └── model.pkl        # Trained model
├── data/
│   ├── grievances.csv   # Sample data
│   ├── grievances_large.csv  # 100K training data
│   └── grievances.json  # Live data storage (JSON)
├── templates/
│   ├── index.html       # Home page
│   ├── result.html      # Result page
│   └── dashboard.html   # Dashboard
├── static/
│   ├── style.css        # Styling
│   └── script.js        # Frontend logic
├── railway.toml         # Railway configuration
├── Procfile            # Deployment configuration
├── runtime.txt         # Python version
└── requirements.txt    # Dependencies
```

## Categories

1. **Infrastructure** - Roads, utilities, public facilities
2. **Environment** - Pollution, waste, green spaces
3. **Social** - Safety, health, education
4. **Administrative** - Government services, documentation

## Technologies Used

- **Backend**: Flask 3.0+
- **ML**: scikit-learn, pandas, numpy
- **Storage**: JSON files (no database)
- **Frontend**: HTML, CSS, JavaScript
- **Deployment**: Railway.app / Render.com

## Data Storage

- **Format**: JSON file (`data/grievances.json`)
- **No database required** - works on all platforms
- **Auto-created** on first run
- **Persistent** across deployments

## Troubleshooting

**Issue: "Module not found"**
```bash
pip install -r requirements.txt
```

**Issue: "Port already in use"**
```bash
python backend/app.py --port 5001
```

**Issue: Railway deployment fails**
- Check logs in Railway dashboard
- Ensure `railway.toml` is present
- Verify GitHub push was successful

## Contact

For issues or questions, contact the development team.

---

**Status**: Ready for Production ✓
**Storage**: JSON (No Database Required)
**Deployment**: Railway.app / Render.com
