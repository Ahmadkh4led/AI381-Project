# AI381 - Production-Grade ML Service

## Project Overview

A machine learning service that predicts a student's final grade (G3) on a scale of 0 to 20.

## Dataset

Student Performance Dataset (student-por.csv).

The model uses nine student-related features, excluding previous grades G1 and G2.

## Installation

```bash
pip install -r requirements.txt
```

## Model Training and Tracking

Train and compare three regression models:

```bash
python -m app.train_mlflow
```

## Model Promotion

Select and promote the best-performing model:

```bash
python -m app.promote
```

The promotion gate requires a minimum MAE improvement of 0.02 when a champion already exists.

## Selected Model

- Model: Linear Regression
- MAE: 2.1262
- R2: 0.1703
- Champion version: 1

See MODEL_SELECTION.md for detailed results and limitations.

## Run the API

```bash
python -m uvicorn app.main:app --reload
```

## API Endpoints

- GET /health: Service health check.
- POST /predict: Predict the final student grade.
- GET /docs: Interactive API documentation.

## Automated Testing

```bash
python -m pytest -v
```

Result: 10 tests passed.

## MLflow Dashboard

```bash
mlflow ui --backend-store-uri sqlite:///mlflow.db
```

Dashboard: http://localhost:5000

## Infrastructure and Deployment

To be completed by the infrastructure team.