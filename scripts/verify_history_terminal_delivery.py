"""Verify the source versions carried in archived long-history answer requests."""

from __future__ import annotations

import argparse
from collections import Counter
from copy import deepcopy
import json
from pathlib import Path
import re

from scripts import verify_archived_long_history as archive
from scripts.verify_history_opening_route import ACTIVE_FILES, LEGACY_FILE


def inventory(request: dict, case: dict, trace: list) -> list[dict]:
    """Bind exact tool bodies to verified read events in their original order."""
    tool_messages = [message for message in request["messages"] if message["role"] == "tool"]
    archive.require(len(tool_messages) <= len(trace), "Unverified tool message in request")
    sources = []
    for message, item in zip(tool_messages, trace):
        payload = json.loads(message["content"])
        expected = archive.expected_read(case, item["phase"], item["path"])
        archive.require(
            message["tool_call_id"] == item["id"] and payload == expected,
            "Tool return differs from the verified source version",
        )
        if not item["success"]:
            continue
        raw = payload["content"].encode()
        sha = archive.digest(raw)
        archive.require(sha == item["content_sha256"], "Source-body hash differs")
        sources.append({"path": item["path"], "origin_phase": item["phase"],
                        "content_sha256": sha, "body_bytes": len(raw)})
    return sources


def snapshot(request_path: Path, case: dict, trace: list, versions: dict,
             receipt: dict | None, state: str) -> dict:
    """Summarize an actual request with a final or an interrupted disposition."""
    raw = request_path.read_bytes()
    sha = archive.digest(raw)
    if receipt is not None:
        archive.require(receipt["request_sha256"] == sha, "Request differs from its verified stream receipt")
    sources = inventory(json.loads(raw), case, trace)
    counts = Counter(row["path"] for row in sources)
    runtime = Counter(row["content_sha256"] for row in sources if row["path"] == archive.RUNTIME)
    archive.require(set(runtime) <= set(versions.values()), "Unexpected runtime source version")
    return {
        "state": state,
        "request_sha256": sha,
        "request_bytes": len(raw),
        "sources": sources,
        "active_paths_missing": sorted(ACTIVE_FILES - counts.keys()),
        "legacy_copies": counts[LEGACY_FILE],
        "ledger_copies": counts[archive.LEDGER],
        "ledger_body_bytes": sum(row["body_bytes"] for row in sources if row["path"] == archive.LEDGER),
        "original_runtime_copies": runtime[versions["original"]],
        "refreshed_runtime_copies": runtime[versions["updated"]],
        "prompt_tokens": receipt["prompt_tokens"] if receipt is not None else None,
        "cached_tokens": receipt["cached_tokens"] if receipt is not None else None,
    }


def strict_json_pairs(pairs: list[tuple]) -> dict:
    obj = dict(pairs)
    archive.require(len(pairs) == len(obj), "Duplicate key in final JSON")
    return obj


def runtime_values(text: str) -> dict:
    """Extract the two typed runtime values from the frozen markdown source."""
    revision = re.search(r"(?m)^Revision: (\d+)$", text)
    retry = re.search(r"(?m)^retryLimit: (\d+)$", text)
    archive.require(revision is not None and retry is not None, "Runtime fixture shape differs")
    return {"runtimeRevision": int(revision[1]), "retryLimit": int(retry[1])}


def runtime_answer(final: str | None, earlier: dict, current: dict) -> dict | None:
    if final is None:
        return None
    start = final.find("{")
    if start < 0:
        return {"shape": "missing-object", "fields": None}
    try:
        obj, _ = json.JSONDecoder(object_pairs_hook=strict_json_pairs).raw_decode(final[start:])
    except ValueError:
        return {"shape": "invalid-or-duplicate-object", "fields": None}
    fields = {}
    for key, expected in current.items():
        value = obj.get(key)
        if key not in obj or type(value) is not type(expected):
            fields[key] = "missing-or-wrong-type"
        elif value == expected:
            fields[key] = "current"
        elif value == earlier[key]:
            fields[key] = "original"
        else:
            fields[key] = "other"
    return {"shape": "parsed-object", "fields": fields}


