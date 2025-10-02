# AirQualityPrediction
**Environmental Monitoring — Air Quality Prediction System**

## What is included
- `app.py` : Flask API server (endpoints: /predict, /health_advisory)
- `train.py` : Example training script (generates synthetic data and trains a small LSTM)
- `models/` : will contain saved model after training
- `services/weather_api.py` : placeholder function to fetch weather/pollution data (simulate or integrate OpenWeatherMap)
- `services/advisory.py` : wrapper to call OpenAI GPT-3.5 (placeholder — configurable)
- `database/schema.sql` : PostgreSQL schema for required tables
- `requirements.txt` : python dependencies
- `sample_data/pollution_sample.csv` : small synthetic dataset for quick testing
- `presentation/Presentation.pptx` : simple slide deck for submission
- `README_SETUP.md` : Step-by-step setup and deployment instructions

## Quickstart (local)
1. Create virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # or venv\Scripts\activate on Windows
   pip install -r requirements.txt
   ```
2. (Optional) Train a small demo model:
   ```bash
   python train.py
   ```
   This will produce `models/demo_model.h5`
3. Run Flask app:
   ```bash
   export FLASK_APP=app.py
   export OPENAI_API_KEY=your_key_here   # optional for advisory
   flask run
   ```
4. Try endpoints:
   - `GET /predict?city=demo`  (uses sample dataset to make prediction)
   - `GET /health_advisory?city=demo&pm25=120`

## Notes & Limitations
- This repo provides a working skeleton meeting the tool restrictions in the prompt (TensorFlow for model, Flask backend, PostgreSQL schema). It includes a simple LSTM model trained on synthetic data so you can test end-to-end quickly.
- For production and to satisfy accuracy/time constraints (85% for 24h, <5min processing), you must use real historical datasets (CPCB, OpenAQ, local monitoring stations), perform hyperparameter tuning, and deploy on a machine with sufficient CPU/GPU.
- Celery setup and Redis broker instructions are in README_SETUP.md.

## Files to replace before final submission
- Replace `services/weather_api.py` with a real weather/pollution API integration (OpenWeatherMap/CPCB/OpenAQ).
- Replace placeholder OpenAI calls with a valid API key for health advisory generation.
