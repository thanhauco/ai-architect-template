# ADR 0002 — Use pgvector (Postgres) as the vector store

> *Completed example of the [ADR template](../../../templates/02-architecture-decision-record.md).*

| Field | Value |
| --- | --- |
| Status | Accepted |
| Date | 2026-02-22 |
| Deciders | Platform Eng, Sam Okafor (ML Eng) |

## Context
[RAG](0001-adopt-rag-over-fine-tuning.md) needs a store for ~85k chunk embeddings (1536-d) plus
keyword (BM25) search and rich metadata filtering (source_type, locale, freshness). We already
operate Postgres in production with backups, HA, and regional replicas for data residency.
Corpus size is modest and grows slowly. We need **hybrid** search (vector + keyword) and strong
operational maturity over maximum vector scale.

## Decision
> We will use **Postgres with the `pgvector` extension** as the vector store, alongside
> Postgres full-text (BM25-style) search for the keyword half of hybrid retrieval.

## Options considered
| Option | Pros | Cons |
| --- | --- | --- |
| **pgvector (Postgres)** ✅ | Reuse existing ops/HA/residency; vectors + keyword + metadata in one store; transactional updates; no new vendor | Not the fastest at very large scale (>10M vectors) |
| Dedicated vector DB | Best ANN performance at huge scale; built-in hybrid | New system to operate/secure; another data-residency story; overkill at our size |
| In-memory index (FAISS) | Fast, simple | No persistence/HA/metadata filtering; awkward updates |

## Rationale
At ~85k chunks (design for 5× = ~425k), pgvector's performance is more than adequate, and
**operational simplicity dominates**: we get HA, backups, regional replicas (residency),
metadata filtering, and transactional re-indexing for free by reusing Postgres. Keeping vectors
and keyword search in one store makes [hybrid retrieval](0003-hybrid-retrieval-and-reranking.md)
straightforward. "Boring infrastructure, interesting models."

## Consequences
- **Positive:** no new infrastructure to secure/operate; residency and HA inherited; simple
  hybrid + metadata filtering; cheap.
- **Negative / trade-offs:** if the corpus grows beyond a few million vectors or latency
  tightens, we may need a dedicated ANN store; we accept that future migration risk now.
- **Follow-ups:** tune the HNSW/IVF index parameters; monitor retrieval latency as corpus grows.

## Revisit when
Vector count approaches several million, retrieval p95 exceeds budget, or we need advanced ANN
features pgvector lacks.
