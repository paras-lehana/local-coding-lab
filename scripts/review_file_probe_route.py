"""Verify the file-probe read order from exact archived requests and SSE."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts import run_file_probe_candidate as probe


ROOT, *ROUTERS, RUNTIME, HOST, OVERRIDES = probe.ALLOWED
POLICIES = (RUNTIME, HOST, OVERRIDES)
ALLOWED = set(probe.ALLOWED)
REQUEST_NAME = re.compile(r"request-(\d{2})\.json")


def file_sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_call(call: dict) -> tuple[str, str, str] | None:
    """Return a raw, matchable signature and the one allowed literal path."""
    function = call.get("function", {})
    identifier, arguments = call.get("id"), function.get("arguments")
    if not isinstance(identifier, str) or not identifier or not isinstance(arguments, str):
        return None
    if function.get("name") != "read_file":
        return None
    try:
        parsed = json.loads(arguments)
    except ValueError:
        return None
    if not isinstance(parsed, dict) or set(parsed) != {"path"}:
        return None
    path = parsed["path"]
    if isinstance(path, str) and path in ALLOWED:
        return identifier, arguments, path
    return None


def stream_turn(path: Path) -> dict:
    """Reassemble call fragments while keeping partial turns separate."""
    calls = {}
    result = {"observed": False, "finish": None, "visible": False, "calls": [],
              "tool_fragments": 0, "stream_sha256": None}
    if not path.is_file():
        return result
    raw = path.read_bytes()
    result["stream_sha256"] = hashlib.sha256(raw).hexdigest()
    error = False
    for line in raw.splitlines():
        try:
            row = json.loads(line)
        except (ValueError, UnicodeError):
            # A stopped collector can leave a truncated last line.
            error = True
            break
        event = row.get("event", {})
        if "error" in event:
            error = True
            break
        choices = event.get("choices") or []
        result["observed"] |= bool(choices or event.get("usage"))
        for choice in choices:
            delta = choice.get("delta", {})
            text = delta.get("content")
            result["visible"] |= isinstance(text, str) and bool(text.strip())
            if choice.get("finish_reason"):
                result["finish"] = choice["finish_reason"]
            for fragment in delta.get("tool_calls", []):
                record = calls.setdefault(
                    fragment["index"],
                    {"id": "", "function": {"name": "", "arguments": ""}},
                )
                if fragment.get("id"):
                    record["id"] = fragment["id"]
                for key in record["function"]:
                    record["function"][key] += fragment.get("function", {}).get(key, "")
    result["tool_fragments"] = len(calls)
    if error:
        result["finish"] = None
    if result["finish"] == "tool_calls":
        result["calls"] = [read_call(calls[index]) for index in sorted(calls)]
    return result


def exact_returns(messages: list, issued: set, expected: dict) -> set[str]:
    """Require an earlier emitted call and its exact fixture response on wire."""
    active = {}
    delivered = set()
    for message in messages:
        if message["role"] == "assistant":
            active = {}
            for tool in message.get("tool_calls") or []:
                signature = read_call(tool)
                identifier = tool.get("id")
                if isinstance(identifier, str):
                    active[identifier] = signature if identifier not in active else None
        if message["role"] != "tool":
            continue
        identifier = message.get("tool_call_id")
        signature = active.pop(identifier, None) if isinstance(identifier, str) else None
        if signature is None or signature not in issued:
            continue
        try:
            body = json.loads(message.get("content"))
        except (TypeError, ValueError):
            continue
        if body == expected[signature[2]]:
            delivered.add(signature[2])
    return delivered


def review(run: Path) -> dict:
    """Audit route, observed file delivery, and terminal delivery separately."""
    sources = probe.lab.read_json(run / "sources.json")
    fingerprints = probe.lab.read_json(probe.FIXTURE / "fingerprints.json")
    fixtures = {name: (probe.FIXTURE / name).read_text(encoding="utf-8") for name in probe.ALLOWED}
    if any(file_sha(probe.FIXTURE / name) != fingerprints["files"][name] for name in fixtures):
        raise ValueError("The public source fixture has changed")
    if sources != fixtures:
        raise ValueError("The archived file map differs from the frozen six-source fixture")
    expected = {name: json.loads(probe.benchmark.read_fixture(name, sources)) for name in fixtures}
    requests = sorted(path for path in run.iterdir() if REQUEST_NAME.fullmatch(path.name))
    if not requests or [int(path.stem[-2:]) for path in requests] != list(range(len(requests))):
        raise ValueError("Expected a contiguous file-probe request sequence starting at turn zero")
    opening_text = json.dumps(probe.lab.read_json(requests[0]), ensure_ascii=False)
    visible_paths = [name for name in probe.ALLOWED if name in opening_text]
    issued, first, observed, terminal = set(), {}, set(), set()
    first_batch = None
    rows = []
    for index, path in enumerate(requests):
        payload = probe.lab.read_json(path)
        stream = stream_turn(run / f"stream-{index:02d}.jsonl")
        carried = exact_returns(payload["messages"], issued, expected)
        if stream["observed"]:
            observed.update(carried)
        if stream["finish"]:
            terminal.update(carried)
        valid = [call for call in stream["calls"] if call is not None]
        if stream["calls"] and first_batch is None:
            first_batch = [call[2] if call else None for call in stream["calls"]]
        for call in valid:
            first.setdefault(call[2], (index, carried))
        issued.update(valid)
        rows.append({"turn": index, "request_sha256": file_sha(path),
                     "stream_sha256": stream["stream_sha256"],
                     "exact_supported_source_paths_in_request": sorted(carried),
                     "terminal_read_paths_requested": [call[2] for call in valid],
                     "observed_response": stream["observed"], "finish": stream["finish"],
                     "visible_text": stream["visible"], "tool_fragments": stream["tool_fragments"]})

    prerequisites = {name: {ROOT} for name in ROUTERS}
    prerequisites.update({name: {ROOT, *ROUTERS} for name in POLICIES})
    early_calls = {
        name: sorted(prerequisites[name] - evidence)
        for name, (_, evidence) in first.items()
        if name in prerequisites and prerequisites[name] - evidence
    }
    all_requested = set(first) == ALLOWED
    ordered = all_requested and first_batch == [ROOT] and not early_calls
    last = rows[-1]
    final = last["finish"] == "stop" and last["visible_text"] and not last["tool_fragments"]
    return {
        "opening_named_paths": visible_paths,
        "first_terminal_tool_batch": first_batch,
        "first_read_turn": {name: turn for name, (turn, _) in first.items()},
        "missing_prerequisites_at_first_read": early_calls,
        "all_six_paths_requested": all_requested,
        "ordered_root_then_routers_then_policy": ordered,
        "root_only_ordered_route": ordered and visible_paths == [ROOT],
        "source_paths_acknowledged_by_server": sorted(observed),
        "source_paths_carried_into_terminal_turn": sorted(terminal),
        "terminal_visible_final": final,
        "turns": rows,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = review(args.run)
    with args.output.open("x", encoding="utf-8", newline="\n") as output:
        json.dump(result, output, indent=2)
        output.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
