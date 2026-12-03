\# System Architecture

This diagram illustrates the architecture of the AI381 Production-Grade ML Service.

```mermaid
flowchart TD
    A[User / Client] --> B[FastAPI Service]
    B --> C[Input Validation]
    C --> D[ML Model]
    D --> E[Prediction Response]
    E --> A

    B --> F[/health Endpoint/]

    G[Training Pipeline] --> H[MLflow Tracking]
    H --> I[Model Promotion Gate]
    I --> J[Champion Model]
    J --> D

    K[Docker Image] --> B
    L[GitHub Actions CI/CD] --> K
    L --> M[GHCR]
    M --> N[Kubernetes / Minikube]
    N --> B