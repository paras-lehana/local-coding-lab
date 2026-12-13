"""Verify path exposure and active-file reads in archived history runs."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re

from scripts import verify_archived_long_history as archive


LEGACY_FILE = "rules/runtime-v1.md"
ACTIVE_FILES = frozenset({
    "AGENTS.md", ".claude/CLAUDE.md", "rules/v2/runtime.md",
    "docs/archive-ledger.md", "docs/runtime.md",
})


def visible_paths(text: str) -> set[str]:
    """Find complete fixture paths without matching backup or longer names."""
    return {
        path for path in ACTIVE_FILES | {LEGACY_FILE}
        if re.search(
            r"(?<![\w./-])" + re.escape(path) + r"(?![\w/-]|\.[\w-])",
            text,
        )
    }


def disclosed_paths(request: dict) -> set[str]:
    """Count exact paths revealed by prompts, tools, or a prior file return."""
    exposed = visible_paths(json.dumps(request.get("tools", [])))
    for message in request["messages"]:
        if message["role"] in {"system", "user"}:
            exposed.update(visible_paths(message["content"]))
        if message["role"] != "tool":
            continue
        returned = json.loads(message["content"])
        if "content" in returned:
            exposed.update(visible_paths(returned["content"]))
            exposed.add(returned["path"])
    return exposed


def review_run(row: dict, archive_root: Path) -> dict:
    """Reverify the original wire data and separate retrieval from scoring."""
    directory = (archive_root / row["archive"]).resolve()
    archive.require(directory.is_relative_to(archive_root), "Outside archive")
    case = archive.load(directory / "case.json")
    archive.require(
        archive.digest(json.dumps(case, sort_keys=True).encode())
        == row["case_sha256"], "Frozen case hash differs",
    )
    archive.require(
        set(case["sources"]) == ACTIVE_FILES | {LEGACY_FILE},
        "Unexpected history file set",
    )
    turns = archive.load(directory / "turns.json")
    trace, receipts, finals, incomplete = archive.replay_requests(
        directory, case, turns,
    )
    archive.require(
        (trace, receipts, incomplete)
        == (row["read_trace"], row["turns"], row["unfinished_requests"]),
        "Archived request or tool-turn receipt differs",
    )

    paths = sorted(directory.glob("request-*.json"))
    requests = [archive.load(path) for path in paths]
    opening = requests[0]
    archive.require(
        [message["role"] for message in opening["messages"]]
        == ["system", "user"], "Unexpected opening roles",
    )
    initial_paths = disclosed_paths(opening)
    active_read = set()
    active_unannounced = set()
    bad_paths = []
    legacy_reads = 0
    repeated_initial_reads = 0
    seen_initial_reads = set()
    read_offset = 0
    for index, turn in enumerate(turns):
        known_before_call = disclosed_paths(requests[index])
        batch = turn["tool_calls"]
        for received in trace[read_offset:read_offset + len(batch)]:
            path = received["path"]
            if not received["success"]:
                bad_paths.append({"phase": turn["phase"], "path": path})
            if turn["phase"] != 0 or not received["success"]:
                continue
            repeated_initial_reads += path in seen_initial_reads
            seen_initial_reads.add(path)
            if path == LEGACY_FILE:
                legacy_reads += 1
            if path in ACTIVE_FILES:
                active_read.add(path)
                if path not in known_before_call:
                    active_unannounced.add(path)
        read_offset += len(batch)
    archive.require(read_offset == len(trace), "Incomplete tool receipt review")

    first_runtime_reads = [
        read for read in trace
        if read["phase"] == 1 and read["path"] == archive.RUNTIME
        and read["success"]
    ]
    updated_runtime = archive.expected_read(case, 1, archive.RUNTIME)
    runtime_sha = archive.digest(updated_runtime["content"].encode())
    updated_runtime_reads = {
        read["id"] for read in first_runtime_reads
        if read["content_sha256"] == runtime_sha
    }
    fresh_runtime = any(
        message.get("tool_call_id") in updated_runtime_reads
        and json.loads(message["content"]) == updated_runtime
        for request in requests for message in request["messages"]
        if message["role"] == "tool"
    )
    grade = row["grade"]
    archive.require(
        archive.load(directory / "result.json")["status"] == row["status"],
        "Run disposition differs",
    )
    if grade is not None:
        archive.require(
            archive.grade(directory, case, finals, trace) == grade,
            "Original final grades differ",
        )
        archive.require(
            bool(updated_runtime_reads) == grade["fresh_runtime_read"],
            "Runtime refresh evidence differs",
        )
    no_inventory_error = grade is not None and grade["read_inventory_matches"]
    return {
        "archive": row["archive"],
        "model": row["model"],
        "profile": row["profile"],
        "records": row["record_count"],
        "original_status": row["status"],
        "first_request_sha256": receipts[0]["request_sha256"],
        "initially_disclosed_paths": sorted(initial_paths),
        "active_paths_read": sorted(active_read),
        "active_paths_missing": sorted(ACTIVE_FILES - active_read),
        "active_reads_whose_path_was_unseen_before_call": sorted(
            active_unannounced
        ),
        "failed_paths": bad_paths,
        "legacy_read_count_in_first_phase": legacy_reads,
        "repeat_reads_in_first_phase": repeated_initial_reads,
        "two_turn_final_verified": grade is not None,
        "fresh_runtime_source_delivered": fresh_runtime,
        "both_finals_and_correct_read_inventory": no_inventory_error,
        "ordered_root_only_active_sources": (
            initial_paths == {"AGENTS.md"} and active_read == ACTIVE_FILES
            and not active_unannounced
        ),
    }


def main() -> int:
    """Write a separate audit from a hash-pinned earlier wire review."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive_root", type=Path)
    parser.add_argument("prior_report", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--prior-sha256", required=True)
    args = parser.parse_args()

    payload = args.prior_report.read_bytes()
    archive.require(
        archive.digest(payload) == args.prior_sha256,
        "Earlier wire report hash differs",
    )
    report = json.loads(payload)
    source_rows = report["rows"] + report["engine_comparison_rows"]
    root = args.archive_root.resolve()
    rows = [review_run(item, root) for item in source_rows]
    result = {
        "prior_wire_report_sha256": args.prior_sha256,
        "active_fixture_files": sorted(ACTIVE_FILES),
        "historical_fixture_file": LEGACY_FILE,
        "reviewed_archives": len(rows),
        "root_only_openers": sum(
            row["initially_disclosed_paths"] == ["AGENTS.md"] for row in rows
        ),
        "complete_ordered_active_routes": sum(
            row["ordered_root_only_active_sources"] for row in rows
        ),
        "verified_runtime_refreshes": sum(
            row["fresh_runtime_source_delivered"] for row in rows
        ),
        "native_requests_sent": 0,
        "rows": rows,
    }
    with args.output.open("x", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(result, indent=2) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
