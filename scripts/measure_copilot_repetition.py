"""Count repeated Copilot skill and agent catalogs in a private JSON request.

Read-only. Print only aggregate counts. No HTTP, model loading or packet rewriting
on disk. Supply both pinned Qwen4 files for an optional prompt-size estimate.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
import json
from pathlib import Path
import re
from typing import Callable

from scripts import measure_qwen4_request as sizing

VERSION = re.compile(r"<customizationsUpdate>.*?</customizationsUpdate>", re.DOTALL)
CONTEXT = re.compile(r"\A<context>(.*?)</context>", re.DOTALL)
GROUPS = ("skill", "agent")


def tagged(text: str, tag: str) -> list[str]:
    """Match literal, unnested client tags. Decline incomplete or nested blocks."""
    start, end = f"<{tag}>", f"</{tag}>"
    blocks = re.findall(start + r".*?" + end, text, re.DOTALL)
    if text.count(start) != len(blocks) or text.count(end) != len(blocks):
        raise ValueError("Ambiguous client markup")
    return blocks


def catalog(text: str) -> dict:
    """Compare ordered and sorted hashes of entire records, including duplicates."""
    row = {}
    for kind in GROUPS:
        blocks = tagged(text, kind + "s")
        if len(blocks) > 1:
            raise ValueError("Multiple catalogs")
        entries = tagged(blocks[0], kind) if blocks else []
        hashes = [sizing.sha(entry.encode()) for entry in entries]
        row[kind] = {
            "count": len(hashes),
            "ordered": sizing.sha("".join(hashes).encode()),
            "members": sizing.sha("".join(sorted(hashes)).encode()),
        }
    return row


def inspect(packet: dict, counter: Callable | None = None) -> dict:
    """Measure byte-exact repeats after the first update. Preserve every change."""
    if not isinstance(packet, dict) or not isinstance(packet.get("messages"), list):
        raise ValueError("Expected Chat Completions messages")
    messages = packet["messages"]
    if not messages or not all(isinstance(m, dict) for m in messages):
        raise ValueError("Invalid messages")
    if messages[0].get("role") != "system" or not isinstance(messages[0].get("content"), str):
        raise ValueError("Missing initial system text")
    baseline = catalog(messages[0]["content"])
    copy = deepcopy(packet)
    last = None
    updates = []
    for index, msg in enumerate(messages[1:], 1):
        if msg.get("role") == "system":
            raise ValueError("Multiple system messages")
        if msg.get("role") != "user":
            continue
        text = msg.get("content")
        if not isinstance(text, str):
            raise ValueError("Expected text messages")
        context = CONTEXT.match(text)
        if not context:
            continue
        inner = context.group(1)
        blocks = tagged(inner, "customizationsUpdate")
        if not blocks:
            continue
        if len(blocks) != 1:
            raise ValueError("Multiple updates in one message")
        block = blocks[0]
        current = catalog(block)
        if not any(group["count"] for group in current.values()):
            raise ValueError("Unrecognized update")
        duplicate = block == last
        updates.append(dict(message=index, sha256=sizing.sha(block.encode()),
                            bytes=len(block.encode()), catalog=current, duplicate=duplicate))
        # Only in a private copy for counterfactual measurement. Never touch the user request.
        if duplicate:
            match = VERSION.search(inner)
            start, end = match.span()
            offset = context.start(1)
            copy["messages"][index]["content"] = text[:offset + start] + text[offset + end:]
        last = block
    result = dict(baseline=baseline, updates=updates,
                  repeats=sum(u["duplicate"] for u in updates),
                  repeated_bytes=sum(u["bytes"] for u in updates if u["duplicate"]))
    if counter is not None:
        before = len(counter(packet)[1])
        after = len(counter(copy)[1])
        result.update(input_tokens=before, hypothetical_tokens=after, difference=before - after)
    return result


def main() -> int:
    """Restrict output to sizes and counts, even for a private project."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("request", type=Path)
    parser.add_argument("--template", type=Path)
    parser.add_argument("--tokenizer", type=Path)
    args = parser.parse_args()
    if bool(args.template) != bool(args.tokenizer):
        parser.error("Supply both pinned files or neither")
    try:
        packet = sizing.strict_json(sizing.read_regular(args.request).decode("utf-8"))
        counter = sizing.build_counter(args.template, args.tokenizer) if args.template else None
        row = inspect(packet, counter)
    except (OSError, ValueError, TypeError, KeyError, AttributeError, ImportError):
        parser.error("Check the text-only capture, client tags and pinned Qwen4 files")
    data = {key: row["baseline"][key]["count"] for key in GROUPS}
    data["updates"] = len(row["updates"])
    data.update({k: v for k, v in row.items() if type(v) is int})
    print(json.dumps(data))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
