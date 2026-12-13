"""Summarize the exact isolated CSV chunk checks without executing a candidate."""
from __future__ import annotations

import argparse
import ast
from collections import Counter
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SUITE = ROOT / "benchmarks/checks/coding-v1/suite.py"
SUITE_SHA256 = "d69a90527dc9939d32c7a7751bb080064fcc24acfeeef97ab8c1fada84bceea5"
SCENARIOS = (
    "empty input",
    "basic final record",
    "trailing LF",
    "trailing delimiter",
    "blank LF record",
    "blank CRLF record",
    "two CRLF records",
    "quoted comma with CRLF",
    "doubled quote",
    "quoted CRLF and doubled quote",
    "quoted empty field",
    "mixed quoted newlines",
)


def cases() -> list[str]:
    """Read the pinned trusted fixture as data."""
    source = SUITE.read_bytes()
    if hashlib.sha256(source).hexdigest() != SUITE_SHA256:
        raise ValueError("The frozen CSV suite changed")
    branch, = (
        node for node in ast.walk(ast.parse(source))
        if isinstance(node, ast.If) and ast.unparse(node.test) == "task == 'csv_stream'"
    )
    values, = (
        ast.literal_eval(node.value) for node in branch.body
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "cases"
                                                for t in node.targets)
    )
    if len(values) != len(SCENARIOS) or any(not isinstance(value, str) for value in values):
        raise ValueError("Unexpected frozen CSV fixture")
    return values


def partitions(text: str) -> list[tuple[str, ...]]:
    """Mirror the single chunk, character, padded and two-chunk controls."""
    chars = tuple(text)
    return [(text,), chars, ("", *chars, ""),
            *((text[:index], text[index:]) for index in range(len(text) + 1))]


def review(outcome: dict) -> dict:
    """Require the entire ordered CSV receipt and retain every frozen grade."""
    if outcome.get("status") != "exited" or outcome.get("returncode") != 0:
        raise ValueError("The isolated grader did not exit normally")
    run = json.loads(outcome["stdout"])
    rows = run["checks"]
    if (not isinstance(rows, list) or type(run["passed"]) is not int
            or type(run["total"]) is not int or run["total"] != len(rows)
            or any(not isinstance(row, dict) or type(row.get("passed")) is not bool for row in rows)
            or run["passed"] != sum(row["passed"] for row in rows)):
        raise ValueError("Malformed isolated check receipt")

    pointer = 0
    scenarios = {}
    for index, (name, text) in enumerate(zip(SCENARIOS, cases())):
        variants = partitions(text)
        current = rows[pointer:pointer + len(variants)]
        labels = [f"CSV {index} split {j}" for j in range(len(variants))]
        if [row.get("label") for row in current] != labels:
            raise ValueError("Missing, reordered or extra frozen CSV checks")
        passed = [row["passed"] for row in current]
        by_partition: dict[tuple[str, ...], set[bool]] = {}
        for variant, success in zip(variants, passed):
            by_partition.setdefault(variant, set()).add(success)
        interior = passed[4:3 + len(text)]
        scenarios[name] = {
            "passed": sum(passed),
            "total": len(passed),
            "whole_chunk_passed": passed[0],
            "one_character_chunks_passed": passed[1],
            "padded_character_chunks_passed": passed[2],
            "interior_splits_passed": sum(interior),
            "interior_splits_total": len(interior),
            "failed_after_splitting_a_passing_input": passed[0] and any(not p for p in passed[1:]),
            "passing_split_after_failed_whole_input": not passed[0] and any(passed[1:]),
            "distinct_partitions": len(by_partition),
            "repeat_partition_disagreements": sum(len(statuses) != 1 for statuses in by_partition.values()),
            "passing_partition_indices": [j for j, success in enumerate(passed) if success],
        }
        pointer += len(variants)
    if pointer != len(rows):
        raise ValueError("Unexpected additional isolated CSV checks")

    failed = [row.get("error", "") for row in rows if not row["passed"]]
    error_types = Counter(
        error.split(":", 1)[0] if isinstance(error, str) and error.split(":", 1)[0].isidentifier()
        else "unknown" for error in failed
    )
    return {
        "checks_passed": run["passed"],
        "error_types": dict(error_types),
        "len_on_iterator_failures": sum(error == "TypeError: object of type 'list_iterator' has no len()"
                                        for error in failed),
        "checks_total": run["total"],
        "all_partitions_pass_input_count": sum(row["passed"] == row["total"] for row in scenarios.values()),
        "passing_whole_but_failed_split_input_count": sum(
            row["failed_after_splitting_a_passing_input"] for row in scenarios.values()),
        "failing_whole_but_passing_split_input_count": sum(
            row["passing_split_after_failed_whole_input"] for row in scenarios.values()),
        "repeat_partition_disagreements": sum(row["repeat_partition_disagreements"] for row in scenarios.values()),
        "scenarios": scenarios,
    }


def main() -> int:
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
    print(json.dumps(result | {"outcome_sha256": args.sha256, "suite_sha256": SUITE_SHA256}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
