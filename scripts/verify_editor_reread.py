"""Verify the current-rule answer from a recorded Continue conversation."""
import argparse
import json
from pathlib import Path

from prepare_canvas_navigator_trial import digest, write_receipt
from record_canvas_navigator_evidence import (
    matches_file_return, read_file_path, read_wire, text_parts, verify_wire,
)


def unique_fields(pairs):
    fields = dict(pairs)
    if len(fields) != len(pairs):
        raise ValueError("Duplicate response fields")
    return fields


def verify(wire, first, last, initial_request, packet, rule):
    """Grade the latest bound rule return and the exact completed answer."""
    if not 1 <= first <= last:
        raise ValueError("Expected an ordered range of captured follow-up requests")
    if digest(rule) != packet["fresh_rule_sha256"]:
        raise ValueError("The changed rule differs from its pinned bytes")
    baseline = json.loads(initial_request)
    initial, = [list(text_parts(row)) for row in baseline["messages"] if row["role"] == "user"]
    question = packet["fresh_rule_question"]
    marker = packet["earlier_chat_marker"]
    if not marker or not any(marker in text for text in initial) or marker in question:
        raise ValueError("The history marker must originate in the initial user message")
    rule_path = packet["rule"]
    expected_rule = rule.decode("utf-8")
    result = {}
    observed_returns = {}
    latest_reads = ()
    latest_read_request = None

    def followup(number, messages, returns, reads, text, calls, attachments):
        nonlocal latest_reads, latest_read_request
        users = [list(text_parts(row)) for row in messages if row["role"] == "user"]
        if (len(users) != 2 or users[0] != initial
                or any(marker in part for part in users[1])):
            raise ValueError("The follow-up does not preserve the original user message and marker boundary")
        rule_returns = [
            (call_id, matches_file_return(parts, path, expected_rule))
            for call_id, path, parts in returns if path == rule_path
        ]
        for call_id, matches in rule_returns:
            observed_returns.setdefault(call_id, set()).add(matches)
        issued = tuple(dict.fromkeys(
            call["id"] for call in calls if read_file_path(call["function"]) == rule_path
        ))
        if issued:
            latest_reads, latest_read_request = issued, number
        if number == last:
            result.update(visible=text, outstanding_calls=len(calls),
                          rule_returns=rule_returns)

    _, _, receipts, seconds = verify_wire(
        wire, first, last, baseline["model"], question,
        {rule_path: expected_rule}, trace=followup,
    )
    final = receipts[-1]
    fresh_return_present = rule_path in final["verified_model_read_paths"]
    rule_returns = result["rule_returns"]
    latest_call, latest_matches = rule_returns[-1] if rule_returns else (None, False)
    fresh_calls = {call_id for call_id, matches in rule_returns if matches}
    latest_reads_present = bool(latest_reads) and fresh_calls.issuperset(latest_reads)
    latest_matches = latest_matches and latest_call in latest_reads and latest_reads_present
    conflicting_latest_returns = any(
        observed_returns.get(call_id) == {False, True} for call_id in latest_reads
    )
    terminal = final["finish_reason"] == "stop" and not result["outstanding_calls"]
    try:
        visible = json.loads(result["visible"], object_pairs_hook=unique_fields)
    except ValueError:
        visible = None
    exact_answer = visible == {
        "current_rule_label": packet["current_rule_label"],
        "earlier_chat_marker": marker,
    }
    return {
        "initial_request_sha256": digest(initial_request),
        "fresh_rule_sha256": digest(rule),
        "followup_requests": receipts,
        "wall_seconds": seconds,
        "final_stop": terminal,
        "new_rule_tool_return_in_final_request": fresh_return_present,
        "latest_rule_read_request_number": latest_read_request,
        "all_latest_rule_reads_match_in_final_request": latest_reads_present,
        "latest_rule_tool_return_matches": latest_matches,
        "conflicting_latest_rule_tool_returns": conflicting_latest_returns,
        "exact_answer": exact_answer,
        "verified_reread_and_answer": (
            terminal and latest_matches and not conflicting_latest_returns
            and exact_answer
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--wire", required=True, type=Path)
    parser.add_argument("--first", required=True, type=int)
    parser.add_argument("--last", required=True, type=int)
    parser.add_argument("--initial-request", required=True, type=Path)
    parser.add_argument("--packet", required=True, type=Path)
    parser.add_argument("--fresh-rule", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    proof = verify(
        args.wire.resolve(), args.first, args.last,
        read_wire(args.initial_request.absolute()), json.loads(read_wire(args.packet.absolute())),
        read_wire(args.fresh_rule.absolute()),
    )
    write_receipt(args.output, proof)
    return 0 if proof["verified_reread_and_answer"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
