# Experiment Log — `<Project Name>`

> *The running record from [experimentation](../docs/03-experimentation.md). One row per run.
> A tracker (MLflow, W&B) is better for scale; this is the human-readable summary and decision log.*

## Baseline
| Item | Value |
| --- | --- |
| Description | `<simplest approach, e.g. single prompt, logistic regression>` |
| Test set | `<name + version, frozen>` |
| Key metric(s) | `<groundedness / F1 / recall@k>` |
| Baseline score | `<x>` |
| Target / bar | `<y>` |

## Runs
*Change one factor per run. Keep the test set and metric definitions constant.*

| ID | Date | Hypothesis | Changed factor | Key metric | Cost/req | p95 | Result | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E01 | `<date>` | `<...>` | `<...>` | `<x>` | `<$>` | `<s>` | `<✅/❌>` | `<...>` |
| E02 | `<date>` | `<...>` | `<...>` | `<x>` | `<$>` | `<s>` | `<✅/❌>` | `<...>` |

## Reproducibility (per run)
*Record enough to re-run exactly.*

- **Code version:** `<commit>`
- **Data version:** `<dataset hash>`
- **Config / params:** `<...>`
- **Environment:** `<model versions, deps>`
- **Seed(s):** `<...>`

## Decision
*The winner and why — promote into an [ADR](02-architecture-decision-record.md).*

- **Selected:** `<run ID / approach>`
- **Rationale:** `<beats baseline by …; within cost/latency budget>`
- **Rejected & why:** `<...>`
- **ADR:** `<link>`

---
*Example: [SupportGenie Experiments](../sample-project/docs/04-experiments.md).*
