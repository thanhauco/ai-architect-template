# RAG Architecture (Retrieval-Augmented Generation)

Ground an LLM in **your** knowledge by retrieving relevant context at query time and putting
it in the prompt. The default architecture for assistants, Q&A, and copilots over private or
fast-changing knowledge.

## When to use it

- The system must answer using **specific, current, or proprietary** knowledge.
- You need **citations** and the ability to update knowledge **without retraining**.
- Hallucination must be reduced by grounding answers in retrieved sources.

> **Rule of thumb:** If the gap is *facts*, use RAG. If the gap is *behavior or format*,
> consider [fine-tuning](fine-tuning.md). You can do both.

## Two phases

### 1. Ingestion (offline)

```mermaid
flowchart LR
    DOCS[(Source documents)] --> LOAD[Load + parse]
    LOAD --> CHUNK[Chunk]
    CHUNK --> EMB[Embed]
    EMB --> IDX[(Vector store + metadata)]
```

### 2. Query (online)

```mermaid
flowchart LR
    Q[User query] --> EMBQ[Embed query]
    EMBQ --> RET[Retrieve top-k]
    RET --> RERANK[Rerank]
    RERANK --> CTX[Assemble context]
    CTX --> LLM[LLM generates answer]
    LLM --> GUARD[Grounding + safety check]
    GUARD --> ANS[Answer + citations]
```

## The decisions that decide quality

| Decision | Why it matters | Guidance |
| --- | --- | --- |
| **Chunking** | Too big = noisy context; too small = lost meaning | Start ~300–800 tokens, overlap ~10–15%; respect document structure |
| **Embedding model** | Sets retrieval ceiling | Match to domain/language; evaluate, don't assume |
| **Retrieval strategy** | Vector misses exact terms | Use **hybrid** (keyword + vector) for names, codes, IDs |
| **Top-k** | Too few misses; too many dilutes + costs | Tune empirically (often 3–8) |
| **Reranking** | Cheap retrieval is imprecise | Add a cross-encoder reranker for precision |
| **Context assembly** | Window budget is finite | Deduplicate, order by relevance, include metadata |
| **Prompt** | Controls grounding + format | Instruct "answer only from context; cite sources; say you don't know" |

## Grounding and guardrails

- Require the model to **cite** the chunks it used; verify citations exist.
- Run a **groundedness/faithfulness** check (does the answer follow from the context?).
- On low retrieval confidence, **refuse or hand off** rather than guess.

## Failure modes

| Failure | Symptom | Mitigation |
| --- | --- | --- |
| Poor retrieval | Right docs not fetched | Hybrid search, reranking, better chunking |
| Lost in the middle | Ignores mid-context facts | Rerank; shorten; place key facts well |
| Stale index | Wrong/old answers | Scheduled re-ingestion; freshness metadata |
| Hallucination despite context | Invents beyond sources | Strict prompt + groundedness eval + refusal |
| Context overflow | Truncated/garbled | Budget tokens; summarize; fewer, better chunks |

## Evaluation focus

Two layers — **retrieval** (recall@k, MRR, nDCG) and **generation** (groundedness, relevance,
correctness, citation accuracy). See [evaluation](../05-evaluation.md) and
[evaluation patterns](../patterns/evaluation-patterns.md). Wire it all into a reusable
[harness](../patterns/harness-and-loop-engineering.md).

## Worked example

The [SupportGenie sample project](../../sample-project/README.md) is a full RAG system: see its
[Solution Design](../../sample-project/docs/02-solution-design.md) and
[code skeleton](../../sample-project/src).

## Related

- Patterns: [Prompt Engineering](../patterns/prompt-engineering.md) ·
  [Cost & Latency](../patterns/cost-and-latency.md) ·
  [Security & Privacy](../patterns/security-and-privacy.md)
