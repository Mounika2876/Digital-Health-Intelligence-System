from pydantic import BaseModel

class HealthData(BaseModel):
    age: float
    bmi: float
    blood_pressure: float
    cholesterol: float
    glucose: float