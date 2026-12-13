"""Analyze frozen Python dependency and scheduling receipts as data."""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
from itertools import combinations
import json
from pathlib import Path
import random
import re


ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "benchmarks/checks/coding-v1"
SUITE_SHA256 = "d69a90527dc9939d32c7a7751bb080064fcc24acfeeef97ab8c1fada84bceea5"
EVALUATOR_SHA256 = "bf64b9d20732ba3dba8caf4a48012fad0d77719d5b44058790077b1738dd217c"
SEED = 89173
PROFIT_FAILURE = re.compile(r"^AssertionError: expected \d+, got ")


def dag_cases() -> list[dict[str, list[str]]]:
    """Reconstruct the trusted suite's ordered dependency fixtures."""
    rng = random.Random(SEED)
    edges = [{}, {"z": ["a", "a"], "b": []}, {"a": ["a"]}, {"a": [], "x": ["y"], "y": ["x"]}]
    return edges + [
        {x: [y for y in "abcdefg" if rng.random() < .15] for x in "abcdef" if rng.random() < .85}
        for _ in range(60)
    ]


def schedule_cases() -> list[list[tuple[int, int, int]]]:
    """Reconstruct the trusted suite's ordered small scheduling fixtures."""
    rng = random.Random(SEED)
    cases = []
    for _ in range(60):
        jobs = []
        for _ in range(rng.randrange(10)):
            start = rng.randrange(-4, 12)
            jobs.append((start, start + rng.randrange(1, 8), rng.randrange(1, 40)))
        cases.append(jobs)
    return cases


def cyclic(deps: dict[str, list[str]]) -> bool:
    """Classify cycles without calling or importing any model answer."""
    names = set(deps).union(*(set(values) for values in deps.values()))
    waiting = {name: set(deps.get(name, [])) for name in names}
    while waiting:
        available = {name for name, prereqs in waiting.items() if not prereqs}
        if not available:
            return True
        waiting = {name: prereqs - available for name, prereqs in waiting.items() if name not in available}
    return False


def groups(task: str) -> tuple[list[str], dict[str, list[int]]]:
    """Return frozen labels and indices for contract categories."""
    if task == "dag":
        labels = [f"edge {i}" for i in range(4)] + [f"graph {i}" for i in range(60)]
        graphs = dag_cases()
        cycles = [cyclic(g) for g in graphs]
        return labels, {
            "empty_graph_edge": [0], "repeated_prerequisite_edge": [1],
            "self_cycle_edge": [2], "disconnected_cycle_edge": [3],
            "acyclic": [i for i, cycle in enumerate(cycles) if not cycle],
            "cyclic": [i for i, cycle in enumerate(cycles) if cycle],
        }
    if task == "schedule":
        labels = [f"brute-force oracle {i}" for i in range(60)] + ["5000 jobs scalability"]
        jobs = schedule_cases()
        groups_by_case = {"empty": [], "single_job": [], "multiple_disjoint": [], "multiple_overlap": [],
                          "touching_endpoints": [], "large_contiguous_batch": [60]}
        for i, items in enumerate(jobs):
            pairs = list(combinations(items, 2))
            if not items:
                bucket = "empty"
            elif not pairs:
                bucket = "single_job"
            elif any(max(a[0], b[0]) < min(a[1], b[1]) for a, b in pairs):
                bucket = "multiple_overlap"
            else:
                bucket = "multiple_disjoint"
            groups_by_case[bucket].append(i)
            if any(a[1] == b[0] or b[1] == a[0] for a, b in pairs):
                groups_by_case["touching_endpoints"].append(i)
        return labels, groups_by_case
    raise ValueError("Unsupported frozen graph task")


def review(task: str, outcome: dict) -> dict:
    """Require the full frozen receipt and summarize exact original verdicts."""
    for name, expected in (("suite.py", SUITE_SHA256), ("evaluate.py", EVALUATOR_SHA256)):
        if hashlib.sha256((FIXTURES / name).read_bytes()).hexdigest() != expected:
            raise ValueError(f"The frozen fixture changed ({name})")
    if outcome.get("status") != "exited" or outcome.get("returncode") != 0:
        raise ValueError("The isolated worker did not exit normally")
    labels, category_indices = groups(task)
    score = json.loads(outcome["stdout"])
    rows = score["checks"]
    if (
        not isinstance(rows, list)
        or type(score["total"]) is not int
        or score["total"] != len(labels)
        or any(not isinstance(row, dict) or type(row.get("passed")) is not bool for row in rows)
        or [row.get("label") for row in rows] != labels
        or type(score["passed"]) is not int
        or score["passed"] != sum(row["passed"] for row in rows)
    ):
        raise ValueError("Incomplete, malformed or reordered frozen check receipt")
    kinds = Counter()
    failures = []
    for row in rows:
        if not row["passed"]:
            failures.append(row["label"])
            error = row.get("error", "")
            kind = error.partition(":")[0] if isinstance(error, str) else ""
            kinds[kind if kind.isidentifier() else "unknown"] += 1
    result = {
        "checks_passed": score["passed"], "checks_total": score["total"], "failed_labels": failures,
        "failure_types": dict(sorted(kinds.items())),
        "group_scores": {key: {"passed": sum(rows[i]["passed"] for i in indices), "total": len(indices)}
                         for key, indices in category_indices.items()},
    }
    if task == "schedule":
        # Both equality assertions run in order. Correct profit must precede a failed list comparison.
        small = rows[:-1]
        mutation = [row["label"] for row in small if not row["passed"]
                    and str(row.get("error", "")).startswith("AssertionError: expected [")]
        wrong_profit = [row["label"] for row in small if not row["passed"]
                        and PROFIT_FAILURE.match(str(row.get("error", "")))]
        result["schedule_detail"] = {
            "small_profit_confirmed": sum(row["passed"] for row in small) + len(mutation),
            "small_wrong_profit": len(wrong_profit),
            "small_input_mutation_after_correct_profit": len(mutation),
            "small_other_failures": sum(not row["passed"] for row in small) - len(mutation) - len(wrong_profit),
            "small_total": len(small),
        }
    return result


def main() -> int:
    """Summarize one pinned task outcome."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", choices=("dag", "schedule"))
    parser.add_argument("outcome", type=Path)
    parser.add_argument("--sha256", required=True)
    args = parser.parse_args()
    try:
        raw = args.outcome.read_bytes()
        if hashlib.sha256(raw).hexdigest() != args.sha256:
            raise ValueError("The isolated outcome hash changed")
        result = review(args.task, json.loads(raw))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.error(str(exc))
    print(json.dumps(result | {"task": args.task, "outcome_sha256": args.sha256, "suite_sha256": SUITE_SHA256}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
