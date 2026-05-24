"""Centralized, version-controlled configuration.

These knobs (chunking, retrieval, thresholds, and the **release-gate bar**) are the same ones
tuned during [experimentation](../../docs/04-experiments.md). Keeping them here — not scattered
as magic numbers — is part of treating evaluation and prompts as code.
"""

from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    # --- Chunking (offline ingestion) ---
    chunk_target_words: int = 380          # ~512 tokens
    chunk_overlap: float = 0.12

    # --- Retrieval (online) ---
    candidate_k: int = 20                  # candidates from hybrid retrieval
    top_k: int = 5                         # chunks kept after reranking
    hybrid_alpha: float = 0.5              # 1.0 = vector only, 0.0 = keyword only

    # --- Guardrails ---
    min_rerank_score: float = 0.18         # below this -> refuse + human handoff
    min_groundedness: float = 0.70         # answer must be this grounded to send

    # --- Release-gate bar (enforced by the eval harness in CI) ---
    gate_groundedness: float = 0.85
    gate_recall_at_k: float = 0.90
    gate_max_segment_regression: float = 0.02

    @staticmethod
    def from_env() -> "Settings":
        """Allow env overrides so the same code runs in dev, CI, and prod."""
        d = Settings()
        return Settings(
            chunk_target_words=int(os.getenv("SG_CHUNK_WORDS", d.chunk_target_words)),
            chunk_overlap=float(os.getenv("SG_CHUNK_OVERLAP", d.chunk_overlap)),
            candidate_k=int(os.getenv("SG_CANDIDATE_K", d.candidate_k)),
            top_k=int(os.getenv("SG_TOP_K", d.top_k)),
            hybrid_alpha=float(os.getenv("SG_HYBRID_ALPHA", d.hybrid_alpha)),
            min_rerank_score=float(os.getenv("SG_MIN_RERANK", d.min_rerank_score)),
            min_groundedness=float(os.getenv("SG_MIN_GROUND", d.min_groundedness)),
        )


SETTINGS = Settings.from_env()
