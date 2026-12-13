"""Check streaming CSV with several boundaries and empty chunks inside the stream."""
from __future__ import annotations

import json
from pathlib import Path
import sys

VARIANTS = ("single", "targeted", "uneven", "internal-empty")


def load_cases(path: Path) -> list[dict]:
    fixture = json.loads(path.read_bytes())
    if fixture["schema_version"] != 1 or fixture["benchmark"] != "csv-chunks-v2":
        raise ValueError("Unknown CSV diagnostic fixture")
    cases = fixture["cases"]
    if len(cases) != 8 or len({case["id"] for case in cases}) != len(cases):
        raise ValueError("Unexpected CSV case roster")
    for case in cases:
        partitions = case["partitions"]
        raw, = partitions["single"]
        if (tuple(partitions) != VARIANTS
                or len({tuple(chunks) for chunks in partitions.values()}) != len(VARIANTS)
                or any("".join(chunks) != raw for chunks in partitions.values())
                or any(len(partitions[key]) < 3 for key in VARIANTS[1:])
                or "" not in partitions["internal-empty"][1:-1]):
            raise ValueError(f"Unexpected CSV partitions for {case['id']}")
    return cases


def run_checks(parse, cases: list[dict]) -> list[dict]:
    """Supply a fresh unsized iterator for each partition of the same text."""
    results = []
    for case in cases:
        for variant, chunks in case["partitions"].items():
            row = {"id": case["id"], "partition": variant, "passed": False}
            try:
                actual = parse(iter(chunks))
                if not isinstance(actual, list) or any(
                    not isinstance(fields, list) or any(not isinstance(value, str) for value in fields)
                    for fields in actual
                ):
                    row["error"] = "expected-lists"
                elif actual != case["expected_rows"]:
                    row["error"] = "rows-differ"
                else:
                    row["passed"] = True
            except Exception as exc:
                row["error"] = type(exc).__name__
            results.append(row)
    return results


def main() -> int:
    work = Path("/work")
    if sys.platform != "linux" or Path.cwd() != work:
        raise SystemExit("Use the reviewed Linux namespace wrapper.")
    sys.path.insert(0, str(work))
    from evaluate import namespace

    cases = load_cases(work / "cases.json")
    try:
        source = (work / "candidate.py").read_text(encoding="utf-8")
        parse = namespace(source)["parse_csv_chunks"]
        if not callable(parse):
            raise TypeError("Expected a callable CSV entry point")
    except (ValueError, TypeError, SyntaxError, KeyError, ImportError) as exc:
        print(json.dumps({"status": "source-review-required", "error": type(exc).__name__}))
        return 1
    checks = run_checks(parse, cases)
    print(json.dumps({"status": "completed", "passed": sum(c["passed"] for c in checks), "checks": checks}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
