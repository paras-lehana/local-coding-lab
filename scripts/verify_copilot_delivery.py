"""Check the published Windows provider evidence without private message text."""
from __future__ import annotations

import json
import re
from pathlib import Path

from scripts import continue_linked_rules as flow
from scripts import continue_workspace_cases as roots
from scripts.continue_linked_rules import MAIN, COPILOT, CLAUDE, PRIMARY, CODE, require, sha

REPORT = flow.ROOT / "reports/2026-12-18-copilot-local-delivery.json"
REFERENCE = flow.ROOT / "reports/2026-12-11-qwen4-continue-native-reasoning-context-cost.json"
RULES = [MAIN, COPILOT, CLAUDE]
PATHS = RULES + [PRIMARY, CODE]
MARKERS = ["ROOT-LILAC-23", "COPILOT-LAKE-41", "ROUTER-OLIVE-59"]
# Each character represents a fresh chat, in the order below.
# b = static budget, p = priority error, m = message limit, n = no greeting,
# g = greeting without rules, y = greeting and all three rules.
MODES = [("Copilot", "Agent"), ("Copilot", "Ask"), ("Local", "Ask"),
         ("Local", "Agent"), ("Local", "Ask")]
GRID = {
    "small01": (8192, 6144, "bbnpn"),
    "small02": (8192, 6144, "bbnpn"),
    "low01": (16384, 12288, "bbnmn"),
    "standard01": (32768, 24576, "bbygy"),
    "expanded01": (32768, 30720, "byyyy"),
    "large01": (65536, 49152, "yyyyy"),
    "full01": (131072, 98304, "yyyyy"),
}
STOPS = {"b": "static budget", "p": "priority error", "m": "message limit"}


def sources(case: str, after: bool = False) -> dict[str, bytes]:
    """Reconstruct the two trees and the exact externally supplied change."""
    if case.startswith("pair"):
        files = roots.fixtures("northfirst" if case == "pair01" else "southfirst")
        for key, name in roots.NAMES.items():
            files[f"{key}/{COPILOT}"] = f"# {name} Copilot\n\nRead the retry policy.\n".encode()
        return files
    changed = case == "single02" and after
    files = flow.snapshot("changed", changed)
    if changed:
        for k, marker in zip(RULES, MARKERS, strict=True):
            files[k] += f"\nRevision {marker}.\n".encode()
        start = files[CODE].index(b"    if attempt >= 5:")
        files[CODE] = (files[CODE][:start] + b"    if attempt >= 3:\n        return 1800\n"
                       b"    return 150 * (attempt + 1) ** 2\n")
    return files


def validate_read(request: dict, name: str, path: str, body: bytes) -> None:
    """The observed tools omitted the trailing newline."""
    text = body.rstrip(b"\n")
    require(request["received"] == dict(tool=name, path=path, bytes=len(text),
                                        sha256=sha(text)), "unexpected tool result")


def check_pair(session: dict) -> None:
    """Check which instructions were supplied before any explicit read."""
    case = session["case"]
    req = session["requests"]
    first = "north" if case == "pair01" else "south"
    files = sources(case)
    require(len(req) == 12, "pair size")
    for base, tool, folders in [(0, "view", [first]), (6, "read_file", ["north", "south"])]:
        auto = sorted(f"{root}/{path}" for root in folders for path in RULES)
        require(req[base]["files"] == auto, "automatic project selection")
        require([r["kind"] for r in req[base:base + 6]] == [tool] * 5 + ["answer"], "order")
        for i, path in enumerate(PATHS, 1):
            key = f"south/{path}"
            validate_read(req[base + i], tool, key, files[key])


def check_single(session: dict) -> None:
    """Verify initial, reloaded and edited revisions against the deterministic source."""
    req = session["requests"]
    require(len(req) == 15 and all(session[k] is True for k in (
        "kept", "post_close_saved", "history_retained", "new_chat_fresh")), "save proof")
    require([q["tools"] for q in req[:6]] == [24, 24, 24, 7, 0, 47], "single tool mix")
    require([q["revisions"] for q in req[:6]] == [[], []] + [RULES] * 4, "refresh")
    require(all(q["files"] == sorted(RULES) for q in req[:6]), "initial rules")
    before = sources("single02")
    after = sources("single02", True)
    for i, path, version in [(8, PRIMARY, before), (9, CODE, before), (11, PRIMARY, after),
                              (12, CODE, before), (15, CODE, after)]:
        validate_read(req[i - 1], "read_file", path, version[path])
    edit = req[13]["received"]
    require(edit["tool"] == "replace_string_in_file" and edit["path"] == CODE
            and edit["bytes"] == 168 and edit["sha256"] ==
            "ff3259be0422993c7826a5d93a8ab280bf78922f84c30a992d444627628f0471", "edit receipt")


