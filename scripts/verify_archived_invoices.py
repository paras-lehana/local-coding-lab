"""Check both original and supplemental grades for stock and invoice code."""
from __future__ import annotations

import csv
from decimal import Decimal
from pathlib import Path

from scripts.continue_linked_rules import ROOT, require, sha
from scripts.verify_csv_factorial import check_guest, read

REPORT = ROOT / "reports/2026-12-18-archived-invoices-and-stock.json"
PROOF = REPORT.with_name(REPORT.stem + "-adoption.json")
PARTS = ROOT / "catalog/experiment-ledger-archived-invoices-20261218.parts"
TABLES = ROOT / "reports/2026-12-18-experiment-tables-archived-invoices-v1"
PREVIOUS = ROOT / "reports/2026-12-18-experiment-tables-csv-factorial-v1"
SEAL = "6fba5ba0c8a02faef5a702aaef6b682bee2d32f45f086819d438dfb6451fae28"
BASES = ("inventory-transaction-holdout-wasi", "invoice-helper-behavior-wasi")
TASKS = ("inventory_fix", "multi_file")
CONFIGS = (
    "flint-iq3xxs-gpukv64-20261023",
    "qwen-iq3s-budget4096-cache1536-coding-a",
    "qwen-q4-native-coverage-a",
    "gemma26-cpu28-resident6-extended64-20261026",
    "flint-q3xl-native72-completion-20261202",
    "gemma12-qat-complete-off72-20261110",
)


def inventory(data: dict, cases: dict) -> dict:
    """Check stock after each call and before any independent reset."""
    require(data["status"] == "observed" and
            set(data["scenarios"]) == set(cases), "scenario set")
    result = {}
    for mode in ("sequential", "independent"):
        joint = balances = preserved = unchanged = 0
        for key, case in cases.items():
            rows = data["scenarios"][key][mode]
            require(set(rows) == {s[0] for s in case["steps"]}, "steps")
            prior = case["stock"]
            for label, _, answer, after in case["steps"]:
                item = rows[label]
                ok = item["result"] == answer
                right = item["resulting_stock"] == after
                same = item["resulting_stock"] == prior
                rejected = answer != "true"
                require(item["return_exact"] == ok and
                        item["stock_exact"] == right and
                        item["stock_untouched"] == same and
                        item["expected_rejection"] == rejected, "transaction")
                joint += ok and right and item["requests_untouched"]
                balances += right
                preserved += rejected and same
                unchanged += item["requests_untouched"]
                prior = after if mode == "independent" else item["resulting_stock"]
        result[mode] = dict(joint_passes=joint, stock_exact=balances,
                            requests_untouched=unchanged,
                            rejected_stock_untouched=preserved)
    return result


def invoice(data: dict, cases: dict) -> dict:
    """Distinguish delegating once from producing the correct amount."""
    require(data["status"] == "graded" and set(data["cases"]) == set(cases),
            "invoice fixtures")
    correct = delegates = full = 0
    for key, (_, _, amount, _) in cases.items():
        row = data["cases"][key]
        calls = row["calls"]
        require(len(calls) == row["total_helper_calls"], "incomplete trace")
        delegated = (len(calls) == 1 and
                     calls[0]["type"] in ("Decimal", "str") and
                     Decimal(calls[0]["value"]) == Decimal(amount))
        require(delegated == row["one_call_with_exact_taxed_subtotal"],
                "changed amount")
        correct += row["exact_cents"]
        delegates += delegated
        full += delegated and row["exact_cents"] and row["preserved_inputs"]
    return dict(loaded=True, correct_cents=correct,
                delegated_exact_once=delegates, all_requirements=full)


