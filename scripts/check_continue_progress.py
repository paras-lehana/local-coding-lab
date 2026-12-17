"""Flag exact repeated file reads and changed versions in a saved chat request.

Read one local JSON body. Print only positions and counts. No writes, network
requests, cancellation or intervention in a running editor.
"""
from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path

from scripts.check_continue_span import read_regular
from scripts.grade_indic_v1 import strict_json
from scripts.review_lantern_reads import followup_key


def inspect(messages: list[dict]) -> dict:
    """Locate repeated whole-file calls without counting repeated call IDs."""
    if not isinstance(messages, list) or not all(
        isinstance(row, dict) for row in messages
    ):
        raise ValueError("Expected a list of chat messages")
    calls = Counter(
        item.get("id") for row in messages if row.get("role") == "assistant"
        for item in (row.get("tool_calls") or []) if item.get("id")
    )
    returns = Counter(
        row.get("tool_call_id") for row in messages if row.get("role") == "tool"
    )
    previous = None
    observed = {}
    warnings = []
    revisions = []
    length = matched = 0
    index = 0
    while index < len(messages):
        pair = messages[index:index + 2]
        key = followup_key(pair)
        if key and calls[pair[1]["tool_call_id"]] == returns[pair[1]["tool_call_id"]] == 1:
            path, digest, error = key
            position = index + 2
            matched += 1
            if path in observed and observed[path] != (digest, error):
                revisions.append(position)
            observed[path] = (digest, error)
            length = length + 1 if key == previous else 1
            if length == 3:
                warnings.append({"at_message": position, "read_error": error})
            previous = key
            index += 2
        else:
            previous = None
            length = 0
            index += 1
    return {
        "matched_read_results": matched,
        "repeated_reads": warnings,
        "different_results_at": revisions,
        "user_messages": sum(m.get("role") == "user" for m in messages),
    }


def main() -> int:
    """Audit a single saved request. Suppress potentially sensitive content."""
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("request", type=Path)
    args = cli.parse_args()
    try:
        req = strict_json(read_regular(args.request).decode("utf8"))
        observations = inspect(req["messages"])
    except (OSError, KeyError, AttributeError, TypeError, ValueError):
        cli.error("Expected a readable chat-completion JSON request")
    print(json.dumps(observations))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
