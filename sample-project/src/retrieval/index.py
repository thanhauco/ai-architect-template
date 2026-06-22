"""Hybrid retrieval over the knowledge index.

Combines a *lexical* signal (keyword overlap — stands in for BM25 / Postgres full-text) with a
*semantic* signal (bag-of-words cosine — stands in for embedding similarity), fused by
``hybrid_alpha``. This is the design chosen in
[ADR-0003](../../docs/adr/0003-hybrid-retrieval-and-reranking.md): hybrid fixes the exact-term
misses that pure vector search makes.

Swap the two ``# STUB`` scorers for a real embedding model + pgvector to productionize; the
``HybridIndex.search`` interface stays identical.
"""

from __future__ import annotations

from pathlib import Path

from common.config import SETTINGS
from common.text import cosine, keyword_overlap, term_vector
from common.types import Chunk, RetrievedChunk
from ingestion.build_index import build_chunks


class HybridIndex:
    """In-memory hybrid index. Production swaps this for pgvector + BM25."""

    def __init__(self, chunks: list[Chunk]):
        self.chunks = chunks
        # Precompute term vectors for the "semantic" stub.
        self._vectors = {c.chunk_id: term_vector(f"{c.title}. {c.text}") for c in chunks}

    @classmethod
    def from_kb_dir(cls, kb_dir: Path | None = None) -> "HybridIndex":
        """Build the index in memory directly from the KB (handy for eval/dev)."""
        chunks = build_chunks(kb_dir) if kb_dir else build_chunks()
        return cls(chunks)

    def search(
        self,
        query: str,
        candidate_k: int | None = None,
        alpha: float | None = None,
    ) -> list[RetrievedChunk]:
        """Return the top `candidate_k` chunks by fused hybrid score."""
        k = candidate_k or SETTINGS.candidate_k
        a = SETTINGS.hybrid_alpha if alpha is None else alpha
        qv = term_vector(query)

        scored: list[RetrievedChunk] = []
        for c in self.chunks:
            semantic = cosine(qv, self._vectors[c.chunk_id])      # STUB: embedding similarity
            lexical = keyword_overlap(query, f"{c.title}. {c.text}")  # STUB: BM25
            fused = a * semantic + (1 - a) * lexical
            scored.append(RetrievedChunk(chunk=c, score=fused))

        scored.sort(key=lambda r: r.score, reverse=True)
        return scored[:k]
