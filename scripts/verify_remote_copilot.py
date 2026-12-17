"""Rebuild public fixture hashes, call order and catalog comparisons for Remote SSH."""
from __future__ import annotations

import json
import re

from scripts import continue_linked_rules as flow
from scripts import verify_copilot_delivery as local
from scripts.continue_linked_rules import CODE, PRIMARY, require, sha

REPORT = flow.ROOT / "reports/2026-12-18-copilot-remote-editor.json"
PROMPTS = {1, 2, 5, 8, 11, 12, 13, 14, 15, 16, 17, 20}
FINALS = {1, 4, 7, 10, 11, 12, 13, 14, 15, 16, 19, 22}


def digests(files: dict[str, bytes]) -> dict[str, str]:
    return {k: sha(v) for k, v in files.items()}


def check_turns(session: dict, totals: dict) -> None:
    """Verify every returned excerpt and the separately saved final implementation."""
    before = flow.snapshot("changed", False)
    changed = flow.snapshot("changed", True)
    final = {**changed, CODE: local.sources("single02", True)[CODE]}
    require(session["original"] == digests(before) and session["saved"] == digests(final),
            "workspace")
    reads = {3: (PRIMARY, before), 4: (CODE, before), 6: (PRIMARY, changed),
             7: (CODE, before), 10: (CODE, final), 18: (PRIMARY, final),
             19: (CODE, final), 21: (PRIMARY, final), 22: (CODE, final)}
    rows = session["requests"]
    require([q["n"] for q in rows] == list(range(1, 23)), "request order")
    for n, q in enumerate(rows, 1):
        totals["accepted"] += 1
        require(q["origin"] == "remote" and q["messages"] == 3 + 2 * ((n - 1) % 11),
                "routing or history")
        require(q.get("user_request", False) is (n in PROMPTS)
                and q.get("displayed", False) is (n in FINALS), "prompt or response")
        require(("received" in q) == (n not in PROMPTS), "tool attribution")
        if n in (1, 12):
            require(q["initial_files"] == local.RULES, "initial sources")
            totals["chats"] += 1
        if n in PROMPTS:
            totals["user_requests"] += 1
        if n in FINALS:
            require(re.fullmatch("[0-9a-f]{64}", q["view_sha256"]), "view")
            totals["displayed"] += 1
        if n not in PROMPTS:
            totals["tool_returns"] += 1
            if n == 9:
                edit = q["received"]
                require(edit["tool"] == "replace_string_in_file" and edit["path"] == CODE
                        and edit["bytes"] == 87, "edit")
            else:
                path, files = reads[n]
                local.validate_read(q, "read_file", path, files[path])
        require((q["context"], q["input_limit"], q["output_budget"]) ==
                (131072, 98304, 16384), "budget")
        require(q["input_margin"] == 98304 - q["input_tokens"] >= 0
                and q["remaining"] == 131072 - 16384 - q["input_tokens"]
                and q["input_tokens"] - q["without_tools"] == q["schema_delta"], "budget math")
        require(all(re.fullmatch("[a-f0-9]{64}", q[k]) for k in
                    ("raw_sha256", "render_sha256", "token_vector_sha256")), "digest")


def check_catalogs(session: dict) -> None:
    """Keep the initial ordering change separate from exact later repetitions."""
    rows = session["requests"]
    a = session["host"] == "A"
    start, new = (rows[n]["baseline"] for n in (0, 11))
    require(start["skill"]["members"] == new["skill"]["members"]
            and start["agent"] == new["agent"] and (start != new) is a, "membership")
    for n, q in enumerate(rows, 1):
        require(q["baseline"] == (start if n <= 11 else new), "baseline")
        require(q["tools"] == (52 if a else 49) and q["baseline"]["agent"]["count"] == 23
                and q["baseline"]["skill"]["count"] == (57 if a else 21), "catalog sizes")
        updates = q["updates"]
        positions = [idx for idx in (10, 16, 22)
                     if a and n <= 11 and idx < q["messages"]]
        require([u["message"] for u in updates] == positions, "update positions")
        for i, update in enumerate(updates):
            require(update["catalog"] == new and update["sha256"] == rows[4]["updates"][0]["sha256"]
                    and update["bytes"] == 46831 and update["duplicate"] is (i > 0),
                    "update identity")
        repeats = max(0, len(updates) - 1)
        require(q["repeats"] == repeats and q["repeated_bytes"] == repeats * 46831
                and q["input_tokens"] - q["hypothetical_tokens"]
                == q["difference"] == 11618 * repeats, "repeated cost")
    expected = [36846, 73663, 36863, 38691] if a else [29002, 30939, 29012, 30808]
    require([rows[i]["input_tokens"] for i in (0, 10, 11, 21)] == expected, "endpoints")


def verify(data: dict) -> dict:
    """Refuse editorial credit for a controlled client run."""
    require(data["schema"] == 1 and [s["host"] for s in data["sessions"]] == ["A", "B"],
            "host coverage")
    aborted = data["exclusion"]
    require(aborted["closed"] and aborted["unchanged"] and aborted["accepted"] == 0,
            "startup exclusion")
    archive = json.loads(local.REFERENCE.read_bytes())["same_user_turns"]
    require(len(data["calibration"]) == 3, "calibration")
    for i, pin in enumerate(data["calibration"], 1):
        old = archive[str(i)]
        require(old["request_body_sha256"] == pin["request_sha256"]
                and all(old[k] == pin[k] for k in
                        ("input_tokens", "render_sha256", "token_vector_sha256")), "calibration")
    totals = dict(hosts=0, chats=0, initialization_exclusions=1, accepted=0, user_requests=0,
                  displayed=0, tool_returns=0, saved_patches=0, long_streams=0,
                  native_attempts=0, model_credits=0)
    for s in data["sessions"]:
        require(s["version"] == dict(server="1.151.0", provider="0.79.0",
                sha256="db32932e3c8215f7c7e1f07cd96e96a8cd27f1f64f1b9fa77b056798bee5b5e2"),
                "version")
        require(all(s[k] is True for k in ("closed", "temporary_removed", "kept",
                "remote_provider_warning", "local_harness")), "session evidence")
        require(s["comments"] == 15 and 75 <= s["stream_seconds"] < 120, "long stream")
        check_turns(s, totals)
        check_catalogs(s)
        totals["hosts"] += 1
        totals["saved_patches"] += 1
        totals["long_streams"] += 1
    require(totals == data["summary"], "summary")
    return totals


if __name__ == "__main__":
    print(json.dumps(verify(json.loads(REPORT.read_bytes())), indent=2))
