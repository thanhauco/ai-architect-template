# 00 · The AI Project Lifecycle

A shared mental model for how an AI system moves from a vague idea to a reliable production
service — and keeps improving after launch.

## Why a lifecycle (and not just "train a model")

Most AI projects fail for non-modeling reasons: the wrong problem, untrustworthy data, no
way to measure quality, or no plan to operate the system. A lifecycle keeps the whole team
aligned on *what happens next* and *what "done" means* at each step.

```mermaid
flowchart TD
    A[1 · Problem Framing] --> B[2 · Data Engineering]
    B --> C[3 · Experimentation]
    C --> D[4 · Model Development]
    D --> E[5 · Evaluation]
    E -->|good enough| F[6 · Deployment / MLOps]
    E -->|not yet| C
    F --> G[7 · Monitoring & Observability]
    G -->|drift / new needs| A
    H[[8 · Responsible AI & Governance]]
    H -.spans.- A
    H -.spans.- C
    H -.spans.- E
    H -.spans.- G
```

## The stages

1. **[Problem Framing](01-problem-framing.md)** — Define the decision, the users, the
   success metrics, and the constraints. Decide *whether AI is even the right tool*.
2. **[Data Engineering](02-data-engineering.md)** — Source, understand, clean, and govern
   the data the system depends on. For GenAI, this includes the knowledge corpus.
3. **[Experimentation](03-experimentation.md)** — Cheaply test approaches to find one worth
   investing in. Optimize for *learning rate*, not polish.
4. **[Model Development](04-model-development.md)** — Build the chosen approach properly:
   pipelines, prompts, retrieval, training, and reproducibility.
5. **[Evaluation](05-evaluation.md)** — Measure quality against an offline test set and a
   clear bar. This is the gate to production.
6. **[Deployment & MLOps](06-deployment-mlops.md)** — Package, serve, and release the system
   safely with CI/CD, rollback, and infrastructure as code.
7. **[Monitoring & Observability](07-monitoring-observability.md)** — Watch quality, cost,
   latency, and drift in production. Close the feedback loop.
8. **[Responsible AI & Governance](08-responsible-ai-governance.md)** — Safety, fairness,
   privacy, security, and accountability across *every* stage.

## It is a loop, not a line

The arrows above show the happy path, but real projects iterate constantly:

- Evaluation that falls short sends you **back to experimentation**.
- Monitoring that detects drift or new user needs sends you **back to problem framing**.
- Governance review can **pause** any stage until risks are addressed.

> **Tip:** Treat the first pass through the lifecycle as a *thin slice* — the simplest
> version that touches every stage end to end. You learn more from one complete loop than
> from a perfect data pipeline with no path to production.

## Roles across the lifecycle

| Stage | Primary owner | Key collaborators |
| --- | --- | --- |
| Problem Framing | Product / Architect | Stakeholders, Eng lead |
| Data Engineering | Data / ML Engineer | Domain experts, Security |
| Experimentation | ML / AI Engineer | Architect |
| Model Development | ML / AI Engineer | Platform / DevOps |
| Evaluation | ML Engineer / QA | Domain experts, Risk |
| Deployment & MLOps | Platform / DevOps | ML Engineer |
| Monitoring | SRE / ML Engineer | Product |
| Responsible AI | Architect / Risk | Legal, Security, all |

## Artifacts produced

Each stage produces a durable document. Together they form the project's "paper trail":

| Stage | Artifact | Template |
| --- | --- | --- |
| Problem Framing | Project Charter | [01-project-charter](../templates/01-project-charter.md) |
| Cross-cutting | Architecture Decision Record | [02-architecture-decision-record](../templates/02-architecture-decision-record.md) |
| Model Development | Solution Design Doc | [03-solution-design-doc](../templates/03-solution-design-doc.md) |
| Data Engineering | Dataset Datasheet | [04-dataset-datasheet](../templates/04-dataset-datasheet.md) |
| Experimentation | Experiment Log | [05-experiment-log](../templates/05-experiment-log.md) |
| Model Development | Model Card | [06-model-card](../templates/06-model-card.md) |
| Evaluation | Evaluation Report | [07-evaluation-report](../templates/07-evaluation-report.md) |
| Deployment | Deployment Runbook | [08-deployment-runbook](../templates/08-deployment-runbook.md) |
| Governance | Risk Assessment | [09-risk-assessment](../templates/09-risk-assessment.md) |
| Governance | Responsible AI Checklist | [10-responsible-ai-checklist](../templates/10-responsible-ai-checklist.md) |

See it all come together in the [SupportGenie sample project](../sample-project/README.md).

---

Next: **[01 · Problem Framing →](01-problem-framing.md)**
