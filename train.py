# Simple training script that generates synthetic pollution data and trains a tiny LSTM
import numpy as np
import pandas as pd
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense
import os

os.makedirs("models", exist_ok=True)
os.makedirs("sample_data", exist_ok=True)

# generate synthetic hourly pm2.5 data for 90 days (~2160 hours)
rng = pd.date_range(end=pd.Timestamp.now(), periods=2160, freq='H')
base = 50 + 20*np.sin(np.arange(len(rng))/24 * 2*np.pi)  # daily cycle
noise = np.random.normal(0, 5, size=len(rng))
trend = np.linspace(0, 5, len(rng))
pm25 = base + noise + trend
df = pd.DataFrame({'timestamp': rng, 'pm25': pm25})
df.to_csv('sample_data/pollution_sample.csv', index=False)
print('Saved sample_data/pollution_sample.csv')

# Prepare dataset for 24-hour input -> next hour prediction
values = df['pm25'].values
X, y = [], []
seq_len = 24
for i in range(len(values)-seq_len):
    X.append(values[i:i+seq_len])
    y.append(values[i+seq_len])
X = np.array(X)
y = np.array(y)
X = X.reshape((X.shape[0], X.shape[1], 1))

# build tiny model
model = Sequential([
    LSTM(32, input_shape=(seq_len,1)),
    Dense(1)
])
model.compile(optimizer='adam', loss='mse', metrics=['mae'])
model.fit(X, y, epochs=5, batch_size=64, validation_split=0.1)

model.save('models/demo_model.h5')
print('Saved models/demo_model.h5')
