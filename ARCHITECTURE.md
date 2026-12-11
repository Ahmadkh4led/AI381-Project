# System Architecture

This diagram illustrates the architecture of the AI381 Production-Grade ML Service, including model training, experiment tracking, model promotion, API serving, CI/CD, GitOps, Kubernetes deployment, reliability, and security.

```mermaid
flowchart TD
    subgraph ML["Machine Learning Pipeline"]
        A[Student Performance Dataset] --> B[Training Pipeline]
        B --> C[Model Evaluation]
        C --> D[MLflow Tracking]
        D --> E[Model Promotion Gate]
        E --> F[Champion Model]
    end

    subgraph APP["Application Layer"]
        G[FastAPI Service] --> H[Input Validation]
        H --> I[Champion Model]
        I --> J[Prediction Response]
        G --> K["/health Endpoint"]
    end

    F --> L[models/model.joblib]
    L --> G

    subgraph DEVOPS["DevOps and CI/CD"]
        M[GitHub Repository] --> N[GitHub Actions]
        N --> O[CI Tests]
        N --> P[Trivy Security Scan]
        N --> Q[Publish Workflow]
        Q --> R[Docker Build]
        R --> S[GHCR]
    end

    subgraph GITOPS["GitOps"]
        V[Kubernetes Manifests]
        W[Argo CD]
        V --> W
        W --> X[Automatic Sync and Self-Healing]
    end

    M --> V

    subgraph K8S["Kubernetes / Minikube"]
        T[Kubernetes Deployment]
        Y[Kubernetes Service]
        Z[Application Pod]
        AA[Health Probes]
        AB[Rolling Update Strategy]
        AC[Container Security]
        AD[Automatic Pod Recovery]

        T --> Z
        Y --> Z
        AA --> Z
        AB --> T
        AC --> Z
        AD --> T
    end

    S -->|Container Image| T
    X -->|Synchronize Desired State| T
    X --> Y

    Z --> G
    U[User / Client] --> Y
    J --> U

    K -.-> AA
```

## Architecture Overview

- **Dataset and Training:** The Student Performance Dataset is used to train and evaluate regression models.
- **MLflow:** Tracks experiments, model parameters, metrics, and model artifacts.
- **Model Promotion Gate:** Selects and promotes the best-performing model based on the configured MAE improvement threshold.
- **Champion Model:** The promoted model is saved as `models/model.joblib` and loaded by the FastAPI application.
- **FastAPI:** Provides `/health` and `/predict` endpoints and validates incoming prediction requests.
- **Docker:** Packages the FastAPI application and the trained model into a container image.
- **GitHub Actions:** Runs automated tests, performs security scanning with Trivy, and builds and publishes the Docker image.
- **GHCR:** Stores the published Docker image.
- **Kubernetes / Minikube:** Deploys the application using the image published to GHCR.
- **Kubernetes Service:** Provides a stable access point for the application pods.
- **Argo CD:** Synchronizes Kubernetes manifests from the main branch of the GitHub repository.
- **GitOps:** Uses Git as the source of truth for deployment configuration, with automatic synchronization and self-healing enabled.
- **Health Probes:** Startup, liveness, and readiness probes monitor application health and readiness.
- **Rolling Update Strategy:** Allows a new pod to become ready before removing the old pod, reducing the risk of service interruption.
- **Container Security:** Disables privilege escalation, drops additional Linux capabilities, uses the RuntimeDefault seccomp profile, and disables automatic service account token mounting.
- **Automatic Pod Recovery:** Kubernetes automatically creates a replacement pod when an application pod is deleted.

## Prediction Request Flow

1. The user sends a prediction request through the Kubernetes Service.
2. The service forwards the request to a ready application pod.
3. FastAPI validates the input data.
4. The trained champion model generates the predicted final grade.
5. FastAPI returns the prediction response to the user.

## GitOps Deployment Flow

1. Kubernetes configuration changes are committed to GitHub.
2. Argo CD monitors the Kubernetes manifests on the main branch.
3. Argo CD synchronizes the desired configuration with the Kubernetes cluster.
4. Kubernetes performs the deployment update using the configured rolling update strategy.
5. Health probes verify application startup, health, and readiness.
6. The Kubernetes Service routes requests to ready application pods.

Publishing a new container image under the same latest tag does not automatically guarantee a new Kubernetes rollout.

## Reliability and Deployment Validation

The following deployment capabilities were successfully tested:

- Kubernetes deployment and service availability.
- Health probes.
- Rolling update completion.
- Container privilege escalation and Linux capability restrictions.
- Automatic pod replacement after deletion.
- Argo CD synchronization with the main branch.
- Health endpoint availability.
- Prediction endpoint execution with HTTP 200.

Argo CD reported Synced and Healthy status.

The final prediction test returned a predicted grade of 8.49 out of 20.

With a single application replica, temporary service interruption remains possible during unexpected pod failures.

Detailed deployment instructions, validation results, and troubleshooting notes are available in `RUNBOOK.md`.
