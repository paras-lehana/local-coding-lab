"""Check archived interval code across original, scale and four-cell cases."""
from __future__ import annotations

import csv
from pathlib import Path

from benchmarks.checks.interval_cells import LAYOUTS
from scripts.continue_linked_rules import ROOT, require, sha
from scripts.verify_archived_invoices import CONFIGS, history
from scripts.verify_csv_factorial import check_guest, read

REPORT = ROOT / "reports/2026-12-18-interval-output-and-mutation.json"
PROOF = REPORT.with_name(REPORT.stem + "-adoption.json")
PARTS = ROOT / "catalog/experiment-ledger-interval-review-20261218.parts"
TABLES = ROOT / "reports/2026-12-18-experiment-tables-interval-review-v1"
PREVIOUS = ROOT / "reports/2026-12-18-experiment-tables-archived-invoices-v1"
SEAL = "f8da269cb9fecd36ac16e97507b84acb7b83a65d2d794f2f29475efb8db9a0f7"
NEW = {
    "merged": ("Merged ranges complete", 256),
    "unit": ("Split unit ranges complete", 256),
    "reverse_twice": ("Repeated reversed unit ranges complete", 256),
    "coverage": ("Exact occupied cells", 768),
    "exact": ("Canonical result", 768),
    "unchanged": ("Both inputs preserved", 768),
}


def grid(values: dict) -> dict:
    """Read four bits per independent assignment, retaining both mutation flags."""
    require(set(values) == set(LAYOUTS), "layout")
    rows = []
    metrics = {}
    for name in LAYOUTS:
        s = values[name]
        require(len(s) == 256 and all(c in "01345789bcdf" for c in s),
                "grid length or impossible exact result")
        rows.extend(int(c, 16) for c in s)
        metrics[name] = s.count("f")
    for key, flags in (("coverage", 1), ("exact", 2), ("unchanged", 12)):
        metrics[key] = sum(r & flags == flags for r in rows)
    return {"interval_cells_" + k + "_v1": n for k, n in metrics.items()}


def scales(output: dict, fixtures: dict) -> dict:
    """Require four coordinate transforms of all five test shapes."""
    cases = output["cases"]
    require(output["status"] == "graded" and len(cases) == 4
            and set(cases) == set(fixtures), "scale factors")
    result = {}
    signatures = set()
    exact = kept = 0
    for arm, batch in cases.items():
        require(len(batch) == 5 and set(batch) == set(fixtures[arm]), "scale shapes")
        signature = []
        for name in sorted(batch):
            row = batch[name]
            ok, intact = row["exact_result"], row["input_preserved"]
            require(type(ok) is bool and type(intact) is bool
                    and row["exception"] is None, "scale result")
            exact += ok
            kept += intact
            signature.append((ok, intact))
        signatures.add(tuple(signature))
        result[arm + "_joint"] = sum(a and b for a, b in signature)
    result.update(all_exact_results=exact, all_inputs_preserved=kept,
                  matched_verdicts=len(signatures) == 1)
    return {f"supplemental_interval_scale_{k}_v1": n for k, n in result.items()}


def original(row: dict, frozen: list) -> dict:
    """Count a mutation failure only if the value comparison passed first."""
    require(len(frozen) == 105 and set(frozen) <= {"pass", "wrong", "mutation"}
            and row["original_grade"] == dict(passed=frozen.count("pass"), total=105),
            "frozen interval checks")
    counts = dict(checks_passed=frozen.count("pass"),
                  equal_result_before_mutation_check=105-frozen.count("wrong"),
                  failed_with_input_mutation=frozen.count("mutation"),
                  failed_with_wrong_result=frozen.count("wrong"),
                  failed_with_other_errors=0, handpicked_passes=frozen[:5].count("pass"),
                  seeded_passes=frozen[5:].count("pass"), native_reply_unfenced=row["raw"])
    return {f"python_interval_{k}_v1": n for k, n in counts.items()}


