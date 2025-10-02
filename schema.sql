-- PostgreSQL schema for AirQualityPrediction
CREATE TABLE IF NOT EXISTS weather_data (
    id SERIAL PRIMARY KEY,
    city VARCHAR(128),
    timestamp TIMESTAMP,
    temperature REAL,
    humidity REAL,
    wind_speed REAL,
    other JSONB
);

CREATE TABLE IF NOT EXISTS pollution_data (
    id SERIAL PRIMARY KEY,
    city VARCHAR(128),
    timestamp TIMESTAMP,
    pm25 REAL,
    pm10 REAL,
    no2 REAL,
    so2 REAL,
    co REAL,
    o3 REAL
);

CREATE TABLE IF NOT EXISTS predictions (
    id SERIAL PRIMARY KEY,
    city VARCHAR(128),
    generated_at TIMESTAMP DEFAULT now(),
    forecast_for TIMESTAMP,
    pm25_pred REAL,
    pm10_pred REAL,
    no2_pred REAL,
    so2_pred REAL,
    co_pred REAL,
    o3_pred REAL,
    meta JSONB
);
