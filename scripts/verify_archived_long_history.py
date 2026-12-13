"""Regrade archived two-turn history across engines without inference."""

import argparse
import hashlib
import json
import re
from pathlib import Path, PureWindowsPath

LEDGER = "docs/archive-ledger.md"
RUNTIME = "docs/runtime.md"
CAMPAIGNS = ("2026-10-15-campaign", "2026-10-16-expansion")
STRATA_CAMPAIGN = "2026-10-18-strata"
STRATA_RUNS = {
    "flash-history": "flash-server-full-experts32-config.json",
    "flash-large-history": "flash-server-full-experts128-config.json",
    "llama-history": "llama-control/runs/server-20261018-012506/launch.json",
    "q36-nograph-history": "q36-nograph-server-config.json",
}
WINDOW_SECONDS = 1200
PATH_PATTERN = re.compile(r"(?:[\w.-]+/)+[\w.-]+|AGENTS\.md")


def digest(data: bytes) -> str:
    """Return the SHA-256 of an original artifact or decoded content."""
    return hashlib.sha256(data).hexdigest()


def load(path: Path) -> dict | list:
    """Decode archived JSON independently of the collection runner."""
    return json.loads(path.read_bytes())


def require(condition: bool, message: str) -> None:
    """Fail closed on a conflicting receipt."""
    if not condition:
        raise ValueError(message)


def stream_receipt(path: Path, turn: dict) -> dict:
    """Rebuild visible text, reasoning, calls and usage from the SSE events."""
    content, reasoning, calls, visible = [], [], {}, []
    usage = timings = finish = None
    last_event = None
    fingerprints = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        event = row.get("event", {})
        last_event = row["seconds"]
        if event.get("system_fingerprint"):
            fingerprints.add(event["system_fingerprint"])
        usage = event.get("usage") or usage
        timings = event.get("timings") or timings
        for choice in event.get("choices", []):
            finish = choice.get("finish_reason") or finish
            delta = choice.get("delta", {})
            if delta.get("content"):
                content.append(delta["content"])
                visible.append(last_event)
            thought = delta.get("reasoning_content", delta.get("reasoning"))
            if thought:
                reasoning.append(thought)
            for fragment in delta.get("tool_calls", []):
                call = calls.setdefault(fragment["index"], {
                    "id": "", "type": "function",
                    "function": {"name": "", "arguments": ""},
                })
                if fragment.get("id"):
                    call["id"] = fragment["id"]
                for key in ("name", "arguments"):
                    call["function"][key] += fragment.get("function", {}).get(
                        key, ""
                    )
    require(
        ("".join(content), "".join(reasoning), finish, usage, timings,
         [calls[index] for index in sorted(calls)],
         visible[0] if visible else None)
        == tuple(turn[key] for key in (
            "content", "reasoning_content", "finish_reason", "usage", "timings",
            "tool_calls", "first_final_seconds",
        )),
        f"Parsed stream differs from archived turn in {path}",
    )
    return {
        "finish": finish,
        "prompt_tokens": usage["prompt_tokens"],
        "cached_tokens": timings["cache_n"],
        "fresh_tokens": timings["prompt_n"],
        "completion_tokens": usage["completion_tokens"],
        "prefill_seconds": timings["prompt_ms"] / 1000,
        "decode_tokens_per_second": timings["predicted_per_second"],
        "first_visible_seconds_from_start": visible[0] if visible else None,
        "last_event_seconds_from_start": last_event,
        "runtime_fingerprints": sorted(fingerprints),
    }


def expected_read(case: dict, phase: int, path: str) -> dict:
    """Resolve the exact frozen source version in effect for this phase."""
    if path in case["phases"][phase].get("unavailable", []):
        return {"error": (
            "Temporarily unavailable; use the earlier delivered version."
        )}
    sources = dict(case["sources"])
    for step in case["phases"][:phase + 1]:
        sources.update(step.get("updates", {}))
    if path not in sources:
        return {"error": "Path unavailable in the frozen fixture"}
    lines = sources[path].splitlines()
    return {"path": path, "content": "\n".join(
        f"{index}: {line}" for index, line in enumerate(lines, 1)
    )}


