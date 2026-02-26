# Deployment Runbook — `<Service Name>`

> *The output of [deployment & MLOps](../docs/06-deployment-mlops.md). The operational source of
> truth: how to release, roll back, and respond to incidents. Rehearse it before you need it.*

| Field | Value |
| --- | --- |
| Service | `<name>` |
| Environments | `<dev / staging / prod>` |
| On-call / owner | `<rotation/contact>` |
| Last rehearsed | `<YYYY-MM-DD>` |

## 1. Architecture & dependencies
*What runs where, and what it depends on (model endpoint, vector store, APIs). Link the
[Solution Design](03-solution-design-doc.md).*

| Dependency | Purpose | Health check | If it's down |
| --- | --- | --- | --- |
| `<model endpoint>` | `<...>` | `<...>` | `<fallback>` |
| `<vector store>` | `<...>` | `<...>` | `<fallback>` |

## 2. Release procedure
*Prefer automation; this documents what the pipeline does and any manual gates.*

1. Merge to `<branch>` → CI runs tests **and the [evaluation harness](../docs/patterns/harness-and-loop-engineering.md) gate**.
2. Build artifact `<image:tag>`.
3. Deploy to **staging** → run smoke + integration tests.
4. **Canary** `<X%>` of prod traffic → watch `<metrics>` for `<duration>`.
5. Progressive rollout to 100% if healthy.

**Pre-release checklist**
- [ ] Evaluation gate passed (meets the bar, no segment regression)
- [ ] [Model Card](06-model-card.md) updated
- [ ] Config/secrets present in target env (no secrets in code)
- [ ] Rollback verified available

## 3. Rollback procedure
*Must be one fast, tested action.*

```bash
# Example
<deploy previous known-good version: image/tag or "promote previous">
```
- Trigger to roll back: `<error rate > X / quality drop / latency breach>`
- Expected time to roll back: `<minutes>`

## 4. Configuration & secrets
- Config source: `<app config / env>`
- Secrets: `<vault / managed identity — never in code>`
- Model & prompt versions: `<how pinned and traced per request>`

## 5. Monitoring & alerts
*Link dashboards. See [monitoring](../docs/07-monitoring-observability.md).*

| Signal | SLO | Alert threshold | Action |
| --- | --- | --- | --- |
| p95 latency | `<2s>` | `<>2.5s 5m>` | `<...>` |
| Error rate | `<<1%>` | `<>2%>` | `<...>` |
| Cost / hour | `<$X>` | `<spike>` | `<...>` |
| Online quality | `<≥ bar>` | `<drop>` | `<...>` |

## 6. Incident response
| Symptom | Likely cause | First action |
| --- | --- | --- |
| `<latency spike>` | `<model endpoint / retries>` | `<...>` |
| `<quality drop>` | `<index stale / model change>` | `<...>` |
| `<cost spike>` | `<retry loop / prompt bloat>` | `<...>` |

- Escalation: `<who, when>`
- Comms: `<status page / channel>`

---
*Example: [SupportGenie Deployment Runbook](../sample-project/docs/06-deployment-runbook.md).*
