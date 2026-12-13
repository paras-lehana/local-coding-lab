"""Read frozen worker-pool check receipts without evaluating model code."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

if __package__:
    from .review_js_merge_checks import EVALUATOR, EVALUATOR_SHA256
else:
    from review_js_merge_checks import EVALUATOR, EVALUATOR_SHA256


LABELS = (
    "empty", "invalid 0", "invalid -1", "invalid 1.5", "invalid NaN", "invalid Infinity",
    "order and bounded parallelism", "synchronous results", "sync throw preserved",
    "no task starts after observed failure", "no unhandled rejections",
)


def review(outcome: dict) -> dict:
    """Keep full grades, load failures and missing verdicts distinct."""
    if hashlib.sha256(EVALUATOR.read_bytes()).hexdigest() != EVALUATOR_SHA256:
        raise ValueError("The frozen JavaScript evaluator changed")
    no_grade = {"passed": None, "total": None, "checks": None}
    stdout = outcome["stdout"]
    if not stdout.strip():
        return {
            "disposition": "missing-verdict",
            "isolated_process_status": outcome["status"],
            "isolated_process_returncode": outcome["returncode"],
            **no_grade,
        }
    if outcome.get("status") != "exited" or outcome.get("returncode") != 0:
        raise ValueError("An abnormal isolated exit reported a check verdict")
    result = json.loads(stdout)
    checks = result["checks"]
    if (
        not isinstance(checks, list)
        or type(result["total"]) is not int
        or result["total"] != len(checks)
        or any(not isinstance(c, dict) or type(c.get("passed")) is not bool for c in checks)
        or type(result["passed"]) is not int
        or result["passed"] != sum(c["passed"] for c in checks)
    ):
        raise ValueError("Malformed isolated worker-pool receipt")
    labels = tuple(c.get("label") for c in checks)
    if labels == ("compile/load",) and result["passed"] == 0:
        return {"disposition": "compile-or-load-failed", **no_grade}
    if labels != LABELS:
        raise ValueError("Missing, extra or reordered frozen worker-pool checks")
    return {"disposition": "full-verdict", "passed": result["passed"], "total": result["total"],
            "checks": {c["label"]: c["passed"] for c in checks}}


def main() -> int:
    """Print the verified check disposition for one pinned receipt."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("outcome", type=Path)
    parser.add_argument("--sha256", required=True)
    args = parser.parse_args()
    try:
        raw = args.outcome.read_bytes()
        if hashlib.sha256(raw).hexdigest() != args.sha256:
            raise ValueError("The isolated outcome hash changed")
        verdict = review(json.loads(raw))
    except (OSError, KeyError, TypeError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(verdict | {"outcome_sha256": args.sha256, "evaluator_sha256": EVALUATOR_SHA256}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
