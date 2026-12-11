import logging
import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException

from app.schemas import StudentInput

logger = logging.getLogger(__name__)
app = FastAPI(title="Student Performance Prediction")
model = joblib.load("models/model.joblib")
@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict")
def predict(student: StudentInput):
    try:
        features = pd.DataFrame([student.model_dump()])

        prediction = float(model.predict(features)[0])

        return {
            "predicted_grade": round(prediction, 2)
        }

    except Exception:
        logger.exception("Prediction failed")
        raise HTTPException(
            status_code=500,
            detail="Prediction failed. Please try again later."
        )
