"""Check the linked policy and automatic instruction evidence without a model."""
from __future__ import annotations

import json
import re

from scripts import continue_linked_rules as exercise
from scripts import measure_qwen4_request as budget
from scripts.continue_linked_rules import (
    MAIN, CLAUDE, COPILOT, INDEX, LINKED, CODE, PRIMARY, require, sha,
)

REPORT = exercise.ROOT / "reports/2026-12-18-continue-linked-rules.json"
CONTROLLERS = {
    "linked": "cae608e0562a909547e62c0960f0348d813cb0dd46f39a01797105abe5824d7f",
    "range": "3d0630b79dbf7862f74322b6c0a133ce4ce8d4e540d07fba11cd51784976a82a",
    "repeat": "2b2de92e1548f646609950fdb1f961f3f44f3e1110946b1913de7c4c2142c0d6",
    "rules": "5aa9c68d3acecabca82943490b1ec279428bc6f3f8dce3a26d8e6647519eab70",
}
NAMES = {
    "agents": MAIN, "claude": "CLAUDE.md", "singular": "AGENT.md",
    "dotclaude": CLAUDE, "github": COPILOT, "rules": ".continue/rules/lantern.md",
}
ORIGINS = {k: [k] for k in NAMES} | {
    "all": list(NAMES), "alternate": ["singular", "claude", "github", "dotclaude"],
    "norules": [],
}
CALIBRATION = exercise.ROOT / "reports/2026-12-11-qwen4-continue-native-reasoning-context-cost.json"
TARGETS = [
    (name, slot, "linked") for name in exercise.CASES for slot in (4096, 131072)
] + [("buried", slot, "range") for slot in (4096, 131072)] + [
    (case, 131072, "repeat") for case in ("steady", "changed")
] + [(case, 131072, "rules") for case in ORIGINS]


def origin_files(case: str, newer: bool) -> dict[str, bytes]:
    """Recreate the distinct automatic rule markers from the public recipe."""
    prefix = "bamboo" if newer else "willow"
    indices = {k: i for i, k in enumerate(NAMES)}
    return {
        NAMES[k]: (
            f"# Workspace rule {indices[k]}\n\nUse revision "
            f"{prefix}-{592 + 27 * indices[k]} for this workspace.\n"
        ).encode() for k in ORIGINS[case]
    }


def sequence(case: str, series: str, turn: int) -> list[str]:
    """Determine required order independently of the private controller."""
    prefix = [MAIN, COPILOT, CLAUDE, PRIMARY]
    if series == "rules":
        return []
    if series == "repeat":
        if turn == 0:
            return prefix + [PRIMARY]
        return [PRIMARY, PRIMARY, PRIMARY, CODE]
    if turn:
        if case == "withdrawn":
            return prefix + [INDEX]
        if case == "moved":
            return prefix + [INDEX, LINKED, CODE]
        if series == "range":
            return prefix + [PRIMARY, CODE]
    return prefix + [CODE]


def expected_bytes(item: dict, files: dict[str, bytes]) -> bytes:
    """Reconstruct the expected tool return for an explicitly known fixture."""
    path = item["path"]
    if item["kind"] == "read_file_range":
        require(path == PRIMARY and item["span"] == [2201, 2205], "Wrong range")
        return b"\n".join(files[PRIMARY].split(b"\n")[2200:2205])
    require(item["kind"] == "read_file" and "span" not in item, "Wrong tool")
    if path == PRIMARY and path not in files:
        return (
            b'read_file failed with the message: File "docs/rules/current.md" '
            b"does not exist or is not accessible. You might want to check "
            b"the path and try again.\n\nPlease try something else or "
            b"request further instructions."
        )
    if path == PRIMARY and len(files[path]) > 100_000:
        if item["context"] == 4096:
            return (
                b"read_file failed with the message: File docs/rules/current.md "
                b"is too large (19608 tokens vs 2048 token limit). "
                b"Try another approach\n\nPlease try something else or "
                b"request further instructions."
            )
        return files[path][:100_000]
    return files[path]


def evidence_id(value: str) -> bool:
    """Require a complete lowercase SHA-256 string."""
    return bool(re.fullmatch("[a-f0-9]{64}", value))


