# System Architecture

This diagram illustrates the architecture of the AI381 Production-Grade ML Service, including model training, experiment tracking, model promotion, API serving, and deployment.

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
        G --> K[/health Endpoint/]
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

    S --> T[Kubernetes / Minikube]
    T --> G

    U[User / Client] --> G
    J --> U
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