"""The answer pipeline: retrieve -> rerank -> assemble -> generate -> guardrail.

This is the online RAG flow from the [Solution Design](../../docs/02-solution-design.md). The
generation step is an extractive **STUB** (it pulls the most relevant sentences from the top
chunks) so the skeleton runs without an LLM. Replace ``_generate`` with a real LLM call —
constrained to the retrieved context and required to cite ``[doc:ID]`` — to productionize.
"""

from __future__ import annotations

import re
from functools import lru_cache

from api.guardrails import detect_injection, groundedness_proxy
from common.config import SETTINGS
from common.text import keyword_overlap
from common.types import Answer, Citation, RetrievedChunk
from retrieval.index import HybridIndex
from retrieval.rerank import Reranker

_SENTENCE_RE = re.compile(r"(?<=[.!?])\s+")

_HANDOFF_TEXT = (
    "I'm not confident I can answer this accurately from ACME's documentation. "
    "Let me hand you to a human support agent."
)


@lru_cache(maxsize=1)
def _index() -> HybridIndex:
    """Build the index once and reuse it across requests."""
    return HybridIndex.from_kb_dir()


@lru_cache(maxsize=1)
def _reranker() -> Reranker:
    return Reranker()


def assemble_context(chunks: list[RetrievedChunk]) -> str:
    return "\n\n".join(f"[doc:{r.chunk.doc_id}] {r.chunk.title}\n{r.chunk.text}" for r in chunks)


def retrieve(question: str) -> list[RetrievedChunk]:
    """Hybrid retrieve + rerank to the top_k. Shared by the API and the eval harness."""
    candidates = _index().search(question, candidate_k=SETTINGS.candidate_k)
    return _reranker().rerank(question, candidates, top_k=SETTINGS.top_k)


def _generate(question: str, chunks: list[RetrievedChunk]) -> tuple[str, list[str]]:
    """STUB generator: extract the most relevant sentences from the top chunks.

    A real implementation calls an LLM with the system prompt + assembled context and parses
    its cited answer. The contract (grounded text + the chunk ids used) is the same.
    """
    used: list[str] = []
    picked: list[str] = []
    for r in chunks[:2]:  # use the two best chunks
        sentences = _SENTENCE_RE.split(r.chunk.text)
        best = max(sentences, key=lambda s: keyword_overlap(question, s), default="")
        if best and keyword_overlap(question, best) > 0:
            picked.append(best.strip())
            used.append(r.chunk.chunk_id)
    text = " ".join(picked)
    return text, used


def answer(question: str, channel: str = "help_center", locale: str = "en") -> Answer:
    """Answer a question with grounded citations, or hand off when unsure."""
    # 1. Input guardrail: treat injection attempts as out-of-scope and refuse.
    if detect_injection(question):
        return Answer(text=_HANDOFF_TEXT, confident=False, handoff=True)

    # 2. Retrieve candidates and 3. rerank to the top_k.
    top = retrieve(question)

    # 4. Low-confidence retrieval -> refuse + human handoff (out-of-scope protection).
    if not top or top[0].score < SETTINGS.min_rerank_score:
        return Answer(text=_HANDOFF_TEXT, confident=False, handoff=True)

    # 5. Assemble context and 6. generate a grounded answer.
    context = assemble_context(top)
    text, used_ids = _generate(question, top)

    # 7. Output guardrail: verify the answer is grounded in the retrieved context.
    grounded = groundedness_proxy(text, context)
    if not text or grounded < SETTINGS.min_groundedness:
        return Answer(text=_HANDOFF_TEXT, confident=False, handoff=True)

    # 8. Build citations from the chunks actually used.
    used_chunks = [r.chunk for r in top if r.chunk.chunk_id in used_ids]
    seen: set[str] = set()
    citations: list[Citation] = []
    for c in used_chunks:
        if c.doc_id not in seen:
            seen.add(c.doc_id)
            citations.append(Citation(doc_id=c.doc_id, title=c.title, url=c.url))

    return Answer(
        text=text,
        citations=citations,
        confident=True,
        handoff=False,
        used_chunk_ids=used_ids,
    )
