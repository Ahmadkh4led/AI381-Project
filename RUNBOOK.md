
# Runbook - Student Performance Prediction

## 1. Project Overview

This runbook explains how to build, deploy, monitor, and troubleshoot the Student Performance Prediction API.

The application uses FastAPI to serve a machine learning model that predicts students' final grades (G3) on a scale of 0 to 20.

## 2. Prerequisites

Make sure the following tools are installed:

- Git
- Docker
- kubectl
- Minikube
- Python 3.14 (for local development)

## 3. Build the Docker Image

Build the Docker image from the project root directory:

```bash
docker build -t student-performance-api:latest .
```

Verify that the image was created:

```bash
docker images
```

## 4. Run the Application Locally

Start the application:

```bash
docker run -d -p 8000:8000 --name student-api student-performance-api:latest
```

Check the health endpoint:

```bash
curl http://localhost:8000/health
```

Expected response:

```json
{"status":"ok"}
```

Test the prediction endpoint:

```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "studytime": 2,
    "failures": 0,
    "absences": 4,
    "Medu": 3,
    "Fedu": 2,
    "traveltime": 1,
    "goout": 3,
    "health": 5,
    "freetime": 3
  }'
```

Expected response format:

```json
{"predicted_grade": 10.5}
```

The predicted grade may differ depending on the trained model.

Open the API documentation:

```text
http://localhost:8000/docs
```

## 5. Deploy to Minikube

Start Minikube:

```bash
minikube start
```

### Option A: Use a Locally Built Docker Image

Load the local image into Minikube:

```bash
minikube image load student-performance-api:latest
```

Make sure the image field in `k8s/deployment.yaml` matches:

```yaml
image: student-performance-api:latest
```

### Option B: Use a Published GHCR Image

Use the actual published image from GitHub Container Registry (GHCR).

Update the image field in `k8s/deployment.yaml` to the published image name and tag.

### Apply Kubernetes Manifests

Apply the deployment and service:

```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
```

Check the deployment:

```bash
kubectl get deployments
kubectl get pods
kubectl get services
```

Wait for the deployment to become ready:

```bash
kubectl rollout status deployment/student-performance-api
```

## 6. Access the API

Access the service using:

```bash
minikube service student-performance-service
```

Open the `/docs` endpoint to test the prediction API.

## 7. Monitoring and Troubleshooting

Check running pods:

```bash
kubectl get pods
```

View application logs:

```bash
kubectl logs deployment/student-performance-api
```

Describe the application pods:

```bash
kubectl describe pods -l app=student-performance-api
```

Check deployment status:

```bash
kubectl rollout status deployment/student-performance-api
```

If a pod is not running, check its events and logs to identify the problem.

## 8. Rollback

Check the deployment history:

```bash
kubectl rollout history deployment/student-performance-api
```

Rollback to the previous version:

```bash
kubectl rollout undo deployment/student-performance-api
```

Verify the rollback:

```bash
kubectl rollout status deployment/student-performance-api
```

## 9. Cleanup

Delete the Kubernetes resources:

```bash
kubectl delete -f k8s/
```

Stop Minikube:

```bash
minikube stop
```

Remove the local Docker container:

```bash
docker rm -f student-api
```
