import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
import joblib
import os
from datetime import datetime

def train_model():
    """Train the grievance classification model with 100k+ data"""
    print(f"Starting model training at {datetime.now()}")
    print("-" * 80)
    
    # Load data from large dataset
    csv_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'grievances_large.csv')
    df = pd.read_csv(csv_path)
    
    print(f"Loaded {len(df)} grievances from dataset")
    print(f"\nCategory Distribution:")
    print(df['category'].value_counts())
    print()
    
    # Create pipeline with optimized parameters for large dataset
    model = Pipeline([
        ('tfidf', TfidfVectorizer(
            max_features=5000,
            stop_words='english',
            ngram_range=(1, 2),
            min_df=2,
            max_df=0.8
        )),
        ('clf', MultinomialNB(alpha=0.1))
    ])
    
    print("Training model on 100,000 grievances...")
    print("This may take a few moments...")
    print()
    
    # Train model
    model.fit(df['grievance_description'], df['category'])
    
    # Save model
    model_path = os.path.join(os.path.dirname(__file__), 'model.pkl')
    joblib.dump(model, model_path)
    
    print("=" * 80)
    print("MODEL TRAINING COMPLETE")
    print("=" * 80)
    print(f"Model saved to: {model_path}")
    print(f"Training completed at {datetime.now()}")
    print()
    
    # Evaluate on training data
    train_score = model.score(df['grievance_description'], df['category'])
    print(f"Training Accuracy: {train_score * 100:.2f}%")

if __name__ == '__main__':
    train_model()

