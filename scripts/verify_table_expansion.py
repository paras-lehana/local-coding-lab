"""Verify a ledger expansion even when wider rows shift page boundaries."""
from __future__ import annotations

import csv
from pathlib import Path
from typing import Iterator

from scripts.continue_linked_rules import require, sha
from scripts.verify_csv_factorial import read


def verify_pages(folder: Path, seal: str, rows: int, columns: int) -> dict:
    """Validate both table generations, including untouched pages."""
    file = folder / "manifest.json"
    require(sha(file.read_bytes()) == seal, "manifest")
    meta = read(file)
    require(meta["rows"] == rows and meta["columns"] == columns, "dimensions")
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


def compare(previous: Path, current: Path, old_pin: str, new_pin: str,
            selected: dict, added: list[str], rows: int, columns: int) -> None:
    """Permit only the specified writes to previously unmeasured cells."""
    require(bool(added) and len(set(added)) == len(added), "new fields")
    prev = verify_pages(previous, old_pin, rows, columns)
    new = verify_pages(current, new_pin, rows, columns + len(added))
    headers = new["headers"]
    require(headers[:-len(added)] == prev["headers"] and
            [h.rsplit("(", 1)[-1][:-1] for h in headers[-len(added):]]
            == list(added), "changed columns")
    positions = {h.rsplit("(", 1)[-1][:-1]: i for i, h in enumerate(headers)
                 if h.endswith(")")}

    def records(folder: Path, manifest: dict) -> Iterator[list[str]]:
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
    for older, actual in zip(records(previous, prev),
                             records(current, new), strict=True):
        cfg = actual[1]
        require(cfg not in seen and older[1] == cfg, "duplicate or reordered row")
        seen.add(cfg)
        older.extend(["not-tried"] * len(added))
        for field, value in selected.get(cfg, {}).items():
            i = positions[field]
            require(older[i] == "not-tried", "overwrite")
            older[i] = value
        require(older == actual, "unrelated configuration change")
    require(len(seen) == rows and set(selected) <= seen, "export coverage")
