"""Check the October and November JS and TS replies and Windows job receipts."""
from __future__ import annotations

import json

from scripts.continue_linked_rules import ROOT, require, sha
from scripts.verify_archived_invoices import CONFIGS, history
from scripts.verify_csv_factorial import read
from scripts import verify_sql_scale as previous

REPORT = ROOT / "reports/2026-12-18-javascript-typescript-replay.json"
PROOF = REPORT.with_name(REPORT.stem + "-adoption.json")
SEAL = "a41992c20403611c5ad4d5cb68d350caa48129f854190f35a5ed5460d6165edb"
TABLES = ROOT / "reports/2026-12-18-experiment-tables-typed-v1"
PARTS = ROOT / "catalog/experiment-ledger-typed-20261218.parts"
TASKS = ("js_merge", "js_pool", "ts_validation")
NEW = {
    "typed_merge_raw_v1": ("Deep merge, raw JS", None),
    "typed_merge_base_v1": ("Deep merge, base cases", 8),
    "typed_merge_more_v1": ("Deep merge, extra cases", 6),
    "typed_pool_raw_v1": ("Worker pool, raw JS", None),
    "typed_pool_base_v1": ("Worker pool, bounded individual checks", 10),
    "typed_pool_waits_v1": ("Worker pool, timed out assertions", 0),
    "typed_pool_settle_v1": ("Worker pool, barrier cases", 3),
    "typed_pool_order_v1": ("Worker pool, synchronous throw and refill traces", 4),
    "typed_pool_kept_v1": ("Worker pool, inputs unchanged in traces", 4),
    "typed_pool_clean_v1": ("Worker pool, no unhandled rejection in three Jobs", None),
    "typed_ts_raw_v1": ("Pagination, raw TS", None),
    "typed_ts_strict_v1": ("Pagination, strict TypeScript 5.9.3", None),
    "typed_ts_loaded_v1": ("Pagination, emitted program loaded", None),
    "typed_ts_base_v1": ("Pagination, original runtime cases", 25),
    "typed_ts_more_v1": ("Pagination, extra fields and limits", 12),
    "typed_resumed_js_bytes_v1": ("Qwen3.6 resumed JS working set limit, bytes", 0),
    "typed_initial_ts_bytes_v1": ("Qwen3.6 original TS working set limit, bytes", 0),
}


def bind_profiles(study: dict) -> None:
    """The Q4 JS replay has a separate working set and original interruption."""
    rows = study["profiles"]
    require(len(rows) == len({p["request"] for p in rows}) == 18
            and len({p["source"] for p in rows}) == 18, "input uniqueness")
    base = read(previous.REPORT)["profiles"]
    for i, p in enumerate(rows):
        history(p)
        group, task = divmod(i, 3)
        require(p["configuration"] == CONFIGS[group] and p["task"] == TASKS[task]
                and p["case"] == f"case{group+1}-{p['task']}", "configuration")
        resumed = group == 2 and task != 2
        require(p["resumed"] is resumed and p["model"] == base[2*group]["model"]
                and p["deadline"] == base[2*group]["deadline"], "lineage")
        if resumed:
            require(p["report"] == "2026-10-24-qwen-q4-native-js-resume.json",
                    "resumed source")
        else:
            require(p["report"] == base[2*group]["report"], "original source")
        require(p["raw"] == (p["source"] == p["visible"])
                and p["old_response_pin"] == (group != 5)
                and ("reviewed" in p) == (group == 5), "source evidence")
        d = read(REPORT.parent / p["report"])
        require(p["resident_max_bytes"] ==
                d.get("resident_limit_receipt", {}).get("maximum_bytes"), "working set")
    a, b = (read(REPORT.parent / rows[i]["report"]) for i in (8, 6))
    require(all(a[k] == b[k] for k in (
        "model", "profile", "request_controls", "controller_sha256", "collector_sha256",
        "verified_runtime_variant", "suite_sha256", "mmap_prefetch_disabled"))
        and rows[8]["resident_max_bytes"] == 14883332096
        and rows[6]["resident_max_bytes"] == rows[7]["resident_max_bytes"] == 12609183744,
        "working set distinction")
    failed, = [r for r in a["tasks"] if r["task"] == "js_pool"]
    require(failed["error"] == study["original_incomplete"]["reason"] == "worker_exit_1"
            and not study["original_incomplete"]["visible"] and not failed["finish_reason"],
            "interrupted request")


def job(receipt: dict, value: dict) -> None:
    """Check containment and exact serialized stdout without executing a reply."""
    wire = (json.dumps(value, ensure_ascii=False, separators=(",", ":")) + "\n").encode()
    require(sha(wire) == receipt["stdout"] and receipt["profile_removed"]
            and receipt["appcontainer"] and receipt["child_exit"] ==
            receipt["capabilities"] == receipt["active_job_processes"] == 0
            and receipt["status"] == "exited" and 0 < receipt["wall_ms"] <= 5000
            and 0 < receipt["peak_working_set_bytes"] <= 256 * 2**20
            and receipt["host_min_available_bytes"] >= 3 * 2**30, "isolated execution")


