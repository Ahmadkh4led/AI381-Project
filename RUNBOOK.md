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

For manual deployment before enabling GitOps, apply the Kubernetes manifests:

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

For manual deployments without active GitOps reconciliation, rollback to the previous version:

```bash
kubectl rollout undo deployment/student-performance-api
```

Verify the rollback:

```bash
kubectl rollout status deployment/student-performance-api
```

When GitOps is active, revert the relevant configuration change in Git instead, allowing Argo CD to synchronize the desired state.

## 9. Cleanup

Stop the port-forward process using `Ctrl+C` in its terminal.

If GitOps is active, disable automated synchronization and self-healing before manually deleting application resources.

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

## 10. Kubernetes Reliability and Security

### Health Probes

The deployment includes three HTTP health probes using the `/health` endpoint:

- Startup probe: allows the application sufficient time to initialize.
- Liveness probe: restarts an unhealthy container.
- Readiness probe: prevents traffic from reaching an unready container.

The startup probe allows approximately 150 seconds for application initialization before startup failure is declared.

### Rolling Update Strategy

The deployment uses the RollingUpdate strategy with:

- maxSurge: 1
- maxUnavailable: 0

This configuration allows a new pod to start before the old pod is removed, provided sufficient resources are available.

It reduces the risk of service interruption during deployment updates.

### Security Configuration

The deployment includes the following security controls:

- Disabled privilege escalation.
- Removal of all additional Linux capabilities.
- RuntimeDefault seccomp profile.
- Disabled automatic service account token mounting.

These settings reduce unnecessary container privileges and improve deployment security.

### Resource Management

The deployment defines CPU and memory requests and limits:

- CPU request: 100m
- CPU limit: 500m
- Memory request: 128Mi
- Memory limit: 512Mi

These settings help Kubernetes schedule workloads and control resource consumption.

## 11. GitOps with Argo CD

Argo CD manages the Kubernetes manifests stored in GitHub.

Install Argo CD:

```bash
kubectl create namespace argocd
```

```bash
kubectl apply --server-side --force-conflicts -n argocd -f https://raw.githubusercontent.com/argoproj/argo-cd/stable/manifests/install.yaml
```

Check Argo CD readiness:

```bash
kubectl get pods -n argocd
```

After merging the GitOps configuration into main, register the application:

```bash
kubectl apply -f gitops/application.yaml
```

Verify synchronization:

```bash
kubectl get applications -n argocd
```

Expected status:

- Sync Status: Synced
- Health Status: Healthy

Automatic synchronization and self-healing are enabled.

Automatic pruning is disabled to prevent unintended resource deletion.

When GitOps is active, deployment configuration changes should be committed to GitHub rather than applied manually.

Argo CD was successfully tested using the sally-devops branch before integration into main.

After merging the changes, the Argo CD application was configured to track the main branch. Synchronization was successfully verified with Synced and Healthy status.

The current configuration synchronizes Kubernetes manifests. Publishing a new image under the same latest tag does not automatically guarantee a new rollout.

## 12. Automatic Recovery Test

List the running application pods:

```bash
kubectl get pods
```

In a local test environment, delete one application pod:

```bash
kubectl delete pod <pod-name>
```

Monitor automatic recovery:

```bash
kubectl get pods -w
```

The Kubernetes Deployment should automatically create a replacement pod.

During testing, the original pod was deleted and Kubernetes successfully created a new pod with:

- READY: 1/1
- STATUS: Running
- RESTARTS: 0

The health endpoint was checked after recovery.

With one replica, temporary service interruption is possible during pod recovery.

## 13. Validation Results

| Validation | Result |
|---|---|
| Kubernetes deployment and service | Passed |
| Health probes | Passed |
| Argo CD synchronization on sally-devops | Synced and Healthy |
| Argo CD synchronization on main | Synced and Healthy |
| Automatic pod recovery | Passed |
| Health endpoint after recovery | Passed |
| Rolling update configuration | Verified |
| Rolling update execution | Successfully completed |
| Container security settings | Verified on running pod |
| Final health endpoint test | Passed |
| Final prediction endpoint test | HTTP 200 - predicted grade: 8.49 |

During the rolling update test, the old pod remained ready while Kubernetes created a new pod.

After connectivity was restored, the deployment successfully completed its rollout, and the new pod reached 1/1 Running.

The running pod confirmed that privilege escalation was disabled and all additional Linux capabilities were dropped.

The Argo CD application was successfully configured to track the main branch and reported Synced and Healthy status.

Both API endpoints were successfully tested through the Kubernetes service on port 8002.

### Final Prediction Test

The following input was submitted through the FastAPI interactive documentation:

```json
{
  "studytime": 1,
  "failures": 3,
  "absences": 0,
  "Medu": 4,
  "Fedu": 4,
  "traveltime": 1,
  "goout": 1,
  "health": 1,
  "freetime": 1
}
```

HTTP response status:

```text
200 OK
```

Response body:

```json
{
  "predicted_grade": 8.49
}
```

This confirms that the deployed API successfully processed a prediction request after the Kubernetes reliability and security updates.

Final validation was completed on December 11, 2026.

The pod recorded two container restarts. Their cause and the root cause of the intermittent Kubernetes connection timeouts remain unconfirmed.

## 14. Troubleshooting Notes

### Slow Application Startup

The application initially experienced a container restart during startup.

A startup probe was added to allow more initialization time before liveness checks begin.

### Argo CD Installation Error

During installation, Kubernetes reported that the CustomResourceDefinition annotations exceeded the permitted size.

The issue was resolved using server-side apply.

### Kubernetes Connection Timeout

During local testing, Kubernetes occasionally returned:

```text
TLS handshake timeout
```

Restarting Docker Desktop and starting Minikube restored connectivity:

```bash
minikube start --driver=docker
```

The connection issue later recurred. Its root cause has not been confirmed.

During final validation, Minikube was running, the Kubernetes node was Ready, and the API server was accessible.

Do not delete the Minikube cluster as the first troubleshooting step.

### Deployment Verification

After restoring connectivity, verify the deployment:

```bash
kubectl rollout status deployment/student-performance-api --timeout=240s
```

Check the running pods:

```bash
kubectl get pods
```

Verify Argo CD synchronization:

```bash
kubectl get applications -n argocd
```

Verify the GitOps target branch:

```bash
kubectl get application student-performance -n argocd -o jsonpath='{.spec.source.targetRevision}'
```

Expected result:

```text
main
```

Check the applied security configuration:

```bash
kubectl get deployment student-performance-api -o yaml
```

Inspect the running application pod:

```bash
kubectl get pods -l app=student-performance-api -o yaml
```

Finally, verify the health and prediction endpoints through the Kubernetes service.
