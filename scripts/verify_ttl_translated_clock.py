"""Audit the public TTL clock experiment without running any submitted program."""
from __future__ import annotations

import hashlib
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "reports/2026-12-18-ttl-translated-clock.json"
PROOF = REPORT.with_name(REPORT.stem + "-adoption.json")
TABLES = ROOT / "reports/2026-12-18-experiment-tables-ttl-translated-clock-v1"
ARCHIVE = "2026-12-13-archived-ttl-cache.json"
CLOCK = "2026-12-14-ttl-clock-boundaries.json"
CONSTRUCTORS = "2026-12-16-ttl-constructors-across-archive.json"
SCALES = ("zero", "exact_fraction", "large_integer", "large_lifetime")


def load(path: Path) -> dict:
    return json.loads(path.read_bytes())


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check(valid: bool, detail: str) -> None:
    if not valid:
        raise ValueError(detail)


def verify_guest(entry: dict) -> int:
    receipt = entry["exit"]
    check(receipt["returncode"] == 0 and receipt["host_stop"] is False, "guest exit")
    check(set(entry["trace"]) == set(SCALES), "clock coverage")
    counts = {}
    for name, traces in entry["trace"].items():
        check(len(traces) == 3, "seed count")
        for result, reads in zip(traces, (97, 94, 94)):
            if result["passed"] is True:
                check(result == dict(passed=True, steps=192, observations=reads), "trace length")
            else:
                check(result["passed"] is False and 0 <= result["step"] < 192
                      and result["reason"] and result["observations"] <= reads, "failure record")
        counts[name] = sum(t["passed"] for t in traces)
    check(counts == entry["passed_by_scale"], "per-scale totals")
    return sum(counts.values())


