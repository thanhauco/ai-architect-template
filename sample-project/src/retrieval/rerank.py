"""Cross-encoder reranking (stub).

Hybrid retrieval is tuned for *recall* (don't miss the right chunk); reranking is tuned for
*precision* (put the best chunk first). A real reranker is a cross-encoder that jointly encodes
(query, chunk) — far more accurate than the bi-encoder retrieval score, but too expensive to run
over the whole corpus, so we only rerank the ``candidate_k`` shortlist.

STUB: this version scores by query-term coverage with a title bonus. Replace with a real
cross-encoder (e.g., a sentence-transformers model) in production.
"""

from __future__ import annotations

from common.config import SETTINGS
from common.text import keyword_overlap
from common.types import RetrievedChunk


class Reranker:
    def rerank(
        self,
        query: str,
        candidates: list[RetrievedChunk],
        top_k: int | None = None,
    ) -> list[RetrievedChunk]:
        k = top_k or SETTINGS.top_k
        rescored: list[RetrievedChunk] = []
        for r in candidates:
            body_cov = keyword_overlap(query, r.chunk.text)
            title_cov = keyword_overlap(query, r.chunk.title)
            score = 0.8 * body_cov + 0.2 * title_cov  # STUB: cross-encoder relevance
            rescored.append(RetrievedChunk(chunk=r.chunk, score=score))
        rescored.sort(key=lambda r: r.score, reverse=True)
        return rescored[:k]
