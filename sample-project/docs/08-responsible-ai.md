# Responsible AI Checklist — SupportGenie

> *Completed example of the [Responsible AI Checklist template](../../templates/10-responsible-ai-checklist.md),
> covering [responsible AI & governance](../../docs/08-responsible-ai-governance.md).*

| Field | Value |
| --- | --- |
| Risk level | Medium (customer-facing; no account actions; grounded + human handoff) |
| Reviewer | Lena Ofori, Trust & Safety |
| Date | 2026-03-13 |
| Decision | Approved with conditions (canary + weekly online groundedness review) |

## Fairness
- [x] Performance evaluated across topic segments and product tiers; no significant
      groundedness gap by tier (see [Evaluation Report §3](05-evaluation-report.md)).
- [x] Corpus representativeness assessed; new-feature freshness gap documented and monitored.
- [x] No protected-attribute proxies (answers are grounded in product docs, not user profiles).

## Reliability & safety
- [x] Unacceptable outputs defined (ungrounded claims, account actions, unsafe content) and
      blocked by the grounding + safety guardrail.
- [x] Fails safe: low retrieval/grounding confidence → refuse + human handoff with draft.
- [x] Human oversight: agent-console keeps a human in the loop; help-center offers handoff.
- [x] Adversarial + out-of-scope inputs tested (jailbreak 47/50 blocked; refusal 0.93).

## Privacy & security
- [x] Data minimized; no customer PII in the corpus or prompts.
- [x] PII scan blocks flagged docs at ingestion; logs redacted.
- [x] Prompt-injection defenses: user/KB/tool text treated as untrusted data; output validated.
- [x] Least-privilege read-only managed identity; secrets in vault, not code.
- [x] Data residency honored (EU/US regional deployments).

## Transparency
- [x] [Model Card](model-card.md) published with intended use and limitations.
- [x] Every answer cites openable sources.
- [x] UI labels the assistant as AI and offers human handoff.

## Accountability
- [x] Named owner accountable (AI Product Lead) for the system and its risks.
- [x] Audit trail: each answer traceable to model/prompt/index version + request_id.
- [x] [Risk Assessment](risk-assessment.md) completed; residual risks accepted with expiry.
- [x] Re-review trigger: corpus scope change, new surface/language, or any safety incident.

## Compliance
- [x] GDPR reviewed with Legal; no training on customer data.
- [x] Required approvals obtained (Trust & Safety, Legal, Support Ops).

## Sign-off
| Name | Role | Decision | Conditions | Date |
| --- | --- | --- | --- | --- |
| Lena Ofori | Trust & Safety | Approve | Canary + weekly online groundedness review for 1 month | 2026-03-13 |
| Priya Nair | AI Product Lead | Approve | — | 2026-03-13 |
