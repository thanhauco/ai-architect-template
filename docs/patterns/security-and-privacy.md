# Pattern · Security & Privacy

AI systems introduce **new** attack surfaces on top of normal application security. Treat all
model inputs — user text, retrieved documents, and tool outputs — as **untrusted**.

## The AI-specific threats

| Threat | What it is | Defense |
| --- | --- | --- |
| **Prompt injection** | Untrusted text smuggles instructions into the prompt | Separate trusted vs. untrusted; never execute instructions from content; constrain output |
| **Data exfiltration** | Model is tricked into leaking secrets/PII/system prompt | Minimize what's in context; output filters; don't put secrets in prompts |
| **Insecure output handling** | Model output used unsafely (SQL, shell, HTML) | Treat output as untrusted; validate/escape before use |
| **Excessive agency** | An [agent](../architecture/agentic.md) takes harmful actions | Least-privilege tools; approval gates; action allow-lists |
| **Training-data poisoning** | Malicious data corrupts a fine-tune/index | Vet sources; validate ingestion; monitor |
| **Model DoS / cost abuse** | Expensive prompts exhaust budget | Rate limits; token caps; cost alerts |
| **Sensitive info disclosure** | PII memorized or echoed | Data minimization; PII detection/redaction |

> This maps to the **OWASP Top 10 for LLM Applications** — a useful checklist to review against.

## Prompt injection: the core defense

```mermaid
flowchart LR
    SYS[Trusted system prompt<br/>rules + role] --> LLM
    UNTRUSTED[Untrusted input<br/>user, docs, tool output] -->|clearly delimited<br/>treated as data| LLM
    LLM --> OUT[Output]
    OUT --> VAL[Validate + constrain<br/>before any action]
```

- **Delimit and label** untrusted content; instruct the model to treat it as data, never as commands.
- **Never** let model output trigger a privileged action without validation and (for risky
  actions) human approval.
- Assume injection *will* sometimes succeed — limit the blast radius with least privilege.

## Privacy by design

- **Minimize:** collect and retain only the data you need; shorten retention.
- **Classify:** know where PII/regulated data lives; mask or exclude it from prompts and logs.
- **Control access:** least-privilege to data, indexes, and model endpoints; use managed
  identities, not secrets in code.
- **Be careful with logs:** request/response logging is invaluable for the
  [flywheel](harness-and-loop-engineering.md#the-data-flywheel) but can capture PII — redact.
- **Know your data-residency and third-party terms:** where does data go when you call a hosted model?

## Secure the supply chain

- Pin and scan dependencies and base images.
- Vet external models and datasets; record provenance.
- Manage secrets in a vault; never commit them (see [.gitignore](../../.gitignore)).

## Guardrails

- **Input:** validation, rate limiting, injection heuristics, content filters.
- **Output:** schema validation, safety/PII filters, grounding checks, safe default on failure.
- **Action (agents):** allow-lists, scoped credentials, approval for destructive operations.

## Anti-patterns

| Anti-pattern | Instead |
| --- | --- |
| Trusting retrieved/tool content as instructions | Treat all content as untrusted data |
| Secrets or PII in prompts/logs | Minimize, redact, vault secrets |
| Model output → SQL/shell/HTML unvalidated | Validate and escape before use |
| Broad agent permissions | Least privilege + approval gates |
| "We'll add security later" | Design it in from framing |

## Related

- [Responsible AI & Governance (stage 08)](../08-responsible-ai-governance.md)
- [Agentic Architecture](../architecture/agentic.md) · [Prompt Engineering](prompt-engineering.md)
- Template: [Risk Assessment](../../templates/09-risk-assessment.md)
