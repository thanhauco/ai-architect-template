# Project Charter — `<Project Name>`

> *The output of [problem framing](../docs/01-problem-framing.md). Keep it to one or two pages.
> Sign off before building.*

| Field | Value |
| --- | --- |
| Status | `<Draft / Approved>` |
| Owner | `<name, role>` |
| Stakeholders | `<names/teams>` |
| Last updated | `<YYYY-MM-DD>` |

## 1. Problem statement
*One or two sentences. What decision/task gets better, for whom, and why now?*

> Today, **`<user>`** does **`<task>`** by **`<current process>`**, which is
> **`<too slow / costly / inconsistent>`**. We want to **`<change>`** so that **`<outcome>`**.

## 2. Problem type
*Classification / regression / ranking / generation / extraction / agentic. See [framing](../docs/01-problem-framing.md).*

`<type>` — `<one line on why>`

## 3. Why AI (and the non-AI baseline)
*What simple, rules-based approach are we beating? Quantify it.*

- Baseline: `<rule/heuristic/manual process>` → `<measured performance/cost>`
- AI is justified because: `<valuable, repetitive, error-tolerant, hard to script>`

## 4. Success metrics
| Layer | Metric | Current | Target |
| --- | --- | --- | --- |
| Business | `<e.g. cost per ticket>` | `<x>` | `<y>` |
| Product | `<e.g. deflection rate>` | `<x>` | `<y>` |
| Model | `<e.g. groundedness>` | `<x>` | `<y>` |

**Ship threshold:** `<explicit, e.g. "groundedness ≥ 0.85 AND deflection ≥ 60% at p95 < 2s">`

## 5. Scope
- **In scope:** `<...>`
- **Out of scope (for now):** `<...>`
- **Thin first slice:** `<the smallest end-to-end version we will ship first>`

## 6. Constraints & NFRs
| Constraint | Requirement |
| --- | --- |
| Latency | `<interactive < 2s / batch / ...>` |
| Cost | `<budget per request and per month>` |
| Privacy / compliance | `<PII, regulations, residency>` |
| Accuracy tolerance | `<cost of a wrong answer>` |
| Explainability | `<needed? how much?>` |
| Scale | `<requests/sec, corpus size, growth>` |

## 7. Top risks
*Seed the [Risk Assessment](09-risk-assessment.md).*

| Risk | Likelihood | Impact | Owner |
| --- | --- | --- | --- |
| `<e.g. hallucination>` | `<L/M/H>` | `<L/M/H>` | `<name>` |

## 8. Stakeholders & sign-off
| Name | Role | Decision | Date |
| --- | --- | --- | --- |
| `<name>` | `<role>` | `<Approve/Reject>` | `<date>` |

---
*Example: [SupportGenie Project Charter](../sample-project/docs/01-project-charter.md).*