def replay_requests(directory: Path, case: dict, turns: list) -> tuple:
    """Verify exact conversation continuity and file bytes in each request."""
    requests = sorted(directory.glob("request-*.json"))
    streams = sorted(directory.glob("stream-*.jsonl"))
    require(len(requests) == len(streams), f"Capture gap in {directory}")
    reads = iter(load(directory / "tools.json"))
    expected_messages = []
    trace, receipts, finals = [], [], {}
    last_phase = None
    for index, turn in enumerate(turns):
        request, stream = requests[index], streams[index]
        phase = turn["phase"]
        messages = load(request)["messages"]
        if index == 0:
            require(messages[0]["role"] == "system", f"No system in {request}")
            expected_messages.append(messages[0])
        if phase != last_phase:
            expected_messages.append({
                "role": "user", "content": case["phases"][phase]["question"]
            })
            last_phase = phase
        receipt = stream_receipt(stream, turn)
        ledger_ids = {read["id"] for read in trace if (
            read["path"] == LEDGER and read["success"]
        )}
        require(messages == expected_messages, f"History differs in {request}")
        receipt.update({
            "phase": phase,
            "request_sha256": digest(request.read_bytes()),
            "stream_sha256": digest(stream.read_bytes()),
            "full_prior_ledger_in_request": any(
                message.get("tool_call_id") in ledger_ids
                for message in messages if message["role"] == "tool"
            ),
        })
        receipts.append(receipt)
        message = {"role": "assistant", "content": turn["content"]}
        if turn["reasoning_content"]:
            message["reasoning_content"] = turn["reasoning_content"]
        if turn["tool_calls"]:
            message["tool_calls"] = turn["tool_calls"]
        expected_messages.append(message)
        if (turn["finish_reason"] == "stop" and not turn["tool_calls"]
                and turn["content"].strip()):
            finals[phase] = turn["content"]
        for call in turn["tool_calls"]:
            item = next(reads)
            path = json.loads(call["function"]["arguments"])["path"]
            response = expected_read(case, phase, path)
            require(
                item == {"phase": phase, "call": call, "response": response},
                f"Read receipt differs for {path} at {request}",
            )
            trace.append({
                "id": call["id"], "phase": phase, "path": path,
                "success": "content" in response,
                "content_sha256": digest(response["content"].encode())
                if "content" in response else None,
                "error": response.get("error"),
            })
            wire = json.dumps(response)
            expected_messages.append({
                "role": "tool", "tool_call_id": call["id"], "content": wire
            })
    require(next(reads, None) is None, f"Unexpected tools in {directory}")
    incomplete = []
    for request, stream in zip(requests[len(turns):], streams[len(turns):]):
        require(load(request)["messages"] == expected_messages,
                f"Incomplete request differs at {request}")
        incomplete.append({
            "request_sha256": digest(request.read_bytes()),
            "stream_sha256": digest(stream.read_bytes()),
            "stream_bytes": stream.stat().st_size,
        })
    return trace, receipts, finals, incomplete


def grade(directory: Path, case: dict, finals: dict, trace: list) -> dict:
    """Score the original count, six typed facts and truthful current reads."""
    result = {}
    for phase, final in finals.items():
        answer = directory / f"answer-{phase:02d}.txt"
        require(answer.read_text(encoding="utf-8") == final,
                f"Final answer differs from its stream at {answer}")
        result[f"answer_{phase}_sha256"] = digest(answer.read_bytes())
    ready = re.fullmatch(r"READY\s*(\d+)", finals[0].strip())
    reported = ready or re.fullmatch(r"(\d+)", finals[0].strip())
    reported = reported or re.search(r"\b(\d+) records\b", finals[0])
    count = int(reported[1]) if reported else None
    start = finals[1].find("{")
    values, end = json.JSONDecoder().raw_decode(finals[1][start:])
    fresh_paths = {
        read["path"] for read in trace if read["phase"] == 1 and read["success"]
    }
    cited_paths = set(PATH_PATTERN.findall(finals[1][start + end:]))
    record_count = sum(line.startswith("Record ")
                       for line in case["sources"][LEDGER].splitlines())
    return result | {
        "reported_count": count,
        "count_correct": count == record_count,
        "ready_format": ready is not None,
        "facts": {
            key: key in values and type(values[key]) is type(expected)
            and values[key] == expected
            for key, expected in case["checks"].items()
        },
        "exact_json_keys": values.keys() == case["checks"].keys(),
        "read_inventory_matches": cited_paths == fresh_paths,
        "fresh_runtime_read": RUNTIME in fresh_paths,
        "fresh_paths": sorted(fresh_paths),
        "listed_paths": sorted(cited_paths),
    }


def load_profile(directory: Path) -> tuple:
    """Identify the exact archived launch and settings behind these requests."""
    if directory.parent.name == STRATA_CAMPAIGN:
        path = directory.parent / STRATA_RUNS[directory.name]
        config = load(path)
        profile = dict(config.get("profile", {}))
        if not profile:
            profile = {
                "model": config["model_name"],
                "args": [
                    PureWindowsPath(arg).name
                    if PureWindowsPath(arg).drive else arg
                    for arg in config["args"]
                ],
                "reasoning_effort": config.get("reasoning_effort"),
            }
        association = directory / "collection-profile.json"
        if association.is_file():
            require(load(association)["server_config_sha256"]
                    == digest(path.read_bytes()), f"Wrong server for {directory}")
        profile.setdefault("runtime_variant", config.get("runtime_variant"))
        return path.stem, profile, path
    path = directory.parent / "trial.json"
    trial = load(path)
    return trial["profile"], trial["profile_snapshot"], path


