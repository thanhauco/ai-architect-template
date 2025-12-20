# 04 · Model Development

> **Purpose:** Build the approach you chose in experimentation into a clean, reproducible,
> production-bound system — pipelines, prompts, retrieval, training, and interfaces.

This is where a promising prototype becomes maintainable software. The emphasis shifts from
*learning fast* to *building right*.

## Why it matters

- Production AI is mostly software engineering wrapped around a model.
- Reproducibility and modularity here determine how painful operations will be later.
- A clean [Solution Design Doc](../templates/03-solution-design-doc.md) prevents the team
  from re-deriving decisions every sprint.

## Key activities

### 1. Write the solution design
Before building, document the target architecture: components, data flow, interfaces,
external dependencies, and the failure/fallback behavior. Use the
[Solution Design Doc](../templates/03-solution-design-doc.md) and the relevant
[reference architecture](architecture/README.md).

### 2. Build modular, testable components
Separate concerns so each piece can be tested and replaced:

```mermaid
flowchart LR
    IN[Input handling
    + validation] --> PRE[Preprocessing /
    feature or context build]
    PRE --> CORE[Model / inference
    core]
    CORE --> POST[Post-processing /
    guardrails]
    POST --> OUT[Response +
    citations / scores]
```

- **Input handling:** validation, auth, rate limiting, schema enforcement.
- **Preprocessing:** feature computation (classic ML) or retrieval + context assembly (RAG).
- **Core:** the model call — local model, hosted LLM, or training loop.
- **Post-processing:** output parsing, guardrails, citation/grounding checks, formatting.

### 3. Make it reproducible
- Pin dependencies and model/version identifiers.
- Version data and prompts alongside code.
- Seed randomness where it matters; record seeds.
- Containerize the runtime so "works on my machine" becomes "works everywhere."

### 4. Engineer the core technique
- **Classic ML:** training script, hyperparameters from experimentation, model serialization,
  a feature pipeline shared with serving.
- **Prompting / RAG:** version-controlled prompt templates, retrieval pipeline, context
  window budgeting, structured output schemas. See [prompt engineering](patterns/prompt-engineering.md).
- **Fine-tuning:** training config, checkpoints, the base-model contract, and a documented
  path to re-train. See [fine-tuning architecture](architecture/fine-tuning.md).

### 5. Add guardrails and fallbacks
Decide what happens when things go wrong *before* they do:
- Input validation and prompt-injection defenses ([security pattern](patterns/security-and-privacy.md)).
- Output validation (schema, safety, grounding) with a safe default on failure.
- Graceful degradation (cached answer, "I don't know", human handoff).

### 6. Document the model
Produce a [Model Card](../templates/06-model-card.md): intended use, training data, metrics,
limitations, and ethical considerations. This is essential for review and for future maintainers.

## What "good" looks like

- [ ] A [Solution Design Doc](../templates/03-solution-design-doc.md) describes components and data flow.
- [ ] Code is modular, with unit tests on non-model logic (parsing, retrieval, guardrails).
- [ ] The whole pipeline is reproducible from pinned versions and containerized.
- [ ] Prompts/configs are version-controlled, not hard-coded inline magic.
- [ ] Guardrails and fallbacks are implemented and tested.
- [ ] A [Model Card](../templates/06-model-card.md) is written.

## Anti-patterns

| Anti-pattern | Why it hurts | Instead |
| --- | --- | --- |
| Notebook-to-prod copy-paste | Unmaintainable, untested | Refactor into modules + tests |
| Hard-coded prompts scattered in code | Impossible to evaluate or change safely | Version prompts as assets |
| Training/serving skew | Offline ≠ online behavior | Share one feature/context pipeline |
| No fallback path | One bad output takes down UX | Safe defaults + degradation |
| "We'll document later" | Knowledge lost when people leave | Model card + design doc as you build |

## Artifacts

- **[Solution Design Doc](../templates/03-solution-design-doc.md)**
- **[Model Card](../templates/06-model-card.md)**
- Supporting **[ADRs](../templates/02-architecture-decision-record.md)** for build-time decisions.

See completed examples: [SupportGenie Solution Design](../sample-project/docs/02-solution-design.md),
[Model Card](../sample-project/docs/model-card.md).

---

Previous: **[← 03 · Experimentation](03-experimentation.md)** · Next: **[05 · Evaluation →](05-evaluation.md)**