def verify_session(session: dict) -> None:
    """Check both turns, source versions, continuity, tool results and budgets."""
    case, slot, series = (session[k] for k in ("case", "context", "series"))
    require((case, slot, series) in TARGETS, "Unexpected session")
    require(session["controller_sha256"] == CONTROLLERS[series]
            and session["closed"] is True and session["unchanged_events"] is True
            and session["displayed_turns"] == 2
            and evidence_id(session["client_sha256"]), "Session proof")
    factory = origin_files if series == "rules" else exercise.snapshot
    requests = session["requests"]
    seen = old_count = new_count = 0
    cursor = 0
    for turn, label in enumerate(("before", "after")):
        files = factory(case, bool(turn))
        expected = {k: sha(v) for k, v in files.items()}
        require(session[label] == expected, "Source version")
        body = sequence(case, series, turn)
        for step, name in enumerate([None] + body):
            require(cursor < len(requests), "Missing request")
            record = requests[cursor]
            cursor += 1
            for field in ("request_sha256", "render_sha256", "system_sha256",
                          "token_vector_sha256"):
                require(evidence_id(record[field]), "Missing request evidence")
            require(record["turn"] == turn and record["context"] == slot
                    and record["output_budget"] == 1024
                    and record["input_tokens"] > 0
                    and record["remaining"] == slot - record["input_tokens"] - 1024,
                    "Token budget")
            require(record["tools"] == requests[0]["tools"]
                    and "read_file" in record["tools"]
                    and "run_terminal_command" not in record["tools"]
                    and ("read_file_range" in record["tools"]) == (series == "range"),
                    "Tool catalog")
            require(record.get("path") == name, "Read route")
            if series != "rules":
                require(record["main_in_system"] is True, "Root instructions")
            if name is not None:
                require((record["kind"] == "read_file_range") ==
                        (series == "range" and turn == 1 and step == 5),
                        "Unexpected range")
                returned = expected_bytes(record, files)
                require(record["received_bytes"] == len(returned)
                        and record["received_sha256"] == sha(returned), "Tool return")
                old_count += returned.count(b"2,000")
                new_count += returned.count(b"1,800")
                seen += 1
            require(record["tool_results"] == seen, "Lost a previous result")
            require((record["old_timing"], record["new_timing"]) ==
                    (old_count, new_count), "Rendered rule version")
            progress = record["progress"]
            expected_reads = seen - int(series == "range" and turn and step >= 5)
            require(progress["matched_read_results"] == expected_reads
                    and progress["user_messages"] == turn + 1, "Read audit")
            warnings = progress["repeated_reads"]
            if series == "repeat" and turn == 1 and step >= 3:
                require(warnings == [{"at_message": 20, "read_error": False}],
                        "Third identical read")
            else:
                require(warnings == [], "Spurious repetition warning")
            change = []
            if turn and case != "steady" and series != "rules":
                if series == "repeat" and step >= 1:
                    change = [16]
                if series != "repeat" and step >= 4:
                    change = [22]
            require(progress["different_results_at"] == change, "Version change")
    require(cursor == len(requests), "Unplanned request")
    if series == "rules":
        verify_origins(session)


def verify_calibration(data: dict) -> None:
    """Compare with three previously scored native prompt vectors."""
    require(data["tokenizer_revision"] == budget.REVISION
            and data["tokenizer_sha256"] == budget.TOKENIZER_SHA
            and data["template_sha256"] == budget.TEMPLATE_SHA,
            "Different tokenizer or template")
    require(sha(CALIBRATION.read_bytes()) == data["calibration_sha256"],
            "Calibration metadata")
    reference = json.loads(CALIBRATION.read_bytes())["same_user_turns"]
    require(len(data["calibration"]) == 3, "Missing calibration")
    for i, item in enumerate(data["calibration"], 1):
        expected = reference[str(i)]
        require(item["request_sha256"] == expected["request_body_sha256"]
                and all(item[k] == expected[k] for k in
                        ("input_tokens", "render_sha256", "token_vector_sha256")),
                "Calibration mismatch")


def verify(data: dict) -> dict:
    """Recompute the public fixture and the cross-session evidence joins."""
    require(data["schema"] == 1 and data["new_native_requests"] == 0
            and data["extension_sha256"] ==
            "bf0cfcb86d297237a4afb6440f98ef0aac062ac7cba25c8cd39f9cd4d95d2be0"
            and data["version"] == "2.0.0" and data["model_scores"] == 0
            and data["excluded_before_launch"] == 1 and data["excluded_partial"] == 1,
            "Scope")
    verify_calibration(data)
    sessions = data["sessions"]
    keys = [(s["case"], s["context"], s["series"]) for s in sessions]
    require(sorted(keys) == sorted(TARGETS), "Incomplete comparison")
    require(len({s["client_sha256"] for s in sessions}) == len(sessions)
            and len({s["editor_sha256"] for s in sessions}) == 1
            and evidence_id(sessions[0]["editor_sha256"]), "Session identity")
    for s in sessions:
        verify_session(s)
    all_requests = [r for s in sessions for r in s["requests"]]
    require(len(set(r["request_sha256"] for r in all_requests)) == len(all_requests),
            "Reused request")
    for name in exercise.CASES:
        if name == "buried":
            continue
        matched = [s for s in sessions if s["series"] == "linked" and s["case"] == name]
        a, b = ([r["token_vector_sha256"] for r in s["requests"]] for s in matched)
        require(a == b, "Slot changed the actual token sequence")
    verify_replays(data["archived_replays"])
    return {
        "sessions": len(sessions), "requests": len(all_requests),
        "tool_returns": sum("path" in item for item in all_requests),
        "actual_inference_requests": 0, "original_loops_identified": 5,
    }


