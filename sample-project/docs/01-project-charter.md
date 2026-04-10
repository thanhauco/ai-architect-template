# Project Charter — SupportGenie

> *Completed example of the [Project Charter template](../../templates/01-project-charter.md).*

| Field | Value |
| --- | --- |
| Status | Approved |
| Owner | Priya Nair, AI Product Lead |
| Stakeholders | Customer Support Ops, Trust & Safety, Platform Eng, Legal |
| Last updated | 2026-02-10 |

## 1. Problem statement
> Today, **ACME Cloud customers and support agents** find answers to product questions by
> **searching scattered docs and waiting in a ticket queue**, which is **slow and
> inconsistent** (median first response 6h). We want to **provide an AI assistant that answers
> grounded questions instantly with citations** so that **customers self-serve common issues
> and agents resolve tickets faster**.

## 2. Problem type
**Generation / Q&A** grounded in a private knowledge base → a [RAG](../../docs/architecture/rag.md)
system. Not pure generation: every answer must be traceable to ACME's documentation.

## 3. Why AI (and the non-AI baseline)
- **Baseline:** the existing keyword search over docs + a static FAQ. Measured **self-serve
  resolution: 22%**; the rest become tickets. Keyword search fails on natural-language questions.
- **AI is justified:** high volume (~9,000 support questions/week), highly repetitive (top 100
  intents cover ~70% of volume), error-tolerant *with* citations and human handoff, and hard to
  script because questions are phrased in countless ways.

## 4. Success metrics
| Layer | Metric | Current | Target |
| --- | --- | --- | --- |
| Business | Cost per resolved question | $4.10 | ≤ $1.80 |
| Business | Median first response time | 6h | < 1 min (assisted) |
| Product | Ticket deflection (self-serve) | 22% | ≥ 60% |
| Product | Answer acceptance (CSAT thumbs-up) | n/a | ≥ 75% |
| Model | Groundedness | n/a | ≥ 0.85 |
| Model | Retrieval recall@5 | n/a | ≥ 0.90 |

**Ship threshold:** groundedness ≥ 0.85 **AND** recall@5 ≥ 0.90 **AND** p95 latency < 2.0s
**AND** cost/query ≤ $0.02, with deflection ≥ 60% validated in canary.

## 5. Scope
- **In scope:** English-language product & billing questions answered from the public docs +
  internal KB; citations; human handoff; an agent-assist surface in the ticketing tool.
- **Out of scope (for now):** taking actions on accounts (refunds, restarts), non-English
  languages, voice, and anything requiring authentication beyond read-only ticket status.
- **Thin first slice:** answer top-50 intents from the public docs in the help-center widget,
  with citations and handoff. Ship to canary, then expand the corpus and surfaces.

## 6. Constraints & NFRs
| Constraint | Requirement |
| --- | --- |
| Latency | Interactive: p95 < 2.0s (streamed) |
| Cost | ≤ $0.02 / query; ≤ $6k / month at projected volume |
| Privacy / compliance | No training on customer PII; GDPR; data residency in EU + US regions |
| Accuracy tolerance | A wrong-but-confident answer is costly → grounding + refusal required |
| Explainability | Every answer cites sources the user can open |
| Scale | ~9k questions/week now; design for 5× growth |

## 7. Top risks
| Risk | Likelihood | Impact | Owner |
| --- | --- | --- | --- |
| Hallucinated/ungrounded answer | M | H | AI Product Lead |
| Retrieval misses the right doc | M | H | ML Eng |
| Prompt injection via KB or user input | M | M | Security |
| PII leakage into prompts/logs | L | H | Privacy |
| Cost overrun at scale | M | M | Platform Eng |

Full analysis: [Risk Assessment](risk-assessment.md).

## 8. Stakeholders & sign-off
| Name | Role | Decision | Date |
| --- | --- | --- | --- |
| Priya Nair | AI Product Lead | Approve | 2026-02-10 |
| Marco Reyes | Support Ops Director | Approve | 2026-02-10 |
| Lena Ofori | Trust & Safety | Approve w/ conditions (RAI review pre-launch) | 2026-02-11 |