def check_grid(session: dict, summary: dict) -> None:
    """Count submitted text and supplied project rules independently from visible replies."""
    slot, limit, codes = GRID[session["case"]]
    require((session["slot"], session["input_limit"], session["output"]) ==
            (slot, limit, 1024), "profile budget")
    n = 0
    for i, (trial, mode, code) in enumerate(zip(session["trials"], MODES, codes, strict=True)):
        summary["budget_trials"] += 1
        require((trial["harness"], trial["mode"]) == mode, "mode")
        if code in STOPS:
            require(trial["result"] == STOPS[code] and trial["request"] is None
                    and trial["user_delivered"] is None, "preflight error")
            continue
        n += 1
        row = session["requests"][n - 1]
        require(trial["result"] == "displayed" and trial["request"] == n, "reply")
        require(trial["user_delivered"] is (code != "n"), "missing user")
        require(row["files"] == (sorted(RULES) if code == "y" else []), "instruction coverage")
        require(row["tools"] == [24, 7, 20, 47, 20][i], "tools")
        summary["displayed"] += 1
        summary["greeting_present"] += int(trial["user_delivered"])
        summary["missing_greeting"] += int(not trial["user_delivered"])
        summary["complete"] += int(trial["user_delivered"] and len(row["files"]) == 3)
    require(n == len(session["requests"]), "unexpected requests")


def verify(data: dict) -> dict:
    """Check the recorded digests, table, budgets, closure and scope."""
    require((data["schema"], data["editor"], data["extension"]) == (1, "1.151.0", "0.79.0"),
            "editor build")
    refs = json.loads(REFERENCE.read_bytes())["same_user_turns"]
    require(len(data["calibration"]) == 3, "calibration count")
    for i, entry in enumerate(data["calibration"], 1):
        ref = refs[str(i)]
        require(entry["request_sha256"] == ref["request_body_sha256"] and
                all(entry[k] == ref[k] for k in ("input_tokens", "render_sha256",
                                                 "token_vector_sha256")), "calibration")
    sessions = data["sessions"]
    require([s["case"] for s in sessions] ==
            ["single01", "single02", "pair01", "pair02", *GRID], "profile coverage")
    counts = dict(profiles=len(sessions), native_attempts=0, scored=0, requests=0, tools=0,
                  budget_trials=0, displayed=0, greeting_present=0, missing_greeting=0, complete=0)
    for s in sessions:
        case = s["case"]
        require(s["closed"] is True and s["history_stable"] is True, "closure")
        for side in ["before", "after"]:
            expected = sources(case, side == "after")
            require(s[side] == {k: sha(v) for k, v in expected.items()}, "file digest")
        for n, q in enumerate(s["requests"], 1):
            counts["requests"] += 1
            counts["tools"] += int("received" in q)
            require(q["n"] == n and q["scope_header"] and q["bare_bearer"], "request order")
            require(all(re.fullmatch("[0-9a-f]{64}", q[k]) for k in (
                "raw_sha256", "render_sha256", "token_vector_sha256")), "hash format")
            require(q["output_field"] == "max_completion_tokens" and
                    (q["context"], q["input_limit"], q["output_budget"]) ==
                    (s["slot"], s["input_limit"], s["output"]), "declared budget")
            require(0 < q["input_tokens"] and
                    q["remaining"] == s["slot"] - s["output"] - q["input_tokens"] and
                    q["input_margin"] == s["input_limit"] - q["input_tokens"] and
                    q["schema_delta"] == q["input_tokens"] - q["without_tools"], "sizing")
            if "received" in q:
                require(n > 1 and q["received"]["tool"] == s["requests"][n - 2]["kind"],
                        "call attribution")
        if case in GRID:
            check_grid(s, counts)
        elif case.startswith("pair"):
            check_pair(s)
        elif case == "single02":
            check_single(s)
        else:
            require(not s["requests"] and s["initial_denials"] == s["classified_bare"]
                    == s["header_only_controls"] == 6, "authentication control")
    require(counts == data["summary"], "summary")
    return counts


def verify_routes(data: dict) -> dict:
    """Verify the short transport controls separately from the editor."""
    require(data["schema"] == 1 and data["inference"] is False
            and data["remote_chat_ui"] is False, "transport scope")
    a, b = data["temporary"], data["existing"]
    probe = b'{"model":"test-lantern","messages":[{"role":"user","content":"hi"}],"stream":true}'
    reply = (b'data: {"choices":[{"index":0,"delta":{"content":"LAB_"}}]}\n\n'
             b'data: {"choices":[{"index":0,"delta":{"content":"OK"},"finish_reason":"stop"}]}\n\n'
             b'data: [DONE]\n\n')
    for s, names in [(a, ["A", "B"]), (b, ["A", "B", "Windows return path"])]:
        require(s["windows_backend"] == "ConnectionRefusedError"
                and s["windows_forward"] == "RemoteDisconnected", "offline condition")
        require(s["probe_sha256"] == sha(probe) and s["reply_sha256"] == sha(reply), "payload")
        require([v["alias"] for v in s["results"]] == names, "route coverage")
        for i, result in enumerate(s["results"]):
            require(result["status"] == 200 and result["digest"] == sha(reply), "response")
            if i < 2:
                require(result["sse"] and result["terminal"] and result["correct"]
                        and result["chunks"] == 3, "stream")
    for result in a["results"]:
        require(result["original"] == "UND_ERR_SOCKET" and result["temporary_closed"]
                and result["loopback"] and result["existing_preserved"], "temporary listener")
    require(b["closed"] and b["original_tunnels_preserved"] and b["listener_seconds"] > 0
            and b["after_health"] == b["windows_backend"]
            and b["after_forwarded"] == b["windows_forward"], "postflight")
    return {"hosts": 2, "streams": 5, "native_attempts": 0}


ROUTES = REPORT.with_name("2026-12-18-copilot-ssh-backend.json")


if __name__ == "__main__":
    print(json.dumps({"client": verify(json.loads(REPORT.read_bytes())),
                      "transport": verify_routes(json.loads(ROUTES.read_bytes()))}, indent=2))
