"""Compare four fresh, private VS Code tool-picker captures. Print counts only."""
from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path

from scripts import measure_copilot_repetition as catalogs
from scripts import measure_qwen4_request as sizing


def compare(packets: list[dict]) -> dict:
    """Check read/edit, all, read/edit again, and read alone with a common greeting."""
    if len(packets) != 4:
        raise ValueError("Expected four bodies")
    groups, functions, schemas, systems = [], [], [], []
    for body in packets:
        messages = sizing.normalize(body)
        if [m["role"] for m in messages] != ["system", "user", "user"]:
            raise ValueError("Use fresh chats")
        if "hi" not in messages[-1]["content"].splitlines():
            raise ValueError("Expected the same greeting")
        if catalogs.inspect(body)["updates"]:
            raise ValueError("Unexpected catalog update")
        tools = body["tools"]
        names = {x["function"]["name"] for x in tools if x["type"] == "function"}
        if "read_file" not in names or len(names) != len(tools):
            raise ValueError("Ambiguous tool selection")
        functions.append(names)
        schemas.append(tools)
        text = messages[0]["content"]
        systems.append(text.splitlines())
        groups.append({})
        for topic in catalogs.GROUPS:
            blocks = catalogs.tagged(text, topic + "s")
            groups[-1][topic] = Counter(catalogs.tagged(blocks[0], topic) if blocks else [])
    initial, wide, again, read = functions
    if not (read < initial < wide and initial == again and schemas[0] == schemas[2]):
        raise ValueError("Tool selection did not reverse")
    if initial - read != {"replace_string_in_file", "insert_edit_into_file"}:
        raise ValueError("Unexpected editing tools")
    if not groups[0] == groups[2]:
        raise ValueError("Catalog membership did not return")
    if len(systems[0]) != len(systems[2]):
        raise ValueError("System lengths changed")
    return {
        "tool_counts": [len(f) for f in functions],
        "changed_system_lines_on_return": sum(a != b for a, b in zip(systems[0], systems[2])),
        "same_user_messages_on_return": packets[0]["messages"][1:] == packets[2]["messages"][1:],
        "same_output_and_model": len({(p["model"], p["max_completion_tokens"])
                                       for p in packets}) == 1,
        **{topic: {
            "counts": [catalog[topic].total() for catalog in groups],
            "shared_with_first": [(catalog[topic] & groups[0][topic]).total()
                                  for catalog in groups],
        } for topic in catalogs.GROUPS},
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("requests", nargs=4, type=Path, metavar="BODY")
    args = parser.parse_args()
    try:
        result = compare([sizing.strict_json(sizing.read_regular(p).decode("utf-8"))
                          for p in args.requests])
    except (TypeError, ValueError, AttributeError, KeyError, OSError):
        parser.error("Check the four text-only captures, order and tool selections")
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
