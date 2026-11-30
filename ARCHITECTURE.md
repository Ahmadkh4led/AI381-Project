
# System Architecture

This diagram illustrates the planned architecture of the AI381 Production-Grade ML Service.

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
    I --> D

    J[Docker Image] --> B
    K[GitHub Actions CI/CD] --> J
    K --> L[Kubernetes / Minikube]
    L --> B
```
