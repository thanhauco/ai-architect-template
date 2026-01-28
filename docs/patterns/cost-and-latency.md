# Pattern · Cost & Latency

AI systems can be slow and expensive by default. Cost and latency are **architecture
concerns**, not afterthoughts — design for them and monitor them like any other SLO.

## Why it matters

- Token-based pricing means cost scales with usage *and* with prompt/response length.
- Multi-step ([agentic](../architecture/agentic.md)) systems multiply both cost and latency.
- Users abandon slow experiences; finance abandons expensive ones.

## The levers

### Reduce work
| Lever | Effect | Note |
| --- | --- | --- |
| **Caching** | Skip repeated work entirely | Exact-match and **semantic** caching for common queries |
| **Right-size the model** | Cheaper + faster per call | Use the smallest model that passes the [bar](harness-and-loop-engineering.md) |
| **Shorten context** | Fewer input tokens | Better retrieval/reranking beats stuffing context |
| **Cap output** | Fewer output tokens | Set `max_tokens`; ask for concise formats |
| **Route by difficulty** | Spend big only when needed | Small model first, escalate on low confidence |

### Hide latency
| Lever | Effect | Note |
| --- | --- | --- |
| **Streaming** | Lower *perceived* latency | Stream tokens; users see progress immediately |
| **Parallelize** | Lower wall-clock | Fire independent retrieval/tool calls concurrently |
| **Async + queues** | Smooth load | For non-interactive work, go batch/streaming |
| **Speculative/prefetch** | Overlap steps | Start likely next steps early where safe |

### Spend less per token
- Use **batch APIs** for offline workloads (often much cheaper).
- Prefer **smaller or distilled** models for narrow tasks ([fine-tuning](../architecture/fine-tuning.md)).
- Negotiate/region-optimize hosted model usage; consider self-hosting at high volume.

## A cost/latency budget

Set explicit targets in [problem framing](../01-problem-framing.md) and enforce them in the
[harness](harness-and-loop-engineering.md):

```text
p95 latency      ≤ 2.0 s   (interactive)
cost / request   ≤ $0.02
cost / month     ≤ $X at N requests/day
```

A change that improves quality but blows the latency or cost budget is a **failed** change —
the harness should report all three together.

## Measure, then optimize

- Instrument **tokens, cost, and latency per request** with the model/prompt version.
- Watch p50/p95/**p99** — tail latency is what users remember.
- Alert on cost anomalies: a retry loop or a prompt-size regression is a budget incident.
  See [Monitoring](../07-monitoring-observability.md).

> **Warning:** Don't optimize blind. Profile where time and tokens actually go (retrieval vs.
> generation vs. tool calls) before cutting. Premature optimization hurts quality for no gain.

## Anti-patterns

| Anti-pattern | Instead |
| --- | --- |
| Biggest model for every call | Right-size; route by difficulty |
| Stuffing the whole corpus into context | Retrieve + rerank the few best chunks |
| No caching | Cache common and semantically-similar queries |
| Ignoring tail latency | Track and budget p95/p99 |
| No cost monitoring | Per-request cost metrics + budget alerts |

## Related

- [Harness & Loop Engineering](harness-and-loop-engineering.md) — budget as a release gate.
- [Monitoring](../07-monitoring-observability.md) · [Agentic Architecture](../architecture/agentic.md)