def metric_values(row: dict, output: dict, fixtures: tuple) -> dict:
    """Use separate format cells because the settings span both tasks."""
    first = row["task"] == TASKS[0]
    passed = output["frozen"]
    require(len(passed) == (10 if first else 15) and
            all(type(v) is bool for v in passed) and
            row["original_grade"] == dict(passed=sum(passed), total=len(passed)),
            "frozen grade")
    extra = output["supplement"]["candidate"]
    if first:
        scores = inventory(extra, fixtures[0])
        result = {
            "python_inventory_invoice_unfenced_v1": row["raw"],
            "python_inventory_fix_passed_v1": sum(passed),
            "python_inventory_fix_atomic_behavior_v1": sum(passed[:5]),
            "python_inventory_fix_validate_before_mutation_v1": sum(passed[5:]),
            "python_inventory_fix_accepts_unknown_zero_v1": passed[2],
        }
        for mode, record in scores.items():
            for key, value in record.items():
                result[f"supplemental_inventory_{mode}_{key}_v1"] = value
        return result
    result = {
        "python_multi_file_passed_v1": sum(passed),
        "python_multi_file_standalone_rounding_v1": sum(passed[:7]),
        "python_multi_file_invoice_total_and_immutability_v1": sum(passed[7:11]),
        "python_multi_file_invalid_quantity_v1": sum(passed[11:]),
        "python_multi_file_raw_two_file_format_pass_v1": row["raw"],
    }
    for key, value in invoice(extra, fixtures[1]).items():
        result[f"supplemental_invoice_helper_{key}_v1"] = value
    return result


def history(row: dict) -> None:
    """Verify grade, timing and which native artifacts were pinned earlier."""
    file = REPORT.parent / row["report"]
    require(file.parent == REPORT.parent and
            sha(file.read_bytes()) == row["report_sha256"], "original report")
    data, text = read(file), file.read_text("utf8")
    for key in ("request", "response"):
        require((row[key] in text) == row[f"old_{key}_pin"], "native pin")
    records = data.get("tasks", data.get("coding", data.get("coding_tasks")))
    if isinstance(records, dict):
        records = records["tasks"]
    saved, = [r for r in records if r["task"] == row["task"]]
    require(saved["finish_reason"] == row["finish"] == "stop"
            and row["seconds"] == round(saved["wall_seconds"], 3)
            and row["first_content_seconds"] ==
            round(saved["first_content_seconds"], 3)
            and row["decode_tok_s"] == round(saved["decode_tok_s"], 3),
            "timing or termination")
    if "grading" in data:
        saved, = [r for r in data["grading"]["rows"]
                  if r["task"] == row["task"]]
    grade = saved.get("frozen_checks")
    if grade is None:
        grade = dict(passed=saved["checks_passed"], total=saved["checks_total"])
    require(grade == row["original_grade"], "historical grade changed")


def scores(study: dict) -> dict:
    """Verify exact guest output lines and bind each row to the prior suite."""
    require(study["native_requests"] == 0 and study["history_unchanged"] and
            len(study["profiles"]) == 12 and len(study["receipts"]) == 14,
            "scope")
    prior = [REPORT.parent / f"2026-12-14-{k}.json" for k in BASES]
    require([sha(p.read_bytes()) for p in prior] == study["prior"], "datasets")
    fixtures = (read(prior[0])["scenarios"], read(prior[1])["fixtures"])
    for key in ("suite", "evaluate"):
        file = ROOT / "benchmarks/checks/coding-v1" / (key + ".py")
        require(sha(file.read_bytes().replace(b"\r\n", b"\n")) ==
                study["suite" if key == "suite" else "evaluator"], key)
    for key, receipt in study["receipts"].items():
        check_guest(receipt, study["results"][key])
        require(receipt["packet_sha256"] == study["packets"][key], "packet")
    control = study["results"]["control-inventory_fix"]["supplement"]
    for name, totals in (("reference", [18, 18]), ("mutate_first", [3, 11])):
        result = inventory(control[name], fixtures[0])
        require([r["joint_passes"] for r in result.values()] == totals,
                "inventory controls")
    helpers = study["results"]["control-multi_file"]["supplement"]
    positive = invoice(helpers["reference"], fixtures[1])
    bypass = invoice(helpers["bypass"], fixtures[1])
    require(positive["all_requirements"] == bypass["correct_cents"] == 5
            and bypass["delegated_exact_once"] == 0, "helper controls")
    metrics = {}
    for i, row in enumerate(study["profiles"]):
        history(row)
        key = row["request"]
        require(row["task"] == TASKS[i % 2] and key not in metrics
                and key in study["receipts"], "task order")
        metrics[key] = metric_values(row, study["results"][key], fixtures)
    return metrics


