"""Cross-check SQL replays, scale controls and their configuration records."""
from __future__ import annotations

from benchmarks.checks import sql_scale as fixture
from scripts.continue_linked_rules import ROOT, require, sha
from scripts.verify_archived_invoices import CONFIGS, history
from scripts.verify_csv_factorial import check_guest, read

REPORT = ROOT / "reports/2026-12-18-sqlite-scale.json"
PROOF = REPORT.with_name(REPORT.stem + "-adoption.json")
PARTS = ROOT / "catalog/experiment-ledger-sql-scale-20261218.parts"
TABLES = ROOT / "reports/2026-12-18-experiment-tables-sql-scale-v1"
PREVIOUS = ROOT / "reports/2026-12-18-experiment-tables-builds-v1"
SEAL = "da291244f62bb67ab37aa86539c7f0feac3171d324c40023697b7045c1f3b6c5"
BASE = REPORT.parent / "2026-12-13-archived-sqlite-reporting-and-islands.json"
BINDINGS = REPORT.parent / "2026-12-13-sql-archive-matrix-adoption.json"
EXTRA = REPORT.parent / "2026-12-14-sqlite-schema-and-data-holdout-wasi.json"
FIVE = ROOT / "reports/2026-12-18-five-coding-tasks.json"
TASKS = (fixture.REPORT, fixture.ISLANDS)
CASES = {f"{n}-{s}" for n in fixture.SIZES for s in ("plain", "indexed")}
KINDS = {
    "ordered": ("original ordered results", 20),
    "raw": ("starts with SQL, no fence", None),
    "held_executed": ("edge cases executed", 5),
    "held_values": ("edge cases with exact ordered results", 5),
    "held_names": ("edge cases with requested names", 5),
    "held_joint": ("edge cases with both results and names", 5),
    "scale_executed": ("scaled cases executed", 4),
    "scale_values": ("scaled cases with exact ordered results", 4),
    "scale_joint": ("scaled cases with both results and names", 4),
    **{f"work_{size}_{mode}": (f"SQLite work at {size} groups, {mode}", 0)
       for size in fixture.SIZES for mode in ("plain", "indexed")},
}
NEW = {f"{task}_{key}_v1": (f"{label} {title}", n)
       for task, label in zip(TASKS, ("Reporting", "Bookings"))
       for key, (title, n) in KINDS.items()}
CONTROLS = {
    "accounts": "report_reference", "bookings": "interval_reference",
    "no_alias": "wrong_report_column", "bad_join": "inflating_join",
    "no_gaps": "collapsed_gaps",
}


