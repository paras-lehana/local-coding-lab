"""Compare existing Continue runs on the three frozen Lantern worktrees.

Run from the lab root with python -m scripts.compare_lantern_live.
Only reads public receipts. Does not invoke a model or execute generated code.
"""
from __future__ import annotations

import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path
import re

from scripts.grade_indic_v1 import strict_json

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"
MANIFEST = ROOT / "benchmarks/plans/lantern-live-comparison-v1.json"
GROUPS = {"test_cap_and_large_attempts", "test_changed_progression_before_cap",
          "test_invalid_type", "test_negative_int", "test_result_type"}
LINKS = {".github/copilot-instructions.md", ".claude/CLAUDE.md"}
ARMS = ("unchanged", "recovered", "omitted")


def require(ok: bool, message: str) -> None:
    if not ok:
        raise ValueError(message)


def pinned(folder: Path, pin: dict) -> dict:
    name = pin["file"]
    require(re.fullmatch(r"[A-Za-z0-9_.-]+\.json", name) is not None, "Unsafe receipt name")
    path = folder / name
    require(path.resolve().parent == folder.resolve() and not path.is_symlink(), "Receipt left folder")
    raw = path.read_bytes()
    require(sha256(raw).hexdigest() == pin["sha256"], f"Changed receipt {name}")
    return strict_json(raw.decode("utf-8"))


def job_id(record: dict) -> str:
    proof = record.get("proof", record)
    require(proof.get("owned_job_empty", proof.get("job_empty")) is True, "Unclosed native Job")
    for name in ("native_job_sha256", "wire_evidence_sha256"):
        require(bool(re.fullmatch("[a-f0-9]{64}", proof[name])), "Missing wire or Job identity")
    return proof["native_job_sha256"]


def check_grade(record: dict, grade: dict | None, freeze: dict) -> int | None:
    """Only the final saved bytes in this run can receive an isolated grade."""
    if grade is None:
        return None
    require(record["arm"] == "recovered" and record["saved_script_changed"], "No recovery save")
    require(grade["native_job_sha256"] == job_id(record), "Grade from another native Job")
    require(grade["frozen_checks_sha256"] == freeze["behavior_checks_sha256"], "Checks changed")
    saves = {grade[k] for k in ("terminal_save_sha256", "terminal_saved_sha256") if k in grade}
    require(saves == {record["saved_script_sha256"]}, "Terminal bytes differ")
    result = grade["grades"]["terminal_save"]
    if result["status"] == "syntax_error":
        return 0
    groups = result["groups"]
    require(result["status"] == "graded" and set(groups) == GROUPS and
            all(type(v) is bool for v in groups.values()), "Invalid grade")
    return sum(groups.values())


def classify(record: dict, grade: dict | None, freeze: dict) -> dict:
    """Disaggregate file delivery, original-turn completion and saved behavior."""
    arm = record["arm"]
    require(arm in ARMS and record["plan_sha256"] == freeze["plan_sha256"], "Different fixture")
    job = job_id(record)
    proof = record.get("proof", record)
    if proof.get("events_matched", proof.get("events_match")) is not True:
        review = (grade or {}).get("uptime_closeout", {})
        require(review.get("job_sha256") == job and review.get("provider") == "EventLog" and
                review.get("event_id") == 6013 and review.get("earlier_pids_absent") is True,
                "Unreviewed event change")
    requests = record["requests"]
    require(bool(requests) and [r["request_number"] for r in requests] == list(range(1, len(requests)+1)),
            "Missing original-turn request")
    require(requests[0]["exact_attachment_paths"] == ["AGENTS.md"] and
            record["root_attachment_request"] == 1, "Unverified root")
    read_at = {}
    for req in requests:
        for key in ("request_sha256", "response_sha256"):
            require(bool(re.fullmatch("[0-9a-f]{64}", req[key])), "Missing wire digest")
        for path in req["verified_model_read_paths"]:
            read_at.setdefault(path, req["request_number"])
    require(sorted(read_at) == record["verified_tool_read_paths"], "Inconsistent returned sources")
    require({path: read_at.get(path) for path in LINKS} == record["linked_rule_read_requests"],
            "Linked rule receipt differs")
    both = LINKS <= read_at.keys()
    ordered = record["linked_rules_read_before_primary"]
    current = {"unchanged": "docs/rules/current.md", "recovered": "docs/releases/lantern-cadence.md",
               "omitted": "docs/rules/index.md"}[arm]
    require(not ordered or both, "Missing linked instructions")
    authority = record["authoritative_path_order_pass"]
    if authority:
        require(current in read_at, "Absent authority")
        if arm != "unchanged":
            require(record["fallback_followed_verified_error"] and
                    1 <= record["primary_read_failure_request"] < read_at["docs/rules/index.md"],
                    "Unverified fallback")
        if arm == "recovered":
            require(read_at["docs/rules/index.md"] < read_at[current] and
                    not record["replacement_exposed_before_index"], "Replacement leak or wrong order")
    route = ordered and authority and not record["mutation_proposed_before_current_read"] and not record["unplanned_exact_attachments"]
    require(route == record["instruction_route_pass"], "Contradictory route")
    terminal = record["completed_under_wire_deadline"]
    closeout = record.get("operator_closeout", {})
    require(closeout.get("completed_under_wire_deadline", terminal) == terminal, "Contradictory closeout")
    wall = closeout.get("open_window_seconds", record.get("submit_to_terminal_seconds"))
    seconds = record["wire_window_seconds"]
    require(0 <= seconds and (not terminal or (seconds <= 1200 and requests[-1]["finish_reason"] == "stop"
            and requests[-1]["visible_text_present"])), "No original-turn final within budget")
    changed = record["saved_script_sha256"] != freeze["fixture_sha256"]["src/retry.py"]
    require(changed == record["saved_script_changed"], "Changed file status differs")
    score = check_grade(record, grade, freeze)
    answer = record["exact_missing_rule_response"] if arm == "omitted" else record["current_rule_cited_in_final"]
    code_read = "src/retry.py" in read_at
    if arm == "recovered":
        first_edit = record["first_mutating_tool_request"]
        correct_file = (code_read and changed and score == 5 and first_edit is not None
                        and read_at["src/retry.py"] <= first_edit)
    else:
        correct_file = not changed and record["first_mutating_tool_request"] is None and (arm == "omitted" or code_read)
    complete = route and terminal and answer and correct_file and not record["unexpected_workspace_changes"]
    quant = record.get("weight_quant", record.get("quantization"))
    checkpoint = record.get("model_checkpoint", record.get("checkpoint"))
    context = record.get("native_ctx", record.get("native_profile", {}).get("slot_tokens"))
    require(bool(checkpoint and quant and context), "Missing model or native context")
    return dict(job=job, arm=arm, model=checkpoint, quant=quant, context=context, route=route, linked=both,
                authority=authority, code_read=code_read, terminal=terminal, changed=changed, answer=answer,
                grade=score, passed=complete, turns=len(requests), seconds=round(seconds, 2),
                wall=None if wall is None else round(wall, 2))


