"""Verify that the latest submitted question and expected rules reached a local client."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from scripts.check_continue_span import read_regular
from scripts.grade_indic_v1 import strict_json


def delivered(body: dict, question: str, rules: list[str]) -> dict:
    """Use the last user message. An answer or a path in history cannot satisfy the check."""
    if not question.strip() or any(not rule.strip() for rule in rules):
        raise ValueError("Empty witness")
    if not isinstance(body, dict) or not isinstance(body.get("messages"), list):
        raise ValueError("Expected a text-only Chat Completions packet")
    messages = body["messages"]
    if not messages or any(not isinstance(m, dict) or m.get("role") not in
                           {"user", "assistant", "tool", "system"} or
                           not isinstance(m.get("content"), (str, type(None))) for m in messages):
        raise ValueError("Unsupported message")
    if messages[-1]["role"] != "user":
        raise ValueError("Use the opening packet of a user turn")
    last = (messages[-1]["content"] or "").strip()
    # A quoted previous question elsewhere in Copilot's prompt is insufficient.
    start, end = "<userRequest>", "</userRequest>"
    if start in last or end in last:
        if last.count(start) != 1 or last.count(end) != 1 or last.index(start) > last.index(end):
            raise ValueError("Ambiguous request tags")
        last = last.partition(start)[2].partition(end)[0].strip()
    system = [m.get("content") or "" for m in messages if m["role"] == "system"]
    return dict(question=last == question.strip(),
                in_system=[any(rule.strip() in m for m in system) for rule in rules])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("packet", type=Path)
    parser.add_argument("question", type=Path)
    parser.add_argument("rules", type=Path, nargs="*")
    args = parser.parse_args()

    def source(path):
        return read_regular(path).decode("utf-8-sig")

    try:
        result = delivered(strict_json(source(args.packet)), source(args.question),
                           [source(p) for p in args.rules])
    except (TypeError, ValueError, OSError):
        parser.error("Check text captures, question, rules and request boundaries")
    print(json.dumps(result))
    return 0 if result["question"] and all(result["in_system"]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
