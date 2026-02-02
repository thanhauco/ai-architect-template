# Pattern · Harness & Loop Engineering

> **The operating system of an AI project.** A *harness* is the reusable infrastructure that
> runs evaluations consistently. *Loop engineering* is the deliberate design of the feedback
> loops that turn those evaluations into continuous improvement.
>
> Together they answer the question that decides whether an AI system thrives or rots:
> **"How does this system get better every week?"**

Most teams build a model. Winning teams build the **machine that improves the model**. This
pattern is that machine. It ties together [experimentation](../03-experimentation.md),
[evaluation](../05-evaluation.md), [deployment](../06-deployment-mlops.md), and
[monitoring](../07-monitoring-observability.md) into one system.

---

## Part 1 · The Evaluation Harness

A harness is **code**, not a notebook you run by hand. It is the single, reusable component
that takes *a system version* and *a dataset* and produces *comparable scores*.

```mermaid
flowchart LR
    subgraph Harness
      DS[(Datasets<br/>frozen + versioned)] --> RUN[Runner<br/>executes system on each case]
      SYS[System under test<br/>model+prompt+config version] --> RUN
      RUN --> SCO[Scorers<br/>metrics + LLM-judge]
      SCO --> REP[Reporter<br/>scores, slices, diffs]
      REP --> GATE{Meets bar?}
    end
    GATE -->|yes| PROMOTE[Promote / ship]
    GATE -->|no| BACK[Back to dev]
```

### The five parts of a harness

