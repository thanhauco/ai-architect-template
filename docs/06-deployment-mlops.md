# 06 · Deployment & MLOps

> **Purpose:** Package, serve, and release the system reliably and repeatably — with
> automation, safe rollouts, and the ability to undo a bad change quickly.

A model that only runs in a notebook has zero business value. This stage turns it into a
dependable service.

## Why it matters

- Deployment is where AI meets reliability engineering. Users feel outages and latency.
- Manual deployments are slow and error-prone; automation makes releases boring (good).
- Without rollback, one bad model version becomes an incident instead of a non-event.

## Serving patterns

| Pattern | When to use | Notes |
| --- | --- | --- |
| **Online / real-time API** | Interactive apps, assistants | Latency-critical; autoscale; cache |
| **Batch / offline** | Scoring large datasets on a schedule | Throughput over latency |
| **Streaming** | Event-driven scoring | Integrates with queues/event hubs |
| **Edge / on-device** | Privacy, offline, ultra-low latency | Constrained resources; quantize |

## Reference deployment shape

```mermaid
flowchart LR
    Client --> GW[API Gateway
    auth, rate limit]
    GW --> SVC[Inference service
    container/serverless]
    SVC --> CACHE[(Cache)]
    SVC --> MODEL[Model / LLM
    endpoint]
    SVC --> STORE[(Vector store /
    feature store)]
    SVC --> OBS[Telemetry
    logs, metrics, traces]
```

## Key activities

### 1. Package the system
- Containerize the service and pin every dependency and model version.
- Externalize configuration and secrets (no credentials in images or code).
- Produce an immutable, versioned artifact per release.

### 2. Define infrastructure as code (IaC)
Describe compute, networking, scaling, and dependencies in code (Bicep, Terraform, etc.) so
environments are reproducible and reviewable. No click-ops in production.

### 3. Build a CI/CD pipeline
A typical AI release pipeline:

```mermaid
flowchart LR
    A[Commit] --> B[Lint + unit tests]
    B --> C[Build container]
    C --> D[Run evaluation suite]
    D -->|passes bar| E[Deploy to staging]
    E --> F[Smoke + integration tests]
    F --> G[Canary / progressive rollout]
    G --> H[Full rollout]
    D -->|fails bar| X[Block release]
```

> **Key idea:** the [evaluation suite](05-evaluation.md) is a **release gate**. A model that
> regresses below the bar should fail the build like any other test.

### 4. Choose a safe rollout strategy
- **Canary:** route a small % of traffic to the new version; watch metrics; expand.
- **Blue/green:** stand up the new version alongside the old; switch traffic; keep old warm.
- **Shadow:** send real traffic to the new version without serving its responses; compare.

### 5. Plan rollback
Every release must be reversible. Keep the previous version deployable and document the exact
rollback steps in a [Deployment Runbook](../templates/08-deployment-runbook.md).

### 6. Manage models and prompts as versioned assets
- Register models/prompts with versions and stage tags (staging, production).
- Tie each production response back to the exact model+prompt+config that produced it.

## What "good" looks like

- [ ] The service is containerized with pinned dependencies and externalized config/secrets.
- [ ] Infrastructure is defined as code and peer-reviewed.
- [ ] CI/CD runs tests **and the evaluation suite** as a gate.
- [ ] Rollout is progressive (canary/blue-green) with automated health checks.
- [ ] Rollback is one documented, tested action.
- [ ] Models and prompts are versioned and traceable from any response.
- [ ] A [Deployment Runbook](../templates/08-deployment-runbook.md) exists and has been rehearsed.

## Anti-patterns

| Anti-pattern | Why it hurts | Instead |
| --- | --- | --- |
| Manual deploys | Slow, inconsistent, risky | Automate with CI/CD |
| Secrets in code/images | Security breach waiting | Secret manager + managed identity |
| Big-bang releases | Blast radius = everyone | Canary / progressive rollout |
| No rollback plan | Incidents instead of non-events | Keep previous version ready |
| Skipping eval in CI | Quality regressions ship silently | Gate releases on evaluation |
| Click-ops infra | Unreproducible environments | Infrastructure as code |

## Artifacts

- **[Deployment Runbook](../templates/08-deployment-runbook.md)** — release, rollback, and on-call steps.
- CI/CD pipeline definition and IaC (code).

See a completed example: [SupportGenie Deployment Runbook](../sample-project/docs/06-deployment-runbook.md).

---

Previous: **[← 05 · Evaluation](05-evaluation.md)** · Next: **[07 · Monitoring & Observability →](07-monitoring-observability.md)**
