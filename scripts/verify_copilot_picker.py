"""Verify the two live tool-picker workflows and the separate template replay."""
from __future__ import annotations

from collections import Counter
import re

from scripts import verify_editor_slot_budget as budget
from scripts import verify_remote_copilot as remote
from scripts.continue_linked_rules import CODE, PRIMARY, ROOT, require, sha
from scripts.editor_slot_budget import fit

TRACE = ROOT / "reports/2026-12-18-copilot-tool-picker.json"
COUNTS = TRACE.with_name(TRACE.stem + "-counts.json")
SAVED = {**remote.flow.snapshot("changed", True), CODE: remote.local.sources("single02", True)[CODE]}
WORK = [h + str(i) for h in "AB" for i in range(1, 23)]
READ = [h + str(i) for h in "AB" for i in range(26, 30)]
PICK = ["editFiles", "readFile"]


def verify_session(session, control, previous, totals):
    """Keep client functionality, model output and offline projections separate."""
    a = session["host"] == "A"
    for key in ("version", "permission", "controller", "host"):
        require(session[key] == previous[key], "client identity")
    require(all(session[k] is True for k in ("closed", "temporary_removed", "kept",
            "remote_provider_warning", "local_harness")), "lifecycle")
    require(session["comments"] == 15 and 75 <= session["stream_seconds"] < 120, "stream")
    require(session["selections"] == {"picker": PICK, "narrow-again": PICK,
            "read-only": ["readFile"]}, "choices")
    rows = session["requests"]
    require(len(rows) == 29, "length")
    remote.check_turns(dict(session, requests=rows[:22]), totals)
    for key in ("hosts", "saved_patches", "long_streams"):
        totals[key] += 1
    current, settled = rows[0]["baseline"], rows[11]["baseline"]
    require(current["skill"]["members"] == settled["skill"]["members"]
            and (current != settled) is a, "ordering")
    counts = [57] * 4 if a else [56, 21, 56, 56]
    require(control == dict(tool_counts=[4, 52, 4, 2] if a else [5, 49, 5, 3],
            changed_system_lines_on_return=1, same_user_messages_on_return=True,
            same_output_and_model=True, skill=dict(counts=counts, shared_with_first=counts),
            agent=dict(counts=[0, 23, 0, 0], shared_with_first=[0] * 4)), "membership")
    require(len(session["control_seconds"]) == 4 and all(
        0 < seconds < 120 for seconds in session["control_seconds"]), "timings")
    basic = ["read_file", "session_store_sql"] + ([] if a else ["task_complete"])
    edit = ["insert_edit_into_file", "read_file", "replace_string_in_file", *basic[1:]]
    for n, q in enumerate(rows, 1):
        require(q["n"] == n and q["origin"] == "remote", "route")
        require(re.fullmatch("[0-9a-f]{64}", q["declarations_sha256"]), "declarations")
        if n == 24:
            require(q["tools"] == control["tool_counts"][1] and
                    q["baseline"]["agent"]["count"] == 23 and
                    q["baseline"]["skill"]["count"] == counts[1], "all tools")
        else:
            funcs = basic if n >= 26 else edit
            require(q["functions"] == funcs and q["tools"] == len(funcs), "functions")
            require(q["declarations_sha256"] == rows[25 if n >= 26 else 0]["declarations_sha256"],
                    "declarations changed")
            require(q["baseline"] == (current if n < 12 else settled) and
                    q["baseline"]["skill"]["count"] == counts[0] and
                    q["baseline"]["agent"]["count"] == 0, "catalog")
        expected = [i for i in (10, 16, 22) if a and n <= 11 and i < q["messages"]]
        require([u["message"] for u in q["updates"]] == expected, "updates")
        for i, u in enumerate(q["updates"]):
            require(u["bytes"] == 42186 and u["catalog"] == settled and
                    u["sha256"] == rows[4]["updates"][0]["sha256"] and
                    u["duplicate"] is (i > 0), "update identity")
        repeats = max(0, len(expected) - 1)
        require(q["repeats"] == repeats and q["repeated_bytes"] == 42186 * repeats
                and q["input_tokens"] - q["hypothetical_tokens"] == q["difference"]
                == 10513 * repeats, "cost")
        if n < 23:
            continue
        totals["accepted"] += 1
        require(q["messages"] == 3 + 2 * max(0, n - 26), "fresh history")
        require((q["context"], q["input_limit"], q["output_budget"]) ==
                (131072, 98304, 16384), "budget")
        require(q["input_margin"] == 98304 - q["input_tokens"] >= 0
                and q["remaining"] == 114688 - q["input_tokens"]
                and q["schema_delta"] == q["input_tokens"] - q["without_tools"], "arithmetic")
        if n <= 26:
            totals["chats"] += 1
            require(q["initial_files"] == remote.local.RULES, "rules")
        require(q.get("user_request", False) is (n <= 27) and ("received" in q) is (n > 27),
                "attribution")
        if n <= 27:
            totals["user_requests"] += 1
        else:
            key = PRIMARY if n == 28 else CODE
            remote.local.validate_read(q, "read_file", key, SAVED[key])
            totals["tool_returns"] += 1
        require(q.get("displayed", False) is (n <= 26 or n == 29), "reply")
        if q.get("displayed"):
            totals["displayed"] += 1
            require(re.fullmatch("[0-9a-f]{64}", q["view_sha256"]), "view")


