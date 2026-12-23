from pathlib import Path

MODEL_DIR = Path(__file__).resolve().parent / "models"

from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np

app = Flask(__name__)

# Load your machine learning model
model = joblib.load(MODEL_DIR / "heart-disease_100%.pkl")

# Define route for the HTML page
@app.route('/')
def index():
    return render_template('heart.html')

# Define route to handle prediction request
@app.route('/predict2', methods=['POST'])
def predict2():
    # Receive form data
    features = [float(x) for x in request.form.values()]
    # Convert to numpy array
    input_features = np.array(features).reshape(1, -1)
    # Make prediction
    prediction = model.predict(input_features)[0]
    # Return prediction result
    return jsonify({'prediction': int(prediction)})

if __name__ == '__main__':
    app.run(debug=True)