def scores(study: dict) -> dict:
    """Match each unchanged reply to the original evaluation and guest receipts."""
    prior = REPORT.parent / "2026-12-14-interval-coordinate-scale-wasi.json"
    fixture = ROOT / "benchmarks/checks/interval_cells.py"
    require(sha(prior.read_bytes()) == study["prior"] and
            sha(fixture.read_bytes().replace(b"\r\n", b"\n")) == study["grid_sha256"],
            "case inputs")
    cases = read(prior)["held_out_fixture"]
    require(study["native_requests"] == 0 and study["history_unchanged"]
            and len(study["profiles"]) == 6 and len(study["receipts"]) == 7,
            "scope")
    for key in ("suite", "evaluate"):
        file = ROOT / "benchmarks/checks/coding-v1" / (key + ".py")
        require(sha(file.read_bytes().replace(b"\r\n", b"\n")) ==
                study["suite" if key == "suite" else "evaluator"], key)
    for key, receipt in study["receipts"].items():
        check_guest(receipt, study["results"][key])
        require(receipt["packet_sha256"] == study["packets"][key], "packet")
    control = study["results"]["control"]
    require(all(v == "f" * 256 for v in control["grid"].values())
            and len(control["grid"]) == 3
            and all(value == 5 for name, value in scales(control["supplement"], cases).items()
                    if name.endswith("_joint_v1")), "reference")
    result = {}
    for row in study["profiles"]:
        history(row)
        request = row["request"]
        require(row["task"] == "intervals" and request not in result and
                request in study["receipts"] and row["code"]["subtract_intervals"]
                == row["source"], "identity")
        out = study["results"][request]
        result[request] = (original(row, out["frozen"]) | grid(out["grid"]) |
                           scales(out["supplement"], cases))
    return result


def check(study: dict, proof: dict) -> dict:
    """Validate every regraded record and prepare expected exported values."""
    expected = scores(study)
    records = {a["id"]: a for file in PARTS.glob("attempts-*.json")
               for a in read(file)["records"]}
    require(len(records) == 6 and proof["native_requests"] == 0
            and proof["preserved_attempt_seals"] == 3058 and
            proof["attempts"] == 3064 and proof["prior_index_sha256"] ==
            read(REPORT.parent / "2026-12-18-archived-invoices-and-stock-adoption.json")
            ["index_sha256"], "ledger transition")
    computed = {}
    for i, row in enumerate(study["profiles"]):
        key, cfg = row["request"], CONFIGS[i]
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
    require(len(computed) == 6 and sum(map(len, computed.values())) == 126,
            "selected cells")
    return computed


def verify_pages(folder: Path, seal: str) -> dict:
    """Validate both table generations, including untouched pages."""
    file = folder / "manifest.json"
    require(sha(file.read_bytes()) == seal, "manifest")
    meta = read(file)
    require(meta["rows"] == 2419 and meta["columns"] == (698 if folder == TABLES else 692), "dimensions")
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
    old = read(REPORT.parent / "2026-12-18-archived-invoices-and-stock-adoption.json")
    prev = verify_pages(PREVIOUS, old["manifest_sha256"])
    new = verify_pages(TABLES, proof["manifest_sha256"])
    headers = new["headers"]
    require(headers[:-6] == prev["headers"] and
            [h.rsplit("(", 1)[-1][:-1] for h in headers[-6:]]
            == [f"interval_cells_{k}_v1" for k in NEW], "changed columns")
    positions = {h.rsplit("(", 1)[-1][:-1]: i for i, h in enumerate(headers)
                 if h.endswith(")")}

    def records(folder: Path, manifest: dict):
        """Read row order across page boundaries that moved with row width."""
        for page in manifest["pages"]:
            name, = [x["path"] for x in page["files"] if x["path"].endswith(".csv")]
            with (folder / name).open(encoding="utf8", newline="") as handle:
                reader = csv.reader(handle)
                require(next(reader) == manifest["headers"], "page headers")
                for key, row in zip(page["configuration_ids"], reader, strict=True):
                    require(row[1] == key and len(row) == len(manifest["headers"]), "table row")
                    yield row

    seen = set()
    for older, actual in zip(records(PREVIOUS, prev), records(TABLES, new), strict=True):
        cfg = actual[1]
        require(cfg not in seen and older[1] == cfg, "duplicate or reordered row")
        seen.add(cfg)
        older.extend(["not-tried"] * 6)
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
    print("Verified 7 isolated guests, 6 replies, 126 cells and 2,419 rows.")
