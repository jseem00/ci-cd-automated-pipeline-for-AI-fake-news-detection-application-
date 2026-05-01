import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score, classification_report
import pickle
import os

# Define absolute paths to ensure it can be run from anywhere
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, 'model_training', 'sample_dataset.csv')
MODEL_DIR = os.path.join(BASE_DIR, 'app')

def train():
    print("Loading dataset...")
    try:
        df = pd.read_csv(DATA_PATH)
    except FileNotFoundError:
        print(f"Error: Dataset not found at {DATA_PATH}")
        return

    # Basic preprocessing: ensure text is string and drop NaNs
    df['text'] = df['text'].astype(str)
    df.dropna(inplace=True)

    X = df['text']
    y = df['label'] # 1 for Fake, 0 for Real

    print(f"Dataset loaded. Total samples: {len(df)}")

    # Split dataset
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Create a pipeline with TF-IDF Vectorizer and Naive Bayes Classifier
    print("Training model...")
    model = make_pipeline(TfidfVectorizer(stop_words='english'), MultinomialNB())
    
    # Train the model
    model.fit(X_train, y_train)

    # Evaluate the model
    print("Evaluating model...")
    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    print(f"Model Accuracy: {accuracy * 100:.2f}%")
    print("Classification Report:")
    print(classification_report(y_test, predictions, target_names=["Real", "Fake"]))

    # Ensure model directory exists
    os.makedirs(MODEL_DIR, exist_ok=True)
    
    # Save the pipeline (vectorizer + model)
    model_path = os.path.join(MODEL_DIR, 'model.pkl')
    with open(model_path, 'wb') as f:
        pickle.dump(model, f)
    
    print(f"Model successfully saved to {model_path}")

if __name__ == '__main__':
    train()
