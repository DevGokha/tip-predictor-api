from flask import Flask, request, jsonify
import joblib
import numpy as np

# 1. Create a new Flask app
app = Flask(__name__)

# 2. Load the trained model (use joblib.load here)
try:
    model = joblib.load('tip_model.pkl')
    print("Model loaded successfully.")
except FileNotFoundError:
    print("Error: 'tip_model.pkl' not found. Please run train.py first.")
    exit() # Exit if model isn't found

# 3. Define a "route" or "endpoint" for predictions
@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        features = [data['total_bill'], data['size']]
        final_features = np.array(features).reshape(1, -1) 
        prediction = model.predict(final_features)
        return jsonify({'prediction': prediction[0]})
    except Exception as e:
        return jsonify({'error': str(e)})

# 4. Run the app
if __name__ == '__main__':
    app.run(debug=True)
    