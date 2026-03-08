# Templates

Copy-paste, fill-in-the-blank documents for an AI project. Each one maps to a lifecycle stage
and has a completed example in the [SupportGenie sample project](../sample-project/README.md).

## How to use

1. Copy the template you need into your own project's `docs/` folder.
2. Replace every `<placeholder>` and delete the *italic guidance* notes.
3. Keep it short. A living one-pager beats a perfect document no one reads.
4. Review and version it like code.

## The set

| # | Template | Stage | Purpose |
| --- | --- | --- | --- |
| 01 | [Project Charter](01-project-charter.md) | [Framing](../docs/01-problem-framing.md) | Align on problem, scope, metrics, risks |
| 02 | [Architecture Decision Record](02-architecture-decision-record.md) | Cross-cutting | Record one significant decision and its trade-offs |
| 03 | [Solution Design Doc](03-solution-design-doc.md) | [Model Dev](../docs/04-model-development.md) | Describe components, data flow, interfaces |
| 04 | [Dataset Datasheet](04-dataset-datasheet.md) | [Data](../docs/02-data-engineering.md) | Document a dataset's origin, content, and caveats |
| 05 | [Experiment Log](05-experiment-log.md) | [Experimentation](../docs/03-experimentation.md) | Track runs, configs, and results |
| 06 | [Model Card](06-model-card.md) | [Model Dev](../docs/04-model-development.md) | Document a model's use, metrics, and limits |
| 07 | [Evaluation Report](07-evaluation-report.md) | [Evaluation](../docs/05-evaluation.md) | State the ship / no-ship decision with evidence |
| 08 | [Deployment Runbook](08-deployment-runbook.md) | [Deployment](../docs/06-deployment-mlops.md) | Release, rollback, and incident steps |
| 09 | [Risk Assessment](09-risk-assessment.md) | [Governance](../docs/08-responsible-ai-governance.md) | Identify, rate, and mitigate risks |
| 10 | [Responsible AI Checklist](10-responsible-ai-checklist.md) | [Governance](../docs/08-responsible-ai-governance.md) | Pre-launch responsible-AI review |

## Principle

> **Documents are interfaces.** A good template captures a decision once so the team can move
> on without re-litigating it. Match the document's weight to the project's risk.
