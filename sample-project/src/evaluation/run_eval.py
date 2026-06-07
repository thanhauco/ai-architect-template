"""Run the evaluation harness on the frozen test set and print a gated report.

    python src/evaluation/run_eval.py

Exit code is non-zero if the release gate fails — so the very same command works as a CI gate
(the release-gate loop in [Harness & Loop Engineering](../../docs/patterns/harness-and-loop-engineering.md)).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

# Make `src` importable when run as a script.
SRC = Path(__file__).resolve().parents[1]
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from common.types import EvalCase  # noqa: E402
from evaluation.harness import evaluate  # noqa: E402

PROJECT_ROOT = Path(__file__).resolve().parents[2]
TESTSET_PATH = PROJECT_ROOT / "eval" / "testset.sample.jsonl"


def load_testset(path: Path = TESTSET_PATH) -> list[EvalCase]:
    cases: list[EvalCase] = []
    with path.open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            d = json.loads(line)
            cases.append(
                EvalCase(
                    id=d["id"],
                    question=d["question"],
                    topic=d.get("topic", "general"),
                    gold_doc_ids=d.get("gold_doc_ids", []),
                    expected_substrings=d.get("expected_substrings", []),
                    out_of_scope=d.get("out_of_scope", False),
                )
            )
    return cases


def main() -> int:
    cases = load_testset()
    report = evaluate(cases)
    print(report.render())
    print(f"({len(cases)} cases evaluated)")
    return 0 if report.passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