| Part | Responsibility | Good practice |
| --- | --- | --- |
| **Datasets** | The cases to evaluate | Frozen, versioned, sliced by segment; include adversarial + out-of-scope |
| **Runner** | Execute the system on each case | Deterministic where possible; capture cost, latency, traces |
| **Scorers** | Turn outputs into metrics | Mix deterministic checks + [LLM-as-judge](evaluation-patterns.md#llm-as-judge-done-responsibly) |
| **Reporter** | Aggregate, slice, and **diff vs. baseline** | Show regressions per segment, not just an average |
| **Gate** | Pass/fail vs. the threshold | The same gate runs in dev, CI, and release |

### One harness, many callers

The point of a harness is that **the exact same evaluation** runs everywhere:

- A developer runs it locally on one change.
- [Experimentation](../03-experimentation.md) runs it across candidate approaches.
- [CI/CD](../06-deployment-mlops.md) runs it as a **release gate**.
- [Monitoring](../07-monitoring-observability.md) runs a variant of it on production traffic.

If those four used different evaluation code, their numbers wouldn't be comparable — and you
couldn't trust any of them. Build it **once**.

### Harness design principles

1. **Deterministic and reproducible.** Pin versions; fix seeds; record everything needed to
   re-run a result exactly.
2. **Fast feedback.** A subset ("smoke" set) runs in seconds for the inner loop; the full set
   runs in CI. Slow harnesses don't get used.
3. **Versioned in lockstep.** Treat datasets, scorers, and thresholds as code under review.
4. **Trace-aware.** Capture inputs, intermediate steps, outputs, cost, and latency so failures
   are debuggable — essential for [RAG](../architecture/rag.md) and [agentic](../architecture/agentic.md) systems.
5. **Comparison-first.** The most useful output is a **diff against the current baseline**, per slice.

---

## Part 2 · Loop Engineering

A harness measures. **Loops** are what you wrap around the measurement to drive improvement.
Engineer them on purpose — don't let them emerge by accident.

### The inner loop and the outer loop

```mermaid
flowchart TB
    subgraph Inner["Inner loop · minutes · a developer iterating"]
      I1[Change prompt/retrieval/model] --> I2[Run smoke harness]
      I2 --> I3[Read diff vs. baseline]
      I3 --> I1
    end
    subgraph Outer["Outer loop · days–weeks · the system improving in production"]
      O1[Ship change] --> O2[Monitor + online eval]
      O2 --> O3[Collect failures + feedback]
      O3 --> O4[Curate into datasets]
      O4 --> O5[Fix: re-prompt / retrain / re-retrieve]
      O5 --> O1
    end
    Inner -. graduates to .-> Outer
    Outer -. new test cases .-> Inner
```

- **Inner loop** optimizes *iteration speed*: how fast a single engineer can try an idea and
  know if it helped. Target: **seconds to minutes**. The smoke harness is its engine.
- **Outer loop** optimizes *system improvement*: how the product gets better in the real world.
  Target: **a reliable weekly cadence**. Monitoring and the data flywheel are its engine.

A healthy project keeps **both** loops tight. A fast inner loop with a broken outer loop ships
quickly but never learns from reality; the reverse learns slowly and frustrates engineers.

### The four loops to engineer explicitly

| Loop | Trigger | Cadence | Output |
| --- | --- | --- | --- |
| **Experimentation loop** | New idea/hypothesis | Minutes | A decision + an [ADR](../../templates/02-architecture-decision-record.md) |
| **Release-gate loop** | A commit / PR | Per change | Pass/fail against the bar in CI |
| **Online-eval loop** | Production traffic | Continuous | Live quality, drift, and cost signals |
| **Data-flywheel loop** | Failures + feedback | Weekly | New test cases + training/retrieval fixes |

### The data flywheel

The compounding advantage of a well-run AI system: **every interaction makes the next version
better.** This is the loop that, run consistently, turns a mediocre launch into a strong product.

```mermaid
flowchart LR
    A[Production traffic] --> B[Log + sample]
    B --> C[Online eval +<br/>user feedback]
    C --> D[Triage failures]
    D --> E[Curate into the<br/>frozen test set]
    E --> F[Fix: prompt / retrieval /<br/>data / fine-tune]
    F --> G[Harness proves<br/>improvement, no regression]
    G --> H[Ship]
    H --> A
```

**The rule that makes it work:** every production failure becomes a permanent test case. Once a
failure is in the harness dataset, the system can **never silently regress** on it again. The
test set is a ratchet — it only gets stronger.

### Closing the loop with humans

- **Feedback capture:** thumbs up/down, edits, escalations, abandonment — instrument these as
  first-class signals, not afterthoughts.
- **Triage path:** a defined owner reviews sampled failures on a schedule and labels them.
- **Human-in-the-loop:** for high-stakes outputs, route low-confidence cases to a person; their
  corrections are gold-standard training/eval data.

---

## Maturity model

Use this to locate your team and pick the next step.

| Level | Harness | Loops | Symptom |
| --- | --- | --- | --- |
| **0 · Vibes** | Manual demos | None | "It looked good when I tried it" |
| **1 · Ad hoc** | A one-off eval script | Experiments only | Numbers exist but aren't reused |
| **2 · Repeatable** | Versioned harness + dataset | Inner loop + CI gate | Releases gated on evaluation |
| **3 · Online** | + production eval | + online-eval loop | Live quality is monitored |
| **4 · Flywheel** | + auto-curation from prod | All four loops humming | The system improves itself weekly |

Aim for **Level 2 before launch** and **Level 4 within a quarter** of going live.

---

## How this maps to the lifecycle

| Stage | Harness & loop role |
| --- | --- |
| [03 · Experimentation](../03-experimentation.md) | The harness makes experiments comparable; the experimentation loop spins fast |
| [05 · Evaluation](../05-evaluation.md) | Defines the datasets, scorers, and bar the harness enforces |
| [06 · Deployment](../06-deployment-mlops.md) | The harness becomes the CI release gate |
| [07 · Monitoring](../07-monitoring-observability.md) | Runs the online-eval loop and feeds the flywheel |

---

## Anti-patterns

| Anti-pattern | Why it hurts | Instead |
| --- | --- | --- |
| Eval code copy-pasted per stage | Numbers aren't comparable; drift between dev/CI/prod | One shared harness |
| Notebook-only evaluation | Not reproducible, not gated, not reused | Harness as version-controlled code |
| Slow harness | Engineers stop running it | Fast smoke subset for the inner loop |
| Static test set forever | Misses new failure modes | Flywheel: add prod failures continuously |
| Feedback collected, never curated | The flywheel never turns | Scheduled triage → dataset |
| Average-only reporting | Hides per-segment regressions | Diff against baseline, sliced |
| Online OR offline (not both) | Blind to either the lab or reality | Run both loops |

---

## Minimal harness interface

A harness is simpler than it sounds. At its core:

```python
# Pseudocode — the contract every harness should expose.
def evaluate(system_version, dataset, scorers, baseline=None) -> Report:
    results = [run(system_version, case) for case in dataset]   # runner (+ traces, cost, latency)
    scores  = [score(r, scorers) for r in results]              # scorers (deterministic + judge)
    report  = aggregate(scores, slice_by=dataset.segments)      # reporter (sliced)
    report.diff = compare(report, baseline)                     # comparison-first
    report.passed = report.meets(thresholds)                    # the gate
    return report
```

The same `evaluate(...)` call powers the inner loop, the CI gate, and (with a sampled live
dataset) the online-eval loop.

See it implemented for a real system in the
[SupportGenie evaluation harness](../../sample-project/src/evaluation) and its
[Evaluation Report](../../sample-project/docs/05-evaluation-report.md) and
[Monitoring Plan](../../sample-project/docs/07-monitoring.md).

## Related

- [Evaluation Patterns](evaluation-patterns.md) — the metrics the scorers compute.
- [Evaluation (stage 05)](../05-evaluation.md) · [Monitoring (stage 07)](../07-monitoring-observability.md)
- [Deployment & MLOps (stage 06)](../06-deployment-mlops.md) — the harness as a release gate.
