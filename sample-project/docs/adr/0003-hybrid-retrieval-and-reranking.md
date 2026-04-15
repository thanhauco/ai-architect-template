# ADR 0003 — Hybrid retrieval + cross-encoder reranking

> *Completed example of the [ADR template](../../../templates/02-architecture-decision-record.md).*

| Field | Value |
| --- | --- |
| Status | Accepted |
| Date | 2026-02-26 |
| Deciders | Sam Okafor (ML Eng), Priya Nair (AI Product) |

## Context
Pure vector retrieval ([E01](../04-experiments.md)) reached recall@5 **0.81** but missed queries
with **exact terms** — error codes, SKUs, CLI flags — where lexical match matters. Retrieval
quality is the ceiling on a [RAG](0001-adopt-rag-over-fine-tuning.md) system's groundedness, and
we must hit recall@5 ≥ 0.90 and groundedness ≥ 0.85.

## Decision
> We will use **hybrid retrieval** (BM25 + vector, fused) to fetch 20 candidates, then a
> **cross-encoder reranker** to select the top 5 for the generation context.

## Options considered
| Option | recall@5 | Cons |
| --- | --- | --- |
| Vector only | 0.81 | Misses exact-term queries (codes, SKUs) |
| Hybrid (BM25 + vector) | 0.88 | Candidate ordering still imprecise |
| **Hybrid + cross-encoder rerank** ✅ | **0.91** | +~0.2s latency, small extra cost |

## Rationale
Hybrid fixed the exact-term misses ([E04](../04-experiments.md): 0.81 → 0.88). Adding a
cross-encoder reranker over 20 candidates lifted recall@5 to **0.91** and groundedness to **0.85+**
([E05](../04-experiments.md)) — clearing the bar. The added latency (1.5s → 1.7s) stays within the
2.0s budget, and reranking only 20 candidates keeps cost negligible. See
[RAG architecture](../../../docs/architecture/rag.md) and
[cost & latency](../../../docs/patterns/cost-and-latency.md).

## Consequences
- **Positive:** meets recall and groundedness bars; robust on both natural-language and
  exact-term queries; precise context improves answer quality and lowers tokens.
- **Negative / trade-offs:** an extra component (reranker) to operate and monitor; ~0.2s added
  latency; reranker is a new dependency with its own fallback (skip rerank → top-5 by hybrid score).
- **Follow-ups:** tune fusion weight α and candidate count; add reranker health checks to the
  [runbook](../06-deployment-runbook.md).

## Revisit when
A better single-stage retriever removes the need for reranking, or latency budget tightens enough
that the reranker's 0.2s is no longer affordable.