def expected_files(n):
    if n <= 22:
        return budget.expected_files(n)
    return max(0, n - 27)


def delivery(model, reference, requests):
    counts = model["counts"]
    if not counts:
        require(reference["status"] == "missing template", "missing")
        return "missing template"
    require(counts.keys() == requests.keys(), "packet coverage")
    rejected = omitted = False
    for key, q in requests.items():
        row = counts[key]
        if row is None:
            rejected = True
            continue
        original, first, *checks = row
        require(all(type(x) is int and x > 0 for x in (original, first)), "token total")
        if not q["repeats"]:
            require(original == first, "no repeat")
        expect = [3, expected_files(q["n"]), q["tools"], q["tools"]]
        require(all(type(n) is int and 0 <= n <= maximum for n, maximum
                    in zip(checks, expect, strict=True)), "markers")
        omitted |= checks != expect
        if model["checkpoint"] == "Qwen/Qwen4-35B-A3B":
            require(row[:2] == [q["input_tokens"], q["hypothetical_tokens"]], "Qwen4 count")
    if rejected:
        return "render rejection"
    if omitted:
        return "incomplete delivery"
    if reference["profile"].get("original_vocab_sha256"):
        return "isolated vocabulary"
    return "intact"


def verify(trace, results, prior):
    """Derive each row, including failures and unknown slots, from the public evidence."""
    require(results["reference_sha256"] == sha(budget.ARTIFACT.read_bytes()) and
            results["trace_sha256"] == sha(TRACE.read_bytes()), "input identity")
    require(results["schema"] == trace["schema"] == 1, "schema")
    require(results["equivalent"] == [q["label"] for q in prior["extra_profiles"]], "controls")
    previous = budget.read(remote.REPORT)
    require(trace["calibration"] == previous["calibration"], "calibration")
    totals = Counter(native_attempts=0, model_credits=0)
    requests = {}
    for session, control, old in zip(trace["sessions"], results["controls"],
                                     previous["sessions"], strict=True):
        verify_session(session, control, old, totals)
        requests.update({session["host"] + str(q["n"]): q for q in session["requests"]})
    require(len(requests) == 58 and dict(totals) == trace["summary"], "totals")
    rows = []
    for model, ref in zip(results["models"], prior["models"], strict=True):
        require(model["checkpoint"] == ref["checkpoint"], "model identity")
        state = delivery(model, ref, requests)
        slot = ref["reference"]["slot"]
        values = ["—"] * 6
        if state == "intact" and slot:
            raw, adjusted = [[model["counts"][k][arm] for k in WORK] for arm in (0, 1)]
            reads = [model["counts"][k][0] for k in READ]
            values = [f"{max(raw):,}", f"{max(adjusted):,}"] + [
                str(fit(counts, slot, reply)["pass"]) for counts, reply in (
                    (raw, 16384), (adjusted, 16384), (raw, 1024), (reads, 16384))]
        rows.append([f"[{ref['checkpoint'].split('/')[-1]}](../{ref['report']})", state,
                     f"{slot:,}" if slot else "—", *values])
    require(len(rows) == 58, "model coverage")
    return rows


def table(rows):
    headings = ["| Checkpoint | Delivery | Slot | Peak | First only | Live /44 | First /44 | 1K /44 | Read /8 |",
                "|---|---|---:|---:|---:|---:|---:|---:|---:|"]
    return "\n".join(headings + ["| " + " | ".join(row) + " |" for row in rows])


if __name__ == "__main__":
    report = budget.read(COUNTS)
    measured = budget.read(TRACE)
    data = budget.read(budget.ARTIFACT)
    budget.check(data)
    summary = verify(measured, report, data)
    require(table(summary) in TRACE.with_suffix(".md").read_text("utf8"), "table")
    print("Verified both tool reversals, 58 requests, 24 tool results and 58 model rows.")
