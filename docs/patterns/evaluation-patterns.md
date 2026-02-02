# Pattern · Evaluation Patterns

Concrete metrics and methods for measuring AI quality. Read [stage 05 · Evaluation](../05-evaluation.md)
for the *why*; this is the *how*.

## Pick metrics by task

### Classification / extraction
- **Precision, Recall, F1** — and decide which error is worse for your use case.
- **PR-AUC** for imbalanced problems; **ROC-AUC** for ranking quality.
- **Confusion matrix**, sliced by segment.
- **Calibration** (reliability curve) when you use the probability.

### Retrieval (RAG)
- **Recall@k** — did the right chunk make the top k? (Often the most important.)
- **MRR** — how high did the first relevant result rank?
- **nDCG** — graded relevance, position-weighted.

### Generation / Q&A
- **Groundedness / faithfulness** — is every claim supported by the provided context?
- **Answer relevance** — does it address the question?
- **Completeness** — does it cover what it should?
- **Correctness** — does it match ground truth (when available)?
- **Citation accuracy** — do cited sources exist and support the claim?

### Safety
- Toxicity, PII leakage, jailbreak resistance, **refusal correctness** (refuses what it should,
  answers what it should).

## LLM-as-judge (done responsibly)

Using a strong model to score outputs is scalable — but only trustworthy if you **calibrate** it.

```mermaid
flowchart LR
    OUT[System output] --> JUDGE[Judge model<br/>+ rubric]
    JUDGE --> SCORE[Score + rationale]
    HUMAN[Human labels<br/>sample] --> CAL{Agreement?}
    SCORE --> CAL
    CAL -->|high| TRUST[Use judge at scale]
    CAL -->|low| FIX[Fix rubric / examples]
    FIX --> JUDGE
```

Guidelines:
- **Use a rubric**, not "rate 1–10." Define each level concretely.
- **Score one dimension at a time** (groundedness, then relevance, …).
- **Ask for a rationale** before the score; it improves reliability and aids debugging.
- **Calibrate against humans** on a sample; track agreement. Re-check when you change models.
- **Prefer pairwise comparison** (A vs. B) over absolute scores when comparing versions.
- **Mind bias:** judges favor longer answers, their own family's style, and position — randomize
  and control for it.

## Build a representative test set

- Sample real inputs across segments, difficulty, and languages.
- Add **adversarial** and **out-of-scope** cases (the system must refuse gracefully).
- **Freeze and version** it. Grow it from production failures (the
  [data flywheel](harness-and-loop-engineering.md#the-data-flywheel)).

## Always slice

A single aggregate hides failures. Break results down by user type, topic, source, language,
and difficulty. *"90% overall, 45% on the top-revenue segment"* is a no-ship.

## Offline vs. online

| | Offline | Online |
| --- | --- | --- |
| When | Pre-deploy, in CI | In production |
| Data | Frozen test set | Real traffic (sampled) |
| Methods | Metrics, LLM-judge | A/B tests, canaries, user feedback |
| Role | Release gate | Continuous truth |

Use both — see [Harness & Loop Engineering](harness-and-loop-engineering.md).

## Related

- [Harness & Loop Engineering](harness-and-loop-engineering.md) — operationalize all of this.
- [Evaluation Report template](../../templates/07-evaluation-report.md)
- Example: [SupportGenie Evaluation Report](../../sample-project/docs/05-evaluation-report.md)
