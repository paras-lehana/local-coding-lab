"""Count one vote per task for the six settings shared by seven tasks."""
from __future__ import annotations

from scripts import compare_five_tasks as original
from scripts import verify_sql_scale as sql
from scripts.continue_linked_rules import ROOT, require, sha
from scripts.verify_csv_factorial import read

REPORT = ROOT / "reports/2026-12-18-seven-coding-tasks.json"


def summarize(tasks: dict) -> dict:
    """Retain original time limits and identify direct, usable output."""
    require(set(tasks) == set(original.TASKS + sql.TASKS), "task set")
    values = list(tasks.values())
    require(len({v["request"] for v in values}) == 7 and
            len({v["report"] for v in values}) == 1 and
            len({v["deadline"] for v in values}) == 1, "mixed cohort")
    direct = [v for v in values if v["behavior"] and v["raw"]]
    return dict(
        tasks=tasks,
        behavior=sum(v["behavior"] for v in values),
        frozen=sum(v["frozen"] for v in values),
        raw_behavior=len(direct),
        raw_behavior_within_1200=sum(v["seconds"] <= 1200 for v in direct),
        total_seconds=round(sum(v["seconds"] for v in values), 3),
        completion_tokens=sum(v["tokens"] for v in values),
        deadline=values[0]["deadline"],
    )


def derive() -> dict:
    """Rebuild the five-task baseline before matching the two SQL tasks."""
    base = original.derive()
    require(read(original.REPORT) == base, "five-task baseline")
    study, proof = read(sql.REPORT), read(sql.PROOF)
    require(sha(sql.REPORT.read_bytes()) == sql.SEAL == proof["source_sha256"],
            "SQL report")
    sql.check(study, proof)
    groups = {k: v["tasks"] for k, v in base["configurations"].items()}
    for p in study["profiles"][:12]:
        request = p["request"]
        cfg = proof["selected"][request]["configuration_id"]
        row = groups[cfg]
        require(p["task"] not in row, "duplicate task")
        result = study["results"][p["source"]]
        extra = all(v["values_exact"] and v["names_exact"]
                    for v in result["holdout"].values())
        extra = extra and all(map(sql.exact, result["scale"].values()))
        row[p["task"]] = dict(
            request=request, report=p["report"], deadline=p["deadline"],
            seconds=p["seconds"], tokens=p["output_tokens"], raw=p["raw"],
            frozen=all(result["frozen"]), supplemental=extra,
            behavior=sql.passed(result),
        )
    return dict(
        model_calls=0, baseline=sha(original.REPORT.read_bytes()),
        sql=sql.SEAL, sql_adoption=sha(sql.PROOF.read_bytes()),
        configurations={key: summarize(tasks)
                        for key, tasks in groups.items()},
    )


if __name__ == "__main__":
    require(derive() == read(REPORT), "seven-task comparison")
    print("Verified 42 responses across seven tasks and six settings.")
