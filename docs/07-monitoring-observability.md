# 07 · Monitoring & Observability

> **Purpose:** Continuously verify the system still works in production — quality, cost,
> latency, and data drift — and close the loop back to earlier stages when it doesn't.

Models are not "set and forget." The world changes, inputs drift, and quality decays. The
job is to *know* before your users tell you.

## Why it matters

- Offline evaluation proves the system *was* good. Monitoring proves it *stays* good.
- AI systems fail silently: they keep returning confident answers that are quietly wrong.
- Production telemetry is the richest source of new test cases and the next iteration's backlog.

## The four things to watch

```mermaid
flowchart LR
    A[Operational health
    latency, errors, uptime, cost] 
    B[Input drift
    distribution shift, new patterns]
    C[Output quality
    online evals, groundedness, feedback]
    D[Model/data drift
    performance decay over time]
    A --- B --- C --- D
```

### 1. Operational health
Standard SRE signals, plus AI-specific cost:
- Latency (p50/p95/p99), error rate, throughput, availability.
- **Token usage and cost per request** — a runaway prompt or retry loop is a budget incident.
- Dependency health (vector store, model endpoint, downstream APIs).

### 2. Input (data) drift
- Track the distribution of incoming requests vs. the training/reference distribution.
- Watch for new topics, languages, lengths, or formats the system wasn't built for.
- Alert on sudden shifts (a new product launch can change every query overnight).

### 3. Output quality
- Run **online evaluations**: sample real traffic and score it (LLM-as-judge + human review).
- Capture **user feedback** signals: thumbs up/down, edits, escalations, abandonment.
- Track grounding/citation rates for RAG; refusal correctness for safety.

### 4. Model & concept drift
- Compare live performance against the offline baseline on a labeled sample.
- Watch for gradual decay (concept drift) and step changes (a dependency or data source changed).

## Closing the feedback loop

```mermaid
flowchart LR
    P[Production traffic] --> L[Logged + sampled]
    L --> E[Online eval + user feedback]
    E --> F[Failure cases]
    F --> T[Add to test set]
    T --> R[Retrain / re-prompt / fix retrieval]
    R --> D[Redeploy]
    D --> P
```

Every production failure is a gift: add it to the [evaluation](05-evaluation.md) test set so
the system can never regress on it again. This is the **data flywheel** at the heart of the
[Harness & Loop Engineering](patterns/harness-and-loop-engineering.md) pattern.

## Key activities

- Instrument the service with structured logs, metrics, and traces (capture model+prompt+
  config version and a request ID on every call).
- Define SLOs (e.g., p95 latency < 2s, groundedness > 0.85 on online sample) and alert on
  breaches.
- Build dashboards for health, cost, drift, and quality.
- Schedule online evaluations and periodic re-baselining.
- Set up a triage path: who gets paged, and what the [runbook](../templates/08-deployment-runbook.md)
  says to do.

## What "good" looks like

- [ ] Every request is traceable to the exact model/prompt/config version that served it.
- [ ] Dashboards cover health, cost, input drift, and output quality.
- [ ] SLOs are defined with alerting on breaches.
- [ ] Online evaluation runs on a sample of real traffic.
- [ ] User feedback is captured and routed into the backlog.
- [ ] Production failures are systematically added to the test set.
- [ ] Cost per request is monitored with budget alerts.

## Anti-patterns

| Anti-pattern | Why it hurts | Instead |
| --- | --- | --- |
| Only infra monitoring | Misses silent quality decay | Monitor output quality too |
| No cost monitoring | Surprise bills, runaway loops | Track tokens/cost with alerts |
| Ignoring drift | Model rots unnoticed | Monitor input + performance drift |
| Feedback collected, never used | Wasted signal | Route feedback into evaluation |
| No request-to-version traceability | Can't debug incidents | Log version + request ID everywhere |

## Artifacts

- Dashboards, alerts, and SLO definitions (code/config).
- Updates to the [Deployment Runbook](../templates/08-deployment-runbook.md) for incident response.

See a completed example: [SupportGenie Monitoring Plan](../sample-project/docs/07-monitoring.md).

---

Previous: **[← 06 · Deployment & MLOps](06-deployment-mlops.md)** · Next: **[08 · Responsible AI & Governance →](08-responsible-ai-governance.md)**