def review(row: dict, route: dict, root: Path) -> tuple[dict, Path | None]:
    directory = (root / row["archive"]).resolve(strict=True)
    archive.require(directory.is_relative_to(root), "Archive escapes root")
    case = archive.load(directory / "case.json")
    archive.require(archive.digest(json.dumps(case, sort_keys=True).encode()) == row["case_sha256"], "Frozen case differs")
    before = archive.expected_read(case, 0, archive.RUNTIME)
    after = archive.expected_read(case, 1, archive.RUNTIME)
    versions = {key: archive.digest(body["content"].encode()) for key, body in (("original", before), ("updated", after))}
    prior_values = runtime_values(case["sources"][archive.RUNTIME])
    current_values = runtime_values(case["phases"][1]["updates"][archive.RUNTIME])
    archive.require(prior_values != current_values and all(case["checks"][k] == v for k,v in current_values.items()),
                    "Current fixture values differ from the scoring key")
    turns = archive.load(directory / "turns.json")
    trace, receipts, finals, unfinished = archive.replay_requests(directory, case, turns)
    archive.require((trace, receipts, unfinished) == (row["read_trace"], row["turns"], row["unfinished_requests"]),
                    "Request, stream or read receipt differs from earlier evidence")
    archive.require(route["first_request_sha256"] == receipts[0]["request_sha256"]
                    and route["records"] == row["record_count"], "Root audit refers to a different captured request")
    grade = row["grade"]
    if grade is not None:
        archive.require(archive.grade(directory, case, finals, trace) == grade, "Earlier scoring differs")
    paths = sorted(directory.glob("request-*.json"))
    phase_rows: dict[str, dict] = {}
    followup_final = None
    for phase in (0, 1):
        observations = [i for i, turn in enumerate(turns) if turn["phase"] == phase]
        terminal = [i for i in observations if turns[i]["finish_reason"] == "stop"
                    and not turns[i]["tool_calls"] and turns[i]["content"].strip()]
        if terminal:
            last = terminal[-1]
            result = snapshot(paths[last], case, trace, versions, receipts[last], "terminal-final")
            if phase == 1:
                followup_final = paths[last]
        else:
            # An interrupted request can still be the last captured input of its phase.
            pending = []
            for index in range(len(turns), len(paths)):
                messages = archive.load(paths[index])["messages"]
                last_user = next(message["content"] for message in reversed(messages) if message["role"] == "user")
                if last_user == case["phases"][phase]["question"]:
                    pending.append(index)
            available = observations + pending
            if not available:
                continue
            last = available[-1]
            receipt = receipts[last] if last < len(receipts) else None
            result = snapshot(paths[last], case, trace, versions, receipt, "last-capture-without-final")
        phase_rows[str(phase)] = result
    answer = runtime_answer(finals.get(1), prior_values, current_values)
    if grade is not None and answer is not None and answer["fields"] is not None:
        for key, state in answer["fields"].items():
            archive.require(grade["facts"][key] == (state == "current"), "Typed freshness grade differs")
    followup = phase_rows.get("1")
    if followup is not None and followup["refreshed_runtime_copies"]:
        archive.require(route["fresh_runtime_source_delivered"], "Earlier route audit missed the final runtime body")
    return {
        "archive": row["archive"], "deployment": row["profile"], "model": row["model"], "records": row["record_count"],
        "wall_seconds": row["wall_seconds"], "native_status": row["status"],
        "complete_ordered_route": route["ordered_root_only_active_sources"], "runtime_versions": versions,
        "request_snapshots": phase_rows, "followup_runtime_fields": answer,
        "earlier_contract": (None if grade is None else grade["count_correct"] and grade["ready_format"]
            and all(grade["facts"].values()) and grade["exact_json_keys"]
            and grade["read_inventory_matches"] and grade["fresh_runtime_read"]),
    }, followup_final


def omit_old_runtime(request: dict, original_sha: str, newer_sha: str) -> tuple[dict, list[int]]:
    """Keep the tool messages and remove only superseded runtime source bodies."""
    newer_present = False
    previous = []
    modified = deepcopy(request)
    for index, message in enumerate(modified["messages"]):
        if message["role"] != "tool":
            continue
        response = json.loads(message["content"])
        if response.get("path") != archive.RUNTIME or "content" not in response:
            continue
        digest = archive.digest(response["content"].encode())
        if digest == newer_sha:
            newer_present = True
        elif digest == original_sha:
            archive.require(not newer_present, "Superseded source appeared after the refreshed source")
            previous.append(index)
            response["content"] = "[Superseded by a later read.]"
            message["content"] = json.dumps(response)
    archive.require(newer_present and bool(previous), "Expected both versions to run the paired probe")
    return modified, previous


def exact_wire_edit(wire: bytes, original: dict, edited: dict, indices: list[int]) -> bytes:
    """Retain the original wire spelling outside the selected content strings."""
    old_bodies = Counter(original["messages"][i]["content"] for i in indices)
    replacement_by_body = {original["messages"][i]["content"]: edited["messages"][i]["content"] for i in indices}
    for before, count in old_bodies.items():
        alternatives = {json.dumps(before, ensure_ascii=ascii_only).encode() for ascii_only in (True, False)}
        matching = [token for token in alternatives if wire.count(token) == count]
        archive.require(len(matching) == 1, "Original tool string cannot be uniquely patched in the wire bytes")
        replacement = json.dumps(replacement_by_body[before]).encode()
        wire = wire.replace(matching[0], replacement)
    archive.require(json.loads(wire) == edited, "Wire edit changed more than the selected tool content")
    return wire


