# Solution Design Doc — `<Project Name>`

> *The output of [model development](../docs/04-model-development.md) planning. Describes HOW the
> system is built: components, data flow, interfaces, and failure behavior.*

| Field | Value |
| --- | --- |
| Status | `<Draft / Reviewed / Approved>` |
| Author | `<name>` |
| Reviewers | `<names>` |
| Last updated | `<YYYY-MM-DD>` |
| Related | [Charter](01-project-charter.md) · [ADRs](02-architecture-decision-record.md) |

## 1. Overview
*One paragraph: what the system does and the chosen [architecture](../docs/architecture/README.md)
(classic ML / RAG / agentic / fine-tuning / hybrid).*

## 2. Architecture
*A diagram (Mermaid) and a short description of each component and its responsibility.*

```mermaid
flowchart LR
    Client --> API[API]
    API --> CORE[<core: retrieval / model / pipeline>]
    CORE --> MODEL[<model / LLM>]
    CORE --> STORE[(<vector / feature store>)]
    API --> OBS[Telemetry]
```

| Component | Responsibility | Tech | Notes |
| --- | --- | --- | --- |
| `<API>` | `<...>` | `<...>` | `<...>` |
| `<Core>` | `<...>` | `<...>` | `<...>` |

## 3. Data flow
*Trace a request end to end: input → preprocessing/retrieval → model → post-processing → output.*

1. `<step>`
2. `<step>`

## 4. Interfaces / contracts
*Request/response schemas, key APIs, and external dependencies.*

```json
// Request
{ "<field>": "<type>" }
// Response
{ "<field>": "<type>" }
```

## 5. Models & prompts
- **Model(s):** `<name/version, hosted or local>` — see [Model Card](06-model-card.md).
- **Prompts:** `<where versioned>` — see [prompt engineering](../docs/patterns/prompt-engineering.md).
- **Config:** `<temperature, top-k, max tokens, …>`

## 6. Guardrails & fallbacks
| Failure | Detection | Fallback |
| --- | --- | --- |
| `<low retrieval confidence>` | `<score < t>` | `<refuse / human handoff>` |
| `<invalid output>` | `<schema check>` | `<safe default>` |
| `<dependency down>` | `<timeout/health>` | `<cache / degrade>` |

## 7. Evaluation & loop engineering
*How quality is measured and how the system improves. See
[Harness & Loop Engineering](../docs/patterns/harness-and-loop-engineering.md).*

- **Harness:** `<datasets, scorers, where it runs>`
- **Release gate:** `<thresholds enforced in CI>`
- **Feedback loop:** `<how prod failures + feedback re-enter the test set>`

## 8. Non-functional requirements
*Restate the targets from the [charter](01-project-charter.md): latency, cost, scale, privacy —
and how the design meets each.*

## 9. Security & privacy
*Data classification, secrets handling, and AI-specific threats. See
[security & privacy](../docs/patterns/security-and-privacy.md).*

## 10. Open questions
- `<...>`

---
*Example: [SupportGenie Solution Design](../sample-project/docs/02-solution-design.md).*
