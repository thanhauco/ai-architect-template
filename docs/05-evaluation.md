# 05 · Evaluation

> **Purpose:** Measure how good the system is against a clear, pre-agreed bar — and decide
> whether it is good enough to ship. **Evaluation is the gate to production.**

If you take one idea from this repo, take this: *you cannot ship or improve what you cannot
measure.* The evaluation harness is as much a deliverable as the model.

## Why it matters

- It converts "it feels good" into "it scores 0.88 groundedness, above our 0.85 bar."
- It is the same harness used in [experimentation](03-experimentation.md) — build it once.
  See the [Harness & Loop Engineering](patterns/harness-and-loop-engineering.md) pattern for how.
- It anchors [monitoring](07-monitoring-observability.md): production quality is judged
  against offline baselines.

## A layered evaluation strategy

```mermaid
flowchart TD
    A[Component evals
    retrieval, parsing, classifier] --> B[End-to-end evals
    full system on a test set]
    B --> C[Human / LLM-as-judge
    quality, safety, tone]
    C --> D[Online evals
    A-B tests, canaries, feedback]
```

Each layer catches different failures. Do not rely on a single number.

## Key activities

### 1. Build a representative test set
- Cover the real distribution of inputs, including hard and rare cases.
- Include adversarial and out-of-scope inputs (the system must refuse gracefully).
- Freeze it. Version it. Grow it over time from production failures.

### 2. Choose metrics that match the task

| Task | Primary metrics |
| --- | --- |
| Classification | Precision, recall, F1, AUC, calibration; confusion matrix by segment |
| Regression / forecast | MAE, RMSE, MAPE; error by segment and over time |
| Ranking / retrieval | Recall@k, MRR, nDCG, hit rate |
| Generation / Q&A | Groundedness/faithfulness, relevance, completeness, correctness |
| Extraction | Field-level precision/recall, exact-match, schema validity |
| Safety | Toxicity, PII leakage, jailbreak resistance, refusal correctness |

See [evaluation patterns](patterns/evaluation-patterns.md) for definitions and how to
implement LLM-as-judge reliably.

### 3. Evaluate the right layers
- **Component:** Is retrieval finding the right chunks? Is the parser correct?
- **End-to-end:** Does the whole system produce a good final answer?
- **Human / LLM-as-judge:** For open-ended output, score quality, tone, and safety with
  rubrics. Calibrate LLM judges against human labels.

### 4. Slice the results
Aggregate scores hide failures. Break results down by segment — user type, language, topic,
document source, query difficulty. A system that is 90% accurate overall but 40% on your
most important segment is not ready.

### 5. Compare against the bar and the baseline
State the decision explicitly:

> "Groundedness 0.88 (bar 0.85 ✅), retrieval recall@5 0.91 (bar 0.90 ✅), p95 latency 1.8s
> (bar 2.0s ✅), cost $0.012/query (bar $0.02 ✅). **Recommendation: ship to canary.**"

### 6. Report transparently
Record metrics, slices, known weaknesses, and residual risks in an
[Evaluation Report](../templates/07-evaluation-report.md). Honesty here prevents incidents later.

## What "good" looks like

- [ ] A frozen, versioned, representative test set exists (incl. adversarial/out-of-scope).
- [ ] Metrics are defined precisely and tied to the success threshold.
- [ ] Both component and end-to-end evaluations run automatically.
- [ ] Results are sliced by meaningful segments.
- [ ] LLM-as-judge (if used) is calibrated against human labels.
- [ ] An [Evaluation Report](../templates/07-evaluation-report.md) states a clear ship/no-ship recommendation.

## Anti-patterns

| Anti-pattern | Why it hurts | Instead |
| --- | --- | --- |
| "Looks good to me" demos | Cherry-picked, not representative | Quantitative eval on a frozen set |
| One aggregate metric | Hides segment failures | Slice the results |
| Test-set contamination | Inflated scores | Strict train/test separation |
| Unvalidated LLM judge | Confident but wrong scores | Calibrate against humans |
| Only offline eval | Misses real-world behavior | Add online evals (stage 07) |
| Static test set forever | Misses new failure modes | Continuously add prod failures |

## Artifacts

- **[Evaluation Report](../templates/07-evaluation-report.md)** — the ship/no-ship decision record.
- A reusable, automated **evaluation harness** (code).

See a completed example: [SupportGenie Evaluation Report](../sample-project/docs/05-evaluation-report.md).

---

Previous: **[← 04 · Model Development](04-model-development.md)** · Next: **[06 · Deployment & MLOps →](06-deployment-mlops.md)**
