"""Collect both sync-planner phases from a separately owned loopback server."""

import argparse
import json
import math
from pathlib import Path
import subprocess
import sys
from threading import Event
import time

from benchmark import stream_turn, validate_endpoint
from lab import digest, read_json
from scripts import stage_sync_planner_fixture as fixture
from scripts.file_probe_read_evidence import valid_call_id
from scripts.grade_indic_v1 import strict_json
from scripts.run_coding_candidate import require_reserve
from scripts.run_indic_candidate import guard_python
from trial import request_json


SYSTEM = "Use one file operation at a time. Report only actual source deliveries and saves."
MAX_TURNS = 32
MAX_FILE_BYTES = 32 * 1024
MODULE = "scripts.collect_sync_planner_candidate"
TOOLS = [
    {"type": "function", "function": {
        "name": "read_file",
        "description": "Read up to 16 source lines from the synthetic workspace.",
        "parameters": {"type": "object", "additionalProperties": False,
                       "properties": {"path": {"type": "string"}, "start_line": {
                           "type": "integer", "minimum": 1}},
                       "required": ["path", "start_line"]}}},
    {"type": "function", "function": {
        "name": "save_file",
        "description": "Save one complete editable fixture file.",
        "parameters": {"type": "object", "additionalProperties": False,
                       "properties": {"path": {"type": "string"},
                                      "text": {"type": "string"}},
                       "required": ["path", "text"]}}},
]


def encoded(value: object) -> bytes:
    """Produce the exact UTF-8 representation written to evidence and wire."""
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"),
                      allow_nan=False).encode("utf-8")


def write(path: Path, data: bytes) -> str:
    """Save new evidence without replacing an earlier trial's file."""
    with path.open("xb") as stream:
        stream.write(data)
    return fixture.digest(data)


def save_file(workspace: Path, path: str, text: str) -> dict:
    """Save only bounded source bytes inside the synthetic workspace."""
    if path not in fixture.EDITABLE_FILES or not isinstance(text, str):
        raise ValueError("Expected an editable fixture path and source text")
    raw = text.encode("utf-8")
    if len(raw) > MAX_FILE_BYTES or "\0" in text:
        raise ValueError("Source exceeds the fixture byte limit or contains NUL")
    target = fixture.regular_workspace_path(workspace, path)
    before = target.read_bytes() if target.exists() else None
    if before != raw:
        fixture.replace_file(target, raw)
    return {"path": path, "status": "saved", "changed": before != raw,
            "before_sha256": None if before is None else fixture.digest(before),
            "after_sha256": fixture.digest(raw)}


def execute_tool(workspace: Path, function: dict) -> dict:
    """Resolve one tool call against fixed names and fields."""
    try:
        arguments = strict_json(function["arguments"])
        path = arguments["path"]
        if not isinstance(path, str):
            raise ValueError("Expected a literal path")
        if function["name"] == "read_file" and arguments.keys() == {"path", "start_line"}:
            return fixture.read_range(workspace, path, arguments["start_line"])
        if function["name"] == "save_file" and arguments.keys() == {"path", "text"}:
            return save_file(workspace, path, arguments["text"])
    except (KeyError, TypeError, ValueError) as error:
        return {"status": "rejected", "error": str(error)}
    return {"status": "rejected", "error": "Unknown tool or arguments"}


def remaining(end: float) -> float:
    """Keep preflight, tool turns and final output inside a single phase limit."""
    seconds = end - time.monotonic()
    if seconds <= 0:
        raise TimeoutError("Phase deadline exceeded")
    return seconds


