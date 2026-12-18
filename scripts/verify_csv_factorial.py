"""Verify archived CSV cross-products, exact guest output and new cells."""
from __future__ import annotations

import csv
import json
from pathlib import Path

from benchmarks.checks import csv_boundaries as end
from benchmarks.checks import csv_factorial as fac
from scripts import verify_csv_retention as earlier
from scripts.continue_linked_rules import ROOT, require, sha

STUDY = ROOT / "reports/2026-12-18-csv-factorial.json"
PROOF = STUDY.with_name(STUDY.stem + "-adoption.json")
PARTS = ROOT / "catalog/experiment-ledger-csv-factorial-20261218.parts"
TABLE = ROOT / "reports/2026-12-18-experiment-tables-csv-factorial-v1"
SEAL = "09154888804b0f92320778892e1ceb42cad40ad9c2ba0688c03d5e1e9cfca8a8"
FIELDS = (
    ("csv_factor_mix_v1", 64),
    ("csv_factor_blank_v1", 8),
    ("csv_factor_quote_v1", 32),
    ("csv_factor_literal_v1", 16),
    ("csv_factor_complete_v1", 120),
    ("csv_factor_partitions_v1", 360),
    ("csv_factor_growth_v1", 2),
    ("csv_endings_inputs_v1", 150),
    ("csv_endings_checks_v1", 450),
    ("csv_factor_buffer_v1", None),
)


def read(path: Path) -> dict:
    """Load one public evidence record."""
    return json.loads(path.read_bytes())


def check_guest(receipt: dict, output: dict) -> None:
    """Recreate the guest's complete single JSON line, including examples."""
    raw = (json.dumps(output, sort_keys=True) + "\n").encode()
    require(receipt["returncode"] == 0 and
            receipt["guest_memory_bytes"] == 128 * 2**20 and
            receipt["guest_fuel_limit"] == 3_900_000_000 and
            receipt["max_working_set_bytes"] <= 384 * 2**20 and
            receipt["min_available_ram_bytes"] >= 3 * 2**30 and
            receipt["error_sha256"] == sha(b"") and
            receipt["output_sha256"] == sha(raw), "guest output")


def check_cases(result: dict, cases: list) -> None:
    """Check exception accounting and the saved whole-input examples."""
    outcomes = result["checks"]
    errors = {f"{k}/{i}" for k, v in outcomes.items()
              for i, mark in enumerate(v) if mark == "E"}
    require(set(result["errors"]) == errors, "exception coverage")
    answers = {k: rows for k, _, rows in cases}
    for k, value in result["examples"].items():
        require(outcomes[k][0] != "E" and
                (outcomes[k][0] == "1") == (value == answers[k]),
                "example mismatch")


def check_growth(arms: dict) -> tuple[int, bool | None]:
    """Only label absence of a prefix after all eight observations."""
    require(set(arms) == {"one", "many"}, "equal-size probes")
    full = True
    matches = False
    for arm in arms.values():
        points = arm["points"]
        if arm["outcome"] == "TypeError":
            require(arm["consumed"] == 0 and not points, "early error")
            full = False
            continue
        require(arm["outcome"] in ("exact", "different") and
                arm["consumed"] == 512 and
                set(points) == {"16", "128", "512", "return"},
                "missing observation")
        for kinds in points.values():
            require(set(kinds) <= {"string", "characters", "chunks"},
                    "copy type")
            matches |= bool(kinds)
    count = sum(v["outcome"] == "exact" for v in arms.values())
    return count, matches if full else None


def check_controls(study: dict) -> None:
    """Distinguish delayed join from incremental buffering."""
    for key, field in (("controls-controls", "controls"),
                       ("follow-controls-controls", "follow_controls"),
                       ("calibration-calibration", "calibration")):
        check_guest(study["receipts"][key], study[field])
    for module, label, expected in (
            (fac, "controls", (360, 120)),
            (end, "follow_controls", (450, 152))):
        results = study[label]
        observed = tuple(module.summarize(results[k]["checks"])["checks"]
                         for k in ("reference", "per_chunk"))
        require(observed == expected, "reference and negative control")
    controls = study["calibration"]
    require(set(controls) == {"reference", "characters", "string",
                             "chunks", "join"}, "calibration group")
    for name, pair in controls.items():
        require(check_growth(pair) == (2, name != "reference"), "calibration")
        for sample in pair.values():
            for key, value in sample["points"].items():
                if name == "join":
                    expected = ["string"] if key == "return" else []
                else:
                    expected = [] if name == "reference" else [name]
                require(value == expected, "calibration time")


def values(row: dict, receipts: dict) -> list:
    """Recompute counts, paired changes and ending matrices from marks."""
    source = row["source"]
    for k, field in ((source + "-factor", "factor"),
                     (source + "-growth", "growth"),
                     ("follow-" + source + "-end", "boundary")):
        check_guest(receipts[k], row[field])
    check_cases(row["factor"], list(fac.cases()))
    check_cases(row["boundary"], list(end.boundaries()))
    score = fac.summarize(row["factor"]["checks"])
    follow = end.summarize(row["boundary"]["checks"])
    require(score == row["score"] and follow == row["boundary_score"],
            "changed score")
    correct, observed = check_growth(row["growth"])
    return [*score["groups"].values(), score["complete"], score["checks"],
            correct, follow["complete"], follow["checks"], observed]


