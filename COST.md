
# Cost Analysis - Student Performance Prediction

## 1. Overview

This document provides an estimated cost analysis for developing, testing, and deploying the Student Performance Prediction system.

The project is designed as an academic project using open-source tools and local development resources.

## 2. Tools and Cost Estimation

| Tool / Resource | Purpose | Estimated Cost |
|---|---|---:|
| Python | Application development | Free |
| FastAPI | API development | Free |
| Scikit-learn | Machine learning model | Free |
| MLflow | Experiment tracking | Free |
| Docker | Containerization | Free for eligible use |
| Kubernetes | Application orchestration | Free |
| Minikube | Local Kubernetes cluster | Free |
| GitHub | Source code management | Free plan available |
| GitHub Actions | CI/CD automation | Depends on plan and usage |
| GitHub Container Registry | Docker image storage | Depends on plan and usage |

## 3. Infrastructure Requirements

The project can run locally using the following suggested resources:

| Resource | Suggested Allocation |
|---|---:|
| CPU | 2 cores |
| RAM | 4 GB |
| Storage | 10 GB |
| Kubernetes Replicas | 1 |

These are planning estimates, not measured resource consumption.

## 4. Cost Optimization

The following practices help minimize costs:

- Use Minikube for local Kubernetes deployment.
- Use open-source machine learning libraries.
- Avoid unnecessary cloud infrastructure.
- Use a single application replica for the academic demonstration.
- Monitor GitHub Actions usage and container registry limits.

## 5. Total Estimated Cost

For local development and demonstration, the expected additional infrastructure cost is approximately **$0**, assuming existing hardware and eligible free software plans are used.

GitHub Actions and GitHub Container Registry usage may be subject to account-specific limits or charges.

## 6. Conclusion

The project uses open-source technologies and local infrastructure to keep development and deployment costs low.

No paid cloud infrastructure is required for the planned local Minikube demonstration.