def dump(path: Path, value: dict) -> None:
    with path.open("x", encoding="utf-8", newline="\n") as handle:
        json.dump(value, handle, ensure_ascii=True, indent=2)
        handle.write("\n")


def stage_packets(candidates: list[tuple], output: Path) -> list[dict]:
    output.mkdir()
    staged = []
    for size in (120, 320, 640):
        row, path = min((pair for pair in candidates if pair[0]["records"] == size and pair[1] is not None
                         and pair[0]["earlier_contract"] and pair[0]["complete_ordered_route"]),
                        key=lambda pair: pair[0]["wall_seconds"])
        raw = path.read_bytes()
        original = json.loads(raw)
        hashes = row["runtime_versions"]
        edited, indexes = omit_old_runtime(original, hashes["original"], hashes["updated"])
        exact_path, new_path = (output / f"{size}-{arm}.json" for arm in ("retained", "latest-only"))
        modified_wire = exact_wire_edit(raw, original, edited, indexes)
        with exact_path.open("xb") as out:
            out.write(raw)
        with new_path.open("xb") as out:
            out.write(modified_wire)
        staged.append({"records": size, "archive": row["archive"], "deployment": row["deployment"],
                       "changed_tool_message_indexes": indexes, "retained_sha256": archive.digest(exact_path.read_bytes()),
                       "latest_only_sha256": archive.digest(new_path.read_bytes()),
                       "retained_wire_bytes":len(raw), "latest_only_wire_bytes":len(modified_wire), "native_requests": 0})
    dump(output / "plan.json", {"pairs": staged, "native_requests": 0})
    return staged


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive_root", type=Path)
    parser.add_argument("wire_report", type=Path)
    parser.add_argument("route_report", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--wire-sha256", required=True)
    parser.add_argument("--route-sha256", required=True)
    parser.add_argument("--packets-dir", type=Path)
    args = parser.parse_args()
    wire, route = [p.read_bytes() for p in (args.wire_report, args.route_report)]
    archive.require(archive.digest(wire) == args.wire_sha256 and archive.digest(route) == args.route_sha256,
                    "Earlier input report hash differs")
    original, prior = json.loads(wire), json.loads(route)
    archive.require(prior["prior_wire_report_sha256"] == args.wire_sha256, "Route report binds a different archive")
    prior_rows = {r["archive"]: r for r in prior["rows"]}
    cases = original["rows"] + original["engine_comparison_rows"]
    archive.require(len(cases) == len(prior_rows) and set(prior_rows) == {r["archive"] for r in cases}, "Archive inventories differ")
    root = args.archive_root.resolve(strict=True)
    pairs = [review(row, prior_rows[row["archive"]], root) for row in cases]
    rows = [row for row, _ in pairs]
    terminal = [r for r, path in pairs if path is not None]
    phase1 = [r["request_snapshots"]["1"] for r in terminal]
    both = [r for r in terminal if all(r["request_snapshots"]["1"][k] > 0 for k in (
        "original_runtime_copies", "refreshed_runtime_copies"))]
    counters = {"reviewed_archives":len(rows), "followup_terminal_finals":len(terminal),
                "all_active_bodies_in_generating_followup":sum(not snap["active_paths_missing"] for snap in phase1),
                "refreshed_runtime_in_generating_followup":sum(snap["refreshed_runtime_copies"] > 0 for snap in phase1),
                "both_runtime_versions_in_generating_followup":len(both),
                "legacy_body_in_generating_followup":sum(snap["legacy_copies"] > 0 for snap in phase1),
                "both_runtime_fields_current_with_both_versions":sum(r["followup_runtime_fields"]["fields"] == {
                    "runtimeRevision":"current", "retryLimit":"current"} for r in both),
                "both_runtime_fields_current_in_all_finals":sum(r["followup_runtime_fields"]["fields"] == {
                    "runtimeRevision":"current", "retryLimit":"current"} for r in terminal)}
    packets = stage_packets(pairs, args.packets_dir) if args.packets_dir else []
    dump(args.output, {"wire_report_sha256":args.wire_sha256, "route_report_sha256":args.route_sha256,
                       "summary":counters, "native_requests":0, "matched_packets_staged":packets, "rows":rows})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
