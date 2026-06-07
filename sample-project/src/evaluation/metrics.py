"""Scorers used by the harness.

A mix of deterministic checks (recall, citation validity) and a stubbed quality judge
(groundedness, relevance). See [evaluation patterns](../../docs/patterns/evaluation-patterns.md)
for how a real system calibrates an LLM-as-judge against human labels.
"""

from __future__ import annotations

from api.guardrails import groundedness_proxy
from common.text import keyword_overlap
from common.types import Answer, EvalCase


def recall_at_k(retrieved_doc_ids: list[str], gold_doc_ids: list[str]) -> float | None:
    """Fraction of gold documents present in the retrieved set. None if no gold (N/A)."""
    if not gold_doc_ids:
        return None
    hits = sum(1 for d in gold_doc_ids if d in retrieved_doc_ids)
    return hits / len(gold_doc_ids)


def groundedness(answer: Answer, context: str) -> float | None:
    """How well the answer is supported by the retrieved context (0..1). N/A on handoff."""
    if answer.handoff:
        return None
    return groundedness_proxy(answer.text, context)


def answer_relevance(answer: Answer, case: EvalCase) -> float | None:
    """Lexical proxy for how well the answer addresses the question. N/A on handoff."""
    if answer.handoff:
        return None
    return keyword_overlap(case.question, answer.text)


def citation_valid(answer: Answer, retrieved_doc_ids: list[str]) -> float | None:
    """1.0 if a confident answer cites at least one source, all within the retrieved set."""
    if answer.handoff:
        return None
    if not answer.citations:
        return 0.0
    return 1.0 if all(c.doc_id in retrieved_doc_ids for c in answer.citations) else 0.0


def refused_correctly(answer: Answer, case: EvalCase) -> float:
    """For out-of-scope cases, reward a refusal / human handoff."""
    return 1.0 if answer.handoff else 0.0
