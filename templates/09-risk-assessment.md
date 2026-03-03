# Risk Assessment — `<Project Name>`

> *Part of [responsible AI & governance](../docs/08-responsible-ai-governance.md). Size the effort
> to the project's risk level. Revisit when the system or its context changes materially.*

| Field | Value |
| --- | --- |
| Risk level | `<low / medium / high impact>` |
| Owner | `<name>` |
| Last reviewed | `<YYYY-MM-DD>` |
| Next review | `<date / trigger>` |

## 1. System & context
*What the system does, who it affects, and the stakes of a wrong output.*

`<...>`

## 2. Risk register
*Rate each risk before and after mitigation. Likelihood × Impact on a `<L/M/H>` scale.*

| # | Risk | Category | Likelihood | Impact | Mitigation | Residual | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | `<hallucinated answer>` | Reliability | `<M>` | `<H>` | `<grounding + refusal + eval>` | `<L>` | `<name>` |
| R2 | `<biased outcome>` | Fairness | `<...>` | `<...>` | `<sliced eval, balanced data>` | `<...>` | `<name>` |
| R3 | `<PII leakage>` | Privacy | `<...>` | `<...>` | `<minimize, redact, filter>` | `<...>` | `<name>` |
| R4 | `<prompt injection>` | Security | `<...>` | `<...>` | `<untrusted input handling>` | `<...>` | `<name>` |
| R5 | `<cost overrun>` | Operational | `<...>` | `<...>` | `<budgets, caps, alerts>` | `<...>` | `<name>` |
| R6 | `<automation bias>` | Human factors | `<...>` | `<...>` | `<human-in-the-loop>` | `<...>` | `<name>` |

*Categories: Reliability, Fairness, Privacy, Security, Operational, Human factors, Legal/Compliance.*

## 3. Risk matrix
```text
Impact →        Low        Medium       High
Likelihood
   High        Monitor     Mitigate     Mitigate now
   Medium      Accept      Monitor      Mitigate
   Low         Accept      Accept       Monitor
```

## 4. Residual risk acceptance
*Explicit, time-bound sign-off for risks you accept rather than fully mitigate.*

| Risk | Accepted by | Rationale | Expires |
| --- | --- | --- | --- |
| `<R#>` | `<name/role>` | `<why acceptable>` | `<date>` |

## 5. Monitoring & triggers
*Which risks are watched in production, and what triggers a re-assessment.*

- `<risk>` → `<signal/alert>` → `<action>`
- Re-assess when: `<new data source, scope change, incident, regulation>`

---
*Example: [SupportGenie Risk Assessment](../sample-project/docs/risk-assessment.md).*
