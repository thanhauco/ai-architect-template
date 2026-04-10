# ADR 0001 — Adopt RAG over fine-tuning for grounded answers

> *Completed example of the [ADR template](../../../templates/02-architecture-decision-record.md).*

| Field | Value |
| --- | --- |
| Status | Accepted |
| Date | 2026-02-19 |
| Deciders | Sam Okafor (ML Eng), Priya Nair (AI Product), Platform Eng |

## Context
SupportGenie must answer ACME-specific questions accurately and **with citations**. The
knowledge changes frequently (docs, pricing, release notes). The
[no-retrieval baseline](../04-experiments.md) scored groundedness **0.41** — it confidently
invents ACME details. We need the model to use *current, specific* knowledge and to show its
sources. Options: (a) fine-tune a model on ACME content, (b) retrieval-augmented generation
(RAG), (c) both.

## Decision
> We will build SupportGenie as a **RAG** system, retrieving from a versioned knowledge index
> at query time, and will **not** fine-tune the generator for knowledge.

## Options considered
| Option | Pros | Cons |
| --- | --- | --- |
| **RAG** ✅ | Current knowledge without retraining; natural citations; update by re-indexing; lower ops | Quality depends on retrieval; context-window budget |
| Fine-tuning the generator | Potentially terse, on-brand answers | Bakes in facts that go stale; no citations; retrain to update; [E08](../04-experiments.md) showed **no quality gain** over RAG |
| Both (RAG + fine-tune) | Best of both eventually | Added cost/complexity unjustified now |

## Rationale
The gap is **facts**, not behavior — the textbook case for RAG over fine-tuning (see
[fine-tuning guide](../../../docs/architecture/fine-tuning.md)). Experiment
[E08](../04-experiments.md) confirmed a LoRA fine-tune matched but did not beat RAG+prompt
(groundedness 0.88 = 0.88) while adding training/hosting cost and removing the ability to update
knowledge by re-indexing. Citations — a hard requirement — fall out of RAG naturally.

## Consequences
- **Positive:** knowledge updates via re-indexing (minutes, not retraining); built-in citations;
  simpler ops; cheaper.
- **Negative / trade-offs:** answer quality is bounded by retrieval quality → invest in
  hybrid retrieval + reranking ([ADR-0003](0003-hybrid-retrieval-and-reranking.md)); must manage
  context-window budget.
- **Follow-ups:** choose a vector store ([ADR-0002](0002-vector-store-selection.md)); build the
  retrieval stack.

## Revisit when
A future need for a specific **style/format** prompting can't hold, or a narrow high-volume task
where a small fine-tuned model would cut cost/latency — then reconsider adding fine-tuning
*alongside* RAG.
