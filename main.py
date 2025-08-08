# backend/main.py

from fastapi import FastAPI
from pydantic import BaseModel
from tensorflow.keras.models import load_model
import numpy as np
import os

app = FastAPI()

class HealthData(BaseModel):
    age: int
    bmi: float
    blood_pressure: float

# Absolute path to model
model_path = os.path.join(os.path.dirname(__file__), "../model_training/saved_model/model.h5")
model_path = os.path.abspath(model_path)

# Load model
try:
    print(f"🔍 Loading model from: {model_path}")
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"❌ Model file not found at: {model_path}")
    model = load_model(model_path)
    print("✅ Model loaded successfully.")
except Exception as e:
    print(f"❌ Failed to load model: {e}")
    model = None

@app.post("/predict")
def predict(data: HealthData):
    if model is None:
        return {"error": "Model not loaded."}
    try:
        input_data = np.array([[data.age, data.bmi, data.blood_pressure]])
        prediction = model.predict(input_data)
        return {"prediction": float(prediction[0][0])}
    except Exception as e:
        return {"error": f"Prediction failed: {str(e)}"}