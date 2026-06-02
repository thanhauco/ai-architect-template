"""The evaluation harness.

This is the concrete version of the ``evaluate(...)`` contract described in
[Harness & Loop Engineering](../../docs/patterns/harness-and-loop-engineering.md):

    runner   -> run the system on each case (here: the shared `pipeline.retrieve` + `answer`)
    scorers  -> turn outputs into metrics (here: `evaluation.metrics`)
    reporter -> aggregate + slice by segment
    gate     -> pass/fail vs. the release bar

The SAME function powers the inner dev loop, the CI release gate, and (with a sampled live
dataset) the online-eval loop. Build it once; call it everywhere.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from statistics import mean

from api import pipeline
from common.config import SETTINGS, Settings
from common.types import CaseResult, EvalCase
from evaluation import metrics

# Metrics that apply to in-scope answering cases.
INSCOPE_METRICS = ["recall@k", "groundedness", "relevance", "citation_valid"]


@dataclass
class Report:
    results: list[CaseResult]
    overall: dict[str, float] = field(default_factory=dict)
    by_topic: dict[str, dict[str, float]] = field(default_factory=dict)
    passed: bool = False
    gate_reasons: list[str] = field(default_factory=list)

    def render(self) -> str:
        lines = ["", "=" * 60, "SupportGenie · Evaluation Report", "=" * 60, "", "Overall:"]
        for k, v in self.overall.items():
            lines.append(f"  {k:<16} {v:.3f}")
        lines.append("")
        lines.append("By topic (groundedness / recall@k):")
        for topic, m in sorted(self.by_topic.items()):
            g = m.get("groundedness")
            r = m.get("recall@k")
            g_s = f"{g:.2f}" if g is not None else "  - "
            r_s = f"{r:.2f}" if r is not None else "  - "
            flag = " ⚠ below bar" if (g is not None and g < SETTINGS.gate_groundedness) else ""
            lines.append(f"  {topic:<22} {g_s} / {r_s}{flag}")
        lines.append("")
        verdict = "PASS ✅ — ship to canary" if self.passed else "FAIL ❌ — blocked"
        lines.append(f"Release gate: {verdict}")
        for reason in self.gate_reasons:
            lines.append(f"  - {reason}")
        lines.append("")
        return "\n".join(lines)


def _mean(values: list[float | None]) -> float | None:
    nums = [v for v in values if v is not None]
    return mean(nums) if nums else None


def evaluate(cases: list[EvalCase], settings: Settings = SETTINGS) -> Report:
    """Run the system over the frozen test set and score it, sliced by topic."""
    results: list[CaseResult] = []

    # --- Runner + scorers: one pass over the dataset ---
    for case in cases:
        top = pipeline.retrieve(case.question)              # shared retrieval path
        retrieved_doc_ids = list(dict.fromkeys(r.chunk.doc_id for r in top))
        context = pipeline.assemble_context(top)
        ans = pipeline.answer(case.question)

        scores: dict[str, float] = {}
        if case.out_of_scope:
            scores["refused"] = metrics.refused_correctly(ans, case)
        else:
            scores["recall@k"] = metrics.recall_at_k(retrieved_doc_ids, case.gold_doc_ids)
            scores["groundedness"] = metrics.groundedness(ans, context)
            scores["relevance"] = metrics.answer_relevance(ans, case)
            scores["citation_valid"] = metrics.citation_valid(ans, retrieved_doc_ids)
        scores = {k: v for k, v in scores.items() if v is not None}

        results.append(
            CaseResult(case=case, answer=ans, retrieved_doc_ids=retrieved_doc_ids, scores=scores)
        )

    # --- Reporter: aggregate overall + slice by topic ---
    overall: dict[str, float] = {}
    for metric in INSCOPE_METRICS + ["refused"]:
        vals = [r.scores.get(metric) for r in results if metric in r.scores]
        m = _mean(vals)
        if m is not None:
            overall[metric] = m

    by_topic: dict[str, dict[str, float]] = {}
    topics = sorted({r.case.topic for r in results})
    for topic in topics:
        t_results = [r for r in results if r.case.topic == topic]
        t_metrics: dict[str, float] = {}
        for metric in INSCOPE_METRICS:
            m = _mean([r.scores.get(metric) for r in t_results if metric in r.scores])
            if m is not None:
                t_metrics[metric] = m
        by_topic[topic] = t_metrics

    # --- Gate: pass/fail vs. the release bar ---
    reasons: list[str] = []
    g_ok = overall.get("groundedness", 0.0) >= settings.gate_groundedness
    r_ok = overall.get("recall@k", 0.0) >= settings.gate_recall_at_k
    if not g_ok:
        reasons.append(
            f"groundedness {overall.get('groundedness', 0):.3f} < bar {settings.gate_groundedness}"
        )
    if not r_ok:
        reasons.append(
            f"recall@k {overall.get('recall@k', 0):.3f} < bar {settings.gate_recall_at_k}"
        )
    low_segments = [t for t, m in by_topic.items()
                    if m.get("groundedness", 1.0) < settings.gate_groundedness]
    if low_segments:
        reasons.append(f"segments below groundedness bar (warning): {', '.join(low_segments)}")

    report = Report(results=results, overall=overall, by_topic=by_topic)
    report.passed = g_ok and r_ok
    report.gate_reasons = reasons
    return report