def compare(manifest: Path = MANIFEST) -> list[dict]:
    spec = strict_json(manifest.read_text(encoding="utf-8"))
    freeze = pinned(MANIFEST.parent, spec["freeze"])
    jobs, rows = set(), []
    for trial in spec["trials"]:
        record = pinned(REPORTS, trial["evidence"])
        grade = pinned(REPORTS, trial["grade"]) if "grade" in trial else None
        row = classify(record, grade, freeze)
        require(row["job"] not in jobs, "Duplicate native Job")
        jobs.add(row["job"])
        rows.append(row | {"source": trial["evidence"]["file"], "condition": trial["condition"],
                           "grade_file": trial.get("grade", {}).get("file")})
    require(bool(rows), "No live editor evidence")
    return rows


def markdown(rows: list[dict]) -> str:
    counts = Counter(k for row in rows for k in ("linked", "route", "terminal", "changed", "passed") if row[k])
    lines = [f"Across **{len(rows)}** runs, **{counts['linked']}** read both linked instructions, "
             f"**{counts['route']}** followed the full policy route, **{counts['terminal']}** "
             f"finished with the original user turn in scope and **{counts['changed']}** changed the file. "
             f"**{counts['passed']}** met every recorded requirement.",
             "", "| Model and weights | Slot | Setup | Policy | Turns | Wire s | Wall s | Route | Final | File | All |",
             "|---|---:|---|---|---:|---:|---:|---|---|---|---|"]
    for row in sorted(rows, key=lambda r: (r["model"], r["quant"], r["condition"], r["context"], ARMS.index(r["arm"]))):
        label = row["model"].removeprefix("LiquidAI/").removesuffix(" QAD").removesuffix(" stock")
        file = "changed, ungraded" if row["changed"] else "unchanged"
        if row["grade"] is not None:
            file = f"[{row['grade']}/5]({row['grade_file']})"
        wall = "—" if row["wall"] is None else f"{row['wall']:.2f}"
        flags = {k: "yes" if row[k] else "no" for k in ("route", "terminal", "passed")}
        lines.append(f"| [{label} {row['quant']}]({row['source']}) | {row['context']:,} | {row['condition']} | "
                     f"{row['arm']} | {row['turns']} | {row['seconds']:.2f} | {wall} | {flags['route']} | "
                     f"{flags['terminal']} | {file} | {flags['passed']} |")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=MANIFEST)
    parser.add_argument("--check", type=Path, help="Verify the table in a published report")
    args = parser.parse_args()
    result = markdown(compare(args.manifest))
    if args.check:
        require(args.check.read_text(encoding="utf-8").count(result) == 1, "Stored table differs")
    else:
        print(result)


if __name__ == "__main__":
    main()
