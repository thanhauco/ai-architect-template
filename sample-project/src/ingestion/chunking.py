"""Structure-aware chunking.

Chunking is a first-class design decision for RAG (see the
[RAG architecture guide](../../docs/architecture/rag.md)). This implementation:

- splits on blank lines (paragraphs) so we never cut mid-sentence where avoidable,
- accumulates paragraphs up to a target word budget,
- adds a small overlap so context isn't lost at boundaries.

A production version would count real tokens and keep tables/headings intact.
"""

from __future__ import annotations

from common.config import SETTINGS
from common.types import Chunk


def _paragraphs(text: str) -> list[str]:
    return [p.strip() for p in text.split("\n\n") if p.strip()]


def chunk_document(
    doc_id: str,
    title: str,
    url: str,
    body: str,
    source_type: str = "public",
    target_words: int | None = None,
    overlap: float | None = None,
) -> list[Chunk]:
    """Split a document body into overlapping, word-budgeted chunks."""
    target = target_words or SETTINGS.chunk_target_words
    ov = SETTINGS.chunk_overlap if overlap is None else overlap

    chunks: list[Chunk] = []
    current: list[str] = []
    current_words = 0
    idx = 0

    def flush(words: list[str]) -> None:
        nonlocal idx
        if not words:
            return
        text = " ".join(words).strip()
        if text:
            chunks.append(
                Chunk(
                    chunk_id=f"{doc_id}#{idx}",
                    doc_id=doc_id,
                    title=title,
                    url=url,
                    text=text,
                    source_type=source_type,
                )
            )
            idx += 1

    for para in _paragraphs(body):
        words = para.split()
        if current_words + len(words) > target and current:
            flush(current)
            # carry an overlap tail into the next chunk
            tail = current[-int(len(current) * ov):] if ov else []
            current = list(tail)
            current_words = len(current)
        current.extend(words)
        current_words += len(words)

    flush(current)
    return chunks