def cells_for(attempt: dict, scores: list) -> list[str]:
    """Check the recorded metrics, including unmeasured retention."""
    metrics = attempt["metrics"]
    require(metrics["new_model_inference_v1"]["value"] is False,
            "inference attribution")
    cells = []
    for (key, limit), number in zip(FIELDS, scores, strict=True):
        if number is None:
            require(key not in metrics, "unobserved input")
            cells.append("not-tried")
            continue
        datum = metrics[key]
        require(datum["complete"] and type(datum["value"]) is type(number)
                and datum["value"] == number and
                datum.get("denominator") == limit, "wrong metric")
        text = f"{number}/{limit}" if limit else str(number).lower()
        cells.append(f"graded: {text} [{attempt['id']}]")
    return cells


def check(study: dict, proof: dict) -> dict:
    """Bind each selected program to the same request and configuration."""
    base, old = read(earlier.STUDY), read(earlier.PROOF)
    require(study["base"] == sha(earlier.STUDY.read_bytes()) == earlier.SEAL
            and study["prompt"] == base["prompt"] and
            study["guest_assets"] == base["guest_assets"] and
            proof["prior_index_sha256"] == old["index_sha256"], "source")
    for module, pin in ((fac, study["fixture"]["factor"]),
                        (end, study["follow_fixture"])):
        raw = Path(module.__file__).read_bytes().replace(b"\r\n", b"\n")
        require(sha(raw) == pin, "fixture")
    require(study["native_requests"] == proof["native_requests"] == 0
            and study["events_unchanged"] and len(study["receipts"]) == 60
            and len(study["profiles"]) == 19 and
            proof["preserved_attempt_seals"] == 3030 and
            proof["attempts"] == 3046, "scope")
    check_controls(study)
    records = {r["id"]: r for path in PARTS.glob("attempts-*.json")
               for r in read(path)["records"]}
    previous = {r["id"]: r for path in earlier.PARTS.glob("attempts-*.json")
                for r in read(path)["records"]}
    selected = proof["selected"]
    require(len(records) == len(selected) == 16, "selections")
    cells = {}
    for p, before in zip(study["profiles"], base["profiles"], strict=True):
        require(all(before[k] == p[k] for k in
                    ("source", "label", "request", "response", "selected")),
                "replaced program")
        scores = values(p, study["receipts"])
        if not p["selected"]:
            continue
        chosen = selected[p["request"]]
        key = chosen["configuration_id"]
        prior = old["selected"][p["request"]]
        record = records[chosen["attempt_id"]]
        anchor = previous[prior["attempt_id"]]
        require(key not in cells and key == prior["configuration_id"]
                == record["configuration_id"] and
                chosen["prior_attempt"] == anchor["id"] and
                chosen["prior_seal"] == anchor["integrity_sha256"] and
                chosen["source_sha256"] == p["source"] and
                record["evidence"][-1]["sha256"] == SEAL and
                all(record[k] == anchor[k] for k in
                    ("requested", "effective", "cohort", "benchmark_id")),
                "configuration mapping")
        cells[key] = cells_for(record, scores)
    require(len(cells) == 16, "unique selected configurations")
    return cells


def export(cells: dict, proof: dict) -> None:
    """Verify every exported value and every untried default."""
    path = TABLE / "manifest.json"
    require(sha(path.read_bytes()) == proof["manifest_sha256"], "manifest")
    meta = read(path)
    width = len(FIELDS)
    headers = meta["headers"][-width:]
    require(meta["columns"] == 692 and all(h.endswith(f"({f})") for h,
            (f, _) in zip(headers, FIELDS, strict=True)), "new columns")
    seen = set()
    for page in meta["pages"]:
        for item in page["files"]:
            path = TABLE / item["path"]
            require(path.parent == TABLE and path.suffix in (".md", ".csv"),
                    "unsafe path")
            data = path.read_bytes()
            if path.suffix == ".md":
                data = data.replace(b"\r\n", b"\n")
            require(sha(data) == item["sha256"] and
                    len(data) == item["bytes"], "page bytes")
            if path.suffix == ".md":
                continue
            with path.open(encoding="utf8", newline="") as handle:
                reader = csv.reader(handle)
                require(next(reader) == meta["headers"], "page header")
                for key, line in zip(page["configuration_ids"], reader,
                                     strict=True):
                    expected = cells.get(key, ["not-tried"] * width)
                    require(key not in seen and line[1] == key and
                            len(line) == meta["columns"] and
                            line[-width:] == expected, "page cells")
                    seen.add(key)
    require(set(cells) <= seen and len(seen) == meta["rows"] == 2419,
            "configuration coverage")


if __name__ == "__main__":
    proof = read(PROOF)
    require(sha(STUDY.read_bytes()) == SEAL == proof["source_sha256"],
            "study seal")
    export(check(read(STUDY), proof), proof)
    print("Verified 60 guests, 19 programs, 16 responses and 24,190 cells.")
