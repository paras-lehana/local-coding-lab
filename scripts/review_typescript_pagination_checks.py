"""Read the frozen isolated TypeScript pagination receipt without running an answer."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
EVALUATOR = ROOT / "benchmarks/checks/coding-v1/evaluate_js.cjs"
EVALUATOR_SHA256 = "8d82f5384f037ead61b9f3dd69db3ac07622059146905480ca83f49a019e19c2"
VALID = ("missing-fields", "trim-and-leading-zeroes", "maximum-safe-integer", "undefined-fields")
INVALID = (
    "null", "true", "false", "array", "object", "nan", "infinity", "negative-number",
    "zero-number", "fractional-number", "empty-string", "whitespace-string", "plus-sign",
    "minus-sign", "exponent-notation", "decimal-notation", "zero-string", "unsafe-integer-string",
    "non-ascii-digits",
)
LABELS = (
    "TypeScript strict compilation", *(f"valid {i}" for i in range(len(VALID))),
    *(f"reject {i}" for i in range(len(INVALID))), "size bound", "immutable",
)


def review(outcome: dict) -> dict:
    """Require the entire ordered receipt and expose its separate contract checks."""
    if hashlib.sha256(EVALUATOR.read_bytes()).hexdigest() != EVALUATOR_SHA256:
        raise ValueError("The frozen TypeScript evaluator changed")
    if outcome.get("status") != "exited" or outcome.get("returncode") != 0:
        raise ValueError("The isolated grader did not exit normally")
    result = json.loads(outcome["stdout"])
    rows = result["checks"]
    if (
        not isinstance(rows, list)
        or type(result["passed"]) is not int
        or type(result["total"]) is not int
        or result["total"] != len(LABELS)
        or any(not isinstance(row, dict) or type(row.get("passed")) is not bool for row in rows)
        or tuple(row.get("label") for row in rows) != LABELS
        or result["passed"] != sum(row["passed"] for row in rows)
    ):
        raise ValueError("Malformed or incomplete frozen TypeScript receipt")
    compiler, *runtime = rows
    valid = runtime[:len(VALID)]
    invalid = runtime[len(VALID):-2]
    return {
        "checks_passed": result["passed"],
        "checks_total": result["total"],
        "strict_compilation_passed": compiler["passed"],
        "compiler_diagnostic_codes": sorted(set(re.findall(r"\bTS[0-9]{4}\b", compiler.get("error", "")))),
        "runtime_passed": sum(row["passed"] for row in runtime),
        "runtime_total": len(runtime),
        "valid_inputs": {key: row["passed"] for key, row in zip(VALID, valid)},
        "invalid_inputs": {key: row["passed"] for key, row in zip(INVALID, invalid)},
        "size_bound_passed": runtime[-2]["passed"],
        "input_immutability_passed": runtime[-1]["passed"],
        "runtime_type_errors": sum(row.get("error", "").startswith("TypeError:") for row in runtime),
    }


def main() -> int:
    """Print a sanitized summary of a hash-pinned isolated outcome."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("outcome", type=Path)
    parser.add_argument("--sha256", required=True)
    args = parser.parse_args()
    try:
        raw = args.outcome.read_bytes()
        if hashlib.sha256(raw).hexdigest() != args.sha256:
            raise ValueError("The isolated outcome hash changed")
        result = review(json.loads(raw))
    except (OSError, KeyError, ValueError, TypeError) as exc:
        parser.error(str(exc))
    print(json.dumps(result | {"outcome_sha256": args.sha256, "evaluator_sha256": EVALUATOR_SHA256}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