def audit_run(directory: Path, root: Path, case: dict) -> dict:
    """Gather a reproducible profile, artifact receipts and outcome."""
    manifest = load(directory / "manifest.json")
    expected = digest(json.dumps(case, sort_keys=True).encode())
    require(manifest["case_sha256"] == expected,
            f"Frozen case hash differs for {directory}")
    name, profile, launch = load_profile(directory)
    result = load(directory / "result.json")
    turns = load(directory / "turns.json")
    trace, receipts, finals, incomplete = replay_requests(directory, case, turns)
    complete = result["status"] == "completed"
    if complete:
        require(set(finals) == {0, 1} and not incomplete,
                f"Incomplete phase in completed {directory}")
    elif 0 in finals:
        partial_answer = directory / "answer-00.txt"
        require(partial_answer.read_text(encoding="utf-8") == finals[0],
                f"Initial answer differs from its stream at {partial_answer}")
    resource = directory.parent / "resource-summary.json"
    resources = load(resource) if resource.is_file() else {}
    usage = {key: resources[key] for key in (
        "dedicated_vram_gib", "peak_rss_gib", "peak_working_set_gib",
        "minimum_free_ram_gib", "minimum_free_vram_mib",
    ) if key in resources}
    followup = next((row for row in receipts if row["phase"] == 1), None)
    phase_one = next((row for row in receipts
                      if row["phase"] == 0 and row["finish"] == "stop"), None)
    wall = result.get("wall_seconds")
    wall_source = "result.json"
    if wall is None:
        wall = receipts[-1]["last_event_seconds_from_start"]
        wall_source = "last native SSE event since workflow start"
    return {
        "archive": directory.relative_to(root).as_posix(),
        "record_count": sum(line.startswith("Record ")
                            for line in case["sources"][LEDGER].splitlines()),
        "case_sha256": expected,
        "ledger_sha256": digest(case["sources"][LEDGER].encode()),
        "launch_receipt_sha256": digest(launch.read_bytes()),
        "status": result["status"],
        "wall_seconds": wall,
        "wall_time_source": wall_source,
        "inside_1200_seconds": complete and wall <= WINDOW_SECONDS,
        "profile": name,
        "model": profile["model"],
        "runtime_variant": profile.get("runtime_variant"),
        "profile_reasoning_effort": profile.get("reasoning_effort"),
        "launch_args": profile["args"],
        "sampling": {key: manifest[key] for key in (
            "seed", "temperature", "max_tokens", "reasoning_budget",
            "deadline_seconds",
        )},
        "resources_for_entire_native_profile": usage,
        "max_completed_prompt_tokens": max(
            row["prompt_tokens"] for row in receipts
        ),
        "followup_actual_prompt_tokens": followup["prompt_tokens"]
        if followup else None,
        "followup_cached_tokens": followup["cached_tokens"] if followup else None,
        "followup_prefill_seconds": followup["prefill_seconds"]
        if followup else None,
        "followup_first_visible_seconds_after_prior_phase": (
            receipts[-1]["first_visible_seconds_from_start"]
            - phase_one["last_event_seconds_from_start"]
        ) if complete else None,
        "turns": receipts,
        "read_trace": trace,
        "unfinished_requests": incomplete,
        "partial_ready_answer": finals.get(0) if not complete else None,
        "grade": grade(directory, case, finals, trace) if complete else None,
    }


def main() -> None:
    """Regrade the frozen ledger cases in three archived campaigns."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive_root", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    rows = []
    for campaign in CAMPAIGNS:
        campaign_root = args.archive_root / campaign
        require(campaign_root.is_dir(), f"Missing campaign {campaign_root}")
        for manifest in sorted(campaign_root.glob("*/context*/manifest.json")):
            directory = manifest.parent
            case_path = directory / "case.json"
            if not case_path.is_file():
                continue
            case = load(case_path)
            if LEDGER in case.get("sources", {}):
                rows.append(audit_run(directory, args.archive_root, case))
    require(bool(rows), "No frozen ledger receipts")
    strata = args.archive_root / STRATA_CAMPAIGN
    engine_rows = [audit_run(strata / name, args.archive_root,
                            load(strata / name / "case.json"))
                   for name in STRATA_RUNS]
    report = {
        "scope": "October 15–18 Windows archived two-turn long-history cases",
        "archive_roots": list(CAMPAIGNS),
        "comparison_window_seconds": WINDOW_SECONDS,
        "fresh_native_requests": 0,
        "rows": rows,
        "engine_comparison_root": STRATA_CAMPAIGN,
        "engine_comparison_rows": engine_rows,
    }
    with args.output.open("x", encoding="utf-8", newline="\n") as output:
        output.write(json.dumps(report, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
