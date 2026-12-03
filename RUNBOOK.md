
# Runbook - Student Performance Prediction

## 1. Project Overview

This runbook explains how to build, deploy, monitor, and troubleshoot the Student Performance Prediction API.

The application uses FastAPI to serve a machine learning model that predicts students' final grades (G3).

## 2. Prerequisites

Make sure the following tools are installed:

- Git
- Docker
- kubectl
- Minikube

## 3. Build the Docker Image

Build the Docker image from the project root directory:

```bash
docker build -t student-performance-api:latest .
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

Open the API documentation:

```text
http://localhost:8000/docs
```

## 5. Deploy to Minikube

Start Minikube:

```bash
minikube start
```

Make sure the Docker image is available to Minikube, or use the published GHCR image in the Kubernetes Deployment.

Apply the Kubernetes manifests:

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

View pod logs:

```bash
kubectl logs deployment/student-performance-api
```

Describe a pod:

```bash
kubectl describe pods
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
