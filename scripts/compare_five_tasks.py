"""Compare five archived tasks on six exact settings, one vote per task."""
from __future__ import annotations

import json

from scripts import verify_archived_invoices as business
from scripts import verify_builds_schedules as builds
from scripts import verify_interval_review as intervals
from scripts.continue_linked_rules import ROOT, require, sha
from scripts.verify_csv_factorial import read

REPORT = ROOT / "reports/2026-12-18-five-coding-tasks.json"
TASKS = ("inventory_fix", "multi_file", "intervals", "dag", "schedule")


def supplemental(task: str, m: dict) -> bool:
    """Require the full behavioral checks on each task, independent of packaging."""
    if task == "inventory_fix":
        return all(m[f"supplemental_inventory_{mode}_joint_passes_v1"] == 18
                   for mode in ("independent", "sequential"))
    if task == "multi_file":
        return m["supplemental_invoice_helper_all_requirements_v1"] == 5
    if task == "intervals":
        return (all(m[f"interval_cells_{k}_v1"] == 256 for k in
                    ("merged", "unit", "reverse_twice"))
                and m["supplemental_interval_scale_all_exact_results_v1"] == 20
                and m["supplemental_interval_scale_all_inputs_preserved_v1"] == 20)
    if task == "dag":
        return m["build_three_both_pass_v1"] == 384 and m["python_dag_scale_complete_v1"] == 4
    require(task == "schedule", "unknown task")
    return (m["python_schedule_overlap_numeric_correct_v1"] == 5
            and m["python_schedule_overlap_preserved_v1"] == 5)


def summarize(rows: dict) -> dict:
    """Keep the deadline diagnostics separate from the assigned cohorts."""
    require(set(rows) == set(TASKS), "missing task")
    records = list(rows.values())
    require(len({r["report"] for r in records}) == 1 and
            len({r["deadline"] for r in records}) == 1 and
            len({r["request"] for r in records}) == 5, "mixed requests")
    return {
        "report": records[0]["report"], "deadline": records[0]["deadline"],
        "behavior": sum(r["behavior"] for r in records),
        "raw_behavior": sum(r["behavior"] and r["raw"] for r in records),
        "raw_behavior_within_1200": sum(r["behavior"] and r["raw"] and
                                        r["seconds"] <= 1200 for r in records),
        "max_seconds": max(r["seconds"] for r in records),
        "total_seconds": round(sum(r["seconds"] for r in records), 3),
        "completion_tokens": sum(r["tokens"] for r in records),
        "tasks": rows,
    }


def derive() -> dict:
    """Bind all thirty independent prompts to the original ledger configurations."""
    rows = {k: {} for k in builds.CONFIGS}
    sources = {}
    for module in (business, intervals, builds):
        source, proof = read(module.REPORT), read(module.PROOF)
        require(sha(module.REPORT.read_bytes()) == module.SEAL == proof["source_sha256"],
                "study seal")
        module.check(source, proof)
        scores = module.scores(source)
        sources[module.REPORT.name] = dict(study=module.SEAL, adoption=sha(module.PROOF.read_bytes()))
        for p in source["profiles"]:
            key, task = p["request"], p["task"]
            cfg = proof["selected"][key]["configuration_id"]
            if cfg not in rows:
                continue
            require(task not in rows[cfg], "duplicate task")
            grade = p["original_grade"]
            ok = grade["passed"] == grade["total"]
            extra = supplemental(task, scores[key])
            rows[cfg][task] = dict(request=key, report=p["report"], deadline=p["deadline"],
                                   seconds=p["seconds"], tokens=p["output_tokens"], raw=p["raw"],
                                   frozen=ok, supplemental=extra, behavior=ok and extra)
    return dict(sources=sources, model_calls=0, configurations={k: summarize(v)
                for k, v in rows.items()})


if __name__ == "__main__":
    computed = derive()
    require(json.loads(REPORT.read_bytes()) == computed, "five-task comparison")
    print("Verified 30 replies on 6 matched configurations and 5 tasks.")