def count(cases: list) -> int:
    require(all(type(r["passed"]) is bool for r in cases), "boolean verdict")
    return sum(r["passed"] for r in cases)


def trace(checks: list) -> int:
    """Recompute every trace from start order and pre-release state."""
    names = ["first", "second", "refill", "success"]
    require([r["name"] for r in checks] == names, "trace set")
    for i, r in enumerate(checks):
        expected = r["same"] and r["peak"] <= 2 and r["started"] == list(range(i+1))
        expected = expected and r["beforeRelease"] == ("ordered" if i == 3 else "sentinel")
        require(expected is r["passed"], "trace result")
    return count(checks)


def extra_checks(study: dict) -> None:
    """Keep controls and reviewer changes out of the model results."""
    results, sandbox = study["results"], study["sandbox"]
    require(study["history_unchanged"] and study["model_calls"] == study["native_requests"] == 0
            and len(results) == 49 and results.keys() == study["packets"].keys()
            == study["receipts"].keys(), "scope")
    for path, field in (("typed-replay.cjs", "fixture"), ("js-pool-throw-order.cjs", "extra"),
                        ("js-pool-settlement-v1.cjs", "barrier"), ("coding-v1/evaluate_js.cjs", "frozen")):
        require(sha((ROOT / "benchmarks/checks" / path).read_bytes()) == study[field], "fixture")
    require(sha((ROOT / "experiments/coding/typescript-5.9.3-files.json").read_bytes())
            == study["manifest"], "compiler manifest")
    require(sandbox["passed"] and sandbox["outside_marker_unchanged"]
            and not sandbox["child_connection_observed"] and sandbox["loopback_before"]
            and sandbox["loopback_after"], "sandbox")
    for r in study["admission"].values():
        job(r, r["verdict"])
    controls = study["admission"]
    require(controls["isolation-proof"]["verdict"] == sandbox["result"]
            and controls["authored-frozen"]["verdict"]["passed"] == 11 and
            controls["authored-unhandled"]["verdict"]["passed"] == 1, "qualification")
    for k, result in results.items():
        r = study["receipts"][k]
        job(r, result)
        kind = "barrier" if "unhandled_rejection" in result else "ts" if result["compiler"] else "js"
        require(r["response_sha256"] == study["packets"][k]
                and r["evaluator_sha256"] == study["runners"][kind], "packet binding")
        if kind == "ts":
            require(result["compiler"]["files"] == 64
                    and result["compiler"]["version"] == "5.9.3", "compiler")
        if result["checks"] and "started" in result["checks"][0]:
            trace(result["checks"])
    for k, n in {"ctrl-ts":37, "ctrl-strict":37, "ctrl-shallow":5, "ctrl-hang":6,
                 "ctrl-hang-barrier":0, "ctrl-early":3, "ctrl-pool":10,
                 "ctrl-pool-barrier":2, "added-ctrl-early":4, "added-ctrl-pool-barrier":2}.items():
        require(count(results[k]["checks"]) == n, "authored control")
    require(results["ctrl-strict"]["compiler"]["errors"] == [{"code":2322,"line":1}]
            and not results["ctrl-ts"]["compiler"]["errors"], "compiler controls")
    for label, change in study["edits"].items():
        original = results[change["parent"]]
        revised = results[change["key"]]
        require(change["key"] == "added-" + label and original["source"] == change["original"]
                and revised["source"] == change["source"] != original["source"], "edit separation")
    for name, n in {"size":10, "size-trace":3, "size-settlement":3, "arrow":37,
                    "arrow-narrow":37, "narrow":37, "type-only":35, "null-also":37,
                    "both-merge":14}.items():
        d = results["added-"+name]
        require(count(d["checks"]) == n and bool(d.get("compiler", {}).get("errors"))
                == (name == "arrow"), "review result")


