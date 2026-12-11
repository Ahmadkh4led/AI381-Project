# AI381 - Production-Grade ML Service

## 1. Project Overview

A machine learning service that predicts a student's final grade (G3) on a scale of 0 to 20.

The service uses FastAPI to provide predictions through a REST API and MLflow to track experiments and manage model promotion.

## 2. Dataset

- Dataset: Student Performance Dataset (`student-por.csv`)
- Target: G3 (final student grade)
- Features: 9 student-related features
- Previous grades G1 and G2 are excluded to prevent data leakage.
- Training set: 80%
- Test set: 20%
- Random seed: 42

## 3. Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## 4. Model Training and Tracking

Train and compare three regression models:

```bash
python -m app.train_mlflow
```

Experiments are tracked using MLflow, including model parameters, evaluation metrics, dataset hash, model signatures, and model artifacts.

## 5. Model Promotion

Promote the best-performing model:

```bash
python -m app.promote
```

The promotion gate requires a minimum MAE improvement of 0.02 when a champion model already exists.

## 6. Selected Model

- Model: Linear Regression
- MAE: 2.1262
- R2: 0.1703
- Registered model: student-grade-model
- Champion version: 1

See `MODEL_SELECTION.md` for detailed results and limitations.

## 7. Run the API Locally

Start the FastAPI application:

```bash
python -m uvicorn app.main:app --reload
```

Interactive API documentation:

```text
http://localhost:8000/docs
```

## 8. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Service health check |
| POST | /predict | Predict the student's final grade |
| GET | /docs | Interactive API documentation |

Example prediction request:

```json
{
  "studytime": 3,
  "failures": 0,
  "absences": 2,
  "Medu": 3,
  "Fedu": 2,
  "traveltime": 1,
  "goout": 3,
  "health": 4,
  "freetime": 2
}
```

Example response:

```json
{
  "predicted_grade": 13.24
}
```

The predicted value may vary depending on the trained model.
### Input Validation and Error Handling

The prediction endpoint validates incoming student data and rejects invalid input, including missing fields, incorrect data types, out-of-range values, and unexpected fields.

- HTTP 422: Returned for invalid prediction requests.
- HTTP 500: Returned when an unexpected prediction error occurs.
- Internal errors are logged without exposing exception details to API users.


## 9. Automated Testing

Run the automated tests:

```bash
python -m pytest -v
```

The project includes 14 automated tests covering:

- Health endpoint functionality.
- Valid prediction requests.
- Prediction output range.
- Deterministic predictions.
- Input validation and numeric ranges.
- Missing required fields.
- Empty requests.
- Strict integer validation.
- Rejection of unexpected fields.
- Prediction failure handling.
- Safe error responses.
- Application error logging.

The tests are distributed as follows:

- 13 prediction API tests.
- 1 health endpoint test.

Latest local test result: **14 tests passed, 2 warnings.**


## 10. MLflow Dashboard

Start the MLflow dashboard:

```bash
mlflow ui --backend-store-uri sqlite:///mlflow.db
```

Dashboard:

```text
http://localhost:5000
```

## 11. Docker

Build the Docker image:

```bash
docker build -t student-performance-api:latest .
```

Run the container:

```bash
docker run -d --name student-api -p 8000:8000 student-performance-api:latest
```

Check the health endpoint:

```bash
curl http://localhost:8000/health
```

## 12. Kubernetes Deployment with Minikube

Start Minikube:

```bash
minikube start --driver=docker
```

Apply the Kubernetes manifests:

```bash
kubectl apply -f k8s/
```

The Kubernetes Deployment uses the Docker image published to GitHub Container Registry (GHCR):

```text
ghcr.io/ahmadkh4led/ai381-project:latest
```

Kubernetes pulls the image from GHCR using the configured image pull policy.

Check the deployment:

```bash
kubectl get pods
kubectl get services
kubectl rollout status deployment/student-performance-api
```

Access the API using port forwarding:

```bash
kubectl port-forward service/student-performance-service 8002:8000
```

Keep the port-forward terminal running.

In another terminal, check the API:

```bash
curl http://localhost:8002/health
```

Interactive API documentation:

```text
http://localhost:8002/docs
```

## 13. CI/CD and Security

GitHub Actions workflows are provided for:

- Automated testing on pushes to `main`, `team-application`, `team-devops`, and `integration-check`, and pull requests targeting `main`.
- Security vulnerability scanning using Trivy on pushes to `main`, `team-devops`, and `integration-check`, and pull requests targeting `main`.
- Docker image building and publishing to GitHub Container Registry (GHCR).

The image publishing workflow runs on pushes to `main` and `integration-check`, or through manual workflow dispatch.

The published Docker image is used by the Kubernetes Deployment.

## 14. Project Documentation

- `ARCHITECTURE.md`: System architecture and data flow.
- `MODEL_SELECTION.md`: Model comparison and selection results.
- `RUNBOOK.md`: Deployment, monitoring, troubleshooting, and rollback instructions.
- `COST.md`: Infrastructure cost estimation.

## 15. Limitations

The selected model has limited predictive power, with an R2 score of 0.1703.

Further improvements may include additional feature engineering, hyperparameter tuning, and using validation data for model selection with an independent test set for final evaluation.
