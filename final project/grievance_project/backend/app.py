from flask import Flask, render_template, request, jsonify
import json
import os
from datetime import datetime
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'model'))
from predict import predict_category, get_all_categories

app = Flask(__name__, template_folder='../templates', static_folder='../static')

# Use JSON file for data storage (no database needed)
DATA_FILE = os.path.join(os.path.dirname(__file__), '..', 'data', 'grievances.json')

def get_grievances_data():
    """Load grievances from JSON file"""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r') as f:
                return json.load(f)
        except:
            return []
    return []

def save_grievances_data(data):
    """Save grievances to JSON file"""
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2, default=str)

def init_data():
    """Initialize data file if it doesn't exist"""
    if not os.path.exists(DATA_FILE):
        save_grievances_data([])

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit_grievance', methods=['POST'])
def submit_grievance():
    data = request.json
    grievance_text = data.get('grievance', '').strip()
    
    if not grievance_text:
        return jsonify({'error': 'Grievance cannot be empty'}), 400
    
    # Predict category
    category, confidence = predict_category(grievance_text)
    
    # Load existing data
    grievances = get_grievances_data()
    
    # Create new grievance
    new_grievance = {
        'id': len(grievances) + 1,
        'description': grievance_text,
        'category': category,
        'status': 'Received',
        'confidence': float(confidence),
        'created_at': datetime.now().isoformat()
    }
    
    # Add to list and save
    grievances.append(new_grievance)
    save_grievances_data(grievances)
    
    return jsonify({
        'id': new_grievance['id'],
        'category': category,
        'confidence': f'{confidence:.2f}%',
        'status': 'Received'
    })

@app.route('/result/<int:grievance_id>')
def result(grievance_id):
    grievances = get_grievances_data()
    grievance = next((g for g in grievances if g['id'] == grievance_id), None)
    
    if grievance:
        return render_template('result.html', grievance=grievance)
    return "Grievance not found", 404

@app.route('/dashboard')
def dashboard():
    grievances = get_grievances_data()
    # Sort by creation date (newest first)
    grievances.sort(key=lambda x: x.get('created_at', ''), reverse=True)
    return render_template('dashboard.html', grievances=grievances)

@app.route('/api/grievances')
def get_grievances():
    grievances = get_grievances_data()
    # Sort by creation date (newest first)
    grievances.sort(key=lambda x: x.get('created_at', ''), reverse=True)
    return jsonify(grievances)

if __name__ == '__main__':
    init_data()
    # Use PORT environment variable if available (Railway/Heroku), else 5000
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
