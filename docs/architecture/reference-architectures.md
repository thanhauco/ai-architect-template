# Choosing an Architecture

A decision guide for picking the right system shape. The wrong choice is expensive to undo,
so spend the time here and record the result in an
[ADR](../../templates/02-architecture-decision-record.md).

## Start with the problem type

```mermaid
flowchart TD
    Q1{Is the output a<br/>prediction over<br/>structured data?}
    Q1 -->|Yes| CML[Classic ML]
    Q1 -->|No| Q2{Does it need<br/>knowledge the base<br/>model lacks?}
    Q2 -->|Yes, factual<br/>knowledge| RAG[RAG]
    Q2 -->|Yes, behavior/<br/>format/domain| Q3{Can prompting<br/>get you there?}
    Q3 -->|Yes| PROMPT[Prompting<br/>+ maybe RAG]
    Q3 -->|No| FT[Fine-tuning]
    Q2 -->|Needs multi-step<br/>actions & tools| AGENT[Agentic]
```

## Decision factors

| Factor | Classic ML | RAG | Agentic | Fine-tuning |
| --- | --- | --- | --- | --- |
| Best at | Prediction/scoring | Grounded Q&A | Multi-step tasks | Specialized behavior |
| Data need | Labeled examples | A knowledge corpus | Tools + APIs | High-quality pairs |
| Freshness | Retrain to update | Update the index | Live via tools | Retrain to update |
| Latency | Low | Medium | High (multi-step) | Low–medium |
| Cost driver | Training + serving | Retrieval + tokens | Many model calls | Training + serving |
| Explainability | Varies | High (citations) | Medium (traces) | Low |
| Main risk | Drift | Retrieval quality | Compounding errors | Staleness, cost |

## Rules of thumb

1. **Prefer the simplest shape that meets the bar.** Prompting < RAG < fine-tuning < agentic
   in complexity. Climb only when the simpler option provably fails your
   [evaluation](../05-evaluation.md).
2. **RAG before fine-tuning for knowledge.** If the gap is *facts*, retrieve them. Fine-tune
   for *behavior, format, or domain style* — not to memorize a corpus.
3. **Combine shapes.** Most real systems are hybrids: RAG + a fine-tuned embedding model, or
   an agent whose tools include a RAG search and a classic ML scorer.
4. **Agentic last.** Autonomy multiplies both capability and failure modes. Reach for it when
   the task genuinely needs planning and tool use, not because it is fashionable.

## Combining architectures (common hybrids)

```mermaid
flowchart LR
    User --> Agent[Agent / Orchestrator]
    Agent --> RAGTool[RAG search tool]
    Agent --> MLTool[Classic ML scorer]
    Agent --> API[Business APIs]
    RAGTool --> VS[(Vector store)]
    Agent --> LLM[LLM<br/>base or fine-tuned]
```

## Next steps

Pick a shape, then read its guide:
[Classic ML](classic-ml.md) · [RAG](rag.md) · [Agentic](agentic.md) · [Fine-tuning](fine-tuning.md).

Whatever you choose, the cross-cutting
[Harness & Loop Engineering](../patterns/harness-and-loop-engineering.md) pattern is what keeps
it improving after launch.
