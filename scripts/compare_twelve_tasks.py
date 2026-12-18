"""Count delivered solutions, harder boundary tests and raw output separately."""
from __future__ import annotations

from scripts import compare_ten_tasks as ten
from scripts import verify_cache_streaming as extra
from scripts.continue_linked_rules import ROOT, require, sha
from scripts.verify_csv_factorial import read

REPORT = ROOT / "reports/2026-12-18-twelve-coding-tasks.json"


def summarize(tasks: dict) -> dict:
    """Keep seconds spent on blank replies. Never give them a code score."""
    start = ten.summarize({k:v for k, v in tasks.items() if k not in extra.TASKS})
    require(set(extra.TASKS) <= tasks.keys() and
            len({v["request"] for v in tasks.values()}) == 12, "twelve unique requests")
    for key in extra.TASKS:
        r = tasks[key]
        require(r["report"] == tasks["ts_validation"]["report"]
                and r["deadline"] == start["deadline"], "changed condition")
        if not r["visible"]:
            require(all(r[k] is None for k in ("behavior", "frozen", "strict", "raw"))
                    and r["tokens"] == 16384, "scoring absent code")
    all_rows = list(tasks.values())
    delivered = [r for r in all_rows if r.get("visible", True)]
    direct = [r for r in delivered if r["behavior"] and r["raw"]]
    strict = [r for r in delivered if r.get("strict", r["behavior"])]
    return dict(
        tasks=tasks, mixed_residency=start["mixed_residency"], deadline=start["deadline"],
        visible=len(delivered), original=sum(r["frozen"] for r in delivered),
        behavior=sum(r["behavior"] for r in delivered), strict=len(strict),
        raw_strict=sum(r["raw"] for r in strict), raw_behavior=len(direct),
        raw_behavior_within_1200=sum(r["seconds"] <= 1200 for r in direct),
        raw_strict_within_1200=sum(r["raw"] and r["seconds"] <= 1200 for r in strict),
        total_seconds=round(sum(r["seconds"] for r in all_rows), 3),
        completion_tokens=sum(r["tokens"] for r in all_rows),
        seconds_without_output=round(sum(r["seconds"] for r in all_rows
                                         if not r.get("visible", True)), 3),
    )


def derive() -> dict:
    """Bind six pairs of remaining requests to the earlier ten tasks."""
    base = ten.derive()
    require(base == read(ten.REPORT), "ten-task baseline")
    study, proof = read(extra.REPORT), read(extra.PROOF)
    require(sha(extra.REPORT.read_bytes()) == extra.SEAL == proof["source_sha256"],
            "remaining requests")
    extra.check(study, proof)
    scores = extra.scores(study)
    groups = {k: v["tasks"] for k, v in base["configurations"].items()}
    for p in study["profiles"]:
        key, task = p["request"], p["task"]
        m = scores[key]
        group = groups[proof["selected"][key]["configuration_id"]]
        require(task not in group, "duplicate task")
        raw = frozen = behavior = strict = None
        if p["source"]:
            raw = p["raw"]
            grade = p["original_grade"]
            frozen = grade["passed"] == grade["total"]
            if task == "ttl_lru":
                behavior = frozen and extra.behavior(m)
                strict = behavior and m["twelve_ttl_invalid_v1"] == 7
            else:
                behavior = strict = frozen and m["twelve_csv_complete_v1"]
        group[task] = dict(request=key, report=p["report"], deadline=p["deadline"],
                           seconds=p["seconds"], tokens=p["output_tokens"], raw=raw,
                           frozen=frozen, behavior=behavior, strict=strict,
                           visible=p["source"] is not None)
    return dict(
        model_calls=0, baseline=sha(ten.REPORT.read_bytes()),
        extension=extra.SEAL, adoption=sha(extra.PROOF.read_bytes()),
        configurations={key: summarize(tasks) for key, tasks in groups.items()},
    )


if __name__ == "__main__":
    require(derive() == read(REPORT), "twelve-task comparison")
    print("Verified 72 assignments including 69 visible answers and three length stops.")
