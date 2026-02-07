# Pattern · Prompt Engineering

Prompts are **code**: version them, test them, and evaluate changes. Treating a prompt as a
disposable string is the single most common cause of flaky LLM systems.

## Principles

1. **Be explicit.** State the role, the task, the constraints, and the output format. Models
   are not mind readers.
2. **Show, don't just tell.** A few good examples (few-shot) often beat paragraphs of instructions.
3. **Constrain the output.** Ask for a specific schema (JSON, fields) and validate it.
4. **Ground claims.** For factual answers, require sources/citations (pairs naturally with
   [RAG](../architecture/rag.md)).
5. **Give an escape hatch.** Tell the model to say "I don't know" rather than guess.

## Anatomy of a robust prompt

```text
[Role]        You are a support assistant for ACME Cloud.
[Task]        Answer the user's question using ONLY the provided context.
[Constraints] - Cite the source id for every claim, e.g. [doc:123].
              - If the context does not contain the answer, say you don't know.
              - Be concise: max 4 sentences.
[Format]      Return JSON: {"answer": string, "citations": string[], "confident": boolean}
[Context]     {{retrieved_chunks}}
[Question]    {{user_question}}
```

## Techniques, and when to use them

| Technique | Use it for | Note |
| --- | --- | --- |
| Zero-shot | Simple, well-known tasks | Cheapest; try first |
| Few-shot | Format/edge cases matter | Examples must be correct and representative |
| Chain-of-thought | Reasoning/multi-step | Keep reasoning out of user-facing output |
| Decomposition | Complex tasks | Break into sub-prompts/steps |
| Structured output | Anything machine-consumed | Enforce + validate a schema |
| Role/system priming | Consistent persona & rules | Put durable rules in the system prompt |

## Engineering prompts as assets

- **Store prompts in version control** as templates with named variables — not inline literals.
- **Version them** and tie each production response to the prompt version that produced it.
- **Test them**: maintain a small suite of input→expected-property cases and run it in CI via
  the [evaluation harness](harness-and-loop-engineering.md).
- **Review changes** like code; a "tiny wording tweak" can swing behavior.

## Defensive prompting

- Separate **trusted instructions** from **untrusted input** (user text, retrieved docs,
  tool output). Never let untrusted content silently become instructions — see
  [Security & Privacy](security-and-privacy.md) for prompt-injection defenses.
- Validate and constrain outputs before acting on them.

## Anti-patterns

| Anti-pattern | Instead |
| --- | --- |
| Prompts hard-coded across the codebase | Centralize as versioned templates |
| "Prompt golf" with no evaluation | Measure every change on a test set |
| Mega-prompts that do everything | Decompose into focused steps |
| Trusting freeform output | Enforce + validate a schema |
| Putting secrets/PII in prompts | Minimize; redact; see security pattern |

## Related

- [Evaluation Patterns](evaluation-patterns.md) · [Harness & Loop Engineering](harness-and-loop-engineering.md)
- [RAG Architecture](../architecture/rag.md) · [Fine-tuning](../architecture/fine-tuning.md)
