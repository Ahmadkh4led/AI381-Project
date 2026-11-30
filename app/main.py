from pathlib import Path

import joblib
import pandas as pd
from fastapi import FastAPI
from app.schemas import StudentInput

app = FastAPI(
    title="Student Performance Prediction API",
    version="1.0.0"
)

BASE_DIR = Path(__file__).resolve().parents[1]
MODEL_PATH = BASE_DIR / "models" / "model.joblib"

model = joblib.load(MODEL_PATH)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict")
def predict(student: StudentInput):
    data = pd.DataFrame([student.model_dump()])

    prediction = int(model.predict(data)[0])

    return {
        "prediction": prediction,
        "result": "Pass" if prediction == 1 else "Fail"
    }