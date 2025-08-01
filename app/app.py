from flask import Flask, request, jsonify, render_template
import pickle
import numpy as np

app = Flask(__name__)

# Load the scaler and model
scaler_path = r'D:\ml\PROJECTS\DIBITIES_PREDICTION\models\scaler.pkl'
model_path = r'D:\ml\PROJECTS\DIBITIES_PREDICTION\app\model\Diabetes Prediction.pkl'

with open(scaler_path, 'rb') as f:
    scaler = pickle.load(f)
with open(model_path, 'rb') as f:
    model = pickle.load(f)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get JSON data from the request
        data = request.get_json()
        features = [
            float(data['pregnancies']),
            float(data['glucose']),
            float(data['bloodPressure']),
            float(data['skinThickness']),
            float(data['insulin']),
            float(data['bmi']),
            float(data['dpf']),
            float(data['age'])
        ]
        
        # Convert to numpy array and reshape
        input_data = np.array(features).reshape(1, -1)
        
        # Scale the input data
        input_data_scaled = scaler.transform(input_data)
        
        # Make prediction and probability
        prediction = model.predict(input_data_scaled)[0]
        probability = model.predict_proba(input_data_scaled)[0][1]  # Probability of class 1 (Diabetic)
        message = 'Diabetic' if prediction == 1 else 'Non-Diabetic'
        
        return jsonify({'message': message, 'probability': probability})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)