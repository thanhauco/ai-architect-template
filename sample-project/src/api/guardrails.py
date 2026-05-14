"""Guardrails: input defenses and an output grounding check.

These are deliberately simple but mark the right *places* to defend. See
[security & privacy](../../docs/patterns/security-and-privacy.md) and
[responsible AI](../../docs/08-responsible-ai-governance.md).
"""

from __future__ import annotations

import re

from common.text import tokenize

# STUB: a couple of obvious prompt-injection patterns. A real system layers a trained
# classifier + strict separation of trusted instructions from untrusted content.
_INJECTION_PATTERNS = [
    r"ignore (all|your|previous) (instructions|rules)",
    r"disregard (the|your) (system )?prompt",
    r"reveal (the|your) (system )?prompt",
    r"you are now",
    r"pretend to be",
]
_INJECTION_RE = re.compile("|".join(_INJECTION_PATTERNS), re.IGNORECASE)


def detect_injection(text: str) -> bool:
    """True if the input looks like a prompt-injection attempt."""
    return bool(_INJECTION_RE.search(text or ""))


def groundedness_proxy(answer_text: str, context_text: str) -> float:
    """Fraction of the answer's content words that appear in the retrieved context.

    STUB: this is a cheap lexical stand-in for an LLM-as-judge groundedness score
    (see [evaluation patterns](../../docs/patterns/evaluation-patterns.md)). It rewards answers
    that stay within the provided sources and penalizes invented content.
    """
    answer_terms = set(tokenize(answer_text))
    if not answer_terms:
        return 0.0
    context_terms = set(tokenize(context_text))
    supported = answer_terms & context_terms
    return len(supported) / len(answer_terms)
