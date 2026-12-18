"""Reconcile cache and CSV assignments and keep output-limit stops ungraded."""
from __future__ import annotations

from scripts import verify_csv_factorial as csv
from scripts import verify_typed_replay as previous
from scripts.continue_linked_rules import ROOT, require, sha
from scripts.verify_archived_invoices import CONFIGS
from scripts.verify_csv_factorial import read

REPORT = ROOT / "reports/2026-12-18-cache-and-streaming.json"
PROOF = REPORT.with_name(REPORT.stem + "-adoption.json")
SEAL = "543034a524f9a35378b4f0a4b6022c21caa6a392d682572d841bc4a65886092d"
TABLES = ROOT / "reports/2026-12-18-experiment-tables-twelve-v1"
PARTS = ROOT / "catalog/experiment-ledger-twelve-20261218.parts"
TASKS = ("ttl_lru", "csv_stream")
NEW = {
    **{f"twelve_{key}_{kind}_v1": (f"{name}, {label}", dtype)
       for key, name in (("ttl", "Cache"), ("csv", "CSV"))
       for kind, label, dtype in (
           ("visible", "visible answer", None), ("tokens", "output tokens", 0),
           ("seconds", "full request seconds", 0), ("raw", "bare code", None))},
    "twelve_ttl_frozen_v1": ("Cache, original checks", 34),
    "twelve_ttl_boundaries_v1": ("Cache, expiry and replacement", 5),
    "twelve_ttl_clocks_v1": ("Cache, translated clock traces", 12),
    "twelve_ttl_sizes_v1": ("Cache, capacity checks", 3),
    "twelve_ttl_invalid_v1": ("Cache, invalid input diagnostics", 7),
    "twelve_ttl_nan_live_v1": ("Cache, NaN retained an entry", None),
    **{f"twelve_ttl_lines_{size}_v1": (f"Cache, insert lines at capacity {size}", 0)
       for size in (32, 128, 512)},
    "twelve_csv_blocks_v1": ("CSV, code blocks in response", 0),
    "twelve_csv_complete_v1": ("CSV, all tested layouts and workload behaviors", None),
}


