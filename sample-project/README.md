# Sample Project · SupportGenie

> A worked example that exercises **every stage** of the [AI project lifecycle](../docs/00-ai-project-lifecycle.md)
> and fills in **every [template](../templates/README.md)** — for one realistic system.

**SupportGenie** is a customer-support AI assistant for *ACME Cloud*, a fictional cloud
hosting provider. It answers customer and support-agent questions grounded in ACME's product
documentation and knowledge base, returns **citations**, deflects repetitive tickets, and
hands off to a human when unsure.

It is built as a [RAG system](../docs/architecture/rag.md) with hybrid retrieval, reranking,
grounding guardrails, and a reusable evaluation
[harness](../docs/patterns/harness-and-loop-engineering.md).

> **Note:** This is an illustrative reference, not a deployable product. The code under
> [`src/`](src) is a readable skeleton with clearly marked stubs where a real model/index call
> would go. The value is in seeing how the documents and stages connect.

---

## How it maps to the lifecycle

| Stage | Document |
| --- | --- |
| 01 · [Problem Framing](../docs/01-problem-framing.md) | [Project Charter](docs/01-project-charter.md) |
| 04 · [Model Development](../docs/04-model-development.md) | [Solution Design](docs/02-solution-design.md) · [Model Card](docs/model-card.md) |
| 02 · [Data Engineering](../docs/02-data-engineering.md) | [Data Design](docs/03-data-design.md) |
| 03 · [Experimentation](../docs/03-experimentation.md) | [Experiments](docs/04-experiments.md) |
| 05 · [Evaluation](../docs/05-evaluation.md) | [Evaluation Report](docs/05-evaluation-report.md) |
| 06 · [Deployment](../docs/06-deployment-mlops.md) | [Deployment Runbook](docs/06-deployment-runbook.md) |
| 07 · [Monitoring](../docs/07-monitoring-observability.md) | [Monitoring Plan](docs/07-monitoring.md) |
| 08 · [Responsible AI](../docs/08-responsible-ai-governance.md) | [Responsible AI](docs/08-responsible-ai.md) · [Risk Assessment](docs/risk-assessment.md) |
| Cross-cutting | [ADRs](docs/adr) |

## Folder structure

```text
sample-project/
├── docs/                       # Every template, filled in for SupportGenie
│   ├── 01-project-charter.md
│   ├── 02-solution-design.md
│   ├── 03-data-design.md
│   ├── 04-experiments.md
│   ├── 05-evaluation-report.md
│   ├── 06-deployment-runbook.md
│   ├── 07-monitoring.md
│   ├── 08-responsible-ai.md
│   ├── model-card.md
│   ├── risk-assessment.md
│   └── adr/                    # Architecture Decision Records
├── src/                        # Readable code skeleton
│   ├── ingestion/              # Build the knowledge index (offline)
│   ├── retrieval/              # Hybrid retrieve + rerank (online)
│   ├── api/                    # The /ask endpoint with guardrails
│   ├── evaluation/             # The reusable evaluation harness
│   └── common/                 # Shared config + types
├── data/
│   └── sample_kb/              # A handful of sample KB articles
├── eval/
│   └── testset.sample.jsonl    # Frozen evaluation cases (sample)
└── requirements.txt
```

## The system at a glance

```mermaid
flowchart LR
    User[Customer / Agent] --> API["/ask API"]
    API --> RET[Hybrid retrieve<br/>BM25 + vector]
    RET --> RR[Rerank<br/>cross-encoder]
    RR --> CTX[Assemble context]
    CTX --> LLM[LLM generate<br/>+ cite sources]
    LLM --> GUARD[Grounding + safety check]
    GUARD -->|grounded| ANS[Answer + citations]
    GUARD -->|low confidence| HO[Human handoff]
    RET --> VS[(pgvector index)]
    API --> OBS[Telemetry: quality, cost, latency]
```

## Headline results (from the [Evaluation Report](docs/05-evaluation-report.md))

| Metric | Target | Achieved |
| --- | --- | --- |
| Groundedness | ≥ 0.85 | **0.88** |
| Retrieval recall@5 | ≥ 0.90 | **0.91** |
| p95 latency | < 2.0 s | **1.8 s** |
| Cost / query | ≤ $0.02 | **$0.012** |
| Ticket deflection (canary) | ≥ 60% | **63%** |

## Where to start reading

1. [Project Charter](docs/01-project-charter.md) — the problem and the bar.
2. [Solution Design](docs/02-solution-design.md) — how it's built.
3. [Experiments](docs/04-experiments.md) → [Evaluation Report](docs/05-evaluation-report.md) — how the design was justified.
4. [`src/`](src) — the code skeleton, especially the [evaluation harness](src/evaluation).