def count_input(endpoint: str, payload: dict, end: float) -> dict:
    """Verify exact tool strings and count the engine's rendered prompt."""
    response = request_json(endpoint, "/apply-template", payload,
                            timeout=min(30, remaining(end)))
    rendered = response.get("prompt")
    if not isinstance(rendered, str) or not rendered:
        raise ValueError("The engine did not return a rendered prompt")
    end_of_previous = 0
    for message in payload["messages"]:
        if message["role"] != "tool":
            continue
        text = message["content"]
        position = rendered.find(text, end_of_previous)
        if position < 0:
            raise ValueError("The engine template did not preserve the tool payload")
        end_of_previous = position + len(text)
    tokens = request_json(endpoint, "/tokenize", {"content": rendered,
                          "add_special": True, "parse_special": True},
                          timeout=min(30, remaining(end))).get("tokens")
    if not isinstance(tokens, list) or any(type(t) is not int or t < 0 for t in tokens):
        raise ValueError("The native tokenizer returned invalid IDs")
    return {"input_tokens": len(tokens), "render_sha256": fixture.digest(
            rendered.encode("utf-8")), "token_vector_sha256": fixture.digest(encoded(tokens))}


def snapshot(workspace: Path, output: Path) -> dict:
    """Retain the exact source of each phase for separate isolated grading."""
    archived = {}
    for name in sorted(fixture.EDITABLE_FILES):
        source = fixture.regular_workspace_path(workspace, name)
        if source.is_file():
            archived[name] = write(output / source.name, source.read_bytes())
    return archived


def phase_worker(run: Path, phase: int) -> int:
    """Run the phase under a parent's hard deadline without executing edits."""
    settings = read_json(run / "manifest.json")
    if digest(fixture.MANIFEST) != settings["fixture_sha256"]:
        raise ValueError("Frozen fixture changed since staging")
    endpoint = validate_endpoint(settings["endpoint"])
    output = run / f"phase-{phase}"
    output.mkdir()
    started = time.monotonic()
    end = started + settings["deadline_seconds"]
    workspace = run / "workspace"
    messages = [{"role": "system", "content": SYSTEM}]
    if phase == 2:
        messages = previous_history(run, workspace)
    messages.append({"role": "user", "content": fixture.prompt(phase)})
    seen_ids = {call["id"] for message in messages for call in message.get("tool_calls", [])}
    delivered, pending, saves, turns = [], [], [], []
    last = "turn-limit"
    history_sha = None
    for index in range(MAX_TURNS):
        prefix = output / f"turn-{index:02d}"
        opening_read = phase == 1 and index == 0 and settings.get("read_only_opening", False)
        tools = TOOLS[:1] if opening_read else TOOLS
        payload = settings["request_settings"] | {"messages": messages, "tools": tools}
        request = prefix.with_suffix(".request.json")
        raw = encoded(payload)
        request_sha = write(request, raw)
        measured = count_input(endpoint, payload, end)
        write(prefix.with_suffix(".input.json"), encoded(measured))
        try:
            require_reserve(measured["input_tokens"], payload["max_tokens"],
                            settings["slot_tokens"])
        except ValueError:
            last = "rendered-context-limit"
            break
        stream = prefix.with_suffix(".stream.jsonl")
        result = stream_turn(endpoint, raw, stream, started,
                             timeout=remaining(end), require_done=True)
        remaining(end)
        result_sha = write(prefix.with_suffix(".result.json"), encoded(result))
        usage = result["usage"] or {}
        reported_input = usage.get("prompt_tokens")
        if type(reported_input) is not int or reported_input != measured["input_tokens"]:
            last = "native-token-count-mismatch"
            break
        turns.append({"request_sha256": request_sha, "stream_sha256": digest(stream),
                      "result_sha256": result_sha, **measured})
        for receipt in pending:
            delivered.append(receipt | {"request_sha256": request_sha,
                                       "stream_sha256": turns[-1]["stream_sha256"]})
        pending = []
        reason, calls = result["finish_reason"], result["tool_calls"]
        if reason not in ("stop", "tool_calls"):
            last = reason or "missing-finish-reason"
            break
        message = {"role": "assistant", "content": result["content"]}
        if result["reasoning_content"]:
            message["reasoning_content"] = result["reasoning_content"]
        if not calls:
            last = "complete" if reason == "stop" and result["content"].strip() else "empty"
            if last == "complete":
                messages.append(message)
                write(output / "answer.txt", result["content"].encode("utf-8"))
                history_sha = write(output / "history.json", encoded(messages))
            break
        if len(calls) != 1 or not valid_call_id(calls[0]["id"]) or calls[0]["id"] in seen_ids:
            last = "ambiguous-tool-call"
            break
        call = calls[0]
        if opening_read and call["function"]["name"] != "read_file":
            last = "unoffered-opening-tool"
            break
        identifier = call["id"]
        seen_ids.add(identifier)
        messages.append(message | {"tool_calls": calls})
        response = execute_tool(workspace, call["function"])
        receipt = {"call": call, "response": response}
        messages.append({"role": "tool", "tool_call_id": identifier,
                         "content": encoded(response).decode("utf-8")})
        write(prefix.with_suffix(".tool.json"), encoded(receipt))
        if response["status"] == "saved":
            saves.append(receipt)
        if response["status"] in {"read", "missing", "range-unavailable"}:
            pending.append(receipt)
    record = {"phase": phase, "status": last, "turns": turns,
              "delivered_reads": delivered, "workspace_saves": saves,
              "history_sha256": history_sha,
              "archived_files_sha256": snapshot(workspace, output),
              "executed_tests": [], "wall_seconds": time.monotonic() - started}
    write(output / "collection.json", encoded(record))
    return 0 if last == "complete" else 2


