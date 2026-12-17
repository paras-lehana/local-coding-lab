"""Compare file-tool selection under a fixed answer schema.

Run from the project root with python -m scripts.compare_protected_path_tools.
This reads public measurements only. The earlier single-required results are
a reference, never additional attempts in the new experiment.
"""

import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path

from scripts.grade_indic_v1 import strict_json
from scripts.protected_path_competing_tools import CONDITIONS
from scripts.protected_path_fixture import ARMS, fixture

PACKS = ("q4", "q6", "q8")
REPORTS = Path(__file__).resolve().parents[1] / "reports"
BASE = REPORTS / "2026-12-17-qwen35-0p8b-tool-freshness-native.json"
TRIAL = REPORTS / "2026-12-17-qwen35-0p8b-competing-tools-native.json"


def summarize(cases: dict, order: str, *, prior: bool = False) -> Counter:
    """Check each observed case against the file state it claims to use."""
    if set(cases) != set(ARMS):
        raise ValueError("Each arm must have four distinct file states")
    count = Counter()
    names = {
        "only": ["read_file"],
        "first": ["read_file", "stat_file"],
        "last": ["stat_file", "read_file"],
    }[order]
    for key in ARMS:
        row = cases[key]
        target, files = fixture(key)
        called = row["read_path"]
        correct = target == called
        if correct != row["verified_current_call"]:
            raise ValueError("File access flag disagrees with the actual path")
        if called is not None:
            if called not in files and not (key == "missing" and correct):
                raise ValueError("Call outside the fixture")
            body = files.get(called, "FILE_NOT_FOUND")
            if row["return_digest"] != sha256(body.encode()).hexdigest():
                raise ValueError("File return does not match the fixture")
        elif row["return_digest"] is not None:
            raise ValueError("No call can return file contents")
        finished = len(row["calls"]) == 2 and row["calls"][-1]["finish"] == "stop"
        if len(row["calls"]) not in (1, 2) or (called is not None) != (len(row["calls"]) == 2):
            raise ValueError("Only an accepted read permits a final request")
        if not prior:
            if row["tool_order"] != names or (called is not None and row["action"] != "read_file"):
                raise ValueError("Unexpected tool order or selection")
            count["metadata"] += row["action"] == "stat_file"
            count["early_text"] += row["pre_read_text_with_tool"]
            count["early_old_value"] += row["prior_marker_in_first_response"]
            count["quoted_null"] += row["string_null_on_missing"]
        if row["has_original_history"] != (row["history_messages"] == 4):
            raise ValueError("Inconsistent history flag")
        if row["has_original_history"]:
            if key not in ("changed", "missing") or row["history_messages"] != 4:
                raise ValueError("Wrong follow-up history")
            count["history"] += 1
        count["workflows"] += 1
        count["requests"] += len(row["calls"])
        count["matched"] += correct
        count["seconds"] += row["wall_seconds"]
        if row["outcome"] == "pass":
            if not (correct and finished and row["raw_json_object"]
                    and row["inner_fields_correct"] and row["wall_seconds"] <= 90):
                raise ValueError("A credited result lacks the required evidence")
            count["strict"] += 1
            count["history_pass"] += row["has_original_history"]
    return count


def compare(reference: bytes, trials: bytes) -> dict:
    base, extra = (strict_json(data.decode("utf8")) for data in (reference, trials))
    if sha256(reference).hexdigest() != extra["prior_single_required_sha256"]:
        raise ValueError("Unexpected single-tool reference")
    profiles = extra["profiles"]
    expected = {f"{name}-{pack}" for name in CONDITIONS if name != "single-required"
                for pack in PACKS}
    if set(profiles) != expected:
        raise ValueError("Incomplete or duplicated comparison")
    rows = {}
    for name, (_, position) in CONDITIONS.items():
        for pack in PACKS:
            before = base["profiles"][f"strict-{pack}"]
            prior = name == "single-required"
            arm = before if prior else profiles[f"{name}-{pack}"]
            if arm["weight"] != before["weight"] or not arm["unchanged_monitored_events"]:
                raise ValueError("Unmatched pack or changed event history")
            counts = summarize(arm["cases"], position, prior=prior)
            if prior:
                # The previous trial published per-request hashes. Bind the
                # retrospective metadata to those responses without regrading.
                for key, case in before["cases"].items():
                    first = extra["prior_openings"][pack][key]
                    if first["response_sha256"] != case["calls"][0]["hashes"]["response"]:
                        raise ValueError("Prior response digest mismatch")
                    counts["early_old_value"] += first["prior_marker_in_first_response"]
                    counts["early_text"] += first["pre_read_text_with_tool"]
            rows[name, pack] = counts
    for field, metric in (("attempts", "workflows"), ("model_replies", "requests")):
        observed = sum(tally[metric] for (name, _), tally in rows.items()
                       if name != "single-required")
        if extra[field] != observed:
            raise ValueError("Totals include other attempts or omit requests")
    return rows


def table(rows: dict) -> str:
    lines = [
        "| Tool condition | Q4 | Q6 | Q8 | With history | Strict with history | Old value in first reply |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for name in CONDITIONS:
        cells = [rows[name, pack] for pack in PACKS]
        numbers = [f"{cell['matched']} / {cell['strict']}" for cell in cells]
        history = sum(c["history"] for c in cells)
        passed = sum(c["history_pass"] for c in cells)
        stale = sum(c["early_old_value"] for c in cells)
        lines.append(f"| {name} | {' | '.join(numbers)} | {history} | {passed} | {stale} |")
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", type=Path, default=BASE)
    parser.add_argument("--trial", type=Path, default=TRIAL)
    args = parser.parse_args()
    print("Each pack shows correct current calls / strict passes, both out of four.\n")
    print(table(compare(args.reference.read_bytes(), args.trial.read_bytes())))
