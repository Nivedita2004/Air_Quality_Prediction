# Placeholder weather/pollution data provider.
# Replace with real API calls (OpenWeatherMap, OpenAQ, CPCB endpoints).
import pandas as pd
import numpy as np
import os

SAMPLE = 'sample_data/pollution_sample.csv'

def get_latest_city_series(city):
    """Return last 24 hourly PM2.5 values for the city.
    Currently uses the included synthetic sample data.
    """
    if not os.path.exists(SAMPLE):
        return None
    df = pd.read_csv(SAMPLE, parse_dates=['timestamp'])
    # for demo, ignore city and return last 24 values
    vals = df['pm25'].values
    if len(vals) < 24:
        return None
    return vals[-24:].tolist()
