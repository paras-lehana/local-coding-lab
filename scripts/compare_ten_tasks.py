"""Count one vote per assignment. Separate resumed settings from single runs."""
from __future__ import annotations

from scripts import compare_seven_tasks as seven
from scripts import verify_typed_replay as typed
from scripts.continue_linked_rules import ROOT, require, sha
from scripts.verify_csv_factorial import read

REPORT = ROOT / "reports/2026-12-18-ten-coding-tasks.json"


def summarize(tasks: dict) -> dict:
    """Exclude any mixed working-set series from same-condition ranking."""
    require(set(tasks) == set(seven.original.TASKS + seven.sql.TASKS + typed.TASKS),
            "task set")
    values = list(tasks.values())
    require(len({v["request"] for v in values}) == 10 and
            len({v["deadline"] for v in values}) == 1, "mixed requests or deadlines")
    resumed = [t for t, v in tasks.items() if v.get("resumed")]
    original = {v["report"] for v in values if not v.get("resumed")}
    require(len(original) == 1, "multiple starting reports")
    if resumed:
        require(set(resumed) == {"js_merge", "js_pool"} and
                original == {"2026-10-24-qwen-q4-native-coding.json"} and
                all(tasks[t]["report"] == "2026-10-24-qwen-q4-native-js-resume.json"
                    for t in resumed), "unrecognized resume")
    direct = [v for v in values if v["behavior"] and v["raw"]]
    return dict(
        tasks=tasks, mixed_residency=bool(resumed),
        behavior=sum(v["behavior"] for v in values),
        frozen=sum(v["frozen"] for v in values),
        raw_behavior=len(direct),
        raw_behavior_within_1200=sum(v["seconds"] <= 1200 for v in direct),
        total_seconds=round(sum(v["seconds"] for v in values), 3),
        completion_tokens=sum(v["tokens"] for v in values),
        deadline=values[0]["deadline"],
    )


def derive() -> dict:
    """Match the seven-task rows before adding the three language checks."""
    base = seven.derive()
    require(read(seven.REPORT) == base, "seven-task baseline")
    study, proof = read(typed.REPORT), read(typed.PROOF)
    require(sha(typed.REPORT.read_bytes()) == typed.SEAL == proof["source_sha256"],
            "typed study")
    typed.check(study, proof)
    evaluations = typed.scores(study)
    groups = {k: v["tasks"] for k, v in base["configurations"].items()}
    for p in study["profiles"]:
        req, task = p["request"], p["task"]
        group = groups[proof["selected"][req]["configuration_id"]]
        require(task not in group, "duplicate task")
        grade = p["original_grade"]
        ok = grade["passed"] == grade["total"]
        extra = typed.passed(task, evaluations[req])
        group[task] = dict(request=req, report=p["report"], deadline=p["deadline"],
                           seconds=p["seconds"], tokens=p["output_tokens"], raw=p["raw"],
                           frozen=ok, supplemental=extra, behavior=ok and extra,
                           resumed=p["resumed"])
    return dict(
        model_calls=0, baseline=sha(seven.REPORT.read_bytes()),
        typed=typed.SEAL, adoption=sha(typed.PROOF.read_bytes()),
        configurations={key: summarize(tasks) for key, tasks in groups.items()},
    )


if __name__ == "__main__":
    require(derive() == read(REPORT), "ten-task comparison")
    print("Verified 60 replies, five same-condition series and one resumed series.")
