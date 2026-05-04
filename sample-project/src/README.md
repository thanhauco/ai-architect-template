# SupportGenie · Code Skeleton

A readable, **dependency-light** reference implementation of the system described in
[`../docs`](../docs). The retrieval, reranking, and generation steps use simple local
stand-ins (marked `# STUB:`) so the whole thing runs on the Python standard library. The point
is to show the *shape* of a RAG system and — above all — the **evaluation harness** that
embodies the [Harness & Loop Engineering](../../docs/patterns/harness-and-loop-engineering.md)
pattern.

## Run the evaluation harness (no setup required)

```bash
# From the sample-project/ directory:
python src/evaluation/run_eval.py
```

This builds the index from [`data/sample_kb/`](data), runs the pipeline over the frozen test
set [`eval/testset.sample.jsonl`](../eval/testset.sample.jsonl), prints a **sliced report**, and
exits non-zero if the **release gate** fails — so the same command works locally and in CI.

## Build the index (offline ingestion)

```bash
python src/ingestion/build_index.py
```

## Run the API (optional — needs `pip install -r requirements.txt`)

```bash
cd src && uvicorn api.app:app --reload
# POST /ask  {"question": "How do I reserve a static IP?"}
```

## Layout

```text
src/
├── common/        # Shared types, config, and text utilities
├── ingestion/     # Offline: parse -> chunk -> (embed) -> index
├── retrieval/     # Online: hybrid retrieve + cross-encoder rerank
├── api/           # The /ask pipeline, guardrails, prompts, and FastAPI app
└── evaluation/    # The reusable harness, scorers, and CLI runner  ← the centerpiece
```

## How the code maps to the docs

| Code | Doc |
| --- | --- |
| `ingestion/` | [Data Design](../docs/03-data-design.md) · [RAG architecture](../../docs/architecture/rag.md) |
| `retrieval/` | [ADR-0003 hybrid + rerank](../docs/adr/0003-hybrid-retrieval-and-reranking.md) |
| `api/pipeline.py` | [Solution Design](../docs/02-solution-design.md) |
| `api/guardrails.py` | [Security & Privacy](../../docs/patterns/security-and-privacy.md) |
| `evaluation/` | [Harness & Loop Engineering](../../docs/patterns/harness-and-loop-engineering.md) · [Evaluation Report](../docs/05-evaluation-report.md) |

## What's a STUB vs. real

| Concern | Skeleton (here) | Production |
| --- | --- | --- |
| Semantic similarity | Bag-of-words cosine | Embedding model (e.g. `text-embedding-3-large`) |
| Keyword search | Term overlap | BM25 / Postgres full-text |
| Vector store | In-memory list | pgvector |
| Reranker | Term-coverage score | Cross-encoder model |
| Generation | Extractive sentence pick | Hosted LLM, constrained to context + citations |
| Groundedness score | Lexical overlap | Calibrated LLM-as-judge |

The **interfaces** stay the same — swapping a stub for the real component does not change the
pipeline or the harness.
