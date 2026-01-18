# Fine-Tuning Architecture

Adapt a base model's **behavior, format, or domain style** by continuing training on
curated examples. Use it to change *how* a model responds — not to inject facts (use
[RAG](rag.md) for facts).

## When to use it

- You need a **consistent style, tone, or output format** that prompting can't reliably hold.
- The task is **narrow and high-volume**, and a smaller fine-tuned model can replace a larger
  prompted one (cheaper, faster).
- You need to teach a **skill or domain idiom** (legal phrasing, code style, structured extraction).

**Prefer alternatives first:**

```mermaid
flowchart TD
    A[Quality gap?] --> B{What kind?}
    B -->|Missing facts| RAG[Use RAG]
    B -->|Wrong format/style| C{Prompting +<br/>few-shot enough?}
    C -->|Yes| P[Prompt engineering]
    C -->|No, and you have<br/>quality examples| FT[Fine-tune]
    B -->|Needs actions| AG[Agentic]
```

## Methods

| Method | What it does | Cost | When |
| --- | --- | --- | --- |
| **Full fine-tuning** | Update all weights | High | Large data, big behavior change, you own infra |
| **PEFT / LoRA** | Train small adapter layers | Low–medium | Most cases — efficient, swappable adapters |
| **SFT** (supervised) | Learn from instruction→response pairs | Medium | Teach desired behavior/format |
| **Preference (DPO/RLHF)** | Learn from preferred vs. rejected | High | Align tone/helpfulness/safety |
| **Distillation** | Train a small model from a big one's outputs | Medium | Cut cost/latency for a narrow task |

For most teams, **LoRA-based SFT** is the pragmatic starting point.

## The pipeline

```mermaid
flowchart LR
    DATA[Curate pairs] --> CLEAN[Dedup + balance + split]
    CLEAN --> TRAIN[Fine-tune base model]
    TRAIN --> EVAL[Evaluate vs. base + bar]
    EVAL -->|better| REG[(Register version)]
    EVAL -->|not better| DATA
    REG --> SERVE[Serve / swap adapter]
    SERVE --> MON[Monitor for staleness]
    MON -. new data .-> DATA
```

## Data is the project

Fine-tuning quality is **dominated by data quality**, not hyperparameters:

- **Quality > quantity.** A few hundred clean, representative pairs beat thousands of noisy ones.
- **Match production.** Examples should mirror real inputs and the exact target format.
- **Deduplicate and balance.** Remove near-duplicates; cover the range of cases.
- **Hold out a clean eval split** the model never sees in training.

## Critical decisions

- **Base model:** capability, license, size, and serving cost. Bigger isn't always better for
  a narrow task.
- **Hyperparameters:** learning rate, epochs, LoRA rank. Over-training causes catastrophic
  forgetting — the model gets worse at everything else.
- **Re-training path:** plan how you'll refresh the model as data and needs evolve.

## Failure modes

| Failure | Symptom | Mitigation |
| --- | --- | --- |
| Overfitting / forgetting | Great on train, worse elsewhere | Fewer epochs, more diverse data, hold-out eval |
| Trying to teach facts | Hallucinates "learned" facts | Use RAG for knowledge |
| Staleness | Decays as world changes | Monitor; schedule re-training |
| Cost surprise | Training + hosting adds up | Compare against prompting/RAG TCO |
| No baseline comparison | Can't prove it helped | Always evaluate vs. the base model |

## Evaluation focus

Always compare the fine-tuned model against the **base model with a good prompt** on the same
frozen test set. Measure the target behavior *and* check for regressions on general ability.
See [evaluation](../05-evaluation.md) and the
[harness](../patterns/harness-and-loop-engineering.md).

## Related

- [RAG](rag.md) — usually the better choice for knowledge gaps.
- [Prompt Engineering](../patterns/prompt-engineering.md) — try this before fine-tuning.
- Template: [Model Card](../../templates/06-model-card.md)
