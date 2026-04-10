# Solution Design — SupportGenie

> *Completed example of the [Solution Design template](../../templates/03-solution-design-doc.md).*

| Field | Value |
| --- | --- |
| Status | Approved |
| Author | Sam Okafor, ML Engineer |
| Reviewers | Priya Nair, Platform Eng, Security |
| Last updated | 2026-03-04 |
| Related | [Charter](01-project-charter.md) · [ADRs](adr) · [Model Card](model-card.md) |

## 1. Overview
SupportGenie is a [RAG](../../docs/architecture/rag.md) assistant. At query time it retrieves
relevant chunks from ACME's knowledge base using **hybrid search** (BM25 + vector), **reranks**
them with a cross-encoder, assembles a token-budgeted context, and asks an LLM to answer **using
only that context, with citations**. A grounding check gates the response; low-confidence cases
hand off to a human. See [ADR-0001](adr/0001-adopt-rag-over-fine-tuning.md) for why RAG over
fine-tuning.

## 2. Architecture

```mermaid
flowchart LR
    subgraph Online
      U[Customer / Agent] --> API[/ask API/]
      API --> Q[Query understanding<br/>+ injection check]
      Q --> HR[Hybrid retrieve<br/>BM25 + vector, 20 cand.]
      HR --> RR[Cross-encoder rerank → top 5]
      RR --> CTX[Context assembly<br/>token budget]
      CTX --> GEN[LLM generate + cite]
      GEN --> G[Grounding + safety guardrail]
      G -->|ok| R[Answer + citations]
      G -->|low conf| H[Human handoff]
      HR --> VS[(pgvector + BM25)]
    end
    subgraph Offline
      KB[(KB + docs)] --> ING[Ingestion pipeline<br/>parse→chunk→embed→index]
      ING --> VS
    end
    API --> OBS[Telemetry]
```

| Component | Responsibility | Tech | Notes |
| --- | --- | --- | --- |
| `/ask` API | Entry point, auth, rate limit, streaming | FastAPI | Stateless; horizontally scaled |
| Query understanding | Normalize, detect injection/out-of-scope | Rules + small classifier | Cheap first gate |
| Hybrid retrieval | Recall the right chunks | Postgres + `pgvector` + BM25 | [ADR-0002](adr/0002-vector-store-selection.md) |
| Reranker | Precision over candidates | Cross-encoder | [ADR-0003](adr/0003-hybrid-retrieval-and-reranking.md) |
| Context assembly | Fit best chunks in token budget | Custom | Dedup + order by relevance |
| Generation | Produce grounded answer | Hosted LLM (GPT-4o-class) | Temp 0.1; max 400 tokens |
| Guardrail | Verify grounding + safety | LLM-judge + rules | Refuse/handoff on fail |
| Ingestion | Build the index offline | Python batch job | Nightly + on-publish webhook |

## 3. Data flow
1. Request hits `/ask`; auth, rate limit, and an **injection/out-of-scope check** run first.
2. The query is embedded and run through **hybrid retrieval** (BM25 + vector) → 20 candidates.
3. A **cross-encoder reranks** candidates → top 5.
4. **Context assembly** dedups, orders by relevance, and trims to the token budget with metadata.
5. The **LLM generates** an answer constrained to the context, emitting `[doc:ID]` citations.
6. The **grounding guardrail** checks every claim is supported and citations resolve.
7. If grounded → return streamed answer + citations; else → **human handoff** with the draft.
8. Telemetry (quality sample, cost, latency, versions) is logged for the
   [monitoring loop](07-monitoring.md).

## 4. Interfaces / contracts
```json
// POST /ask  (request)
{ "question": "string", "channel": "help_center|agent_console", "locale": "en" }

// 200 (response)
{
  "answer": "string",
  "citations": [{ "doc_id": "string", "title": "string", "url": "string" }],
  "confident": true,
  "handoff": false,
  "model_version": "supportgenie-rag@1.4.0"
}
```

## 5. Models & prompts
- **Generation model:** hosted GPT-4o-class, temperature 0.1, max 400 tokens.
- **Embeddings:** `text-embedding-3-large` (1536-d), chosen in [experiments](04-experiments.md).
- **Reranker:** cross-encoder (ms-marco-MiniLM class).
- **Prompts:** versioned templates in `src/api/prompts/`; each response records the prompt
  version. See [prompt engineering](../../docs/patterns/prompt-engineering.md).

## 6. Guardrails & fallbacks
| Failure | Detection | Fallback |
| --- | --- | --- |
| Low retrieval confidence | top reranker score < 0.35 | Refuse + offer human handoff |
| Ungrounded answer | grounding judge < 0.7 | Suppress answer → handoff with draft |
| Invalid output schema | JSON schema validation | Retry once, then safe default |
| Prompt injection detected | input classifier + content delimiting | Strip/ignore; treat KB & user text as data |
| LLM endpoint timeout | 4s timeout | Cached answer if available, else graceful error |

## 7. Evaluation & loop engineering
See [Harness & Loop Engineering](../../docs/patterns/harness-and-loop-engineering.md).
- **Harness:** `src/evaluation/` runs the frozen test set ([`eval/testset.sample.jsonl`](../eval/testset.sample.jsonl))
  through retrieval + generation scorers (recall@k, groundedness, safety), sliced by topic.
- **Release gate:** CI fails if groundedness < 0.85, recall@5 < 0.90, or any top-segment regresses.
- **Feedback loop:** thumbs-down and handoffs are triaged weekly and curated into the test set
  (the [data flywheel](../../docs/patterns/harness-and-loop-engineering.md#the-data-flywheel)).

## 8. Non-functional requirements
- **Latency:** p95 < 2.0s via streaming, parallel retrieval, and reranking only top candidates.
- **Cost:** ≤ $0.02/query via small-candidate reranking, tight context budget, and semantic
  caching of common questions. See [cost & latency](../../docs/patterns/cost-and-latency.md).
- **Scale:** stateless API autoscaled; pgvector read replicas for retrieval.

## 9. Security & privacy
- User input, retrieved KB text, and any tool output are treated as **untrusted**; instructions
  come only from the system prompt. See [security & privacy](../../docs/patterns/security-and-privacy.md).
- No customer PII in prompts; logs are redacted. Read-only data access via managed identity.

## 10. Open questions
- Should agent-console answers use a larger context budget than the help-center widget?
- When to expand to non-English (depends on embedding quality per language).