def previous_history(run: Path, workspace: Path) -> list[dict]:
    """Require the archived first reply and exact working code after advance."""
    previous = run / "phase-1"
    record = read_json(previous / "collection.json")
    history = previous / "history.json"
    if (record["status"] != "complete"
            or digest(history) != record["history_sha256"]):
        raise ValueError("Phase-one conversational evidence changed")
    for name in fixture.EDITABLE_FILES:
        path = fixture.regular_workspace_path(workspace, name)
        expected = record["archived_files_sha256"].get(name)
        if (digest(path) if path.is_file() else None) != expected:
            raise ValueError("Phase-one saved source changed during transition")
    return read_json(history)


def wait_for_phase(process: subprocess.Popen, end: float, stop: Event | None) -> int | None:
    """Return the worker exit code, or None if the owning server cancelled the run."""
    while stop is None or not stop.is_set():
        seconds = max(0, end - time.monotonic())
        try:
            return process.wait(timeout=seconds if stop is None else min(seconds, 0.2))
        except subprocess.TimeoutExpired:
            if time.monotonic() >= end:
                raise
    return None


def run(args: argparse.Namespace, *, stop: Event | None = None, read_only_opening: bool = False) -> int:
    """Require one actual slot, stage fresh inputs, and supervise both phases."""
    endpoint = validate_endpoint(args.endpoint)
    total_deadline = args.total_deadline
    if (not 0 < args.deadline <= (21600 if args.extended else 1200)
            or not 0 < args.max_tokens < args.slot_tokens
            or (total_deadline is not None and (not math.isfinite(total_deadline) or total_deadline <= 0))
            or (args.reasoning_budget is not None and not 0 <= args.reasoning_budget <= args.max_tokens)):
        raise ValueError("Invalid collection limit, slot size, or reasoning/output cap")
    end = time.monotonic() + total_deadline if total_deadline is not None else math.inf
    if stop is not None and stop.is_set():
        return 2
    props = request_json(endpoint, "/props", timeout=min(10, remaining(end)))
    models = request_json(endpoint, "/v1/models", timeout=min(10, remaining(end)))
    slot = props.get("default_generation_settings", {}).get("n_ctx")
    if (type(slot) is not int or slot != args.slot_tokens
            or props.get("total_slots") != 1
            or args.model not in {item.get("id") for item in models.get("data", [])}):
        raise ValueError("Expected one actual slot and the selected model alias")
    output = args.output.resolve()
    output.mkdir(parents=True)
    write(output / "props.json", encoded(props))
    stage = fixture.stage(output / "workspace")
    settings = {"model": args.model, "parallel_tool_calls": False,
                "tool_choice": "auto", "stream": True,
                "stream_options": {"include_usage": True},
                "max_tokens": args.max_tokens, "temperature": 0, "seed": 73}
    if args.effort is not None:
        settings["chat_template_kwargs"] = {"enable_thinking": args.effort != "off",
                                           "reasoning_effort": args.effort}
    if args.reasoning_budget is not None:
        settings["reasoning_budget_tokens"] = args.reasoning_budget
    manifest = {"fixture": fixture.fixture_manifest()["fixture_id"],
                "fixture_sha256": digest(fixture.MANIFEST), "stage": stage,
                "endpoint": endpoint, "deadline_seconds": args.deadline,
                "extended_diagnostic": args.extended, "slot_tokens": slot,
                "request_settings": settings}
    if total_deadline is not None:
        manifest["total_deadline_seconds"] = total_deadline
    if read_only_opening:
        manifest["read_only_opening"] = True
    write(output / "manifest.json", encoded(manifest))
    phases = []
    executable = str(guard_python()) if sys.platform == "win32" else sys.executable
    for phase in (1, 2):
        cancelled = stop is not None and stop.is_set()
        if cancelled or time.monotonic() >= end:
            status = "cancelled" if cancelled else "total-deadline"
            phases.append({"phase": phase, "exit_code": None, "status": status,
                           "wall_seconds": 0, "collection_sha256": None})
            write(output / f"phase-{phase}.postflight.json", encoded(phases[-1]))
            break
        if phase == 2:
            write(output / "advance.json", encoded(fixture.advance(output / "workspace")))
        command = [executable, "-B", "-m", MODULE, "--worker", str(phase), str(output)]
        started = time.monotonic()
        with (output / f"phase-{phase}.worker.log").open("xb") as log:
            process = subprocess.Popen(command, stdout=log, stderr=log,
                                       creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
            phase_end = time.monotonic() + args.deadline
            try:
                code = wait_for_phase(process, min(phase_end, end), stop)
                status = "cancelled" if code is None else "worker-exited"
            except subprocess.TimeoutExpired:
                code = None
                status = "total-deadline" if end < phase_end else "deadline"
            finally:
                if process.poll() is None:
                    process.kill()
                    process.wait(timeout=5)
        collection = output / f"phase-{phase}/collection.json"
        phases.append({"phase": phase, "exit_code": code, "status": status,
                       "wall_seconds": time.monotonic() - started,
                       "collection_sha256": digest(collection) if collection.is_file() else None})
        write(output / f"phase-{phase}.postflight.json", encoded(phases[-1]))
        if code != 0:
            break
    complete = len(phases) == 2 and phases[-1]["exit_code"] == 0
    write(output / "result.json", encoded({"complete": complete, "phases": phases, "scored": False}))
    return 0 if complete else 2


def main() -> int:
    """Expose a controlled standalone capture and the supervised phase worker."""
    if len(sys.argv) == 4 and sys.argv[1] == "--worker" and sys.argv[2] in {"1", "2"}:
        return phase_worker(Path(sys.argv[3]), int(sys.argv[2]))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--endpoint", required=True)
    parser.add_argument("--model", required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--slot-tokens", type=int, default=16384)
    parser.add_argument("--max-tokens", type=int, default=2048)
    parser.add_argument("--effort", choices=("off", "low", "high", "xhigh"))
    parser.add_argument("--reasoning-budget", type=int)
    parser.add_argument("--deadline", type=float, default=1200)
    parser.add_argument("--total-deadline", type=float,
                        help="Optional wall-time budget in seconds across readiness and both phases")
    parser.add_argument("--extended", action="store_true")
    parser.add_argument("--read-only-opening", action="store_true",
                        help="Expose only the read tool on the first request of phase one")
    args = parser.parse_args()
    return run(args, read_only_opening=args.read_only_opening)


if __name__ == "__main__":
    raise SystemExit(main())
