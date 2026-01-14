# Agentic Architecture

Systems where an LLM **plans and acts** over multiple steps, using tools, memory, and
feedback to accomplish a goal. Use it when a task needs decomposition, external actions, and
adaptation — not a single prompt.

## When to use it (and when not to)

**Use it when:**
- The task requires **multiple steps** whose order depends on intermediate results.
- The system must **call tools** (search, APIs, code, databases) to make progress.
- The path can't be fully scripted in advance.

**Avoid it when:**
- A single prompt or [RAG](rag.md) call suffices — agents add latency, cost, and failure modes.
- The task is high-stakes and intolerant of compounding errors without strong guardrails.

> **Warning:** Autonomy multiplies capability *and* risk. Each added step is another chance
> to go wrong, and errors compound. Earn autonomy with evaluation.

## The shape

```mermaid
flowchart TD
    GOAL[Goal / user request] --> PLAN[Plan / reason]
    PLAN --> ACT[Select + call a tool]
    ACT --> TOOLS{Tools}
    TOOLS --> SEARCH[RAG / search]
    TOOLS --> API[Business APIs]
    TOOLS --> CODE[Code / compute]
    TOOLS --> DB[(Databases)]
    SEARCH --> OBS[Observe result]
    API --> OBS
    CODE --> OBS
    DB --> OBS
    OBS --> CHECK{Goal met?}
    CHECK -->|No, and within limits| PLAN
    CHECK -->|Yes| FINAL[Finalize answer / action]
    CHECK -->|Limit hit| STOP[Stop + escalate]
    MEM[(Memory)] -. read/write .- PLAN
```

## Core components

| Component | Responsibility | Key concern |
| --- | --- | --- |
| Planner/reasoner | Decide the next step | Loops, dead-ends, over-planning |
| Tools | Act on the world | Schema clarity, error handling, permissions |
| Memory | Carry state across steps | Relevance, growth, privacy |
| Orchestrator | Run the loop, enforce limits | **Step/time/cost caps**, retries |
| Guardrails | Constrain actions + outputs | Approval gates for risky actions |

## Patterns of agency (least → most autonomy)

1. **Chain / pipeline** — fixed sequence of steps. Predictable; not really "agentic."
2. **Router** — classify the request, dispatch to the right tool/skill.
3. **Tool-calling loop** — model chooses tools until done (the diagram above).
4. **Plan-and-execute** — make a plan, then execute steps, replanning as needed.
5. **Multi-agent** — specialized agents collaborate (researcher, coder, critic). Powerful but
   hardest to evaluate and debug.

Choose the **least** autonomy that solves the task.

## Controlling failure

- **Hard limits:** max steps, wall-clock timeout, and a token/cost budget per task.
- **Tool safety:** least-privilege credentials; validate every tool input/output; make
  destructive actions require explicit approval.
- **Loop detection:** stop on repeated states or no-progress.
- **Human-in-the-loop:** escalate on low confidence or high stakes.
- **Observability:** trace every step (thought → tool → result) for debugging and eval.

## Failure modes

| Failure | Symptom | Mitigation |
| --- | --- | --- |
| Compounding errors | Small early mistake derails the run | Verify intermediate steps; critic agent |
| Infinite/expensive loops | Burns budget, never finishes | Step + cost caps; loop detection |
| Tool misuse | Wrong/destructive calls | Schemas, validation, approval gates |
| Prompt injection via tool output | Hijacked behavior | Treat tool output as untrusted; sanitize |
| Unevaluable behavior | "It works on demos" | Trace-based eval on a task suite |

## Evaluation focus

Evaluate **task success rate**, steps-to-completion, cost per task, and tool-call correctness —
not just final-answer quality. Use **trace-based** evaluation. See
[evaluation patterns](../patterns/evaluation-patterns.md) and the
[harness](../patterns/harness-and-loop-engineering.md).

## Related

- [Security & Privacy](../patterns/security-and-privacy.md) — agents expand the attack surface.
- [Cost & Latency](../patterns/cost-and-latency.md) — multi-step runs are expensive by default.
