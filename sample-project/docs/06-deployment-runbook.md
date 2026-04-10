# Deployment Runbook — SupportGenie

> *Completed example of the [Deployment Runbook template](../../templates/08-deployment-runbook.md),
> covering [deployment & MLOps](../../docs/06-deployment-mlops.md).*

| Field | Value |
| --- | --- |
| Service | supportgenie-api |
| Environments | dev / staging / prod (EU + US) |
| On-call / owner | #supportgenie-oncall · AI Platform team |
| Last rehearsed | 2026-03-05 (game day) |

## 1. Architecture & dependencies
Stateless FastAPI service (containerized, autoscaled) + pgvector index. See
[Solution Design](02-solution-design.md).

| Dependency | Purpose | Health check | If it's down |
| --- | --- | --- | --- |
| LLM endpoint | Generation | `/health` + canary prompt | Serve cached answer; else graceful error + handoff |
| pgvector (Postgres) | Retrieval | connection + sample query | Read replica failover; degrade to BM25-only |
| Reranker service | Precision | `/health` | Skip rerank (top-5 by hybrid score) |
| Embeddings endpoint | Query embedding | `/health` | BM25-only retrieval temporarily |

## 2. Release procedure
1. Merge to `main` → CI runs unit tests **and the [evaluation harness](../../docs/patterns/harness-and-loop-engineering.md) gate**
   (fails if groundedness < 0.85, recall@5 < 0.90, or any top-segment regresses > 2 pts).
2. Build immutable image `supportgenie-api:<gitsha>`.
3. Deploy to **staging** → smoke + integration tests + 25-case eval subset.
4. **Canary 5%** in prod (EU first) → watch groundedness sample, latency, error rate, cost for 60 min.
5. Progressive rollout 5% → 25% → 100% across EU then US if healthy.

**Pre-release checklist**
- [ ] Evaluation gate passed (bar met, no segment regression)
- [ ] [Model Card](model-card.md) updated with v1.4.0 metrics
- [ ] Prompt + model versions pinned and recorded
- [ ] Secrets present via managed identity (none in code/image)
- [ ] Previous image confirmed deployable for rollback

## 3. Rollback procedure
```bash
# Promote the previous known-good image (one action, ~3 min)
./deploy promote --service supportgenie-api --to-previous --regions eu,us
```
- **Trigger:** error rate > 2% (5 min) OR online groundedness < 0.80 OR p95 > 2.5s sustained.
- **Expected time to roll back:** < 5 minutes. Canary makes most rollbacks a non-event.

## 4. Configuration & secrets
- Config via app configuration service; per-region settings (residency).
- Secrets via **managed identity** to LLM/embeddings/DB — never in code or images.
- Each response records `model_version`, `prompt_version`, `index_version`, and a `request_id`.

## 5. Monitoring & alerts
Dashboards in the observability stack. See [Monitoring Plan](07-monitoring.md).

| Signal | SLO | Alert threshold | Action |
| --- | --- | --- | --- |
| p95 latency | < 2.0s | > 2.5s for 5m | Check LLM endpoint + rerank latency |
| Error rate | < 1% | > 2% for 5m | Consider rollback |
| Cost / hour | ≤ $9 | > 1.5× baseline | Check retries / prompt size / traffic |
| Online groundedness | ≥ 0.85 | < 0.80 | Page; inspect retrieval + recent deploy |
| Handoff rate | ~12% | > 25% | Possible index/model regression |

## 6. Incident response
| Symptom | Likely cause | First action |
| --- | --- | --- |
| Latency spike | LLM endpoint slow / retries | Check endpoint health; shed load; cache |
| Quality drop | Stale index / bad deploy | Compare to last deploy; roll back; reindex |
| Cost spike | Retry loop / prompt bloat | Inspect token usage by version; cap; roll back |
| Handoff surge | Retrieval regression | Check index freshness + reranker health |

- **Escalation:** on-call → AI Platform lead (15 min) → Support Ops (customer comms).
- **Comms:** status page + #support-status; templated customer message for degraded mode.
