# Monitoring Plan — SupportGenie

> *Completed example covering [monitoring & observability](../../docs/07-monitoring-observability.md).
> This is where the [Harness & Loop Engineering](../../docs/patterns/harness-and-loop-engineering.md)
> outer loop and data flywheel actually run.*

| Field | Value |
| --- | --- |
| Owner | SRE + ML Eng |
| Dashboards | Health · Quality · Cost · Drift |
| Last updated | 2026-03-12 |

## What we watch

### 1. Operational health
| Signal | SLO |
| --- | --- |
| p95 / p99 latency | < 2.0s / < 3.5s |
| Error rate | < 1% |
| Availability | 99.9% |
| Dependency health | LLM, pgvector, reranker, embeddings |

### 2. Cost
- **Tokens and $ per request**, broken down by retrieval vs. generation vs. rerank.
- Budget alert at 1.5× baseline hourly cost; a retry loop or prompt-size regression pages.
- Semantic cache hit-rate tracked (target ≥ 30% on common questions).

### 3. Output quality (online eval loop)
- **Sampled online eval:** 3% of traffic scored nightly by the same grounding judge as the
  [harness](../../docs/patterns/harness-and-loop-engineering.md) → online groundedness, relevance.
- **User feedback:** thumbs up/down, "open citation" clicks, handoff acceptance, abandonment.
- **Handoff rate** and **refusal rate** as leading indicators of retrieval/model regressions.

### 4. Drift
- **Input drift:** distribution of question topics/lengths vs. the reference set; new-topic
  detection (e.g., a product launch shifts the mix overnight).
- **Performance drift:** weekly online groundedness vs. the offline baseline; alert on decay.
- **Index freshness:** age of retrieved chunks; alert when answers rely on stale content.

## SLOs & alerting
| Signal | SLO | Alert | Action |
| --- | --- | --- | --- |
| Online groundedness | ≥ 0.85 | < 0.80 | Page; check recent deploy + index |
| p95 latency | < 2.0s | > 2.5s/5m | Investigate endpoint/rerank |
| Cost/hour | ≤ $9 | > 1.5× | Inspect tokens by version |
| Handoff rate | ~12% | > 25% | Retrieval/model regression check |
| Thumbs-down rate | < 15% | > 25% | Triage failures urgently |

## Closing the loop (data flywheel)

```mermaid
flowchart LR
    P[Prod traffic] --> S[Sample + log<br/>w/ version + request_id]
    S --> E[Nightly online eval +<br/>user feedback]
    E --> T[Weekly triage<br/>owner reviews failures]
    T --> C[Curate into<br/>frozen test set]
    C --> F[Fix: re-chunk / reindex /<br/>prompt / rerank]
    F --> G[Harness proves<br/>fix + no regression]
    G --> D[Ship]
    D --> P
```

- **Every thumbs-down and handoff is sampled** into a triage queue.
- A weekly 30-minute triage adds real failures to the **frozen test set** so the system can
  never silently regress on them again.
- Traceability: each logged answer carries `model_version`, `prompt_version`, `index_version`,
  and `request_id`, so any incident reproduces exactly.

## Maturity
SupportGenie targets **Level 4 (flywheel)** on the
[maturity model](../../docs/patterns/harness-and-loop-engineering.md#maturity-model): online
eval + automated failure curation feeding a tight inner loop. At launch it is Level 3; the
weekly triage cadence moves it to Level 4 within the first quarter.
