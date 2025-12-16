# 03 · Experimentation

> **Purpose:** Cheaply and quickly test candidate approaches to find one worth investing in.
> Optimize for *learning rate*, not production polish.

Experimentation is where you reduce uncertainty. The goal is not the best possible model —
it is the fastest possible path to a confident decision about *which* approach to build.

## Why it matters

- Building the wrong approach well is more expensive than testing the right one badly.
- Disciplined experiments produce evidence you can defend in an
  [ADR](../templates/02-architecture-decision-record.md).
- A reproducible experiment becomes the seed of the production pipeline.

## Key activities

### 1. Establish a baseline first
Always start with the simplest thing that could work:

- Classic ML: majority class, logistic regression, or a gradient-boosted tree.
- GenAI: a single well-written prompt to a capable model with no retrieval.

Every fancy approach must beat this baseline to justify its complexity.

### 2. Form a hypothesis per experiment
Write each experiment as a testable statement:

> "Adding hybrid (keyword + vector) retrieval will raise answer groundedness from 0.74 to
> ≥ 0.85 without increasing p95 latency beyond 2s."

### 3. Hold the evaluation harness constant
Use the **same frozen test set and metrics** across every experiment so results are
comparable. Build the [evaluation](05-evaluation.md) harness early — it pays for itself
immediately.

### 4. Change one thing at a time
Vary a single factor per run (model, chunk size, k, temperature, feature set). If you change
five things and the score moves, you have learned nothing about *why*.

### 5. Track everything
For every run, record: code version, data version, configuration/hyperparameters, metrics,
cost, latency, and qualitative notes. Use an experiment tracker (MLflow, Weights & Biases) or
at minimum a disciplined [Experiment Log](../templates/05-experiment-log.md).

### 6. Decide and document
Pick a winner against the success threshold from [problem framing](01-problem-framing.md).
Record *why* — including approaches you rejected — in an
[ADR](../templates/02-architecture-decision-record.md).

## What to vary, by approach

| Approach | Common levers |
| --- | --- |
| Classic ML | Features, algorithm, hyperparameters, class weighting, calibration |
| RAG | Chunk size/overlap, embedding model, top-k, hybrid vs. vector, reranking, prompt |
| Prompting | Instructions, few-shot examples, output schema, decomposition, model choice |
| Fine-tuning | Base model, dataset size/quality, LoRA rank, epochs, learning rate |
| Agentic | Tool set, planning strategy, step limits, memory, guardrails |

## What "good" looks like

- [ ] A baseline exists and every candidate is measured against it.
- [ ] Each experiment has a written hypothesis and a single varied factor.
- [ ] All runs use the same frozen test set and metric definitions.
- [ ] Runs are tracked (config + data + code + metrics + cost + latency).
- [ ] Results are reproducible from recorded versions.
- [ ] A decision is recorded in an [ADR](../templates/02-architecture-decision-record.md),
      including rejected options.

## Anti-patterns

| Anti-pattern | Why it hurts | Instead |
| --- | --- | --- |
| No baseline | Can't judge if complexity is worth it | Start simple |
| Changing many things at once | Can't attribute cause | One factor per run |
| Tuning on the test set | Inflated, dishonest scores | Tune on validation; touch test rarely |
| Untracked runs | "Which config gave 0.89?" — unknown | Track everything |
| Polishing too early | Slow learning | Prototype rough, decide fast |
| Chasing SOTA for its own sake | Cost/complexity with no business gain | Optimize the metric that matters |

## Artifacts

- **[Experiment Log](../templates/05-experiment-log.md)** — the running record of runs.
- **[Architecture Decision Records](../templates/02-architecture-decision-record.md)** — the
  decisions the experiments justify.

See a completed example: [SupportGenie Experiments](../sample-project/docs/04-experiments.md).

---

Previous: **[← 02 · Data Engineering](02-data-engineering.md)** · Next: **[04 · Model Development →](04-model-development.md)**
