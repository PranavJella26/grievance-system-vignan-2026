import joblib
import os

def predict_category(grievance_text):
    """Predict the category of a grievance"""
    try:
        # Get the directory where this file is located
        model_dir = os.path.dirname(os.path.abspath(__file__))
        model_path = os.path.join(model_dir, 'model.pkl')

        model = joblib.load(model_path)
        prediction = model.predict([grievance_text])[0]
        confidence = max(model.predict_proba([grievance_text])[0]) * 100

        # Return dictionary format for consistency
        return {
            'category': str(prediction),
            'confidence': float(confidence)
        }
    except Exception as e:
        print(f"Error in predict_category: {e}")
        return {
            'category': 'Error',
            'confidence': 0.0
        }

def get_all_categories():
    """Get all available grievance categories"""
    categories = ['Infrastructure', 'Environment', 'Social', 'Administrative']
    return categories
