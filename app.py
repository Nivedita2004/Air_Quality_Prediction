from flask import Flask, request, jsonify
import numpy as np
import os
from services.weather_api import get_latest_city_series
from services.advisory import get_health_advisory
import tensorflow as tf

app = Flask(__name__)
MODEL_PATH = os.environ.get('MODEL_PATH', 'models/demo_model.h5')
if os.path.exists(MODEL_PATH):
    model = tf.keras.models.load_model(MODEL_PATH)
else:
    model = None

@app.route('/predict', methods=['GET'])
def predict():
    city = request.args.get('city', 'demo')
    # get latest 24-hour series (pm2.5) for the city
    series = get_latest_city_series(city)  # should return list/np.array length 24
    if series is None or len(series) < 24:
        return jsonify({'error': 'insufficient data for city, ensure 24 hourly values available'}), 400
    X = np.array(series[-24:]).reshape((1,24,1))
    if model is None:
        return jsonify({'error': 'model not found. Run train.py to generate demo model.'}), 500
    pred = model.predict(X)[0][0]
    # simple mapping to AQI band for PM2.5 (India/CPCB approximate)
    if pred <= 30:
        band = 'Good'
    elif pred <= 60:
        band = 'Satisfactory'
    elif pred <= 90:
        band = 'Moderate'
    elif pred <= 120:
        band = 'Poor'
    else:
        band = 'Very Poor'
    return jsonify({'city': city, 'predicted_pm25': float(pred), 'band': band})

@app.route('/health_advisory', methods=['GET'])
def advisory():
    city = request.args.get('city', 'demo')
    pm25 = float(request.args.get('pm25', 80))
    advice = get_health_advisory(city, pm25)
    return jsonify({'city': city, 'pm25': pm25, 'advisory': advice})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
