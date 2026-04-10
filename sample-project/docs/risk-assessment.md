# Risk Assessment — SupportGenie

> *Completed example of the [Risk Assessment template](../../templates/09-risk-assessment.md),
> covering [responsible AI & governance](../../docs/08-responsible-ai-governance.md).*

| Field | Value |
| --- | --- |
| Risk level | Medium |
| Owner | Priya Nair, AI Product Lead |
| Last reviewed | 2026-03-13 |
| Next review | 2026-06-13 or on scope change |

## 1. System & context
Customer-facing RAG assistant answering ACME Cloud questions with citations. It cannot take
account actions. Wrong answers are mitigated by grounding, citations, refusal, and human
handoff — so the worst realistic case is a confidently-wrong informational answer, not a
destructive action.

## 2. Risk register
| # | Risk | Category | Likelihood | Impact | Mitigation | Residual | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | Hallucinated / ungrounded answer | Reliability | M | H | Hybrid retrieval, strict grounding prompt, grounding judge ≥ 0.7, citations, refusal | L | ML Eng |
| R2 | Retrieval misses the right doc | Reliability | M | H | Hybrid + reranking; recall@5 gate; handoff on low conf | L | ML Eng |
| R3 | Stale answer (new features) | Reliability | M | M | On-publish ingestion webhook; freshness alert; refuse on low conf | M | Data Eng |
| R4 | Prompt injection (user or KB) | Security | M | M | Untrusted-input handling; output validation; content delimiting | L | Security |
| R5 | PII leakage into prompt/logs | Privacy | L | H | No PII in corpus; ingestion PII scan; log redaction | L | Privacy |
| R6 | Cost overrun at scale | Operational | M | M | Token caps, small-candidate rerank, semantic cache, budget alerts | L | Platform |
| R7 | Automation bias (agents over-trust) | Human factors | M | M | Citations shown; "verify before sending"; agent stays in loop | M | Support Ops |
| R8 | Biased quality across tiers | Fairness | L | M | Topic/tier-sliced eval; no profile-based answers | L | AI Product |

## 3. Risk matrix
```text
Impact →        Low        Medium       High
Likelihood
   High        Monitor     Mitigate     Mitigate now
   Medium      Accept      R3,R6,R7     R1,R2 (mitigated→L)
   Low         Accept      R8           R5 (mitigated→L)
```

## 4. Residual risk acceptance
| Risk | Accepted by | Rationale | Expires |
| --- | --- | --- | --- |
| R3 (freshness) | Priya Nair | Low-volume new-feature gap; refusal + handoff prevent harm; webhook reduces window | 2026-06-13 |
| R7 (automation bias) | Marco Reyes | Agents retain final say; citations enable verification; monitored via feedback | 2026-06-13 |

## 5. Monitoring & triggers
- R1/R2 → online groundedness + handoff rate alerts → page on breach.
- R3 → index-freshness alert → prioritize ingestion.
- R6 → cost/hour alert → inspect tokens by version.
- **Re-assess when:** corpus scope expands, a new surface/language launches, the generator or
  embedding model changes, or any safety incident occurs.
