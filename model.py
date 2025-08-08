import numpy as np
import tensorflow as tf
from sklearn.preprocessing import StandardScaler

# # Load model
# model = tf.keras.models.load_model("../model_training/saved_model/model.h5")

# Dummy scaler (same logic as training)
def preprocess_input(data):
    scaler = StandardScaler()
    dummy_data = np.array([
        [20, 18, 90, 150, 70],
        [80, 35, 180, 300, 200]
    ])
    scaler.fit(dummy_data)
    return scaler.transform(data)