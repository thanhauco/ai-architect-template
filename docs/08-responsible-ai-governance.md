# 08 · Responsible AI & Governance

> **Purpose:** Ensure the system is safe, fair, private, secure, and accountable. This is not
> a final checkpoint — it runs across **every** stage of the lifecycle.

Responsible AI is both an ethical obligation and a practical risk-management discipline. Done
well, it prevents incidents, builds trust, and is increasingly a legal requirement.

## Why it matters

- AI systems can cause real harm at scale: biased decisions, privacy breaches, harmful or
  false outputs, and security exploits.
- Regulation (e.g., the EU AI Act and sector rules) increasingly mandates documentation,
  risk assessment, and human oversight.
- Trust is a prerequisite for adoption. One viral failure can end a product.

## The pillars

```mermaid
mindmap
  root((Responsible AI))
    Fairness
      Bias testing
      Representative data
      Segment evaluation
    Reliability & Safety
      Guardrails
      Graceful failure
      Human oversight
    Privacy & Security
      Data minimization
      PII handling
      Prompt-injection defense
    Transparency
      Model cards
      Explainability
      Citations
    Accountability
      Ownership
      Audit trails
      Risk acceptance
```

### Fairness
- Test performance across demographic and meaningful segments (see [evaluation](05-evaluation.md) slicing).
- Use representative data; document known gaps in the [Dataset Datasheet](../templates/04-dataset-datasheet.md).
- Watch for proxies that encode protected attributes.

### Reliability & Safety
- Define unacceptable outputs and block them with guardrails.
- Fail safe: when unsure, refuse, hand off to a human, or return a conservative default.
- Keep a human in the loop for high-stakes decisions (automation bias is real).

### Privacy & Security
- Minimize data collection and retention; classify and protect PII.
- Defend against prompt injection, data exfiltration, and model/output manipulation — see
  [security & privacy pattern](patterns/security-and-privacy.md).
- Follow least-privilege for data and infrastructure access.

### Transparency
- Publish a [Model Card](../templates/06-model-card.md): intended use, limits, and metrics.
- Provide citations/sources for generated claims (RAG makes this natural).
- Be clear with users that they are interacting with AI.

### Accountability
- Name an owner for the system and its risks.
- Keep audit trails: who deployed what, when, and which version served each decision.
- Record explicit, time-bound **risk acceptances** for residual risks.

## Governance across the lifecycle

| Stage | Responsible-AI activity |
| --- | --- |
| Problem Framing | Assess potential harms; decide if AI is appropriate at all |
| Data Engineering | Consent, licensing, PII handling, representativeness |
| Experimentation | Test for bias and safety, not just accuracy |
| Model Development | Build guardrails, fallbacks, and explainability in |
| Evaluation | Safety, fairness, and robustness evals; sliced results |
| Deployment | Access control, audit logging, secure secrets |
| Monitoring | Watch for emergent bias, abuse, and drift |

## A lightweight governance process

1. **Triage risk level** at framing (low / medium / high impact).
2. **Assess** with a [Risk Assessment](../templates/09-risk-assessment.md) proportional to the level.
3. **Review** before launch using the [Responsible AI Checklist](../templates/10-responsible-ai-checklist.md).
4. **Accept residual risk** explicitly, with an owner and an expiry date.
5. **Re-review** when the system or its context changes materially.

> **Tip:** Match the process weight to the risk. A spam filter and a loan-approval model do
> not need the same level of scrutiny.

## What "good" looks like

- [ ] Potential harms were assessed at framing and revisited at launch.
- [ ] A [Risk Assessment](../templates/09-risk-assessment.md) exists, sized to the risk level.
- [ ] Safety and fairness are evaluated, not assumed.
- [ ] PII and security are handled with documented controls.
- [ ] A [Model Card](../templates/06-model-card.md) documents intended use and limitations.
- [ ] A named owner and audit trail exist.
- [ ] Residual risks are explicitly accepted with owners and expiry dates.
- [ ] The [Responsible AI Checklist](../templates/10-responsible-ai-checklist.md) is completed.

## Anti-patterns

| Anti-pattern | Why it hurts | Instead |
| --- | --- | --- |
| "Ethics review at the end" | Too late to fix design flaws | Govern across every stage |
| One-size-fits-all process | Heavy on low risk, light on high | Proportional governance |
| Accuracy-only evaluation | Masks bias and safety gaps | Evaluate fairness + safety |
| No named owner | Nobody accountable in an incident | Assign ownership |
| Undocumented risk acceptance | Hidden liabilities | Explicit, time-bound sign-off |

## Artifacts

- **[Risk Assessment](../templates/09-risk-assessment.md)**
- **[Responsible AI Checklist](../templates/10-responsible-ai-checklist.md)**
- **[Model Card](../templates/06-model-card.md)** (shared with model development)

See completed examples: [SupportGenie Responsible AI](../sample-project/docs/08-responsible-ai.md),
[Risk Assessment](../sample-project/docs/risk-assessment.md).

---

Previous: **[← 07 · Monitoring & Observability](07-monitoring-observability.md)** ·
Back to: **[00 · Lifecycle](00-ai-project-lifecycle.md)**