def check(study: dict, proof: dict) -> dict:
    """Validate every regraded record and prepare expected exported values."""
    expected = scores(study)
    records = {a["id"]: a for file in PARTS.glob("attempts-*.json")
               for a in read(file)["records"]}
    require(len(records) == 12 and proof["native_requests"] == 0
            and proof["preserved_attempt_seals"] == 3046 and
            proof["attempts"] == 3058 and proof["prior_index_sha256"] ==
            read(REPORT.parent / "2026-12-18-csv-factorial-adoption.json")
            ["index_sha256"], "ledger transition")
    computed = {}
    for i, row in enumerate(study["profiles"]):
        key, cfg = row["request"], CONFIGS[i // 2]
        anchor = proof["selected"][key]
        aid = anchor["attempt_id"]
        record = records[aid]
        require(anchor["configuration_id"] == record["configuration_id"]
                == cfg and anchor["prior_attempt"] == "legacy-" + cfg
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
            if type(value) is bool:
                text = str(value).lower()
            else:
                text = f"{value}/{sample['denominator']}"
            cells[name] = f"graded: {text} [{aid}]"
    require(len(computed) == 6 and sum(map(len, computed.values())) == 132,
            "selected cells")
    return computed


def verify_pages(folder: Path, seal: str) -> dict:
    """Validate both table generations, including untouched pages."""
    file = folder / "manifest.json"
    require(sha(file.read_bytes()) == seal, "manifest")
    meta = read(file)
    require(meta["rows"] == 2419 and meta["columns"] == 692, "dimensions")
    for page in meta["pages"]:
        for entry in page["files"]:
            path = folder / entry["path"]
            require(path.parent == folder and path.suffix in (".csv", ".md"),
                    "page path")
            raw = path.read_bytes()
            if path.suffix == ".md":
                raw = raw.replace(b"\r\n", b"\n")
            require(len(raw) == entry["bytes"] and sha(raw) == entry["sha256"],
                    "table page")
    return meta


def export(selected: dict, proof: dict) -> None:
    """Compare every configuration and metric against the preceding export."""
    old = read(REPORT.parent / "2026-12-18-csv-factorial-adoption.json")
    prev = verify_pages(PREVIOUS, old["manifest_sha256"])
    new = verify_pages(TABLES, proof["manifest_sha256"])
    headers = new["headers"]
    require(headers == prev["headers"], "changed columns")
    positions = {h.rsplit("(", 1)[-1][:-1]: i for i, h in enumerate(headers)
                 if h.endswith(")")}
    seen = set()
    for page, prior in zip(new["pages"], prev["pages"], strict=True):
        ids = page["configuration_ids"]
        require(ids == prior["configuration_ids"], "changed order")
        name, = [x["path"] for x in page["files"] if x["path"].endswith(".csv")]
        with (PREVIOUS / name).open(encoding="utf8", newline="") as before, (
            TABLES / name
        ).open(encoding="utf8", newline="") as after:
            left, right = csv.reader(before), csv.reader(after)
            require(next(left) == next(right) == headers, "page headers")
            for cfg, older, actual in zip(ids, left, right, strict=True):
                require(cfg not in seen and older[1] == actual[1] == cfg and
                        len(older) == len(actual) == len(headers), "table row")
                seen.add(cfg)
                for field, value in selected.get(cfg, {}).items():
                    i = positions[field]
                    require(older[i] == "not-tried", "overwrite")
                    older[i] = value
                require(older == actual, "unrelated configuration change")
    require(len(seen) == 2419 and set(selected) <= seen, "export coverage")


if __name__ == "__main__":
    proof = read(PROOF)
    require(sha(REPORT.read_bytes()) == SEAL == proof["source_sha256"],
            "study seal")
    export(check(read(REPORT), proof), proof)
    print("Verified 14 isolated guests, 12 replies, 132 cells and 2,419 rows.")
