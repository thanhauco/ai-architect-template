# 01 · Problem Framing

> **Purpose:** Decide what decision the system improves, who it serves, how success is
> measured, and whether AI is even the right tool — *before* writing code.

This is the highest-leverage stage. A well-framed problem makes every later stage easier; a
poorly framed one guarantees expensive rework.

## Why it matters

- The most common cause of AI project failure is solving the wrong problem well.
- Success metrics defined here become the **evaluation bar** in stage 05.
- Constraints defined here drive the **architecture choice** in stage 04.

## Key activities

### 1. Identify the decision or task
Describe the concrete thing that gets better. Prefer a sentence of the form:

> "Today, **[user]** does **[task]** by **[current process]**, which is **[too slow / costly /
> inconsistent]**. We want to **[change]** so that **[outcome]**."

### 2. Classify the problem
Knowing the problem *type* narrows the architecture immediately.

| Type | Examples | Typical approach |
| --- | --- | --- |
| Classification | Spam, churn, intent detection | Classic ML / fine-tuned classifier |
| Regression / forecasting | Demand, price, ETA | Classic ML / time series |
| Ranking / recommendation | Search, feed, next-best-action | Retrieval + ranking models |
| Generation / Q&A | Summaries, assistants, copilots | LLM, often with [RAG](architecture/rag.md) |
| Extraction | Entities, fields from documents | Fine-tuned or prompted LLM |
| Agentic / orchestration | Multi-step task automation | [Agentic](architecture/agentic.md) systems |

### 3. Decide if AI is the right tool
AI is justified when the task is **valuable**, **repetitive**, **tolerant of some error**,
and **hard to express as fixed rules**. If a lookup table, a SQL query, or a regex solves
it, do that instead.

> **Warning:** "We should use AI" is not a requirement. Write down the rules-based baseline
> you are beating. If you can't beat it, ship the rules.

### 4. Define success metrics
Separate three layers and make sure they connect:

- **Business metric** — e.g., support cost per ticket, conversion rate, resolution time.
- **Product metric** — e.g., % of answers accepted, deflection rate, CSAT.
- **Model metric** — e.g., accuracy, F1, groundedness, retrieval recall@k.

A model that improves model metrics but not business metrics has not succeeded.

### 5. Map constraints and non-functional requirements
- **Latency** — interactive (<2s), near-real-time, or batch?
- **Cost** — budget per request and per month.
- **Privacy / compliance** — PII, regulated data, data residency.
- **Accuracy tolerance** — what is the cost of a wrong answer?
- **Explainability** — must a human understand *why*?
- **Volume & scale** — requests/sec, corpus size, growth.

### 6. Identify risks early
Capture the obvious failure modes now: hallucination, bias, data leakage, abuse, automation
bias. These feed the [Risk Assessment](../templates/09-risk-assessment.md) and
[Responsible AI Checklist](../templates/10-responsible-ai-checklist.md).

## What "good" looks like

- [ ] The decision/task is written in one or two plain-language sentences.
- [ ] The problem is classified into a known type.
- [ ] A non-AI baseline is documented and quantified.
- [ ] Business, product, and model metrics are defined and linked.
- [ ] A concrete success threshold exists ("≥ 85% groundedness AND ≥ 60% deflection").
- [ ] Latency, cost, privacy, and accuracy constraints are written down.
- [ ] Top risks are listed with owners.
- [ ] A [Project Charter](../templates/01-project-charter.md) is signed off by stakeholders.

## Anti-patterns

| Anti-pattern | Why it hurts | Instead |
| --- | --- | --- |
| Solution-first ("let's build an agent") | Locks in tech before understanding the need | Start from the decision |
| Vanity metrics | Improving accuracy that no one feels | Tie model → product → business metrics |
| No baseline | Can't tell if AI added value | Quantify the current process |
| Unbounded scope | Never ships | Define a thin first slice |
| Ignoring the cost of errors | Surprises in production | Quantify the worst-case wrong answer |

## Artifacts

- **[Project Charter](../templates/01-project-charter.md)** — the primary output of this stage.
- Initial **[Risk Assessment](../templates/09-risk-assessment.md)** entries.

See a completed example: [SupportGenie Project Charter](../sample-project/docs/01-project-charter.md).

---

Previous: **[← 00 · Lifecycle](00-ai-project-lifecycle.md)** · Next: **[02 · Data Engineering →](02-data-engineering.md)**
