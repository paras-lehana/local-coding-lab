"""Isolated diagnostic for the reviewed Python CSV source."""
from __future__ import annotations

import argparse
from hashlib import sha256
import json
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory

SCRIPTS = Path(__file__).resolve().parent
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from grade_worker_pool_settlement import checked_file, namespace_probe
from run_isolated import base_command, bounded

CHECKS = Path(__file__).resolve().parents[1] / "benchmarks/checks"
DIAGNOSTIC = CHECKS / "csv-chunks-v2"
FIXTURE = DIAGNOSTIC / "cases.json"
RUNNER = DIAGNOSTIC / "runner.py"
FROZEN = CHECKS / "coding-v1"
FIXTURE_PIN = "b8595c5e90f2dbb8f6abcb2f177fa273be1c4260de71182a3ca5d2baf07b86f4"
EVALUATOR_PIN = "bf64b9d20732ba3dba8caf4a48012fad0d77719d5b44058790077b1738dd217c"
SUITE_PIN = "d69a90527dc9939d32c7a7751bb080064fcc24acfeeef97ab8c1fada84bceea5"
LIMITS = {"address_space_mib": 768, "cpu_seconds": 20, "wall_seconds": 40}


def expected_checks(fixture: dict) -> list[tuple[str, str]]:
    return [(case["id"], key) for case in fixture["cases"] for key in case["partitions"]]


def verdict(run: dict, expected: list[tuple[str, str]]) -> dict | None:
    """Accept only complete, ordered isolated results for this fixture."""
    if run["status"] != "exited" or run["returncode"] != 0:
        return None
    try:
        result = json.loads(run["stdout"])
    except (ValueError, TypeError):
        return None
    if not isinstance(result, dict) or result.get("status") != "completed":
        return None
    checks = result.get("checks")
    if not isinstance(checks, list) or len(checks) != len(expected):
        return None
    for check, pair in zip(checks, expected, strict=True):
        if (not isinstance(check, dict) or (check.get("id"), check.get("partition")) != pair
                or type(check.get("passed")) is not bool):
            return None
    passed = result.get("passed")
    if type(passed) is not int or passed != sum(check["passed"] for check in checks):
        return None
    return result | {"checks_total": len(expected)}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidate", required=True, type=Path)
    parser.add_argument("--candidate-sha256", required=True)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    if sys.platform != "linux" or not shutil.which("bwrap"):
        parser.error("Requires Linux with bubblewrap; no Windows fallback.")
    if args.output.exists():
        parser.error("Choose a fresh result path for the isolated receipt.")

    candidate = checked_file(args.candidate, args.candidate_sha256, 100_000)
    fixed = [checked_file(FIXTURE, FIXTURE_PIN, 100_000), RUNNER,
             checked_file(FROZEN / "evaluate.py", EVALUATOR_PIN, 100_000),
             checked_file(FROZEN / "suite.py", SUITE_PIN, 100_000)]
    expected = expected_checks(json.loads(FIXTURE.read_bytes()))
    if len(expected) != 32:
        raise ValueError("The frozen CSV check count changed.")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    record = {
        "benchmark": "csv-chunks-v2",
        "candidate_sha256": args.candidate_sha256.lower(),
        "fixture_sha256": FIXTURE_PIN,
        "runner_sha256": sha256(RUNNER.read_bytes()).hexdigest(),
        "evaluator_sha256": EVALUATOR_PIN,
        "suite_sha256": SUITE_PIN,
        "limits": LIMITS,
        "run": None,
        "verdict": None,
    }
    with TemporaryDirectory(prefix="csv-chunks-", dir=args.output.parent) as directory:
        staged = Path(directory) / "candidate.py"
        source = candidate.read_bytes()
        if sha256(source).hexdigest() != record["candidate_sha256"]:
            raise ValueError("The reviewed source changed before staging.")
        staged.write_bytes(source)
        files = [staged, *fixed]
        command = base_command(files)
        proof = namespace_probe(command, sorted(file.name for file in files))
        record["probe"] = proof
        if proof["status"] == "exited" and proof["returncode"] == 0 and proof["stdout"].strip() == "verified":
            evaluated = bounded([*command, "/usr/bin/python3", "-I", "-B", "/work/" + RUNNER.name], **LIMITS)
            record["run"] = evaluated
            record["verdict"] = verdict(evaluated, expected)
    with args.output.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(record, stream, indent=2, allow_nan=False)
        stream.write("\n")
    return 0 if record["verdict"] is not None else 1


if __name__ == "__main__":
    raise SystemExit(main())
