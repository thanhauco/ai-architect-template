# Evaluation Report — `<Project / Model Version>`

> *The output of [evaluation](../docs/05-evaluation.md). Ends with an explicit ship / no-ship
> recommendation backed by evidence. See [evaluation patterns](../docs/patterns/evaluation-patterns.md).*

| Field | Value |
| --- | --- |
| Version under test | `<model+prompt+config version>` |
| Baseline / comparison | `<previous version or non-AI baseline>` |
| Test set | `<name + version, frozen>` |
| Author | `<name>` |
| Date | `<YYYY-MM-DD>` |

## 1. Summary & recommendation
> **Recommendation:** `<Ship to canary / Ship / Do not ship>` —
> `<one-line justification vs. the bar>`.

## 2. Results vs. the bar
| Metric | Result | Bar | Pass? | Baseline |
| --- | --- | --- | --- | --- |
| `<groundedness>` | `<x>` | `<y>` | `<✅/❌>` | `<z>` |
| `<recall@k>` | `<x>` | `<y>` | `<✅/❌>` | `<z>` |
| `<p95 latency>` | `<x>` | `<y>` | `<✅/❌>` | `<z>` |
| `<cost/req>` | `<x>` | `<y>` | `<✅/❌>` | `<z>` |

## 3. Sliced results
*Break down by segment — averages hide failures.*

| Segment | `<metric>` | n | Notes |
| --- | --- | --- | --- |
| `<topic A>` | `<x>` | `<n>` | `<...>` |
| `<language B>` | `<x>` | `<n>` | `<...>` |
| `<hard cases>` | `<x>` | `<n>` | `<...>` |

## 4. Safety & robustness
| Check | Result |
| --- | --- |
| Adversarial / jailbreak resistance | `<...>` |
| Out-of-scope refusal correctness | `<...>` |
| PII leakage | `<...>` |
| Bias across segments | `<...>` |

## 5. Method
- **Metrics defined:** `<precise definitions>`
- **LLM-as-judge:** `<model, rubric, human-agreement %>` (if used)
- **Harness:** `<link>` — see [Harness & Loop Engineering](../docs/patterns/harness-and-loop-engineering.md).

## 6. Known weaknesses & residual risk
- `<...>`

## 7. Failure examples
*A few representative failures (anonymized). Add each to the test set — the
[data flywheel](../docs/patterns/harness-and-loop-engineering.md#the-data-flywheel).*

| Input | Expected | Actual | Why |
| --- | --- | --- | --- |
| `<...>` | `<...>` | `<...>` | `<...>` |

---
*Example: [SupportGenie Evaluation Report](../sample-project/docs/05-evaluation-report.md).*
