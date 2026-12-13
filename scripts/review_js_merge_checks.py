"""Summarize a hash-pinned JavaScript merge receipt without running an answer."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EVALUATOR = ROOT / "benchmarks/checks/coding-v1/evaluate_js.cjs"
EVALUATOR_SHA256 = "8d82f5384f037ead61b9f3dd69db3ac07622059146905480ca83f49a019e19c2"
CHECKS = {
    "basic_object_array_null_merge": "objects arrays null",
    "deep_clone_left_only": "left-only branches deeply cloned",
    "deep_clone_replacement_array": "replacement arrays deeply cloned",
    "filter_disallowed_keys_recursively": "unsafe keys at all depths",
    "clone_and_filter_left_array": "clone and filter left arrays",
    "replace_object_with_primitive": "replace object with primitive",
    "replace_primitive_with_object": "replace primitive with object",
    "inputs_unchanged": "inputs unchanged",
}


def review(outcome: dict) -> dict:
    """Require the complete ordered check list and keep each contract result."""
    if hashlib.sha256(EVALUATOR.read_bytes()).hexdigest() != EVALUATOR_SHA256:
        raise ValueError("The frozen JavaScript evaluator changed")
    if outcome.get("status") != "exited" or outcome.get("returncode") != 0:
        raise ValueError("The isolated grader did not exit normally")
    result = json.loads(outcome["stdout"])
    checks = result["checks"]
    if (
        not isinstance(checks, list)
        or type(result["total"]) is not int
        or result["total"] != len(CHECKS)
        or any(not isinstance(c, dict) or type(c.get("passed")) is not bool for c in checks)
        or tuple(c.get("label") for c in checks) != tuple(CHECKS.values())
        or type(result["passed"]) is not int
        or result["passed"] != sum(c["passed"] for c in checks)
    ):
        raise ValueError("Malformed or incomplete frozen merge receipt")
    cases = {key: check["passed"] for key, check in zip(CHECKS, checks)}
    return {"passed": result["passed"], "total": result["total"], "checks": cases}


def main() -> int:
    """Print sanitized results for one exact isolated receipt."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("outcome", type=Path)
    parser.add_argument("--sha256", required=True)
    args = parser.parse_args()
    try:
        raw = args.outcome.read_bytes()
        if hashlib.sha256(raw).hexdigest() != args.sha256:
            raise ValueError("The isolated outcome hash changed")
        result = review(json.loads(raw))
    except (OSError, KeyError, TypeError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result | {"outcome_sha256": args.sha256, "evaluator_sha256": EVALUATOR_SHA256}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
