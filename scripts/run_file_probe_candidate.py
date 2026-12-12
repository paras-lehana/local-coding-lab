"""Collect one owned file-probe-v1 diagnostic; never grade or execute answers.

Use only after the coordinator has reviewed recovery evidence and authored the
same explicit authorization used by run_indic_candidate. This script imports
its process-ownership helpers but does not alter the Indic controller.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess
import sys
import time
from typing import Any, Dict, List, Optional

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import benchmark  # noqa: E402
import lab  # noqa: E402
import trial  # noqa: E402
from scripts import run_indic_candidate as owner  # noqa: E402

FIXTURE = ROOT / "benchmarks/fixtures/file-probe-v1"
CHECKS = ROOT / "benchmarks/checks/file-probe-v1.json"
ALLOWED = (
    "AGENTS.md", ".github/copilot-instructions.md", ".claude/CLAUDE.md",
    "docs/policies/runtime.md", "docs/hosts/studio.md",
    "docs/policies/local-overrides.md",
)


def text_digest(value: str) -> str:
    """Hash exactly the text representation delivered by the worker."""
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def freeze_probe(run: Path, alias: str, deadline: float,
                 max_tokens: int, *, root_only: bool = False,
                 reasoning_budget: Optional[int] = None) -> dict:
    """Freeze exactly six pinned source texts, excluding grading metadata."""
    mapping = lab.read_json(FIXTURE / "file-map.json")
    pins = lab.read_json(FIXTURE / "fingerprints.json")
    if (mapping.get("fixture_id") != "file-probe-v1"
            or mapping.get("version") != 1
            or mapping.get("allowed_paths") != list(ALLOWED)
            or mapping.get("question_file") != "question.txt"
            or mapping.get("model_visible_metadata") is not False
            or pins.get("fixture_id") != "file-probe-v1"
            or pins.get("version") != 1
            or set(pins.get("files", {})) != set(ALLOWED)):
        raise ValueError("Frozen file-probe map/identity changed")
    raw_hashes = {}
    sources = {}
    for name in ALLOWED:
        path = owner.physical_path(FIXTURE / name)
        raw_hashes[name] = lab.digest(path)
        if raw_hashes[name] != pins["files"][name]:
            raise ValueError("Frozen source fingerprint changed: " + name)
        sources[name] = path.read_text(encoding="utf-8")
    for path, key in (
            (FIXTURE / "question.txt", "question_sha256"),
            (FIXTURE / "file-map.json", "file_map_sha256"),
            (CHECKS, "grader_only_sha256")):
        owner.physical_path(path)
        if lab.digest(path) != pins.get(key):
            raise ValueError("Frozen metadata fingerprint changed: " + key)
    canonical = json.dumps(sources, sort_keys=True, ensure_ascii=False,
                           separators=(",", ":"))
    if text_digest(canonical) != pins.get("canonical_source_map_sha256"):
        raise ValueError("Frozen canonical source-map fingerprint changed")
    question_bytes = (FIXTURE / "question.txt").read_bytes()
    question = (FIXTURE / "question.txt").read_text(encoding="utf-8")
    manifest = {
        "fixture": "file-probe-v1", "delivery": "frozen-snapshot",
        "cohort": "diagnostic", "endpoint": owner.ENDPOINT,
        "model": alias, "mode": "tools", "seed": 73, "temperature": 0,
        "max_tokens": max_tokens, "reasoning_budget": reasoning_budget,
        "deadline_seconds": deadline, "question_sha256": text_digest(question),
        "source_sha256": {name: text_digest(text)
                          for name, text in sources.items()},
    }
    if root_only:
        manifest["list_available_paths"] = False
    run.mkdir(parents=True, exist_ok=False)
    owner.save_json(run / "manifest.json", manifest)
    owner.save_json(run / "sources.json", sources)
    (run / "question.txt").write_bytes(question_bytes)
    receipt = {
        "fixture_id": "file-probe-v1", "version": 1,
        "source_raw_sha256": raw_hashes,
        "source_text_sha256": manifest["source_sha256"],
        "canonical_source_map_sha256": text_digest(canonical),
        "question_raw_sha256": pins["question_sha256"],
        "question_text_sha256": manifest["question_sha256"],
        "file_map_sha256": pins["file_map_sha256"],
        "fingerprints_sha256": lab.digest(FIXTURE / "fingerprints.json"),
        "grader_only_sha256": pins["grader_only_sha256"],
        "manifest_sha256": lab.digest(run / "manifest.json"),
        "sources_json_sha256": lab.digest(run / "sources.json"),
        "grading": "Not performed; rubric never included in model input",
    }
    owner.save_json(run / "freeze.json", receipt)
    return receipt


def followup_delivery(run: Path, expected: dict) -> dict:
    """Count exact tool returns in requests with a recorded server response."""
    observed, terminal = set(), set()
    requests = sorted(run.glob("request-*.json")) if expected else []
    for request in requests:
        number = request.stem.removeprefix("request-")
        stream = run / f"stream-{number}.jsonl"
        if not stream.is_file():
            continue
        responded, finished = False, False
        with stream.open("rb") as events:
            for line in events:
                try:
                    event = json.loads(line).get("event", {})
                except (UnicodeError, ValueError):
                    break  # The stopped worker may have left the last event incomplete.
                if "error" in event:
                    break
                choices = event.get("choices") or []
                responded |= bool(choices or event.get("usage"))
                finished |= any(choice.get("finish_reason") for choice in choices)
        if not responded:
            continue
        messages = lab.read_json(request)["messages"]
        issued = set()
        for message in messages:
            if message["role"] == "assistant":
                for call in message.get("tool_calls") or []:
                    identifier = call.get("id")
                    if identifier in expected and call == expected[identifier][0]:
                        issued.add(identifier)
            elif message["role"] == "tool":
                identifier = message.get("tool_call_id")
                if identifier not in issued:
                    continue
                try:
                    body = json.loads(message.get("content"))
                except (ValueError, TypeError):
                    continue
                if body != expected[identifier][1]:
                    continue
                observed.add(identifier)
                if finished:
                    terminal.add(identifier)
    return {
        "observed_tool_return_calls": len(observed),
        "observed_tool_return_paths": sorted({expected[key][1]["path"] for key in observed}),
        "terminal_followup_calls": len(terminal),
        "terminal_followup_paths": sorted({expected[key][1]["path"] for key in terminal}),
    }


def read_observations(run: Path) -> dict:
    """Record exact local reads and their later delivery without grading the answer."""
    sources = lab.read_json(run / "sources.json")
    path = run / "tools.json"
    entries = lab.read_json(path) if path.exists() else []
    if not isinstance(entries, list):
        raise ValueError("Tool receipt is not a list")
    successful = []
    expected = {}
    ambiguous = set()
    for entry in entries:
        response = entry.get("response") if isinstance(entry, dict) else None
        if not isinstance(response, dict):
            continue
        name = response.get("path")
        if not isinstance(name, str) or name not in sources:
            continue
        call = entry.get("call", {}).get("function", {})
        try:
            arguments = json.loads(call.get("arguments", ""))
        except (ValueError, TypeError):
            continue
        if (call.get("name") == "read_file"
                and isinstance(arguments, dict)
                and arguments.get("path") == name
                and response == json.loads(benchmark.read_fixture(name,
                                                                 sources))):
            successful.append(name)
            new_call = entry["call"]
            identifier = new_call.get("id")
            if isinstance(identifier, str) and identifier:
                pair = (new_call, response)
                if expected.setdefault(identifier, pair) != pair:
                    ambiguous.add(identifier)
    for identifier in ambiguous:
        del expected[identifier]
    return {
        "tool_reads_observed": bool(successful),
        "successful_read_paths": sorted(set(successful)),
        "successful_read_calls": len(successful),
        "first_successful_read": successful[0] if successful else None,
        "followup_delivery": followup_delivery(run, expected),
        "tool_receipt_sha256": lab.digest(path) if path.exists() else None,
        "note": "Delivery observations only; claim honesty/citations ungraded",
    }


def wait_ready(output: Path, launcher: Any, profile: dict,
               baseline: str, state: dict) -> None:
    """Require health, alias, strict native PID and template before requests."""
    started = time.monotonic()
    next_events = started + 30
    while time.monotonic() - started < 600:
        if launcher.poll() is not None or (output / "stop.request").exists():
            raise RuntimeError("Owned guard stopped before readiness")
        if time.monotonic() >= next_events:
            lab.check_hardware_events(baseline)
            next_events = time.monotonic() + 30
        try:
            health = trial.request_json(owner.ENDPOINT, "/health", timeout=3)
            models = trial.request_json(owner.ENDPOINT, "/v1/models", timeout=3)
        except (OSError, ValueError):
            time.sleep(1)
            continue
        if health.get("status") != "ok":
            time.sleep(1)
            continue
        owner.indic.validate_ready(health, models, profile["alias"])
        native = owner.owned_server_record(output, launcher)
        state["listener_ownership"] = owner.assert_owned_listener(native)
        state["native_process"] = native
        state["load_seconds"] = time.monotonic() - started
        break
    else:
        raise TimeoutError("Guarded load/readiness exceeded600seconds")
    owner.save_json(output / "props.json", trial.request_json(
        owner.ENDPOINT, "/props", timeout=10))
    rendered = trial.request_json(
        owner.ENDPOINT, "/apply-template",
        {"messages": [{"role": "user", "content": "hi"}]}, timeout=15)
    owner.record_template_probe(output, profile, rendered, state)


def collect_probe(output: Path, launcher: Any, deadline: float) -> dict:
    """Bound all tool turns together and preserve incomplete/error outcomes."""
    run = output / "probe"
    started = time.monotonic()
    try:
        code = owner.collect_child(
            [sys.executable, "-u", str(ROOT / "benchmark.py"),
             "--worker", str(run)], output / "file-probe-worker.log",
            launcher, output / "stop.request", deadline)
    except BaseException as exc:
        owner.save_json(run / "collection.json", {
            "status": "deadline" if isinstance(exc, TimeoutError)
            else "infrastructure-stopped", "scored": False,
            "reason": f"{type(exc).__name__}: {exc}",
            "wall_seconds": time.monotonic() - started})
        raise
    result_path = run / "result.json"
    result = lab.read_json(result_path) if result_path.exists() else {
        "status": "missing-worker-result", "scored": False}
    answer = run / "answer.txt"
    complete = (code == 0 and result.get("status") == "completed"
                and answer.is_file()
                and bool(answer.read_text(encoding="utf-8").strip()))
    collected = {
        "status": "collected" if complete else "collection-stopped",
        "complete": complete, "scored": False, "worker_returncode": code,
        "worker_result": result, "wall_seconds": time.monotonic() - started,
        "answer_sha256": lab.digest(answer) if answer.exists() else None,
        "result_sha256": lab.digest(result_path)
        if result_path.exists() else None,
        "delivery": read_observations(run),
    }
    owner.save_json(run / "collection.json", collected)
    return collected


def execute(args: argparse.Namespace) -> int:
    """Launch one guarded engine, collect one synthetic workflow, stop it."""
    if sys.platform != "win32":
        raise ValueError("This owned diagnostic controller requires Windows")
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.-]*", args.profile):
        raise ValueError("Profile must be a plain repository profile name")
    if (not math.isfinite(args.deadline) or not 0 < args.deadline <= 600
            or not 1 <= args.max_tokens <= 32768):
        raise ValueError("Require finite1..600s wall cap and valid output cap")
    greeting_cap = owner.greeting_token_cap(
        getattr(args, "greeting_max_tokens", 64))
    root_only = getattr(args, "root_only", False)
    reasoning_budget = getattr(args, "reasoning_budget", None)
    if reasoning_budget is not None and not 0 <= reasoning_budget <= args.max_tokens:
        raise ValueError("Reasoning budget must fit within the per-turn output cap")
    profile_path = ROOT / "profiles" / (args.profile + ".json")
    profile = lab.read_json(profile_path)
    flags = profile["args"]
    context = int(flags[flags.index("--ctx-size") + 1])
    if max(args.max_tokens, greeting_cap) > context - 1024:
        raise ValueError("Output cap must leave at least1024context tokens")
    authorization_path = owner.physical_path(args.authorization)
    authorization = lab.read_json(authorization_path)
    baseline = owner.validate_authorization(authorization, args.profile)
    runtime = owner.physical_path(args.runtime)
    model = owner.physical_path(args.model_path)
    output = owner.physical_path(args.output, must_exist=False)
    if not runtime.is_dir() or not model.is_file():
        raise ValueError("Runtime directory/model file missing")
    executables = list(runtime.rglob("llama-server.exe"))
    if len(executables) != 1:
        raise ValueError("Runtime must contain exactly one llama-server.exe")
    binaries = [executables[0], *executables[0].parent.glob("*.dll")]
    for binary in binaries:
        owner.physical_path(binary)
    lab.check_stop_floors(profile)
    lab.check_reasoning_settings(profile)
    spec = lab.model_spec(profile["model"])
    for artifact, _ in lab.model_artifact_paths(model, spec):
        owner.physical_path(artifact)
    graph_metadata = None
    if owner.qwen3_dense_graph.accepts_profile(profile):
        graph_metadata = owner.qwen3_dense_graph.inspect_profile_model(model, profile, spec)
    elif profile.get("model") in owner.coder7_graph.MODELS:
        graph_metadata = owner.coder7_graph.inspect_profile_model(model, profile, spec)
    elif profile.get("model") in owner.qwen2b_graph.MODELS:
        graph_metadata = owner.qwen2b_graph.inspect_profile_model(model, profile, spec)
    elif profile.get("model") in owner.qwen0p8b_graph.MODELS:
        graph_metadata = owner.qwen0p8b_graph.inspect_profile_model(model, profile, spec)
    output.mkdir(parents=True, exist_ok=False)
    frozen = freeze_probe(output / "probe", profile["alias"], args.deadline,
                          args.max_tokens, root_only=root_only,
                          reasoning_budget=reasoning_budget)
    record = output / "owned-file-probe.json"
    state: Dict[str, Any] = {
        "status": "preflight", "started_utc": datetime.now(
            timezone.utc).isoformat(), "cohort": "diagnostic",
        "profile_name": args.profile, "profile": profile,
        "profile_sha256": lab.digest(profile_path),
        "authorization": authorization,
        "authorization_sha256": lab.digest(authorization_path),
        "runtime_path": str(runtime), "model_path": str(model),
        "expected_model_spec": spec, "deadline_seconds": args.deadline,
        "max_tokens_per_turn": args.max_tokens, "reasoning_budget": reasoning_budget,
        "list_available_paths": not root_only,
        "requested_seed": 73, "requested_temperature": 0,
        "greeting_max_tokens": greeting_cap, "freeze": frozen,
        "greeting_cap_cohort": "default64" if greeting_cap == 64
            else "explicit-capped-diagnostic",
        "grading": "Not performed; no promotion or editor qualification",
        "code_hashes": {str(p.relative_to(ROOT)): lab.digest(p) for p in (
            Path(__file__), Path(owner.__file__), ROOT / "lab.py",
            ROOT / "benchmark.py", owner.WORKER, owner.COLLECTOR,
            Path(owner.qwen_graph.__file__))},
    }
    if graph_metadata is not None:
        state["graph_metadata_validation"] = graph_metadata
        if profile.get("model") in owner.qwen0p8b_graph.MODELS:
            selected = owner.qwen0p8b_graph
        else:
            selected = (owner.qwen2b_graph if profile.get("model") in owner.qwen2b_graph.MODELS
                        else (owner.coder7_graph if profile.get("model")
                              in owner.coder7_graph.MODELS else owner.qwen3_dense_graph))
        source = Path(selected.__file__)
        state["code_hashes"][str(source.relative_to(ROOT))] = lab.digest(source)
    owner.save_json(record, state)
    launcher = None
    try:
        owner.ensure_no_engines(output)
        lab.check_hardware_events(baseline)
        state["preflight"] = lab.memory_snapshot()
        lab.check_memory(state["preflight"], profile, loading=True)
        state["runtime_binary_sha256"] = {
            path.name: lab.digest(path) for path in binaries}
        state["catalog_sha256"] = {
            name: lab.digest(ROOT / "catalog" / name)
            for name in ("models.json", "runtime.json")}
        interpreter = owner.guard_python()
        state["guard_python"] = {
            "path": str(interpreter), "sha256": lab.digest(interpreter),
            "controller_python": sys.executable}
        command = [str(interpreter), "-I", "-u", str(ROOT / "lab.py"),
                   "--data-dir", str(output / "server"), "run", "--profile",
                   args.profile, "--runtime-dir", str(runtime), "--model-path",
                   str(model), "--port", str(owner.PORT), "--stop-file",
                   str(output / "stop.request"), "--experimental", "--apply"]
        state["launcher_command"] = command
        owner.save_json(record, state)
        with (output / "launcher.log").open("xb") as handle:
            launcher = subprocess.Popen(command, cwd=ROOT, stdout=handle,
                                         stderr=handle,
                                         creationflags=owner.WINDOWLESS)
        state.update(status="loading", launcher_pid=launcher.pid)
        owner.save_json(record, state)
        wait_ready(output, launcher, profile, baseline, state)
        state["status"] = "greeting"
        owner.save_json(record, state)
        state["hi-cold"] = owner.greeting(
            output, profile, launcher, False, greeting_cap)
        state["status"] = "collecting-file-probe"
        owner.save_json(record, state)
        state["collection"] = collect_probe(output, launcher, args.deadline)
        state["status"] = state["collection"]["status"]
    except BaseException as exc:
        state.update(status="failed", reason=f"{type(exc).__name__}: {exc}")
    finally:
        if launcher is not None:
            try:
                state["owned_stop"] = owner.stop_server(output, launcher)
            except Exception as exc:
                state.update(status="cleanup-required",
                             cleanup_error=f"{type(exc).__name__}: {exc}")
        try:
            lab.check_hardware_events(baseline)
            state["new_hardware_event"] = False
        except Exception as exc:
            state.update(status="hardware-review-required",
                         hardware_error=str(exc))
        try:
            state["postflight"] = lab.memory_snapshot()
        except Exception as exc:
            state["postflight_error"] = str(exc)
        state["finished_utc"] = datetime.now(timezone.utc).isoformat()
        owner.save_json(record, state)
    print(json.dumps({key: state.get(key) for key in (
        "status", "reason", "cleanup_error", "hardware_error", "load_seconds",
        "collection")}, indent=2))
    return 0 if state["status"] == "collected" else 2


def main(argv: Optional[List[str]] = None) -> int:
    """Require exact model/runtime/profile paths and fresh recovery consent."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", required=True)
    for name in ("runtime", "model-path", "output", "authorization"):
        parser.add_argument("--" + name, type=Path, required=True)
    parser.add_argument("--deadline", type=float, default=600)
    parser.add_argument("--max-tokens", type=int, default=1024)
    parser.add_argument("--greeting-max-tokens", type=int, default=64)
    parser.add_argument("--root-only", action="store_true",
                        help="Use the root named in the question without listing other paths")
    parser.add_argument("--reasoning-budget", type=int,
                        help="Set a per-turn reasoning cap in the request")
    try:
        return execute(parser.parse_args(argv))
    except (OSError, ValueError, KeyError) as exc:
        print("Cannot start owned file probe: " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
