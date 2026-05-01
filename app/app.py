from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import pickle
import os

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend-backend communication

# Determine absolute path to the model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, 'model.pkl')

# Load the trained model globally
model = None
try:
    if os.path.exists(MODEL_PATH):
        with open(MODEL_PATH, 'rb') as f:
            model = pickle.load(f)
            app.logger.info("Model loaded successfully.")
    else:
        app.logger.warning(f"Model file not found at {MODEL_PATH}. Predictions will fail.")
except Exception as e:
    app.logger.error(f"Error loading model: {e}")

@app.route('/')
def home():
    """Serve the frontend index.html."""
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """API endpoint to predict if text is fake or real."""
    if not model:
        return jsonify({'error': 'Model is not loaded. Please train the model first.'}), 500

    try:
        data = request.get_json()
        if not data or 'text' not in data:
            return jsonify({'error': 'No text provided. Please send JSON with a "text" key.'}), 400

        text = data['text']
        if not text.strip():
            return jsonify({'error': 'Text cannot be empty.'}), 400

        # Predict using the loaded scikit-learn pipeline
        prediction = model.predict([text])[0]
        
        # 1 means Fake, 0 means Real
        result = "Fake News" if prediction == 1 else "Real News"
        
        return jsonify({
            'text': text,
            'prediction': result,
            'status': 'success'
        })
    except Exception as e:
        app.logger.error(f"Prediction error: {e}")
        return jsonify({'error': 'An internal error occurred during prediction.'}), 500

if __name__ == '__main__':
    # Run the Flask development server
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
