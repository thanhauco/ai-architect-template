# Experiments — SupportGenie

> *Completed example of the [Experiment Log template](../../templates/05-experiment-log.md),
> covering the [experimentation](../../docs/03-experimentation.md) stage. All runs use the same
> frozen 420-case test set and the same [harness](../../docs/patterns/harness-and-loop-engineering.md).*

## Baseline
| Item | Value |
| --- | --- |
| Description | Single LLM prompt, **no retrieval** ("answer from general knowledge") |
| Test set | supportgenie-eval v1 (420 cases, frozen) |
| Key metrics | groundedness, recall@5 (n/a for no-retrieval), correctness |
| Baseline score | groundedness **0.41**, correctness 0.39 |
| Target / bar | groundedness ≥ 0.85, recall@5 ≥ 0.90 |

The no-retrieval baseline hallucinates ACME-specific details → confirms we need
[RAG](../../docs/architecture/rag.md), not just a good prompt. Recorded in
[ADR-0001](adr/0001-adopt-rag-over-fine-tuning.md).

## Runs
| ID | Date | Hypothesis | Changed factor | Key metric | Cost/req | p95 | Result | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E01 | 02-18 | Naive vector RAG beats baseline | + vector retrieval (k=5) | ground 0.74 / recall@5 0.81 | $0.009 | 1.4s | ✅ vs base | Misses exact terms (error codes, SKUs) |
| E02 | 02-20 | Bigger chunks help context | chunk 1024 vs 512 | ground 0.71 / recall@5 0.79 | $0.012 | 1.5s | ❌ | Noisier context; reverted to 512 |
| E03 | 02-21 | Smaller chunks improve recall | chunk 256 | recall@5 0.83 / ground 0.73 | $0.010 | 1.4s | ➖ | Recall up, answers more fragmented |
| E04 | 02-24 | Hybrid (BM25+vector) fixes exact-term misses | + BM25 hybrid | recall@5 0.88 / ground 0.79 | $0.010 | 1.5s | ✅ | Big win on error-code/SKU queries |
| E05 | 02-26 | Reranking improves precision | + cross-encoder rerank (20→5) | recall@5 0.91 / ground 0.85 | $0.011 | 1.7s | ✅ | Best recall; +0.2s acceptable |
| E06 | 02-27 | `3-large` embeddings beat `3-small` | embedding model | recall@5 0.91 → 0.92 | $0.012 | 1.7s | ✅ | Marginal recall, better on rare topics |
| E07 | 02-28 | Strict grounding prompt cuts hallucination | prompt: "only from context + cite + refuse" | ground 0.88 | $0.012 | 1.8s | ✅ | Refusals up on out-of-scope (desired) |
| E08 | 03-01 | Fine-tuning the generator beats prompting | LoRA SFT on 1.5k pairs | ground 0.88 (=) | $0.012 | 1.8s | ❌ | No quality gain over RAG+prompt; added cost/ops → rejected |

## Reproducibility (representative — E07)
- **Code version:** `commit 4c1a9e2`
- **Data version:** kb-2026.03 (`a91f…`), test set v1
- **Config:** chunk 512/12%, hybrid α=0.5, rerank 20→5, gen temp 0.1, max 400 tok
- **Environment:** embeddings `text-embedding-3-large`, generator GPT-4o-class `2026-01`
- **Seed:** retrieval deterministic; generation temp 0.1

## Decision
- **Selected:** **E07** — hybrid retrieval + cross-encoder rerank + `3-large` embeddings +
  strict grounding prompt.
- **Rationale:** meets the bar (groundedness 0.88 ≥ 0.85; recall@5 0.91 ≥ 0.90) within latency
  (1.8s < 2.0s) and cost ($0.012 ≤ $0.02) budgets.
- **Rejected & why:** larger chunks (E02, noisier); fine-tuning the generator (E08, no gain over
  RAG, more cost/ops) → see [ADR-0001](adr/0001-adopt-rag-over-fine-tuning.md). Hybrid + rerank
  choices recorded in [ADR-0003](adr/0003-hybrid-retrieval-and-reranking.md).
- **ADRs:** [0001](adr/0001-adopt-rag-over-fine-tuning.md), [0002](adr/0002-vector-store-selection.md),
  [0003](adr/0003-hybrid-retrieval-and-reranking.md).
