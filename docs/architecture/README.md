# Reference Architectures

Proven system shapes for the most common kinds of AI project. Each guide covers the shape,
when to use it, the key components, and the decisions that make or break it.

| Architecture | Best for | Guide |
| --- | --- | --- |
| **Classic ML** | Structured data, prediction/scoring | [classic-ml.md](classic-ml.md) |
| **RAG** | Q&A and assistants grounded in your knowledge | [rag.md](rag.md) |
| **Agentic** | Multi-step tasks needing tools and planning | [agentic.md](agentic.md) |
| **Fine-tuning** | Specialized behavior, format, or domain adaptation | [fine-tuning.md](fine-tuning.md) |

Start with the **[decision guide](reference-architectures.md)** if you are unsure which shape fits.

## How to read these

Architecture is about **trade-offs**, not trends. Each guide is explicit about cost,
latency, complexity, and failure modes so you can choose deliberately and record the choice
in an [ADR](../../templates/02-architecture-decision-record.md).

> Cross-cutting techniques that apply to *all* of these (prompting, evaluation,
> harness & loop engineering, cost, security) live under [patterns/](../patterns/README.md).