def identify(i: int, p: dict) -> tuple[str, str]:
    """Keep the existing SQL or six-setting configuration identity."""
    if i < 12:
        cfg = CONFIGS[i // 2]
        return cfg, "legacy-" + cfg
    entry = read(BINDINGS)["observations"][p["task"] + "/" + p["request"]]
    return entry["configuration_id"], entry["selected_attempt"]


def exact(row: dict) -> bool:
    """Require the requested names as well as the correct sorted values."""
    return row["values"] and row["names"]


def passed(result: dict) -> bool:
    """Give one vote to a query that satisfied all three test groups."""
    return (all(result["frozen"]) and all(
        r["values_exact"] and r["names_exact"]
        for r in result["holdout"].values()
    ) and all(map(exact, result["scale"].values())))


def validate_output(result: dict, task: str, cases: dict) -> None:
    """Distinguish rejection, result mismatch and resource exhaustion."""
    require(result["sqlite"] == "3.42.0" and len(result["frozen"]) == 20
            and all(type(v) is bool for v in result["frozen"]),
            "original fixture coverage")
    hold = result["holdout"]
    require(hold.keys() == cases[task].keys(), "edge case coverage")
    for v in hold.values():
        require(all(type(v[k]) is bool for k in
                    ("values_exact", "names_exact", "executed"))
                and not v.get("budget_interrupted"), "edge verdict")
        if v["executed"]:
            require((v["column_names"] == fixture.COLUMNS[task])
                    == v["names_exact"], "column evidence")
        else:
            require(not v["values_exact"] and not v["names_exact"]
                    and bool(v["error"]), "failed SQL")
    require(result["scale"].keys() == CASES, "paired coverage")
    for v in result["scale"].values():
        require(all(type(v[k]) is bool for k in ("values", "names", "executed"))
                and (v["executed"] == (v["error"] is None))
                and (v["executed"] or not (v["values"] or v["names"])),
                "scaled execution")
        require(type(v["ticks"]) is int and 0 <= v["ticks"] < fixture.LIMIT
                and v["ticks"] % fixture.STEPS == 0
                and v["error"] != "interrupted", "work counter")


def metrics(p: dict, result: dict, complete: bool) -> dict:
    """Add per-task scores for older joint configs and scale for all."""
    data = {}
    if complete:
        held = list(result["holdout"].values())
        data.update(
            ordered=sum(result["frozen"]), raw=p["raw"],
            held_executed=sum(v["executed"] for v in held),
            held_values=sum(v["values_exact"] for v in held),
            held_names=sum(v["names_exact"] for v in held),
            held_joint=sum(v["values_exact"] and v["names_exact"]
                           for v in held),
        )
    scale = result["scale"]
    data.update(
        scale_executed=sum(r["executed"] for r in scale.values()),
        scale_values=sum(r["values"] for r in scale.values()),
        scale_joint=sum(map(exact, scale.values())),
    )
    for key, row in scale.items():
        if row["executed"]:
            data["work_" + key.replace("-", "_")] = row["ticks"]
    return {f"{p['task']}_{k}_v1": v for k, v in data.items()}


def scores(study: dict) -> dict:
    """Bind 61 observed replies to 62 queries and five control queries."""
    require(study["native_requests"] == 0 and study["history_unchanged"]
            and len(study["profiles"]) == 61, "scope")
    require(sha(BINDINGS.read_bytes()) ==
            "8c5f01b7f493c205df35343fd25b6aba36edc5edfe312110cc48955b333eee4c"
            and sha(BASE.read_bytes()) == read(BINDINGS)["archive_sha256"]
            and sha(EXTRA.read_bytes()) == study["baseline"] ==
            "4b666bebf3352fc484bd7602bcbdb6535160b7af24f73d151fd898534e4e3d8f",
            "SQL archives")
    prior = read(EXTRA)
    require(prior["frozen_inputs"]["frozen_user_prompt_sha256"]
            == study["prompts"] and prior["requested_columns"]
            == fixture.COLUMNS, "prompt contract")
    for path, key in (("coding-v1/suite", "suite"),
                      ("coding-v1/evaluate", "evaluator"),
                      ("sql_scale", "fixture")):
        code = ROOT / "benchmarks/checks" / (path + ".py")
        require(sha(code.read_bytes().replace(b"\r\n", b"\n")) == study[key], "fixture pin")
    packets = study["packets"]
    results = study["results"]
    require(len(packets) == 67 and packets.keys() == results.keys()
            == study["receipts"].keys(), "packet coverage")
    for k, rec in study["receipts"].items():
        require(rec["packet_sha256"] == packets[k], "guest input")
        check_guest(rec, results[k])
    controls = study["controls"]
    require(controls.keys() == CONTROLS.keys(), "control coverage")
    for name, k in controls.items():
        result = results[k]
        task = TASKS[int(name in ("bookings", "no_gaps"))]
        validate_output(result, task, prior["fixture"])
        require(result["holdout"] ==
                prior["controls"][CONTROLS[name]]["cases"], "baseline")
        if name in ("accounts", "bookings"):
            require(passed(result), "positive control")
        else:
            require(not passed(result) and all(
                v["values"] == (name == "no_alias") and
                v["names"] == (name != "no_alias")
                for v in result["scale"].values()
            ), "negative control")
    archive = {x["native_request_sha256"]: x
               for x in read(BASE)["archive_rows"]}
    values = {}
    sources = set()
    for i, p in enumerate(study["profiles"]):
        task, key, src = p["task"], p["request"], p["source"]
        variants = p["variants"]
        require(key not in values and task in TASKS and src == variants[0]
                and len(set(variants)) == len(variants) == (3 if i == 10 else 1),
                "request or selected block")
        for v in variants:
            validate_output(results[v], task, prior["fixture"])
            sources.add(v)
        result = results[src]
        require(p["original_grade"] ==
                dict(passed=sum(result["frozen"]), total=20),
                "changed historical grade")
        if i < 12:
            history(p)
            require(task == TASKS[i % 2] and p["raw"] is (i in range(2, 6))
                    and p["report"] == read(FIVE)["configurations"][
                        CONFIGS[i // 2]]["report"], "matched six")
            if i >= 10:
                require(p["reviewed_source"] == variants[-1] and
                        len(p["reviewed"]) == 64 and
                        sum(results[variants[-1]]["frozen"]) == 0,
                        "reviewed Gemma answer")
        else:
            r = archive.pop(key)
            require(p["report_sha256"] == sha(BASE.read_bytes()) and
                    r["task"] == task and r["profile_alias"] == p["model"]
                    and r["native_reply_sha256"] == p["response"]
                    and r["source_sha256"] == src and
                    r["reply_sql_prefix_and_unfenced"] == p["raw"]
                    and r["request_wall_seconds"] == p["seconds"],
                    "original query identity")
            require([d == "passed" for d in r["fixture_dispositions"]]
                    == result["frozen"] and result["holdout"] ==
                    prior["query_results"][task + "/" + src]["cases"],
                    "prior fixture results")
        values[key] = metrics(p, result, i < 12)
    require(not archive and len(sources) == 62 and
            sources | set(controls.values()) == results.keys(),
            "unmatched SQL answers")
    return values


def check(study: dict, proof: dict) -> dict:
    """Validate every regraded record and prepare expected exported values."""
    expected = scores(study)
    records = {a["id"]: a for file in PARTS.glob("attempts-*.json")
               for a in read(file)["records"]}
    require(len(records) == 61 and proof["native_requests"] == 0
            and proof["preserved_attempt_seals"] == 3093 and
            proof["attempts"] == 3154 and proof["prior_index_sha256"] ==
            read(REPORT.parent / "2026-12-18-builds-and-schedules-adoption.json")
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
    require(len(computed) == 55 and sum(map(len, computed.values())) == sum(
        map(len, expected.values())),
            "selected cells")
    return computed


REVIEW = ROOT / "reports/2026-12-18-qwen4-sql-review.json"
REVIEW_SEAL = "ef7a16b95c0f90a72addfce25b81acb81cc67a7c9c9b9d81a01133a57db4bd55"


def revisions(study: dict, detail: dict) -> dict:
    """Check reviewer changes without adding them to any model score."""
    names = {"original", "materialize", "join", "one_pass"}
    require(detail["author"] == "reviewer" and detail["native_requests"] == 0
            and detail["parent"] == SEAL and detail["fixture"] == study["fixture"]
            and detail["results"].keys() == names == detail["variants"].keys()
            == detail["receipts"].keys(), "review scope")
    before, = [p for p in study["profiles"] if p["task"] == fixture.REPORT
               and p["model"] == "lab-qwen4-35b-ggml-q4km-4k-experts4"]
    keys = detail["variants"]
    require(keys["original"] == before["source"] and
            len(set(keys.values())) == 4 and
            set(keys.values()) & study["packets"].keys() == {before["source"]},
            "distinct authored variants")
    require(detail["results"]["original"] == study["results"][before["source"]]
            and detail["packets"][before["source"]] ==
            study["packets"][before["source"]], "original replay")
    held = read(EXTRA)["fixture"]
    work = {}
    for name, key in keys.items():
        result, receipt = detail["results"][name], detail["receipts"][name]
        check_guest(receipt, result)
        validate_output(result, fixture.REPORT, held)
        require(passed(result) and
                receipt["packet_sha256"] == detail["packets"][key],
                "review equivalence")
        work[name] = {k: r["ticks"] for k, r in result["scale"].items()}
    return work


def export(selected: dict, proof: dict) -> None:
    """Verify the exact prior export plus the new SQL measurements."""
    from scripts.verify_table_expansion import compare

    prior = read(REPORT.parent / "2026-12-18-builds-and-schedules-adoption.json")
    compare(PREVIOUS, TABLES, prior["manifest_sha256"],
            proof["manifest_sha256"], selected, list(NEW), 2419, 711)


if __name__ == "__main__":
    proof = read(PROOF)
    require(sha(REPORT.read_bytes()) == SEAL == proof["source_sha256"],
            "study seal")
    selected = check(read(REPORT), proof)
    require(sha(REVIEW.read_bytes()) == REVIEW_SEAL, "review seal")
    revisions(read(REPORT), read(REVIEW))
    export(selected, proof)
    print("Verified 67 guests, 61 responses,",
          sum(map(len, selected.values())), "cells and 2,419 rows.")
