"""Tiny text utilities used by chunking, retrieval, and scoring.

In production you would use a real tokenizer (for token budgets) and a real embedding model
(for semantic similarity). These helpers keep the skeleton dependency-free.
"""

from __future__ import annotations

import re
from collections import Counter
from math import sqrt

_WORD_RE = re.compile(r"[a-z0-9]+")

# A minimal stopword list — enough to make lexical overlap meaningful in the demo.
_STOPWORDS = {
    "the", "a", "an", "and", "or", "to", "of", "in", "on", "for", "is", "are", "do", "i",
    "my", "how", "what", "why", "can", "with", "your", "you", "it", "this", "that", "be",
}


def tokenize(text: str) -> list[str]:
    """Lowercase word tokens with stopwords removed."""
    return [t for t in _WORD_RE.findall(text.lower()) if t not in _STOPWORDS]


def term_vector(text: str) -> Counter:
    return Counter(tokenize(text))


def cosine(a: Counter, b: Counter) -> float:
    """Cosine similarity between two term-frequency vectors.

    STUB: stands in for semantic embedding similarity. A real system embeds text with a model
    so that paraphrases match; this bag-of-words version only matches shared words.
    """
    if not a or not b:
        return 0.0
    shared = set(a) & set(b)
    dot = sum(a[t] * b[t] for t in shared)
    na = sqrt(sum(v * v for v in a.values()))
    nb = sqrt(sum(v * v for v in b.values()))
    return dot / (na * nb) if na and nb else 0.0


def keyword_overlap(query: str, text: str) -> float:
    """Fraction of distinct query terms that appear in `text`.

    STUB: stands in for BM25 / Postgres full-text ranking — the *lexical* half of hybrid search,
    good at exact terms (error codes, SKUs) that pure vector search misses.
    """
    q = set(tokenize(query))
    if not q:
        return 0.0
    t = set(tokenize(text))
    return len(q & t) / len(q)