def binding(p: dict, i: int) -> None:
    """Accept an absent grade only when an original length stop is documented."""
    task = TASKS[i % 2]
    require(p["task"] == task and p["configuration"] == CONFIGS[i//2], "task order")
    path = REPORT.parent / p["report"]
    require(path.parent == REPORT.parent and sha(path.read_bytes()) == p["report_sha256"],
            "native source")
    d = read(path)
    for k in ("request", "response"):
        require((p[k] in path.read_text("utf8")) == p["old_"+k+"_pin"], "earlier evidence")
    records = d.get("tasks", d.get("coding", d.get("coding_tasks")))
    if isinstance(records, dict):
        records = records["tasks"]
    case, = [r for r in records if r["task"] == task]
    require(p["finish"] == case["finish_reason"] and
            p["seconds"] == round(case["wall_seconds"], 3), "completion")
    if p["source"] is None:
        require(p["visible"] == sha(b"") and p["finish"] == "length" and
                case["first_content_seconds"] is p["first_content_seconds"] is None
                and p["output_tokens"] == p["limit"] == 16384
                and p["original_grade"] is None and not p["raw"], "no visible code")
        return
    require(p["finish"] == "stop" and p["first_content_seconds"] ==
            round(case["first_content_seconds"], 3) and
            p["raw"] == (p["source"] == p["visible"]), "delivery")
    if "grading" in d:
        case, = [r for r in d["grading"]["rows"] if r["task"] == task]
    grade = case.get("frozen_checks")
    if grade is None:
        grade = dict(passed=case["checks_passed"], total=case["checks_total"])
    require(grade == p["original_grade"], "grade")


def cache(study: dict, source: str) -> dict:
    """Check original traces, three capacity levels and independent input handling."""
    v = study["results"][source + "-correct"]
    sizes = study["results"][source + "-scale"]
    require(set(sizes) == {"32", "128", "512"} and len(v["frozen"]) == 34
            and len(v["clock"]) == 5 and len(v["trace"]) == 4 and
            all(len(group) == 3 for group in v["trace"].values()), "cache checks")
    c = v["constructor"]
    checks = [c[k] for k in ("nan_ttl", "float_capacity", "boolean_capacity")]
    require(set(v["invalid"]) == {"none", "string", "boolean", "fractional-capacity"},
            "invalid case set")
    checks.extend(v["invalid"].values())
    m = dict(twelve_ttl_frozen_v1=sum(v["frozen"]),
             twelve_ttl_boundaries_v1=sum(a["passed"] for a in v["clock"].values()),
             twelve_ttl_clocks_v1=sum(a["passed"] for g in v["trace"].values() for a in g),
             twelve_ttl_invalid_v1=checks.count("value-error"), twelve_ttl_sizes_v1=0)
    require(c["positive_fractional_ttl"] == "accepted" and c["fractional_exact_expiry"],
            "fractional lifetime")
    if c["nan_ttl"] == "accepted":
        require(type(c["nan_retains_value"]) is bool, "NaN observation")
        m["twelve_ttl_nan_live_v1"] = c["nan_retains_value"]
    else:
        require(c["nan_retains_value"] is None, "rejected NaN")
    for n, result in sizes.items():
        if result.get("status") == "case-raised":
            require(result["error_type"] == "KeyError", "unexpected scale error")
            continue
        insert, hits, purge = [result[k] for k in
                               ("full-live-insert", "live-hits", "purge-after-reads")]
        require(all(r["status"] == "returned" and 0 < r["line_events"] <= 100000
                    for r in (insert, hits, purge)), "capacity execution")
        ok = (insert["passed"] and hits["observed"] and purge["passed"] and
              purge["live_preserved"] == purge["expired_missing"] == int(n)//2)
        if ok:
            m["twelve_ttl_sizes_v1"] += 1
            m[f"twelve_ttl_lines_{n}_v1"] = insert["line_events"]
    return m


def behavior(m: dict) -> bool:
    """Valid clocks and workloads. Keep atypical constructor inputs separate."""
    return all(m[f"twelve_ttl_{key}_v1"] == val for key, val in
               (("frozen", 34), ("boundaries", 5), ("clocks", 12), ("sizes", 3)))


def packets(study: dict) -> None:
    """Check every guest, including authored controls and two independent reviews."""
    require(study["native_requests"] == 0 and study["history_unchanged"] and
            len(study["results"]) == 18 and study["results"].keys()
            == study["receipts"].keys() == study["packets"].keys(), "guest scope")
    for name, digest in study["fixtures"].items():
        require(sha((ROOT / "benchmarks/checks/coding-v1" / name).read_bytes()
                    .replace(b"\r\n", b"\n")) == digest, "TTL fixture")
    for k, value in study["results"].items():
        receipt = study["receipts"][k]
        require(receipt["packet_sha256"] == study["packets"][k], "packet")
        # Reconstruct numeric JSON key order used by the guest (32, 128, 512).
        if k.endswith("-scale"):
            value = {int(i): row for i, row in value.items()}
        csv.check_guest(receipt, value)
    ref = study["controls"]
    require(behavior(cache(study, ref["reference"])), "reference")
    for name in ("float-clock", "purge-oldest-only"):
        v = study["results"][ref[name] + "-correct"]
        require(not all(r["passed"] for g in v["trace"].values() for r in g), "control")
    digest = study["control_code"]
    require(sha((ROOT / "benchmarks/checks/ttl_fixed_lifetime.py").read_bytes().replace(b"\r\n", b"\n"))
            == digest, "reviewer implementation")
    optimized = cache(study, digest)
    require(behavior(optimized) and optimized["twelve_ttl_invalid_v1"] == 7 and
            all(optimized[f"twelve_ttl_lines_{n}_v1"] == 192 for n in (32, 128, 512))
            and behavior(cache(study, study["reviewer"])), "separate corrections")


def scores(study: dict) -> dict:
    """Keep missing output, original answer, reviewed block and code grades distinct."""
    packets(study)
    base = read(csv.earlier.STUDY)
    more = read(csv.STUDY)
    require(sha(csv.earlier.STUDY.read_bytes()) == study["csv"] == csv.earlier.SEAL
            and sha(csv.STUDY.read_bytes()) == study["factor"] == csv.SEAL,
            "CSV receipts")
    csv.earlier.check(base, read(csv.earlier.PROOF))
    csv.check(more, read(csv.PROOF))
    rows = study["profiles"]
    require(len(rows) == len({r["request"] for r in rows}) == 12 and
            [i for i, r in enumerate(rows) if not r["source"]] == [1, 4, 9],
            "assignment scopes")
    out = {}
    for i, p in enumerate(rows):
        binding(p, i)
        key, task = p["request"], p["task"]
        prefix = "twelve_ttl_" if task == TASKS[0] else "twelve_csv_"
        out[key] = m = {prefix+"visible_v1": bool(p["source"]),
                        prefix+"tokens_v1": p["output_tokens"], prefix+"seconds_v1": p["seconds"]}
        if not p["source"]:
            if task == TASKS[1]:
                require(any(x.get("request") == key and x["response"] == p["response"]
                            for x in base["excluded"]), "CSV exclusion")
            continue
        m[prefix+"raw_v1"] = p["raw"]
        if task == TASKS[0]:
            require(p["source"] not in {*study["controls"].values(), study["reviewer"],
                                         study["control_code"]}, "reviewer substitution")
            m.update(cache(study, p["source"]))
            require(m["twelve_ttl_frozen_v1"] == p["original_grade"]["passed"], "TTL score")
            continue
        variants = [v for v in base["profiles"] if v["request"] == key]
        one, = [v for v in variants if v["selected"]]
        two, = [v for v in more["profiles"] if v["selected"] and v["request"] == key]
        require(one["source"] == two["source"] == p["source"] and
                one["response"] == two["response"] == p["response"]
                and [r["source"] for r in variants] == p["blocks"]
                and one["block"] == p["selected"] == len(variants), "CSV selected source")
        first = csv.earlier.result(one)
        follow = csv.values(two, more["receipts"])
        require(first["frozen"] == p["original_grade"]["passed"], "CSV base score")
        m["twelve_csv_blocks_v1"] = len(variants)
        m["twelve_csv_complete_v1"] = (
            first["frozen"] == 120 and first["multi"] == 32 and first["long"] == 8 and
            first["intact"] == len(csv.earlier.CASES) and follow[4:] == [120,360,2,150,450,False])
    return out


def identify(i: int, p: dict) -> tuple[str, str]:
    require(CONFIGS[i // 2] == p["configuration"], "lineage")
    return p["configuration"], "legacy-" + p["configuration"]


def check(study: dict, proof: dict) -> dict:
    """Validate every regraded record and prepare expected exported values."""
    expected = scores(study)
    records = {a["id"]: a for file in PARTS.glob("attempts-*.json")
               for a in read(file)["records"]}
    require(len(records) == 12 and proof["native_requests"] == 0
            and proof["preserved_attempt_seals"] == 3172 and
            proof["attempts"] == 3184 and proof["prior_index_sha256"] ==
            read(REPORT.parent / "2026-12-18-javascript-typescript-replay-adoption.json")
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
            proof["manifest_sha256"], selected, list(NEW), 2419, 754)


if __name__ == "__main__":
    proof = read(PROOF)
    require(sha(REPORT.read_bytes()) == SEAL == proof["source_sha256"], "study seal")
    selected = check(read(REPORT), proof)
    export(selected, proof)
    print("Verified 18 WASI guests, twelve requests,",
          sum(map(len, selected.values())), "cells and 2,419 rows.")
