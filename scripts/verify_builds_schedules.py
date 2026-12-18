"""Check paired graph and weighted scheduling results against the original records."""
from __future__ import annotations

from benchmarks.checks import dependency_variants as fixture
from scripts.continue_linked_rules import ROOT, require, sha
from scripts.review_python_graph_checks import groups
from scripts.verify_archived_invoices import CONFIGS, history
from scripts.verify_csv_factorial import check_guest, read

REPORT = ROOT / "reports/2026-12-18-builds-and-schedules.json"
PROOF = REPORT.with_name(REPORT.stem + "-adoption.json")
PARTS = ROOT / "catalog/experiment-ledger-builds-20261218.parts"
TABLES = ROOT / "reports/2026-12-18-experiment-tables-builds-v1"
PREVIOUS = ROOT / "reports/2026-12-18-experiment-tables-interval-review-v1"
SEAL = "2410cfcde734ed49ce6282e591b17d98a362cdde16b4962a24ff163cb2bf1b6d"
BASE = REPORT.parent / "2026-12-13-archived-python-dependency-and-scheduling.json"
BINDINGS = REPORT.parent / "2026-12-13-python-graphs-matrix-adoption.json"
SCALE = REPORT.parent / "2026-12-14-dependency-scale-archive.json"
OVERLAP = REPORT.parent / "2026-12-14-archive-schedule-overlap-wasi.json"
NEW = {
    **{f"build_three_{arm}_v1": (f"Build order on valid graphs, {arm}", 25)
       for arm in fixture.ARMS},
    "build_three_valid_v1": ("Build order, all valid inputs", 150),
    "build_three_cycles_v1": ("Build order, all cycles", 234),
    "build_three_kept_v1": ("Build order, input preserved", 384),
    "build_three_stable_v1": ("Build order, identical verdicts across two guests", 384),
    "build_three_both_pass_v1": ("Build order, correct in both guests", 384),
    "build_raw_source_v1": ("Dependency reply unfenced", None),
    "jobs_raw_source_v1": ("Schedule reply unfenced", None),
}
MASK = "".join("O" if fixture.oracle(fixture.graph(i, "plain")) is not None
               else "C" for i in range(64))


def signatures(record: dict) -> str:
    """Reject impossible outcomes for a known graph and preserve mutation flags."""
    require(set(record) == set(fixture.ARMS), "graph representations")
    for arm, values in record.items():
        require(len(values) == 64 and all(c.upper() in
                ("OWFE" if v == "O" else "CAE") for c, v in zip(values, MASK)),
                "invalid dependency verdict")
    return "".join(record[arm] for arm in fixture.ARMS)


def paired(first: dict, second: dict) -> dict:
    """Keep the first trial intact and score byte-identical replay separately."""
    a, b = signatures(first), signatures(second)
    result = {f"build_three_{arm}_v1": first[arm].count("O") for arm in fixture.ARMS}
    result.update(
        build_three_valid_v1=a.count("O"), build_three_cycles_v1=a.count("C"),
        build_three_kept_v1=sum(x.isupper() for x in a),
        build_three_stable_v1=sum(x == y for x, y in zip(a, b, strict=True)),
        build_three_both_pass_v1=sum(x == y and x in "OC" for x, y in zip(a, b, strict=True)),
    )
    return result


def depth(rows: dict) -> dict:
    """Verify the expected counts and the exception for the disconnected cycle."""
    expected = {"reverse_dependency_chain": 1250, "released_tasks_preempt_old_frontier": 144,
                "unicode_order_and_implied_prerequisites": 6,
                "disconnected_cycle_after_long_chain": None}
    require(rows.keys() == expected.keys(), "depth cases")
    for name, count in expected.items():
        row = rows[name]
        require(row["order_or_cycle_correct"] is True and row["input_preserved"] is True
                and row["observed_task_count"] == count
                and row["exception_type"] == ("ValueError" if count is None else None),
                "depth behavior")
    values = dict.fromkeys(rows, True)
    values.update(semantics=4, preservation=4, complete=4)
    return {f"python_dag_scale_{k}_v1": v for k, v in values.items()}


def jobs(rows: dict) -> dict:
    """Check integer profits, caller input and trace limits against the control."""
    reference = read(OVERLAP)["cases"]["authored_binary"]["cases"]
    require(len(rows) == 5 and rows.keys() == reference.keys(), "overlap cases")
    for label, row in rows.items():
        require(row["jobs"] == reference[label]["jobs"] and row["outcome"] == "returned"
                and type(row["observed"]) is int and row["input_preserved"] is True
                and row["profit_correct"] is True and 0 < row["python_line_events"] <= 12000
                and row["observed"] == row["expected"] == reference[label]["expected"],
                "supplemental scheduling")
    values = dict(numeric_verdicts=5, numeric_correct=5, preserved=5, returned_512=True,
                  events_64=rows["reverse_overlap_64"]["python_line_events"],
                  events_512=rows["reverse_overlap_512"]["python_line_events"])
    return {f"python_schedule_overlap_{k}_v1": v for k, v in values.items()}