def verify_replays(replays: list[dict]) -> None:
    """Link each warning to the first request containing the third result."""
    from scripts import review_lantern_reads as reads

    rows = reads.audit(json.loads(reads.RECEIPTS.read_bytes()))
    require(len(rows) == len(replays) == 5, "Archived scope")
    for replay, expected in zip(replays, rows):
        n = expected["third"] + 1
        file = reads.live.REPORTS / expected["source"]
        req = json.loads(file.read_bytes())["all_wire_attempts"][n - 1]
        require(replay["report"] == expected["source"]
                and replay["third"] == expected["third"]
                and replay["first_request_with_warning"] == n
                and replay["first_warning_request_sha256"] == req["request_sha256"]
                and replay["error"] == expected["explicit_error"]
                and replay["retained_first_user"] is True, "Warning replay")


def verify_origins(session: dict) -> None:
    """Check known rule text that was present without requesting a file."""
    expected = {
        "agents": [MAIN], "rules": [NAMES["rules"]],
        "all": [MAIN, NAMES["rules"]],
    }.get(session["case"], [])
    for request in session["requests"]:
        require(request["old"] == expected and request["fresh"] == [],
                "Auto-loaded markers")
    require(session["requests"][0]["system_sha256"]
            == session["requests"][1]["system_sha256"], "Stale revision check")


TITLES = REPORT.with_name("2026-12-18-continue-title-and-fresh-read.json")


def verify_titles(data: dict) -> dict:
    """Compare matched greetings, explicit rereads and separate title work."""
    require(data["scope"] == "local-continue-title-and-changed-root"
            and data["new_native_requests"] == data["model_scores"] == 0
            and set(data["runs"]) == {"default", "disabled"}, "Title scope")
    default, disabled = (data["runs"][key] for key in ("default", "disabled"))
    require(default["editor_sha256"] == disabled["editor_sha256"]
            and default["client_sha256"] != disabled["client_sha256"],
            "Matched editor")
    for flag, row in enumerate((default, disabled)):
        require(row["version"] == "2.0.0" and row["disabled"] is bool(flag)
                and row["controller_sha256"] ==
                "fd46085ab98462fb2450da3530744addcb93a99c5026e8d772dfb72063d2baad"
                and row["closed"] and row["files_unchanged_during_tools"]
                and row["history_verified"] and len(row["main"]) == 3,
                "Greeting session")
        for position, request in enumerate(row["main"]):
            require(request["old_system"] and not request["new_system"]
                    and request["old_in_render"]
                    and request["new_in_render"] is (position == 2)
                    and request["system_sha256"] == row["main"][0]["system_sha256"],
                    "Rule revision")
            require(request["input_tokens"] == (816, 850, 907)[position]
                    and request["output_budget"] == 1024
                    and request["context"] == 131072
                    and request["remaining"] == 131072 - 1024 - request["input_tokens"],
                    "Greeting budget")
            control = default["main"][position]
            require(all(request[k] == control[k] and evidence_id(request[k])
                        for k in ("render_sha256", "token_vector_sha256")),
                    "Changed foreground prompt")
        require(row["main"][2]["read_sha256"] ==
                sha(origin_files("agents", True)[MAIN]), "New rule missing")
    require(len(default["titles"]) == 1 and not disabled["titles"], "Title count")
    title, = default["titles"]
    require(title["max_tokens"] == title["output_budget"] == 16
            and title["input_tokens"] == 91 and title["after_main_done"]
            and title["turn"] == 0 and title["roles"] == ["user"]
            and title["title_prompt"] and not title["old"] and not title["fresh"],
            "Unexpected auxiliary request")
    return {"sessions": 2, "foreground": 6, "title_calls": 1}


if __name__ == "__main__":
    print(json.dumps({
        "routes": verify(json.loads(REPORT.read_bytes())),
        "greetings": verify_titles(json.loads(TITLES.read_bytes())),
    }, indent=2))
