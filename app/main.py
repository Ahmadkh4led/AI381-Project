from fastapi import FastAPI
from app.schemas import StudentInput
import pandas as pd
import joblib

app = FastAPI(title="Student Performance Prediction")

model = joblib.load("models/model.joblib")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict")
def predict(student: StudentInput):
    features = pd.DataFrame([student.model_dump()])

    prediction = float(model.predict(features)[0])

    return {
        "predicted_grade": round(prediction, 2)
    }