def original(p: dict, result: dict) -> dict:
    """Bind the six October and November pairs to the fixed case order."""
    task = p["task"]
    labels, indices = groups(task)
    history(p)
    require(result["frozen"] == [True] * len(labels) and
            p["original_grade"] == dict(passed=len(labels), total=len(labels)),
            "historical pass count")
    if task == "dag":
        values = {k: True if k.endswith("_edge") else len(indices[k]) for k in
                  ("cyclic", "acyclic", "self_cycle_edge", "disconnected_cycle_edge",
                   "repeated_prerequisite_edge")}
        values.update(passed=64)
        return {"build_raw_source_v1": p["raw"]} | {
            f"python_dag_{k}_v1": v for k, v in values.items()}
    values = dict(passed=61, small_profit_confirmed=60, small_wrong_profit=0,
                  small_input_mutation_after_correct_profit=0, small_other_failures=0,
                  multiple_overlap=len(indices["multiple_overlap"]),
                  touching_endpoints=len(indices["touching_endpoints"]),
                  large_contiguous_batch=True)
    return {"jobs_raw_source_v1": p["raw"]} | {
        f"python_schedule_{k}_v1": v for k, v in values.items()}


def identify(i: int, p: dict) -> tuple[str, str]:
    """Reuse existing deployments even where two replies shared source code."""
    if i < 12:
        cfg = CONFIGS[i // 2]
        return cfg, "legacy-" + cfg
    entry = read(BINDINGS)["observations"]["dag · " + p["model"]]
    return entry["configuration_id"], entry["selected_attempt"]


def scores(study: dict) -> dict:
    """Check 58 guest exits and exact requests, source pins and prior cases."""
    extra = study["confirmation"]
    require(study["native_requests"] == 0 and study["history_unchanged"] is True
            and len(study["profiles"]) == 29 and len(study["receipts"]) == 58
            and extra["initial"] == study["plan_sha256"], "scope")
    require(sha(BINDINGS.read_bytes()) ==
            "38042beb13db016dc4c003b4842e7b9e57284df88634c4ee7741bf0df380546c"
            and sha(BASE.read_bytes()) == read(BINDINGS)["archive_sha256"]
            and sha(OVERLAP.read_bytes()) == study["prior"]
            and sha(SCALE.read_bytes()) == extra["prior"], "history pins")
    frozen = read(BASE)
    require(frozen["prompt_sha256"] == study["prompts"], "prompt")
    checks = ROOT / "benchmarks/checks"
    for name, digest in (("dependency_variants", study["graph_sha256"]),
                         ("coding-v1/dag_scale", extra["fixture"]),
                         ("coding-v1/schedule_overlap", study["schedule_sha256"]),
                         ("coding-v1/suite", study["suite"]),
                         ("coding-v1/evaluate", study["evaluator"])):
        content = (checks / (name + ".py")).read_bytes().replace(b"\r\n", b"\n")
        require(sha(content) == digest, "fixture pin")
    prior = {r["native_request_sha256"]: r for r in frozen["archive_rows"] if r["task"] == "dag"}
    packets = study["packets"] | extra["packets"]
    require(len(packets) == 58 and packets.keys() == study["results"].keys()
            == study["receipts"].keys(), "guest coverage")
    for key, receipt in study["receipts"].items():
        check_guest(receipt, study["results"][key])
        require(receipt["packet_sha256"] == packets[key], "guest input")
    results = study["results"]
    values = {}
    for i, p in enumerate(study["profiles"]):
        k = p["request"]
        require(k not in values and p["task"] ==
                ("schedule" if i < 12 and i % 2 else "dag"), "case order")
        first = results[k]
        if i < 12:
            item = original(p, first)
        else:
            row = prior[k]
            require(row["deployment"] == p["model"] and row["native_reply_sha256"] == p["response"]
                    and row["selected_source_sha256"] == p["source"]
                    and row["checks_passed"] == p["original_grade"]["passed"]
                    and p["report_sha256"] == sha(BASE.read_bytes()), "old deployment")
            require(first["frozen"] == [s not in row["failed_labels"] for s in groups("dag")[0]],
                    "original graph labels")
            item = {}
        if p["task"] == "dag":
            second = results["repeat-" + k]
            require(packets["repeat-" + k] == packets[k] and len(second["frozen"]) == 64
                    and all(type(v) is bool for v in second["frozen"]), "repeat input")
            item.update(paired(first["supplement"], second["supplement"]))
            if i < 12:
                item.update(depth(results["depth-" + k]))
        else:
            item.update(jobs(first["supplement"]))
            if i == 1:
                old = read(OVERLAP)["cases"]["original_flint"]
                require(old["response_sha256"] == p["response"] and
                        old["cases"] == first["supplement"], "Flint reproduction")
        values[k] = item
    return values


def check(study: dict, proof: dict) -> dict:
    """Validate every regraded record and prepare expected exported values."""
    expected = scores(study)
    records = {a["id"]: a for file in PARTS.glob("attempts-*.json")
               for a in read(file)["records"]}
    require(len(records) == 29 and proof["native_requests"] == 0
            and proof["preserved_attempt_seals"] == 3064 and
            proof["attempts"] == 3093 and proof["prior_index_sha256"] ==
            read(REPORT.parent / "2026-12-18-interval-output-and-mutation-adoption.json")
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
    require(len(computed) == 23 and sum(map(len, computed.values())) == 427,
            "selected cells")
    return computed


def export(selected: dict, proof: dict) -> None:
    """Compare the graph and scheduling export to the prior interval data."""
    from scripts.verify_table_expansion import compare

    old = read(REPORT.parent / "2026-12-18-interval-output-and-mutation-adoption.json")
    compare(PREVIOUS, TABLES, old["manifest_sha256"],
            proof["manifest_sha256"], selected, list(NEW), 2419, 698)


if __name__ == "__main__":
    proof = read(PROOF)
    require(sha(REPORT.read_bytes()) == SEAL == proof["source_sha256"],
            "study seal")
    export(check(read(REPORT), proof), proof)
    print("Verified 58 isolated guests, 29 replies, 427 cells and 2,419 rows.")
