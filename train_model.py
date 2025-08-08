# model_training/train_model.py

import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
import os

# Create directory if it doesn't exist
os.makedirs("model_training/saved_model", exist_ok=True)

# Dummy training data
X = np.array([
    [25, 22.5, 120],
    [45, 27.5, 135],
    [60, 30.0, 150],
    [35, 24.0, 125],
    [50, 29.0, 140]
])
y = np.array([0.2, 0.8, 0.95, 0.4, 0.7])

# Build model
model = Sequential([
    Dense(16, activation='relu', input_shape=(3,)),
    Dense(8, activation='relu'),
    Dense(1, activation='sigmoid')
])

model.compile(optimizer='adam', loss='mse')
model.fit(X, y, epochs=100, verbose=0)

# Save full model (architecture + weights + optimizer state)
model.save("model_training/saved_model/model.h5")
print("✅ Model saved successfully.")