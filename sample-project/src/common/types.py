"""Core data types shared across ingestion, retrieval, the API, and the eval harness.

Keeping these in one place is what lets the *same* objects flow through the whole pipeline and
the evaluation harness — a small but important piece of
[loop engineering](../../../docs/patterns/harness-and-loop-engineering.md).
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Chunk:
    """A retrievable unit of the knowledge base."""

    chunk_id: str
    doc_id: str
    title: str
    url: str
    text: str
    source_type: str = "public"  # public | internal


@dataclass
class RetrievedChunk:
    """A chunk plus the score that retrieval/reranking assigned to it."""

    chunk: Chunk
    score: float


@dataclass(frozen=True)
class Citation:
    doc_id: str
    title: str
    url: str


@dataclass
class Answer:
    """The system's response to a question."""

    text: str
    citations: list[Citation] = field(default_factory=list)
    confident: bool = False
    handoff: bool = False
    used_chunk_ids: list[str] = field(default_factory=list)
    model_version: str = "supportgenie-rag@1.4.0-skeleton"


@dataclass
class EvalCase:
    """One frozen evaluation case from the test set."""

    id: str
    question: str
    topic: str
    gold_doc_ids: list[str] = field(default_factory=list)
    expected_substrings: list[str] = field(default_factory=list)
    out_of_scope: bool = False


@dataclass
class CaseResult:
    """The outcome of running the system on one EvalCase, with scores attached."""

    case: EvalCase
    answer: Answer
    retrieved_doc_ids: list[str]
    scores: dict[str, float] = field(default_factory=dict)