def scores(study: dict) -> dict:
    """Omit runtime measurements when JavaScript did not load."""
    bind_profiles(study)
    extra_checks(study)
    results = study["results"]
    out = {}
    for p in study["profiles"]:
        key = p["case"]
        v = results[key]
        checks = v["checks"]
        raw = p["raw"]
        require(v["source"] == p["source"] and
                len({r["label"] for r in checks}) == len(checks), "selected program")
        if p["task"] == "js_merge":
            require(v["loaded"] and len(checks) == 14, "merge cases")
            m = dict(typed_merge_base_v1=count(checks[:8]),
                     typed_merge_more_v1=count(checks[8:]), typed_merge_raw_v1=raw)
            if p["resumed"]:
                m["typed_resumed_js_bytes_v1"] = p["resident_max_bytes"]
        elif p["task"] == "js_pool":
            second = results[key + "-barrier"]
            last = results[study["trace_cases"][key + "-barrier"]]
            require(v["loaded"] and len(checks) == 10 and
                    len(second["checks"]) == 3, "worker cases")
            m = dict(typed_pool_raw_v1=raw, typed_pool_base_v1=count(checks),
                     typed_pool_waits_v1=sum(r["timedOut"] for r in checks),
                     typed_pool_settle_v1=count(second["checks"]),
                     typed_pool_order_v1=trace(last["checks"]),
                     typed_pool_kept_v1=sum(r["same"] for r in last["checks"]),
                     typed_pool_clean_v1=not (v["unhandled"] or
                        second["unhandled_rejection"] or last["unhandled_rejection"]))
        else:
            require(len(checks) == (37 if v["loaded"] else 0), "pagination cases")
            m = dict(typed_ts_raw_v1=raw, typed_ts_loaded_v1=v["loaded"],
                     typed_ts_strict_v1=not v["compiler"]["errors"])
            if v["loaded"]:
                m.update(typed_ts_base_v1=count(checks[:25]), typed_ts_more_v1=count(checks[25:]))
            if p["resident_max_bytes"]:
                m["typed_initial_ts_bytes_v1"] = p["resident_max_bytes"]
        out[p["request"]] = m
    return out


def passed(task: str, m: dict) -> bool:
    """Use one vote per task, independent of the number of assertions."""
    if task == "js_pool":
        return (m["typed_pool_base_v1"] == 10 and m["typed_pool_clean_v1"]
                and m["typed_pool_settle_v1"] == 3 and m["typed_pool_order_v1"] == 4
                and not m["typed_pool_waits_v1"] and m["typed_pool_kept_v1"] == 4)
    if task == "js_merge":
        return m["typed_merge_base_v1"] == 8 and m["typed_merge_more_v1"] == 6
    require(task == "ts_validation", "unknown task")
    return (m["typed_ts_strict_v1"] and m["typed_ts_loaded_v1"]
            and m["typed_ts_base_v1"] == 25 and m["typed_ts_more_v1"] == 12)


def identify(i: int, p: dict) -> tuple[str, str]:
    require(CONFIGS[i // 3] == p["configuration"], "row group")
    return p["configuration"], "legacy-" + p["configuration"]


def check(study: dict, proof: dict) -> dict:
    """Validate every regraded record and prepare expected exported values."""
    expected = scores(study)
    records = {a["id"]: a for file in PARTS.glob("attempts-*.json")
               for a in read(file)["records"]}
    require(len(records) == 18 and proof["native_requests"] == 0
            and proof["preserved_attempt_seals"] == 3154 and
            proof["attempts"] == 3172 and proof["prior_index_sha256"] ==
            read(REPORT.parent / "2026-12-18-sqlite-scale-adoption.json")
            ["index_sha256"], "ledger transition")
    computed = {}
    for i, row in enumerate(study["profiles"]):
        key = row["request"]
        cfg, previous = identify(i, row)
        anchor = proof["selected"][key]
        aid = anchor["attempt_id"]
        record = records[aid]
        require(anchor["configuration_id"] == record["configuration_id"]
                == cfg and anchor["prior_attempt"] == previous
                and anchor["source_sha256"] == row["source"] and
                record["outcome"] == anchor["prior_outcome"] and
                record["evidence"][-1]["sha256"] == SEAL and
                record["evidence"][-2]["sha256"] == row["report_sha256"]
                and record["metrics"]["new_model_inference_v1"]["value"]
                is False, "ledger mapping")
        cells = computed.setdefault(cfg, {})
        for name, value in expected[key].items():
            sample = record["metrics"][name]
            require(name not in cells and sample["complete"] and
                    type(sample["value"]) is type(value) and
                    value == sample["value"], "metric value")
            if type(value) is bool or "denominator" not in sample:
                text = str(value).lower()
            else:
                text = f"{value}/{sample['denominator']}"
            cells[name] = f"graded: {text} [{aid}]"
    require(len(computed) == 6 and sum(map(len, computed.values())) == sum(
        map(len, expected.values())),
            "selected cells")
    return computed


def export(selected: dict, proof: dict) -> None:
    """Compare every new or unchanged ledger value by configuration."""
    from scripts.verify_table_expansion import compare

    prior = read(previous.PROOF)
    compare(previous.TABLES, TABLES, prior["manifest_sha256"],
            proof["manifest_sha256"], selected, list(NEW), 2419, 737)


if __name__ == "__main__":
    proof = read(PROOF)
    require(sha(REPORT.read_bytes()) == SEAL == proof["source_sha256"], "study seal")
    selected = check(read(REPORT), proof)
    export(selected, proof)
    print("Verified 49 diagnostic Jobs, three preflight Jobs, 18 replies,",
          sum(map(len, selected.values())), "cells and 2,419 rows.")
