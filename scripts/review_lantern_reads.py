"""Audit repeated reads in completed Lantern sessions without loading a model.

The optional --wire-dir mode reads a private, trusted lab recording and emits
counts only. The default checks the fixed public comparison and digest receipts.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import re
from pathlib import Path

from scripts import compare_lantern_live as live

MANIFEST = live.MANIFEST.with_name("lantern-live-comparison-v2.json")
RECEIPTS = live.REPORTS / "2026-12-18-lantern-read-repetition.json"
COHORT = RECEIPTS.with_name(RECEIPTS.stem + "-cohort.json")
ROSTER = {"Qwen3.5-0.8B": "M27", "Qwen3-0.6B": "M52", "Inkling-2-Mini": "M26",
          "LiquidAI/LFM3-1.7B": "M56", "LFM3-1.7B stock": "M56", "LFM3-1.7B QAD": "M56"}


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_key(call: dict) -> str | None:
    """Identify an exact read argument without normalizing distinct literal paths."""
    tool = call.get("name", call.get("tool"))
    path = call.get("filepath", call.get("path", call.get("file")))
    if tool != "read_file" or not isinstance(path, str) or not path:
        return None
    return path


def repeated_runs(keys: list) -> list[tuple[int, int]]:
    """Locate consecutive repeated observations. None interrupts a sequence."""
    cursor, found = 1, []
    for key, items in itertools.groupby(keys):
        count = sum(1 for _ in items)
        if key is not None and count >= 3:
            found.append((cursor, count))
        cursor += count
    return found


def calls_on_wire(wire: dict) -> list:
    return wire.get("tool_calls", wire.get("tools", wire.get("native_tools", [])))


def original_calls(record: dict) -> list[str | None]:
    """Restrict the cross-model screen to hash-matched, scored user-turn requests."""
    if len(record["requests"]) == 1:
        return [None]
    keys = []
    for req in record["requests"]:
        matches = [a for a in record["all_wire_attempts"]
                   if a.get("request_sha256") == req["request_sha256"]
                   and a.get("response_sha256") == req["response_sha256"]]
        live.require(len(matches) == 1, "Ambiguous scored request")
        calls = calls_on_wire(matches[0])
        keys.append(read_key(calls[0]) if len(calls) == 1 else None)
    return keys


def followup_key(messages: list) -> tuple[str, str, bool] | None:
    """Extract one immediately returned read, with a matched call ID and exact bytes."""
    if len(messages) < 2:
        return None
    assistant, result = messages[-2:]
    calls = assistant.get("tool_calls", [])
    if assistant.get("role") != "assistant" or result.get("role") != "tool" or len(calls) != 1:
        return None
    call = calls[0]
    if not call.get("id") or result.get("tool_call_id") != call["id"]:
        return None
    fn = call["function"]
    if fn["name"] != "read_file" or not isinstance(result.get("content"), str):
        return None
    args = live.strict_json(fn["arguments"])
    if not isinstance(args, dict) or set(args) != {"filepath"}:
        return None
    key = read_key({"name": fn["name"], "filepath": args["filepath"]})
    if not key:
        return None
    content = result["content"]
    return key, sha(content.encode("utf8")), content.startswith("read_file failed with the message:")


def response_call(raw: bytes) -> tuple[str, str]:
    """Reassemble the one read call emitted by this streaming endpoint."""
    lines = [line[5:].strip() for line in raw.splitlines() if line.startswith(b"data:")]
    live.require(lines and lines[-1] == b"[DONE]", "Missing final stream delimiter")
    identifiers, names, fragments, finishes = [], [], [], []
    for line in lines[:-1]:
        item = live.strict_json(line.decode("utf8"))
        for choice in item.get("choices", []):
            if choice.get("finish_reason"):
                finishes.append(choice["finish_reason"])
            for part in choice["delta"].get("tool_calls") or []:
                live.require(part["index"] == 0, "Unexpected additional operation")
                if part.get("id"):
                    identifiers.append(part["id"])
                fn = part["function"]
                if fn.get("name"):
                    names.append(fn["name"])
                fragments.append(fn.get("arguments", ""))
    live.require(finishes == ["tool_calls"] and len(identifiers) == 1 and names == ["read_file"],
                 "Expected a single terminal read")
    args = live.strict_json("".join(fragments))
    live.require(set(args) == {"filepath"}, "Unexpected read argument")
    return identifiers[0], args["filepath"]


def extract(directory: Path, record: dict) -> list[dict]:
    """Match every private request and response, including the rejected final retries."""
    attempts = record["all_wire_attempts"]
    live.require(len(list(directory.glob("request-*"))) == len(attempts), "Incomplete private recording")
    rows, ids, previous = [], set(), None
    original_user = None
    for n, event in enumerate(attempts, 1):
        scope = directory / f"request-{n:04d}"
        incoming = (scope / "request.body.bin").read_bytes()
        outgoing = (scope / "response.body.bin").read_bytes()
        live.require(n == event["number"] and sha(incoming) == event["request_sha256"]
                     and sha(outgoing) == event["response_sha256"], "Native recording changed")
        messages = live.strict_json(incoming.decode("utf8"))["messages"]
        live.require(sum(m["role"] == "user" for m in messages) == event["user_messages"],
                     "User message count changed")
        users = [m for m in messages if m["role"] == "user"]
        if n == 1:
            original_user = users
        if event["status"] == 200:
            live.require(len(users) == 1 and users == original_user, "Original question changed")
            current = response_call(outgoing)
            live.require(current[0] not in ids, "Repeated call ID")
            ids.add(current[0])
        else:
            live.require(event["status"] == 500 and not users, "Unexpected error state")
            current = None
        if n == 1 or attempts[n - 2]["status"] != 200:
            previous = current
            continue
        key = followup_key(messages)
        live.require(key is not None, "Expected a single completed read in the following request")
        path, content_sha, failure = key
        live.require((messages[-1]["tool_call_id"], path) == previous, "Different streamed call")
        previous = current
        live.require(attempts[n - 2]["tool_calls"] == [{"name": "read_file", "filepath": path}],
                     "Call differs from the archived model response")
        rows.append(dict(request=n - 1, next_request_sha256=event["request_sha256"],
                         returned_sha256=content_sha, explicit_error=failure))
    return rows


def measure(record: dict, returns: list[dict]) -> dict:
    """Check the five repeated-read recordings. Later requests measure exposure only."""
    wire = record["all_wire_attempts"]
    tokens = record["native_rendered_prompt_tokens"]
    n = len(tokens)
    live.require(len(returns) == n and len(wire) == n + 3, "Incomplete return chain")
    live.require(all(w["status"] == 500 and w["user_messages"] == 0 for w in wire[n:])
                 and len({w["request_sha256"] for w in wire[n:]}) == 1, "Unexpected retry pattern")
    keys = []
    for j, row in enumerate(returns):
        event = wire[j]
        live.require(event["status"] == 200 and event["user_messages"] == 1
                     and event["finish_reason"] == "tool_calls" and len(event["tool_calls"]) == 1,
                     "Expected a user-scoped read")
        key = read_key(event["tool_calls"][0])
        live.require(key is not None and row["request"] == j + 1
                     and row["next_request_sha256"] == wire[j + 1]["request_sha256"]
                     and bool(re.fullmatch("[a-f0-9]{64}", row["returned_sha256"]))
                     and type(row["explicit_error"]) is bool, "Return evidence does not match")
        keys.append((key, row["returned_sha256"], row["explicit_error"]))
    runs = repeated_runs(keys)
    live.require(len(runs) == 1 and sum(runs[0]) == n + 1, "Different repetition pattern")
    start, length = runs[0]
    # After observing the third result we could warn before sending the next request.
    alert = start + 2
    return dict(first=start, third=alert, repeats=length, path=keys[-1][0],
                explicit_error=keys[-1][2], later_calls=n - alert, userless_retries=len(wire) - n,
                later_wire_seconds=round(sum(x["wire_seconds"] for x in wire[alert:n]), 3),
                third_input_tokens=tokens[alert - 1], last_input_tokens=tokens[-1],
                original_scored=len(record["requests"]), total_reads=n)


def audit(data: dict) -> list[dict]:
    live.require(data["manifest_sha256"] == sha(MANIFEST.read_bytes()) and data["native_attempts"] == 0,
                 "Different comparison scope")
    trials = live.strict_json(MANIFEST.read_text(encoding="utf8"))["trials"]
    comparison = live.compare(MANIFEST)
    live.require(len(comparison) == 22 and comparison[:19] == live.compare(), "Original cohort changed")
    rows = []
    for trial, original in zip(trials, comparison):
        record = live.pinned(live.REPORTS, trial["evidence"])
        runs = repeated_runs(original_calls(record))
        if not runs:
            continue
        name = original["source"]
        result = measure(record, data["returns"][name])
        live.require(runs == [(result["first"], result["original_scored"] - result["first"] + 1)],
                     "Original user turns differ")
        rows.append(dict(source=name, slot=original["context"], arm=original["arm"],
                         condition=original["condition"], **result))
    live.require(len(rows) == 5 and {r["source"] for r in rows} == set(data["returns"]),
                 "Incomplete flagged cohort")
    return rows


def cohort() -> dict:
    """Keep each exact setup while joining the historical model-label variants."""
    flagged = audit(live.strict_json(RECEIPTS.read_text(encoding="utf8")))
    loops = {r["source"]: r for r in flagged}
    groups = {}
    for trial in live.compare(MANIFEST):
        key = ROSTER[trial["model"]]
        detail = loops.get(trial["source"])
        groups.setdefault(key, []).append({
            **trial, "identical_read_run": detail["repeats"] if detail else None,
            "later_wire_seconds": detail["later_wire_seconds"] if detail else None,
        })
    counts = ("linked", "route", "terminal", "changed", "passed")
    return {
        "schema": 1, "native_attempts": 0, "scope": "retrospective-continue-lantern",
        "manifest_sha256": sha(MANIFEST.read_bytes()), "receipts_sha256": sha(RECEIPTS.read_bytes()),
        "by_roster_id": {key: {"sessions": len(rows),
                               "counts": {k: sum(row[k] for row in rows) for k in counts},
                               "trials": rows}
                         for key, rows in sorted(groups.items())},
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--wire-dir", type=Path, help="Private directory of an archived Qwen3.5 session")
    parser.add_argument("--report", help="The corresponding report filename in the public digest set")
    args = parser.parse_args()
    data = live.strict_json(RECEIPTS.read_text(encoding="utf8"))
    rows = audit(data)
    live.require(live.strict_json(COHORT.read_text(encoding="utf8")) == cohort(), "Cohort changed")
    if args.wire_dir is not None or args.report:
        if not args.wire_dir or args.report not in data["returns"]:
            parser.error("Supply a private recording and its registered report")
        record = live.strict_json((live.REPORTS / args.report).read_text(encoding="utf8"))
        live.require(extract(args.wire_dir, record) == data["returns"][args.report], "Private digest mismatch")
        rows = [x for x in rows if x["source"] == args.report]
    print(json.dumps({"sessions_with_identical_reads": len(rows),
                      "confirmed_reads": sum(x["total_reads"] for x in rows),
                      "successful_requests_after_warning": sum(x["later_calls"] for x in rows),
                      "userless_retries": sum(x["userless_retries"] for x in rows)}, indent=2))


if __name__ == "__main__":
    main()
