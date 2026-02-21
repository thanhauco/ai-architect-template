# Model Card — `<Model Name / Version>`

> *From [model development](../docs/04-model-development.md). Documents what a model is, how it was
> built, how it performs, and where it must not be used. Inspired by "Model Cards" (Mitchell et al.).*

| Field | Value |
| --- | --- |
| Model name / version | `<name vX.Y>` |
| Type | `<classifier / fine-tuned LLM / RAG pipeline / embedding model>` |
| Owner | `<name/team>` |
| Date | `<YYYY-MM-DD>` |
| Status | `<experimental / production>` |

## 1. Intended use
- **Primary use case:** `<what it is for>`
- **Intended users:** `<who>`
- **Out-of-scope / prohibited uses:** `<where it must not be used>`

## 2. How it works
*Architecture and approach in a few sentences. Link the [Solution Design](03-solution-design-doc.md).*

`<...>`

## 3. Training / build data
- **Data:** `<datasets used>` — see [Datasheet](04-dataset-datasheet.md).
- **For fine-tunes:** `<base model, method (LoRA/SFT/DPO), data size>`
- **For RAG:** `<corpus, embedding model, index>`

## 4. Evaluation
*Headline metrics on the frozen test set, sliced by segment. Link the full
[Evaluation Report](07-evaluation-report.md).*

| Metric | Overall | `<segment A>` | `<segment B>` | Bar |
| --- | --- | --- | --- | --- |
| `<groundedness>` | `<x>` | `<x>` | `<x>` | `<y>` |
| `<recall@k>` | `<x>` | `<x>` | `<x>` | `<y>` |

- **Cost / latency:** `<$/req, p95>`

## 5. Limitations
*Where it underperforms; known failure modes; conditions to avoid.*

- `<...>`

## 6. Ethical considerations & risks
*Bias, safety, privacy, misuse potential. Link the [Risk Assessment](09-risk-assessment.md) and
[Responsible AI Checklist](10-responsible-ai-checklist.md).*

- `<...>`

## 7. Maintenance
- **Re-training / refresh trigger:** `<drift threshold / schedule>`
- **Monitoring:** `<what is watched in prod>` — see [monitoring](../docs/07-monitoring-observability.md).
- **Contact:** `<owner>`

---
*Example: [SupportGenie Model Card](../sample-project/docs/model-card.md).*
