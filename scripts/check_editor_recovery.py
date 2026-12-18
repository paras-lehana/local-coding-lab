"""Audit a private post-read chat request without printing project text."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from scripts.check_continue_span import read_regular
from scripts.grade_indic_v1 import strict_json


def body(value: str) -> str:
    """Allow one omitted terminal newline without normalizing source code."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Expected nonempty text")
    return value[:-2] if value.endswith("\r\n") else value.removesuffix("\n")


def audit(packet: dict, target: str, saved: str, discarded: str,
          rules: list[str]) -> dict:
    """Count full bodies, keeping earlier tool and user text separate."""
    target = target.replace("\\", "/")
    if not target or any(s in ("", ".", "..") for s in target.split("/")):
        raise ValueError("Supply a project-relative file")
    current, old = body(saved), body(discarded)
    if old in current or current in old:
        raise ValueError("Use distinct, non-overlapping snapshots")
    if not isinstance(packet, dict):
        raise ValueError("Expected one request")
    msgs = packet.get("messages")
    roles = ("system", "user", "assistant", "tool")
    if not isinstance(msgs, list) or len(msgs) < 3 or any(
            not isinstance(m, dict) or m.get("role") not in roles
            or not isinstance(m.get("content"), (str, type(None)))
            for m in msgs):
        raise ValueError("Expected text messages")
    action, final = msgs[-2:]
    if action["role"] != "assistant" or final["role"] != "tool":
        raise ValueError("Use the request immediately after a file read")
    calls = action.get("tool_calls")
    if not isinstance(calls, list) or len(calls) != 1:
        raise ValueError("Expected one call")
    call = calls[0]
    if (not isinstance(call, dict) or not isinstance(call.get("id"), str)
            or not call["id"] or call["id"] != final.get("tool_call_id")):
        raise ValueError("Call and return must match")
    fn = call.get("function")
    if not isinstance(fn, dict) or fn.get("name") != "read_file":
        raise ValueError("Expected read_file")
    args = strict_json(fn.get("arguments", ""))
    if not isinstance(args, dict) or sum(
            k in args for k in ("filePath", "filepath")) != 1:
        raise ValueError("Ambiguous path")
    path = args.get("filePath", args.get("filepath"))
    if not isinstance(path, str) or ".." in path.replace("\\", "/").split("/"):
        raise ValueError("Invalid path")
    path = path.replace("\\", "/")
    if path != target and not path.endswith("/" + target):
        raise ValueError("Unexpected target")
    stale = {r: sum((m.get("content") or "").count(old) for m in msgs[:-1]
                    if m["role"] == r) for r in roles}
    attached = [sum((m.get("content") or "").count(body(rule))
                    for m in msgs[:-1]) for rule in rules]
    matches = body(final.get("content")) == current
    return dict(latest_matches=matches, earlier_discarded=stale,
                instruction_copies=attached,
                clean=matches and not any(stale.values()) and all(attached))


def main() -> int:
    """Consume explicit local inputs only and emit counts or a generic error."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("packet", type=Path)
    parser.add_argument("target")
    parser.add_argument("saved", type=Path)
    parser.add_argument("discarded", type=Path)
    parser.add_argument("rules", type=Path, nargs="*")
    args = parser.parse_args()

    def text(path: Path) -> str:
        """Read a UTF-8 snapshot without newline conversion."""
        return read_regular(path).decode("utf-8-sig")

    try:
        result = audit(strict_json(text(args.packet)), args.target,
                       text(args.saved), text(args.discarded),
                       [text(p) for p in args.rules])
    except (ValueError, TypeError, OSError, RecursionError):
        parser.error("Check packet, target, snapshots and requested rules")
    print(json.dumps(result))
    return 0 if result["clean"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