def verify(data: dict, proof: dict) -> dict:
    check(data["schema"] == "ttl-clock-translation-v1" and data["native_requests"] == 0
          and proof["native_requests"] == 0 and data["original_grades_changed"] is False,
          "scope")
    check(data["input_seeds"] == [73, 74, 75] and data["seeds_change_model_sampling"] is False
          and data["actual_operations_per_complete_trace"] == 192, "data seeds")
    check(data["guard"]["new_events"] == 0 and data["guard"]["monitored_records"] == 86
          and data["guard"]["stopping_records"] == 28, "event continuity")
    check(data["guest_options"] == [
        "run", "-C", "compiler=winch", "-C", "cache=n", "-C", "parallel-compilation=n",
        "-W", "max-memory-size=134217728", "-W", "fuel=3900000000", "-W", "timeout=8s",
        "-S", "inherit-env=n", "-S", "inherit-network=n", "-S", "tcp=n", "-S", "udp=n",
        "-S", "threads=n", "-I", "-B", "-"], "guest limits")
    rows, results = data["deployments"], data["source_results"]
    required = {"reports/" + r["native_archive"] for r in rows} | {
        "reports/" + CLOCK, "reports/" + CONSTRUCTORS,
        *("benchmarks/checks/coding-v1/" + name + ".py"
          for name in ("ttl_translated_clock", "ttl_clock_boundaries", "suite", "evaluate"))}
    check(set(data["registry"]) == required and len(required) == 12, "registry coverage")
    for name, pin in data["registry"].items():
        path = (ROOT / name).resolve()
        check(path.is_relative_to(ROOT) and digest(path) == pin, "digest " + name)
    archive = {r["native_request_sha256"]: r for r in load(REPORT.parent / ARCHIVE)["archive_rows"]
               if r["grading_mode"].startswith("frozen") and r["checks_passed"] == r["checks_total"] == 34}
    constructors = load(REPORT.parent / CONSTRUCTORS)
    check(constructors["fixture_sha256"] == data["constructor_fixture_sha256"], "constructor pin")
    old = {r["native_request_sha256"]: r["constructors"] for r in constructors["deployments"]}
    clock = load(REPORT.parent / CLOCK)["deployment_verdicts"]
    check(set(archive) == set(old) == set(clock) == {r["request"] for r in rows[:15]}, "archive coverage")
    check(len(rows) == data["deployment_count"] == proof["new_diagnostic_attempts"] == 20
          and len({r["request"] for r in rows}) == 20
          and len({r["roster_id"] for r in rows}) == data["trained_checkpoints"] == 10,
          "deployment counts")
    check(data["original_cohort_rows"] == 18 and data["post_run_source_identity_links"] == 2
          and set(results) == {r["source"] for r in rows[:18]}
          and len(results) == data["distinct_sources"] == 15
          and len({r["source"] for r in rows[16:]}) == 1, "deduplication")
    check(set(proof["selected"]) == {r["request"] for r in rows}
          and len({v["configuration_id"] for v in proof["selected"].values()}) == 20,
          "ledger links")
    scores = {key: verify_guest(item) for key, item in results.items()}
    for row in rows:
        req, src = row["request"], row["source"]
        entry, link = results[src], proof["selected"][req]
        check(src == entry["exit"]["source_sha256"] == link["source_sha256"], "source identity")
        check(row["trace_passes"] == link["trace_checks"] == scores[src]
              and row["clock_checks"] == sum(t["passed"] for t in entry["clock"].values())
              and row["frozen_checks"] == 34, "scores")
        if req in archive:
            prior = archive[req]
            check(row["native_archive"] == ARCHIVE and prior["profile_alias"] == row["profile"]
                  and prior["native_reply_sha256"] == row["reply"] and prior["source_sha256"] == src
                  and prior["original_reply_unfenced"] == row["raw"], "archived reply")
            check(entry["constructor"] == old[req] and entry["clock"] == clock[req], "repeat checks")
        else:
            record = load(REPORT.parent / row["native_archive"])
            case, screen = record["case"], record["source_screen"]
            frozen = record["grading"]["frozen_score"]
            check(case["status"] == "complete" and case["finish_reason"] == "stop"
                  and record["event_history_unchanged"] is True
                  and case["request_sha256"] == req and case["response_sha256"] == row["reply"]
                  and screen["source_sha256"] == src and screen["whole_answer"] == row["raw"]
                  and frozen["passed"] == frozen["total"] == 34, "direct reply")
    check({k: verify_guest(v) for k, v in data["controls"].items()}
          == {"reference": 12, "float-clock": 6, "purge-oldest-only": 0}, "controls")
    check(Counter(scores.values()) == {12: 14, 6: 1}
          and [r["roster_id"] for r in rows if r["trace_passes"] < 12] == ["M53"], "outlier")
    failed = next(results[r["source"]] for r in rows if r["roster_id"] == "M53")
    for name, step, tick, reads in (("large_integer", 1, 0, 1), ("large_lifetime", 6, 3, 3)):
        check(failed["trace"][name] == [
            dict(passed=False, reason="absent", step=step, tick=tick, observations=reads)] * 3,
            "prefix failure")
    cons = [results[r["source"]]["constructor"] for r in rows]
    check(all(c["float_capacity"] == "value-error" and c["fractional_exact_expiry"] is True
              and c["positive_fractional_ttl"] == "accepted" for c in cons), "fractional inputs")
    return dict(requests=len(rows), sources=len(scores), checkpoints=data["trained_checkpoints"],
                complete_trace_sets=sum(r["trace_passes"] == 12 for r in rows),
                unique_passes=list(scores.values()).count(12),
                rejected_nan=sum(c["nan_ttl"] == "value-error" for c in cons),
                retained_nan=sum(c["nan_retains_value"] is True for c in cons),
                rejected_boolean=sum(c["boolean_capacity"] == "value-error" for c in cons))


def audit() -> dict:
    proof = load(PROOF)
    check(proof["source_sha256"] == digest(REPORT), "public evidence changed")
    check(proof["manifest_sha256"] == digest(TABLES / "manifest.json"), "manifest")
    manifest = load(TABLES / "manifest.json")
    check(proof["attempts"] == proof["preserved_attempt_seals"] + 20 == 3007
          and proof["configurations"] == manifest["rows"] == 2419, "ledger counts")
    ids = {key for page in manifest["pages"] for key in page["configuration_ids"]}
    check(len(ids) == manifest["rows"]
          and all(r["configuration_id"] in ids for r in proof["selected"].values()), "table coverage")
    return verify(load(REPORT), proof)


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2))
