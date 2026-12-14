
# SpendSentry AI - Initial Architecture

## Phase 1: Data Foundation

```mermaid
flowchart TD
    A[Sample Billing CSV] --> C[Standard Billing Format]
    B[Resource Inventory CSV] --> D[Resource Inventory Format]

    C --> E[Data Dictionary]
    D --> E

    E --> F[Documented Data Foundation]
    F --> G[Product Requirements]
```

## Planned Application Architecture

```mermaid
flowchart TD
    A[User] --> B[Frontend Dashboard]

    B --> C[FastAPI Backend]

    C --> D[File Upload Module]

    D --> E[Data Validation]

    E --> F[Data Normalisation]

    F --> G[Billing Data Storage]

    G --> H[Cost Analysis Engine]

    G --> I[Anomaly Detection Engine]

    G --> J[Optimisation Engine]

    H --> K[Insights and Dashboard]
    I --> K
    J --> K

    K --> L[Future AI Assistant]
```

## Architecture Notes

Phase 1 only establishes the data formats,
sample datasets, documentation and initial design.

The backend, database, analysis engine and AI
assistant will be implemented in later phases.
```
