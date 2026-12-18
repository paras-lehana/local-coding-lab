"""Validate the CSV response mapping, supplemental scores, and export."""
from __future__ import annotations

import csv
import json
from pathlib import Path

from benchmarks.checks.csv_retention import CASES, PARTITIONS
from scripts.continue_linked_rules import require, sha, ROOT

STUDY = ROOT / "reports/2026-12-18-csv-retention.json"
PROOF = STUDY.with_name(STUDY.stem + "-adoption.json")
EARLIER = ROOT / "reports/2026-12-14-archived-csv-long-streams-wasi.json"
PARTS = ROOT / "catalog/experiment-ledger-csv-retention-20261218.parts"
TABLE = ROOT / "reports/2026-12-18-experiment-tables-csv-retention-v1"
SEAL = "9da29d740c66bd0c67b255d4e39ef336fb834fd6fe0fcbaf12a1c3d7f5ffb57e"
FIELDS = ("csv_frozen_replay_v1", "csv_retention_edges_v1",
          "csv_retention_inputs_v1", "csv_retention_characters_v1")


def read(path: Path):
    return json.loads(path.read_bytes())


def result(row):
    small, long = row["small"], row["long"]["checks"]
    for key, n in (("frozen", 120), ("partition", 32)):
        require(len(small[key]) == n and all(type(x) is bool for x in small[key]), "case count")
    edges = small["edges"]
    require(set(edges) == {case[0] for case in CASES}
            and all(set(item) == set(PARTITIONS) for item in edges.values()), "edge coverage")
    variants = ("single-chunk", "uneven-small-chunks-with-empties")
    require(len(long) == 4, "long inputs")
    scores = dict(frozen=sum(small["frozen"]), multi=sum(small["partition"]),
                  long=sum(t[k]["passed"] for t in long.values() for k in variants),
                  edge=sum(v == "pass" for group in edges.values() for v in group.values()),
                  intact=sum(all(v == "pass" for v in group.values()) for group in edges.values()))
    require(scores == row["score"], "score")
    return scores


def check(data, proof):
    require(data["native_requests"] == proof["native_requests"] == 0 and data["events_unchanged"]
            and len(data["profiles"]) == 19 and len(data["excluded"]) == 3, "scope")
    require(data["base"] == sha(EARLIER.read_bytes()), "earlier report")
    require(data["fixture"]["extra"] == sha((ROOT / "benchmarks/checks/csv_retention.py")
            .read_bytes().replace(b"\r\n", b"\n")), "fixture")
    prior = read(EARLIER)["results"]
    selections = proof["selected"]
    records = [row for path in PARTS.glob("attempts-*.json") for row in read(path)["records"]]
    attempts = {r["id"]: r for r in records}
    require(len(data["receipts"]) == 27 and len(selections) == len(attempts) == 16, "receipts")
    require(all(not r["returncode"] and r["guest_memory_bytes"] == 128 * 2**20
                and r["max_working_set_bytes"] <= 384 * 2**20
                for r in data["receipts"].values()), "guest exit")
    for control in ("characters", "chunks", "string", "reference"):
        probe = data["controls"][control]
        require(probe["copy"]["exact_copies"] == ([] if control == "reference" else [control])
                and all(x == "pass" for g in probe["edges"].values() for x in g.values()), "control")
    cells = {}
    for row in data["profiles"]:
        scores = result(row)
        require(row["source"] + "-small" in data["receipts"], "guest identity")
        if row["origin"] == "early":
            path = ROOT / "reports" / row["report"]
            require(path.parent == ROOT / "reports" and sha(path.read_bytes()) == row["report_hash"],
                    "source report")
            require(row["source"] + "-long" in data["receipts"]
                    and (row["response"] in path.read_text("utf8")) == row["older_response_pin"],
                    "response binding")
            require(row["selected"] == (row["block"] == row["segments"]), "draft selection")
        else:
            prior_row = prior[row["label"]]
            pins = prior_row["pins"]
            require(row["selected"] and row["source"] == pins["reviewed_source_sha256"]
                    and row["response"] == pins["native_response_sha256"]
                    and row["request"] == pins["native_request_sha256"]
                    and row["long"] == prior_row["result"], "older request")
        if not row["selected"]:
            continue
        chosen = selections[row["request"]]
        key, aid = chosen["configuration_id"], chosen["attempt_id"]
        record = attempts[aid]
        require(key not in cells and key == record["configuration_id"]
                and record["evidence"][-1]["sha256"] == SEAL
                and chosen["source_sha256"] == row["source"], "ledger binding")
        observed = "characters" in row["small"]["copy"]["exact_copies"]
        values = [scores["frozen"], scores["edge"], scores["intact"], observed]
        require([record["metrics"][f]["value"] for f in FIELDS] == values, "ledger metrics")
        text = [f"{v}/{d}" for v, d in zip(values, (120, 24, 8))] + [str(observed).lower()]
        cells[key] = [f"graded: {v} [{aid}]" for v in text]
    require(len(cells) == 16 and proof["attempts"] == 3030, "coverage")
    return cells


def export(cells, proof):
    manifest = TABLE / "manifest.json"
    require(sha(manifest.read_bytes()) == proof["manifest_sha256"], "manifest")
    data = read(manifest)
    require(data["columns"] == 682 and all(h.endswith(f"({k})") for h, k in
            zip(data["headers"][-4:], FIELDS, strict=True)), "headers")
    seen = set()
    for page in data["pages"]:
        for file in page["files"]:
            path = TABLE / file["path"]
            require(path.parent == TABLE and path.suffix in (".csv", ".md"), "page path")
            raw = path.read_bytes()
            if path.suffix == ".md":
                raw = raw.replace(b"\r\n", b"\n")
            require(len(raw) == file["bytes"] and sha(raw) == file["sha256"], "page hash")
            if path.suffix == ".csv":
                with path.open(encoding="utf8", newline="") as f:
                    reader = csv.reader(f)
                    require(next(reader) == data["headers"], "CSV headers")
                    for key, line in zip(page["configuration_ids"], reader, strict=True):
                        require(key not in seen and line[1] == key and len(line) == data["columns"]
                                and line[-4:] == cells.get(key, ["not-tried"] * 4), "exported cells")
                        seen.add(key)
    require(set(cells) <= seen and len(seen) == data["rows"] == 2419, "export coverage")


if __name__ == "__main__":
    proof = read(PROOF)
    require(sha(STUDY.read_bytes()) == SEAL == proof["source_sha256"], "changed study")
    export(check(read(STUDY), proof), proof)
    print("Verified 27 guests, 19 programs, 16 selected records and 2,419 exported rows.")
