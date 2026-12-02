"""Grade saved Indic diagnostic JSON without executing generated code.

This is an offline receipt adapter, not a model client or isolated code grader.
Translation and code behavior deliberately remain pending.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
CHECKS = ROOT / "benchmarks/fixtures/indic-v1/checks.json"
CASES = ROOT / "benchmarks/fixtures/indic-v1/cases.json"
MAX_FILE_BYTES = 16 * 1024 * 1024
MAX_ANSWER_BYTES = 1024 * 1024
STATUSES = {"complete", "incomplete", "infrastructure_error"}


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    """Reject duplicate JSON keys instead of silently taking the last one."""
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def _finite_float(value: str) -> float:
    """Reject nonfinite values, including an overflowing JSON exponent."""
    number = float(value)
    if not math.isfinite(number):
        raise ValueError("nonfinite JSON number")
    return number


def _reject_constant(value: str) -> None:
    """Reject the nonstandard NaN and Infinity constants Python accepts."""
    raise ValueError(f"nonstandard JSON constant: {value}")


def strict_json(text: str) -> Any:
    """Parse one complete JSON value with strict keys and finite numbers."""
    return json.loads(
        text, object_pairs_hook=_unique_object,
        parse_float=_finite_float, parse_constant=_reject_constant,
    )


def read_json(path: Path) -> tuple[Any, str]:
    """Read bounded UTF-8 input and return data plus its exact file hash."""
    if path.stat().st_size > MAX_FILE_BYTES:
        raise ValueError(f"input file exceeds {MAX_FILE_BYTES} bytes")
    raw = path.read_bytes()
    return strict_json(raw.decode("utf-8")), hashlib.sha256(raw).hexdigest()


def _has_type(value: Any, kind: str) -> bool:
    """Keep JSON booleans distinct from numbers despite Python equality."""
    if kind == "number":
        return type(value) in (int, float)
    types = {"string": str, "boolean": bool, "null": type(None)}
    if kind not in types:
        raise ValueError(f"unsupported rubric type: {kind}")
    return type(value) is types[kind]


def _schema_errors(value: dict[str, Any], check: dict) -> list[str]:
    """Report exact key and type failures without copying model answers."""
    required = check["required_types"]
    errors = []
    for key in sorted(set(required) - set(value)):
        errors.append(f"missing_key:{key}")
    for key in sorted(set(value) - set(required)):
        errors.append(f"extra_key:{key}")
    for key, kind in required.items():
        if key in value and not _has_type(value[key], kind):
            errors.append(f"wrong_type:{key}:{kind}")
    return errors


def grade_case(check: dict, receipt: dict | None) -> dict:
    """Score deterministic facts; leave human and executable work pending."""
    row: dict[str, Any] = {
        "id": check["id"],
        "collection_status": "missing" if receipt is None else
        receipt["status"],
        "json_format_pass": None, "schema_pass": None,
        "semantic_status": "ungraded", "case_pass": None,
        "errors": [],
    }
    if receipt is None or receipt["status"] != "complete":
        return row
    answer = receipt["answer"]
    raw = answer.encode("utf-8")
    row["answer_sha256"] = hashlib.sha256(raw).hexdigest()
    deterministic = "expected_object" in check
    if not deterministic:
        row["semantic_status"] = (
            "pending_isolated_execution" if "behavior_vectors" in check
            else "pending_human_review"
        )
    if len(raw) > MAX_ANSWER_BYTES:
        raise ValueError(f"answer too large: {check['id']}")
    try:
        value = strict_json(answer)
        if type(value) is not dict:
            raise ValueError("answer must be a JSON object")
    except (ValueError, RecursionError) as exc:
        row["json_format_pass"] = False
        row["errors"] = [f"json_format:{type(exc).__name__}"]
        if deterministic:
            row["case_pass"] = False
        return row
    row["json_format_pass"] = True
    errors = _schema_errors(value, check)
    row["schema_pass"] = not errors
    if deterministic:
        expected = check["expected_object"]
        for key, wanted in expected.items():
            if key in value and value[key] != wanted:
                errors.append(f"wrong_value:{key}")
        row["case_pass"] = not errors
        row["semantic_status"] = "passed" if not errors else "failed"
    elif "literal_substrings_required" in check:
        translation = value.get("translation")
        row["literal_checks"] = {
            literal: isinstance(translation, str) and literal in translation
            for literal in check["literal_substrings_required"]
        }
        # Literal matches never promote this case to semantic success.
    row["errors"] = errors
    return row


def grade_document(document: dict, checks: dict) -> dict:
    """Validate receipt identity and produce a partial diagnostic report."""
    if type(document) is not dict or document.get("fixture_id") != "indic-v1":
        raise ValueError("receipt requires fixture_id indic-v1")
    if checks.get("fixture_id") != "indic-v1" or checks.get("version") != 1:
        raise ValueError("unsupported rubric identity/version")
    answers = document.get("answers")
    if type(answers) is not dict:
        raise ValueError("answers must be an object keyed by case ID")
    known = {check["id"] for check in checks["cases"]}
    if len(known) != 8 or len(checks["cases"]) != 8:
        raise ValueError("rubric must have eight unique cases")
    if set(answers) - known:
        raise ValueError("receipt contains unknown case IDs")
    for case_id, receipt in answers.items():
        if (type(receipt) is not dict
                or type(receipt.get("status")) is not str
                or receipt["status"] not in STATUSES):
            raise ValueError(f"invalid receipt status: {case_id}")
        if receipt["status"] == "complete":
            if type(receipt.get("answer")) is not str:
                raise ValueError(f"complete answer must be a string: {case_id}")
    rows = [grade_case(check, answers.get(check["id"]))
            for check in checks["cases"]]
    deterministic_ids = {check["id"] for check in checks["cases"]
                         if "expected_object" in check}
    if len(deterministic_ids) != 6:
        raise ValueError("expected exactly six deterministic cases")
    deterministic = [row for row in rows if row["id"] in deterministic_ids]
    passed = sum(row["case_pass"] is True for row in deterministic)
    failed = sum(row["case_pass"] is False for row in deterministic)
    return {
        "fixture_id": "indic-v1", "fixture_version": 1,
        "cohort": "diagnostic", "report_status": "partial",
        "model_code_executed": False,
        "summary": {
            "cases_total": 8,
            "completed": sum(row["collection_status"] == "complete"
                             for row in rows),
            "deterministic_total": 6,
            "deterministic_evaluated": passed + failed,
            "deterministic_passed": passed,
            "deterministic_failed": failed,
            "deterministic_unscored": 6 - passed - failed,
            "all_eight_pass_fraction": None,
            "pending_capabilities": ["reviewed isolated code behavior",
                                     "human translation rubric"],
        },
        "cases": rows,
    }


def main(argv: list[str] | None = None) -> int:
    """Write a fresh offline report; never overwrite an earlier receipt."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--answers", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args(argv)
    try:
        if args.output.exists():
            raise ValueError("output already exists; use a fresh path")
        document, input_hash = read_json(args.answers)
        checks, checks_hash = read_json(CHECKS)
        _, cases_hash = read_json(CASES)
        report = grade_document(document, checks)
        report["provenance"] = {
            "answers_sha256": input_hash, "checks_sha256": checks_hash,
            "cases_sha256": cases_hash,
            "grader_sha256": hashlib.sha256(
                Path(__file__).read_bytes()).hexdigest(),
            "evaluation": "offline deterministic JSON checks only",
        }
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("x", encoding="utf-8", newline="\n") as handle:
            json.dump(report, handle, ensure_ascii=False, indent=2,
                      allow_nan=False)
            handle.write("\n")
    except (OSError, UnicodeError, ValueError, RecursionError) as exc:
        parser.exit(2, f"Cannot grade Indic receipt: {exc}\n")
    print(json.dumps(report["summary"], ensure_ascii=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
