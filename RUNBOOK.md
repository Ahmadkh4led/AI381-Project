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

Start Minikube using Docker:

```bash
minikube start --driver=docker
```

The Kubernetes Deployment uses the Docker image published to GitHub Container Registry (GHCR):

```text
ghcr.io/ahmadkh4led/ai381-project:latest
```

The deployment configuration uses `imagePullPolicy: Always` to pull the image from GHCR.

Apply the Kubernetes manifests:

```bash
kubectl apply -f k8s/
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

Access the Kubernetes service using port forwarding:

```bash
kubectl port-forward service/student-performance-service 8002:8000
```

Keep the port-forward terminal running.

In another terminal, check the health endpoint:

```bash
curl http://localhost:8002/health
```

Expected response:

```json
{"status":"ok"}
```

Open the interactive API documentation:

```text
http://localhost:8002/docs
```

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

Stop the port-forward process using `Ctrl+C` in its terminal.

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