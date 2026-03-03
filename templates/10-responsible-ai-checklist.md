# Responsible AI Checklist — `<Project Name>`

> *A pre-launch review for [responsible AI & governance](../docs/08-responsible-ai-governance.md).
> Proportional to risk: a spam filter and a loan model do not need the same scrutiny. Check each
> item or mark N/A with a reason.*

| Field | Value |
| --- | --- |
| Risk level | `<low / medium / high>` |
| Reviewer | `<name/role>` |
| Date | `<YYYY-MM-DD>` |
| Decision | `<Approved / Approved with conditions / Blocked>` |

## Fairness
- [ ] Performance evaluated across meaningful segments (not just overall).
- [ ] Training/eval data representativeness assessed; gaps documented.
- [ ] No proxies for protected attributes driving outcomes unjustifiably.

## Reliability & safety
- [ ] Unacceptable outputs defined and blocked by guardrails.
- [ ] System fails safe (refuse / default / human handoff) on low confidence.
- [ ] Human oversight in place for high-stakes decisions.
- [ ] Adversarial and out-of-scope inputs tested.

## Privacy & security
- [ ] Data minimized; retention and deletion defined.
- [ ] PII classified and handled (masked/excluded from prompts and logs).
- [ ] Prompt-injection and insecure-output-handling defenses in place.
- [ ] Least-privilege access; secrets in a vault, not code.
- [ ] Data residency and third-party model terms reviewed.

## Transparency
- [ ] [Model Card](06-model-card.md) published (intended use + limitations).
- [ ] Sources/citations provided for factual claims (where applicable).
- [ ] Users are informed they are interacting with AI.

## Accountability
- [ ] A named owner is accountable for the system and its risks.
- [ ] Audit trail: each decision traceable to model+prompt+config version.
- [ ] [Risk Assessment](09-risk-assessment.md) completed; residual risks accepted with expiry.
- [ ] Re-review trigger defined (scope/data/context change).

## Compliance
- [ ] Applicable regulations identified (e.g., sector rules, AI-specific law).
- [ ] Required documentation and approvals obtained.

## Sign-off
| Name | Role | Decision | Conditions | Date |
| --- | --- | --- | --- | --- |
| `<name>` | `<role>` | `<...>` | `<...>` | `<date>` |

---
*Example: [SupportGenie Responsible AI](../sample-project/docs/08-responsible-ai.md).*
