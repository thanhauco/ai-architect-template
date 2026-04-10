# Model Card — SupportGenie RAG @ 1.4.0

> *Completed example of the [Model Card template](../../templates/06-model-card.md).*

| Field | Value |
| --- | --- |
| Model name / version | supportgenie-rag@1.4.0 |
| Type | RAG pipeline (hybrid retrieval + rerank + hosted LLM generation) |
| Owner | AI Platform team |
| Date | 2026-03-06 |
| Status | Production (canary) |

## 1. Intended use
- **Primary use case:** answer ACME Cloud product/billing/technical questions grounded in the
  documentation + KB, with citations, for customers (help center) and agents (console).
- **Intended users:** ACME Cloud customers and support agents (English).
- **Out-of-scope / prohibited:** taking account actions (refunds, restarts), answering
  questions requiring customer PII, legal/financial advice, non-English (for now).

## 2. How it works
Hybrid retrieval (BM25 + vector) over the KB → cross-encoder rerank (20→5) → token-budgeted
context → LLM generates an answer constrained to the context with `[doc:ID]` citations → a
grounding guardrail gates the response (refuse/handoff on low confidence). See
[Solution Design](02-solution-design.md).

## 3. Build data
- **Corpus:** kb-2026.03 — 12,400 docs / 84,900 chunks. See [Data Design](03-data-design.md).
- **Embeddings:** `text-embedding-3-large`.
- **Generator:** hosted GPT-4o-class (no fine-tuning — see [ADR-0001](adr/0001-adopt-rag-over-fine-tuning.md)).

## 4. Evaluation
| Metric | Overall | Billing | Incidents (new) | Bar |
| --- | --- | --- | --- | --- |
| Groundedness | 0.88 | 0.90 | 0.81 | ≥ 0.85 |
| recall@5 | 0.91 | 0.93 | 0.85 | ≥ 0.90 |
| Citation accuracy | 0.95 | 0.96 | 0.90 | ≥ 0.90 |

- **Cost / latency:** $0.012 / query, p95 1.8s. Full report: [Evaluation Report](05-evaluation-report.md).

## 5. Limitations
- New-feature questions underperform until docs are published (corpus freshness).
- Multi-hop questions needing 2+ documents are weaker.
- English only; no account-specific or PII-dependent answers.

## 6. Ethical considerations & risks
- Hallucination mitigated by grounding + citations + refusal; residual risk accepted with
  monitoring. Prompt-injection and PII handling addressed. See
  [Risk Assessment](risk-assessment.md) and [Responsible AI](08-responsible-ai.md).

## 7. Maintenance
- **Refresh trigger:** index updates on doc publish (webhook) + nightly; model re-eval on any
  generator/embedding version change.
- **Monitoring:** online groundedness, handoff rate, cost, drift — see [Monitoring](07-monitoring.md).
- **Contact:** #supportgenie-oncall.
