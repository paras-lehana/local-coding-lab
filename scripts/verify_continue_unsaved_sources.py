"""Validate the public open-buffer observations using independently rebuilt text."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

REPORT = Path(__file__).resolve().parents[1] / "reports/2026-12-18-continue-unsaved-sources.json"
PREVIOUS = REPORT.with_name("2026-12-18-continue-read-boundaries.json")
STATES = ("clean", "dirty", "undo", "saved", "long", "erased")


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def require(condition: bool, field: str) -> None:
    if not condition:
        raise ValueError(field)


def texts(state: str) -> tuple[bytes, bytes, bytes]:
    """Return expected text at open, text saved at read and text in the editor."""
    require(state in STATES, "state")
    body = "archive " * (12500 if state == "long" else 1)
    original = f"marker=header-143\n{body}\nmarker=tail-712! आज".encode("utf-8")
    modified = original.replace(b"header-143", b"buffer-725", 1)
    disk = modified if state == "saved" else original
    view = modified if state in {"dirty", "long", "saved"} else original
    return original, disk, b"" if state == "erased" else view


def verify(data: dict) -> dict:
    """Check byte identity, the saved/unsaved distinction and per-session receipts."""
    previous = json.loads(PREVIOUS.read_bytes())
    require(data["scope"] == "isolated-continue-open-buffers" and data["schema"] == 1
            and data["native_attempts"] == data["model_scores"] == 0, "scope")
    require(data["extension_version"] == previous["extension_version"] == "2.0.0"
            and data["bundle_sha256"] == previous["bundle_sha256"]
            and data["read_path"] == previous["read_path"] == "logs/आज.txt"
            and data["held_final"] == "READ_UNVERIFIED" and data["context_tokens"] == 131072,
            "client identity")
    rows = data["observations"]
    require(data["session_count"] == len(rows) == len(STATES)
            and {row["case"] for row in rows} == set(STATES), "session coverage")
    receipts, requests = set(), set()
    for row in rows:
        state = row["case"]
        original, disk, view = texts(state)
        # A cleared document was serialized as one ASCII space by this provider.
        expected = b" " if state == "erased" else view
        require(row["source_at_open_sha256"] == digest(original), "opening")
        require(row["disk_at_read_sha256"] == digest(disk) and row["disk_bytes"] == len(disk), "disk")
        require(row["editor_expected_sha256"] == digest(view)
                and row["editor_expected_bytes"] == len(view), "editor")
        require(row["tool_sha256"] == digest(expected) and row["tool_bytes"] == len(expected), "tool")
        require(row["tool_matches_editor"] is (expected == view)
                and row["tool_matches_disk"] is (expected == disk)
                and row["single_space"] is (expected == b" ")
                and row["tail_seen"] is (state != "erased"), "delivery classification")
        require(row["dirty_at_read"] is (disk != view)
                and row["discarded_test_edit"] is (disk != view)
                and row["state_confirmed_after"] is True, "editor state")
        require(row["first_request_has_marker"] is False and row["tool_id_matched"] is True
                and row["returned_decoy"] is False and row["closed_cleanly"] is True
                and row["unchanged_event_history"] is True, "session")
        require(row["editor_exe_sha256"] == previous["observations"][0]["editor_exe_sha256"],
                "editor build")
        require(len(row["request_sha256"]) == 2, "request pair")
        receipts.add(row["client_receipt_sha256"])
        requests.update(row["request_sha256"])
    require(len(receipts) == 6 and len(requests) == 12
            and all(re.fullmatch("[a-f0-9]{64}", h)
                    for h in receipts | requests | {data["controller_sha256"]}), "receipts")
    return {"sessions": len(rows), "matches_editor": sum(r["tool_matches_editor"] for r in rows),
            "matches_disk": sum(r["tool_matches_disk"] for r in rows),
            "first_request_markers": sum(r["first_request_has_marker"] for r in rows),
            "model_requests": 0}


if __name__ == "__main__":
    print(json.dumps(verify(json.loads(REPORT.read_bytes())), indent=2))
