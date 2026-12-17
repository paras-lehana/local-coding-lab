"""Verify the recorded Windows Continue line reads using synthetic source bytes."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

REPORT = Path(__file__).resolve().parents[1] / "reports/2026-12-18-continue-line-ranges.json"
CONTROL = REPORT.with_name("2026-12-18-continue-unsaved-sources.json")
RANGES = {"early": [1, 2], "whole": None, "cut": [12499, 12502], "closed": [12502, 12502],
          "open": [12502, 12502], "dirty": [1, 2], "short": [3, 3], "beyond": [4, 4],
          "million-whole": None, "million": [125002, 125002],
          "sparse-whole": None, "sparse": [3, 4]}


def sha(text: bytes) -> str:
    return hashlib.sha256(text).hexdigest()


def require(valid: bool, name: str) -> None:
    if not valid:
        raise ValueError(name)


def sources(case: str) -> tuple[bytes, bytes]:
    """Return disk and expected editor versions for the synthetic Hindi file."""
    require(case in RANGES, "unknown case")
    count = 1 if case in ("short", "beyond") else 125000 if case.startswith("million") else 12500
    body = "".join(f"v{n:06}\n" for n in range(1, count + 1))
    if case.startswith("sparse"):
        body = ("archive " * 12500)[:99991] + "\nv012500\n"
    source = f"marker=header-143\n{body}marker=tail-712! आज".encode("utf-8")
    view = source.replace(b"header-143", b"buffer-725") if case == "dirty" else source
    return source, view


def comparison(case: str, view: bytes) -> tuple[bytes, bytes]:
    """Expected caller text and observed behavior for these cases only."""
    bounds = RANGES[case]
    if bounds is None:
        if case == "whole":
            return view, (
                "read_file failed with the message: File logs/आज.txt is too large "
                "(99991 tokens vs 65536 token limit). Try another approach\n\n"
                "Please try something else or request further instructions."
            ).encode("utf-8")
        return view, b" " if case == "million-whole" else view[:100000]
    first, last = bounds
    lines = view.split(b"\n")
    requested = b"\n".join(lines[first - 1:last])
    if first == last:
        # The observed implementation joins all lines before the last, inserts LF,
        # then appends the last requested line (clamped to the final available one).
        return requested, b"\n" + lines[min(last, len(lines)) - 1]
    return requested, requested


def verify(data: dict) -> dict:
    control = json.loads(CONTROL.read_bytes())
    require(data["scope"] == "isolated-continue-line-ranges" and data["schema"] == 1
            and data["native_attempts"] == data["model_scores"] == 0
            and data["experimental_tools_in_test_profile"] is True, "scope")
    require(data["extension_version"] == control["extension_version"] == "2.0.0"
            and data["bundle_sha256"] == control["bundle_sha256"]
            and data["read_path"] == control["read_path"] == "logs/आज.txt"
            and data["held_final"] == "READ_UNVERIFIED" and data["context_tokens"] == 131072,
            "client identity")
    rows = data["observations"]
    require(len(rows) == data["session_count"] == len(RANGES)
            and {r["case"] for r in rows} == set(RANGES), "coverage")
    requests, receipts, controllers = set(), set(), set()
    for row in rows:
        case = row["case"]
        source, view = sources(case)
        desired, received = comparison(case, view)
        expected_tool = "read_file_range" if RANGES[case] else "read_file"
        require(row["tool"] == expected_tool and row["lines"] == RANGES[case], "operation")
        require(row["disk_sha256"] == sha(source) and row["disk_bytes"] == len(source)
                and row["view_sha256"] == sha(view), "input")
        require(row["desired_sha256"] == sha(desired) and row["desired_bytes"] == len(desired),
                "requested content")
        require(row["tool_sha256"] == sha(received) and row["tool_bytes"] == len(received),
                "observed content")
        require(row["range_or_file_exact"] is (desired == received)
                and row["leading_lf"] is received.startswith(b"\n")
                and row["has_tail"] is (b"tail-712!" in received), "comparison")
        require(row["open"] is (case in {"open", "dirty"}) and row["unsaved"] is (case == "dirty")
                and row["first_request_has_marker"] is False and row["returned_decoy"] is False
                and row["tool_id_matched"] is True and row["unchanged_event_history"] is True
                and row["closed_cleanly"] is True, "session")
        require(row["editor_exe_sha256"] == control["observations"][0]["editor_exe_sha256"]
                and len(row["request_sha256"]) == 2, "editor")
        requests.update(row["request_sha256"])
        receipts.add(row["client_receipt_sha256"])
        controllers.add(row["controller_sha256"])
    require(len(requests) == 24 and len(receipts) == 12 and len(controllers) == 3
            and all(re.fullmatch("[0-9a-f]{64}", h) for h in requests | receipts | controllers),
            "receipts")
    valid = [r for r in rows if r["lines"] and r["case"] != "beyond"]
    return dict(sessions=len(rows), in_bounds=len(valid),
                byte_exact=sum(r["range_or_file_exact"] for r in valid),
                extra_leading_lf=sum(r["leading_lf"] for r in valid),
                past_end_repeated_final_line=True, native_attempts=0)


if __name__ == "__main__":
    print(json.dumps(verify(json.loads(REPORT.read_bytes())), indent=2))
