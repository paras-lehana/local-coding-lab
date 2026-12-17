"""Check the public merge observations and all exported cells without running replies."""
from __future__ import annotations

import csv
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "reports/2026-12-18-merge-copy-work.json"
PROOF = REPORT.with_name(REPORT.stem + "-adoption.json")
PAGES = ROOT / "reports/2026-12-18-experiment-tables-merge-copy-work-v1"
PARTS = ROOT / "catalog/experiment-ledger-merge-copy-work-20261218.parts"
TASK = ROOT / "benchmarks/fixtures/router-v1"
NAMES = (
    "bonsai-four-attachment-implementation", "bonsai-stockq2-four-source",
    "bonsai-pq2-batch64-four-source", "inkling32-four-attachment-implementation",
    "inkling32-four-attachment-cap32-retry", "bolt-e4b-four-attachment-implementation",
    "bolt-e4b-four-attachment-thinking128",
)
SHAPES = ("overlap", "wide", "discard")
METRICS = ["merge_tree_values_isolation_v1"] + [
    f"merge_tree_{name}_calls96_v1" for name in SHAPES
]


def sha(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def load(path: Path) -> dict:
    return json.loads(path.read_bytes())


def check(condition: bool, name: str) -> None:
    if not condition:
        raise ValueError(name)


def verify_results(data: dict, proof: dict) -> dict[str, list[str]]:
    """Link original report, source, guest output, intervention and historical row."""
    check(data["archive_only"] is True and data["native_attempts"] == 0
          and data["events_unchanged"] is True, "scope")
    check(data["same_messages_sha256"] ==
          "a5278b196f1b0b2ad6587e09def36cdedd8b0891f797f8e5ceb2b653c7475a3d", "prompt")
    fixture = ROOT / "benchmarks/checks/merge_copy_work.py"
    check(sha(fixture.read_bytes().replace(b"\r\n", b"\n")) == data["fixture_sha256"], "fixture")
    expected = ("src/config_loader.py", ".claude/CLAUDE.md",
                ".github/instructions/v2/python.md", "docs/config-contract.md")
    check(data["source_files"] == {p: sha((TASK / p).read_bytes()) for p in expected}, "sources")
    profiles = data["profiles"]
    check([p["report"] for p in profiles] ==
          [f"2026-12-17-{n}-native.json" for n in NAMES], "profiles")
    check(len(data["results"]) == 5 and set(data["results"]) ==
          {p["source_sha256"] for p in profiles}, "unique programs")
    for work in data["results"].values():
        calls, receipt = work["calls"], work["receipt"]
        check(set(calls) == set(SHAPES), "shapes")
        for shape, values in calls.items():
            sizes = (8, 16, 32, 48, 64, 96) if shape == "overlap" else (8, 32, 96)
            check(set(values) == set(map(str, sizes))
                  and all(type(c) is int and c > 0 for c in values.values()), "cases")
        check(receipt["output_sha256"] == sha((json.dumps(calls, sort_keys=True) + "\n").encode()),
              "guest output")
        check(receipt["returncode"] == 0 and receipt["error_sha256"] == sha(b"")
              and receipt["guest_assets"] == data["wasm"]
              and receipt["guest_memory_bytes"] == 128 * 2**20
              and receipt["guest_fuel_limit"] == 3_900_000_000
              and receipt["max_working_set_bytes"] <= 384 * 2**20
              and receipt["min_available_ram_bytes"] >= 3 * 2**30, "guest exit")
    entries = load(next(PARTS.glob("attempts-*.json")))["records"]
    attempts = {a["id"]: a for a in entries}
    check(len(attempts) == len(entries) == len(proof["selected"]) == 7, "attempt coverage")
    cells = {}
    for row in profiles:
        path = REPORT.parent / row["report"]
        check(sha(path.read_bytes()) == row["report_sha256"], "report digest")
        report = load(path)
        original = report.get("verification", report)
        case = original["case"]
        grade = report.get("grading") or report["grade"]
        checks = grade.get("checks") or grade["grades"]["exact_candidate"]["groups"]
        check(case["status"] == "complete" and case["finish_reason"] == "stop"
              and len(checks) == 6 and all(v is True for v in checks.values()), "grade")
        check(case["request_sha256"] == row["request_sha256"]
              and case["response_sha256"] == row["response_sha256"]
              and original["source_screen"]["source_sha256"] == row["source_sha256"], "archive")
        timing = case["wire_timing"]
        check(round(timing["first_content_seconds"], 3) == row["first_visible_s"]
              and round(timing["wall_seconds"], 3) == row["seconds"], "timing")
        selection = proof["selected"][row["request_sha256"]]
        aid, cfg = selection["attempt_id"], selection["configuration_id"]
        entry = attempts[aid]
        check(entry["configuration_id"] == cfg and cfg not in cells
              and selection["source_sha256"] == row["source_sha256"]
              and entry["evidence"][0] == {"path": "reports/" + row["report"],
                                          "sha256": row["report_sha256"]}
              and entry["evidence"][-1]["sha256"] == proof["source_sha256"], "selection")
        counts = data["results"][row["source_sha256"]]["calls"]
        numbers = [12] + [counts[s]["96"] for s in SHAPES]
        flags = entry["metrics"]
        check([flags[k]["value"] for k in METRICS] == numbers
              and flags[METRICS[0]]["denominator"] == 12
              and flags["new_model_inference_v1"]["value"] is False, "metrics")
        cells[cfg] = [f"reported: {v} [{aid}]" for v in ["12/12", *numbers[1:]]]
    return cells


def verify_tables(cells: dict[str, list[str]], proof: dict) -> int:
    """Check all published page digests and the four new columns on every row."""
    path = PAGES / "manifest.json"
    check(sha(path.read_bytes()) == proof["manifest_sha256"], "page manifest")
    m = load(path)
    check(m["columns"] == len(m["headers"]) == 678
          and all(h.endswith(f"({k})") for h, k in zip(m["headers"][-4:], METRICS)), "columns")
    seen: set[str] = set()
    for page in m["pages"]:
        for file in page["files"]:
            check(bool(re.fullmatch(r"page-[0-9]{4}\.(md|csv)", file["path"])), "filename")
            target = PAGES / file["path"]
            body = target.read_bytes()
            if target.suffix == ".md":
                body = body.replace(b"\r\n", b"\n")
            check(sha(body) == file["sha256"] and len(body) == file["bytes"], "page")
            if target.suffix != ".csv":
                continue
            with target.open(encoding="utf-8", newline="") as stream:
                reader = csv.reader(stream)
                check(next(reader) == m["headers"], "CSV header")
                for cfg, values in zip(page["configuration_ids"], reader, strict=True):
                    check(len(values) == 678 and cfg not in seen and values[1] == cfg, "row")
                    check(values[-4:] == cells.get(cfg, ["not-tried"] * 4), "cell assignment")
                    seen.add(cfg)
    check(set(cells) <= seen and len(seen) == m["rows"] == 2419, "table coverage")
    return len(seen)


def verify() -> dict:
    """Reconcile the preserved snapshot independently of later ledger changes."""
    proof = load(PROOF)
    check(sha(REPORT.read_bytes()) == proof["source_sha256"], "study hash")
    cells = verify_results(load(REPORT), proof)
    return {"profiles": len(cells), "programs": 5, "rows": verify_tables(cells, proof)}


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
