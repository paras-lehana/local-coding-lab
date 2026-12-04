"""Collect frozen coding questions under one currently authorized owned engine.

The existing streaming collector supplies per-case wall limits and raw evidence.
This controller adds current ownership, native context checks and normal stop.
It never grades, executes generated answers, downloads or retries a failed run.
Scope: exact Dhir2B/5B Q4/Q8 and Qwen3.5-9B Q4/Q5 graph contracts;
requested context remains4K/16K, with explicit matching native Qwen modes.
New graph acceptance is not a successful runtime/model qualification result.
"""
from __future__ import annotations

import argparse
import ast
from datetime import datetime, timezone
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess
import sys
import time
from typing import Any, Dict, List

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import lab  # noqa: E402
from scripts import gguf_metadata  # noqa: E402
from scripts import run_context_ladder_candidate as context_tools  # noqa: E402
from scripts import run_indic_candidate as owner  # noqa: E402

COLLECTOR = ROOT / "experiments/flint/collect_coding.py"
DEFAULT_SUITE = ROOT / "benchmarks/checks/coding-v1/suite.py"
SUITE_SHA256 = "d69a90527dc9939d32c7a7751bb080064fcc24acfeeef97ab8c1fada84bceea5"
DEFAULT_TASKS = "intervals,ttl_lru,js_pool,js_merge"
MARGIN = 128
BUDGET_FULL12 = frozenset({"intervals", "ttl_lru", "dag", "csv_stream", "schedule",
    "inventory_fix", "multi_file", "sql_report", "sql_islands", "ts_validation", "js_pool", "js_merge"})


def reasoning_budget_option(args: argparse.Namespace, profile: dict | None = None):
    """Finite own1.7B/new4B-Thinking ON512 arms; default wire is unchanged."""
    value = getattr(args, "reasoning_budget_tokens", None)
    if value is None:
        return None
    selected = args.tasks.split(",")
    allowed = (frozenset({"ttl_lru", "js_merge"}), BUDGET_FULL12)
    if (type(value) is not int or value != 512 or type(args.max_tokens) is not int
            or args.max_tokens != 2048 or type(args.seed) is not int or args.seed != 73
            or type(args.temperature) not in (int, float) or args.temperature != 0
            or type(args.deadline) not in (int, float) or args.deadline != 1200
            or args.extended_diagnostic or len(selected) != len(set(selected))
            or frozenset(selected) not in allowed
            or getattr(args, "greeting_max_tokens", 64) != 1024):
        raise ValueError("Prepared512 cap requires TTL+merge or all12,2048output/1200s,T0/seed73 and uncapped1024 hi")
    if profile is not None and profile.get("model") == "qwen3-4b-thinking2507-q6":
        if (profile.get("qwen3_dense_control") != "thinking2507-gpu16k-q8-on"
                or profile.get("template_kwargs") != {}):
            raise ValueError("Prepared512 override requires own4B-Thinking2507 GPU16K always-thinking profile")
        return value
    if profile is not None and (profile.get("model") != "qwen3-1.7b-q6"
            or profile.get("qwen3_dense_control") != "gpu16k-f16-on"
            or profile.get("template_kwargs", {}).get("enable_thinking") is not True):
        raise ValueError("Prepared512 request override requires exact own1.7B GPU16K nativeON profile")
    return value


def frozen_tasks(source: Path, selection: str) -> List[dict]:
    """Read only the pinned TASKS literal; do not import its grading code."""
    raw = source.read_bytes()
    if hashlib.sha256(raw).hexdigest() != SUITE_SHA256:
        raise ValueError("Frozen coding fixture SHA256 differs")
    tree = ast.parse(raw.decode("utf-8-sig"))
    assignments = [node.value for node in tree.body
                   if isinstance(node, ast.Assign)
                   and any(isinstance(target, ast.Name)
                           and target.id == "TASKS" for target in node.targets)]
    if len(assignments) != 1 or not isinstance(assignments[0], ast.List):
        raise ValueError("Expected one literal frozen TASKS list")
    tasks = []
    for node in assignments[0].elts:
        if (not isinstance(node, ast.Call) or not isinstance(node.func, ast.Name)
                or node.func.id != "dict" or node.args
                or any(item.arg is None for item in node.keywords)):
            raise ValueError("Unexpected executable task definition")
        item = {entry.arg: ast.literal_eval(entry.value)
                for entry in node.keywords}
        if (not re.fullmatch(r"[a-z0-9_]+", item.get("id", ""))
                or not isinstance(item.get("prompt"), str)
                or not item["prompt"].strip()
                or not isinstance(item.get("language"), str)):
            raise ValueError("Invalid frozen task fields")
        tasks.append(item)
    requested = selection.split(",")
    available = {task["id"] for task in tasks}
    if (len(available) != len(tasks) or not requested
            or len(requested) != len(set(requested))
            or not set(requested) <= available):
        raise ValueError("Use unique exact frozen task IDs")
    return [task for task in tasks if task["id"] in requested]


def validate_options(args: argparse.Namespace) -> None:
    """Require explicit finite budgets; longer diagnostics are opt-in."""
    maximum = 21600 if args.extended_diagnostic else 1200
    owner.greeting_token_cap(getattr(args, "greeting_max_tokens", 64))
    reasoning_budget_option(args)
    if (not math.isfinite(args.deadline)
            or not 0 < args.deadline <= maximum
            or not math.isfinite(args.temperature)
            or not 0 <= args.temperature <= 2
            or not 1 <= args.max_tokens <= 32768
            or not 0 <= args.seed < 2**31
            or not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.-]*", args.profile)):
        raise ValueError("Invalid profile, finite deadline, sampling or output cap")


def native_context(metadata: dict, profile: dict) -> int:
    """Reject context extension instead of assuming model-card capacity fits."""
    return context_tools.graph_contract(profile).validate_metadata(metadata, profile)[
        "native_context_tokens"]


def effective_context(profile: dict, props: dict, native: int) -> int:
    """Require the actual single slot to match the requested native profile."""
    flags = profile["args"]
    expected = int(flags[flags.index("--ctx-size") + 1])
    actual = props.get("default_generation_settings", {}).get("n_ctx")
    if (type(actual) is not int or actual != expected or actual > native
            or type(props.get("total_slots")) is not int
            or props.get("total_slots") != 1):
        raise ValueError("Effective context/slot allocation differs")
    return actual


def require_reserve(count: int, output_tokens: int, capacity: int) -> None:
    """Preserve all prompt/template tokens plus output and explicit margin."""
    if (type(count) is not int or count <= 0
            or count + output_tokens + MARGIN > capacity):
        raise ValueError("Rendered input plus output reserve exceeds native slot")


def collector_command(args: argparse.Namespace, output: Path, alias: str,
                      suite: Path, tasks: List[dict]) -> List[str]:
    """Use the existing streaming collector with explicit immutable settings."""
    command = [sys.executable, "-u", str(COLLECTOR),
               "--suite-file", str(suite), "--output", str(output / "coding"),
               "--model", alias, "--endpoint", owner.ENDPOINT,
               "--tasks", ",".join(task["id"] for task in tasks),
               "--temperature", str(args.temperature), "--seed", str(args.seed),
               "--max-tokens", str(args.max_tokens),
               "--deadline", str(args.deadline)]
    if args.extended_diagnostic:
        command.append("--extended-diagnostic")
    if reasoning_budget_option(args) is not None:
        command += ["--reasoning-budget-tokens", "512"]
    return command


def collection_status(run: Path, tasks: List[dict], counts: Dict[str, int],
                      args: argparse.Namespace, returncode: int,
                      alias: str) -> dict:
    """Count completion separately from correctness; never score partial output."""
    path = run / "collect.json"
    if not path.exists():
        return {"status": "collection-incomplete", "completed": 0,
                "requested": len(tasks), "reason": "missing collector receipt",
                "scored": False, "returncode": returncode}
    receipt = lab.read_json(path)
    reasoning_budget = reasoning_budget_option(args)
    if reasoning_budget is not None and (type(receipt.get("reasoning_budget_tokens")) is not int
            or receipt["reasoning_budget_tokens"] != reasoning_budget
            or receipt.get("cohort") != "diagnostic-reasoning-budget512"):
        raise ValueError("Collector explicit512 reasoning-budget receipt differs")
    expected = [task["id"] for task in tasks]
    prompts = {task["id"]: task["prompt"] for task in tasks}
    rows = receipt.get("tasks", [])
    ids = [row.get("task") for row in rows]
    if (ids != expected[:len(ids)] or len(ids) > len(expected)
            or receipt.get("suite_sha256") != SUITE_SHA256
            or receipt.get("max_tokens") != args.max_tokens
            or receipt.get("deadline") != args.deadline
            or receipt.get("temperature") != args.temperature
            or receipt.get("seed") != args.seed
            or receipt.get("model") != alias
            or receipt.get("endpoint") != owner.ENDPOINT.removesuffix("/v1")
            or receipt.get("questions") != tasks):
        raise ValueError("Collector receipt differs from frozen configuration")
    completed = []
    incomplete = []
    for row in rows:
        task_id = row["task"]
        response = run / "responses" / (task_id + ".json")
        request = lab.read_json(run / "requests" / (task_id + ".json"))
        payload = {
            "model": alias, "stream": True,
            "stream_options": {"include_usage": True},
            "max_tokens": args.max_tokens, "temperature": args.temperature,
            "top_p": 0.95, "top_k": 20, "min_p": 0,
            "seed": args.seed, "cache_prompt": False,
            "messages": [{"role": "user", "content": prompts[task_id]}]}
        if reasoning_budget is not None:
            payload["reasoning_budget_tokens"] = reasoning_budget
            payload["temperature"] = float(args.temperature)
            if json.dumps(request.get("payload"), sort_keys=True, separators=(",", ":"), allow_nan=False) != json.dumps(
                    payload, sort_keys=True, separators=(",", ":"), allow_nan=False):
                raise ValueError("Exact typed512 payload differs")
        if (request.get("endpoint") != owner.ENDPOINT
                or request.get("deadline") != args.deadline
                or request.get("payload") != payload
                or Path(request.get("response_file", "")).resolve()
                != response.resolve()):
            raise ValueError("Saved request differs from frozen input/settings")
        body = lab.read_json(response) if response.exists() else {}
        choice = (body.get("choices") or [{}])[0]
        message = choice.get("message", {})
        wall = row.get("wall_seconds")
        complete = (row.get("finish_reason") == "stop"
                    and not row.get("error")
                    and isinstance(wall, (int, float))
                    and math.isfinite(wall) and 0 <= wall <= args.deadline
                    and choice.get("finish_reason") == "stop"
                    and isinstance(message.get("content"), str)
                    and bool(message["content"].strip())
                    and not message.get("tool_calls"))
        if complete:
            usage = body.get("usage") or {}
            if usage.get("prompt_tokens") != counts[task_id]:
                raise ValueError("Actual input tokens differ from rendered count")
            completed.append(task_id)
        else:
            incomplete.append(task_id)
    full = returncode == 0 and completed == expected
    return {"status": "collected" if full else "collection-incomplete",
            "requested": len(expected), "completed": len(completed),
            "complete_tasks": completed, "incomplete_tasks": incomplete,
            "not_run": expected[len(ids):], "scored": False,
            "returncode": returncode, "receipt_sha256": lab.digest(path),
            "raw_child_cohort": receipt.get("cohort"),
            "parent_cohort": "diagnostic-frozen-coding-questions-reasoning-budget512" if reasoning_budget is not None
            else "extended-diagnostic" if args.extended_diagnostic
            else "diagnostic-frozen-coding-questions",
            "note": "Question subset and output cap are explicit; no full12 total "
                    "or accuracy score is inferred from completion. Use parent "
                    "cohort for reports; raw child label is preserved unchanged."}


def collect_owned(command: List[str], output: Path, launcher: Any,
                  cap: float) -> int:
    """Keep partial evidence on guard loss/deadline and never retry a request."""
    started = time.monotonic()
    try:
        return owner.collect_child(command, output / "collector.log", launcher,
                                   output / "stop.request", cap)
    except BaseException as exc:
        owner.save_json(output / "collection-interruption.json", {
            "status": "deadline" if isinstance(exc, TimeoutError)
            else "infrastructure-stopped", "scored": False,
            "reason": f"{type(exc).__name__}: {exc}",
            "wall_seconds": time.monotonic() - started,
            "outer_cap_seconds": cap})
        raise


def execute(args: argparse.Namespace) -> int:
    """Start one owned guard, collect only frozen questions, then stop normally."""
    if sys.platform != "win32":
        raise ValueError("The owned runtime controller requires Windows")
    validate_options(args)
    greeting_cap = owner.greeting_token_cap(
        getattr(args, "greeting_max_tokens", 64))
    profile_path = ROOT / "profiles" / (args.profile + ".json")
    profile = lab.read_json(profile_path)
    reasoning_budget = reasoning_budget_option(args, profile)
    authorization_path = owner.physical_path(args.authorization)
    authorization = lab.read_json(authorization_path)
    baseline = owner.validate_authorization(authorization, args.profile)
    runtime = owner.physical_path(args.runtime)
    model = owner.physical_path(args.model_path)
    suite = owner.physical_path(args.suite_file)
    output = owner.physical_path(args.output, must_exist=False)
    tasks = frozen_tasks(suite, args.tasks)
    executables = list(runtime.rglob("llama-server.exe"))
    if not runtime.is_dir() or not model.is_file() or len(executables) != 1:
        raise ValueError("Exact runtime/model paths and one server are required")
    binaries = [executables[0], *executables[0].parent.glob("*.dll")]
    for binary in binaries:
        owner.physical_path(binary)
    lab.check_stop_floors(profile)
    lab.check_reasoning_settings(profile)
    spec = lab.model_spec(profile["model"])
    for artifact, _ in lab.model_artifact_paths(model, spec):
        owner.physical_path(artifact)
    graph = context_tools.graph_contract(profile)
    graph_metadata = graph.inspect_profile_model(model, profile, spec)
    native = graph_metadata["native_context_tokens"]
    requested_context = int(profile["args"][
        profile["args"].index("--ctx-size") + 1])
    require_reserve(1, args.max_tokens, requested_context)
    output.mkdir(parents=True, exist_ok=False)
    frozen = output / "frozen-suite.py"
    with frozen.open("xb") as handle:
        handle.write(suite.read_bytes())
    if lab.digest(frozen) != SUITE_SHA256:
        raise ValueError("Fixture changed during freeze")
    record = output / "owned-coding.json"
    state: Dict[str, Any] = {
        "status": "preflight", "started_utc": datetime.now(timezone.utc).isoformat(),
        "cohort": ("diagnostic-frozen-coding-questions-reasoning-budget512" if reasoning_budget is not None
                   else "extended-diagnostic" if args.extended_diagnostic else "diagnostic-frozen-coding-questions"),
        "profile_name": args.profile, "profile": profile,
        "profile_sha256": lab.digest(profile_path),
        "authorization": authorization,
        "authorization_sha256": lab.digest(authorization_path),
        "runtime_path": str(runtime), "model_path": str(model),
        "expected_model_spec": spec, "native_context_tokens": native,
        "graph_metadata_validation": graph_metadata,
        "requested_tasks": [task["id"] for task in tasks],
        "deadline_seconds_per_case": args.deadline,
        "max_tokens": args.max_tokens, "seed": args.seed,
        "temperature": args.temperature,
        "request_sampling": {"temperature": args.temperature, "top_p": 0.95,
                             "top_k": 20, "min_p": 0, "seed": args.seed},
        "reasoning_budget_request_override": reasoning_budget,
        "greeting_max_tokens": greeting_cap, "greeting_deadline_seconds": 600,
        "greeting_cap_cohort": "default64" if greeting_cap == 64
            else "explicit-capped-diagnostic",
        "suite_sha256": SUITE_SHA256, "graded": False,
        "controller_scope": "Exact selected graph contract, requested4K/16K; "
                            "actual runtime qualification remains separate",
        "cohort_authority": "This parent diagnostic configuration. The older "
                            "collector's frozen-1200s label is raw provenance, "
                            "not full historical comparability or a12-task score.",
        "code_sha256": {str(p.relative_to(ROOT)): lab.digest(p) for p in (
            Path(__file__), Path(owner.__file__),
            Path(context_tools.__file__), ROOT / "lab.py", COLLECTOR,
            ROOT / "benchmark.py", Path(gguf_metadata.__file__),
            Path(graph.__file__))},
    }
    if context_tools.qwen4_controls.has_control_marker(profile):
        base_source = Path(context_tools.qwen4_graph.__file__)
        state["code_sha256"][str(base_source.relative_to(ROOT))] = lab.digest(base_source)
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
        state["guard_python"] = {"path": str(interpreter),
                                 "sha256": lab.digest(interpreter)}
        command = [str(interpreter), "-I", "-u", str(ROOT / "lab.py"),
                   "--data-dir", str(output / "server"), "run", "--profile",
                   args.profile, "--runtime-dir", str(runtime), "--model-path",
                   str(model), "--port", str(owner.PORT), "--stop-file",
                   str(output / "stop.request"), "--experimental", "--apply"]
        state["launcher_command"] = command
        owner.save_json(record, state)
        if (lab.digest(profile_path) != state["profile_sha256"]
                or lab.digest(frozen) != SUITE_SHA256):
            raise ValueError("Profile or frozen fixture changed before launch")
        with (output / "launcher.log").open("xb") as handle:
            launcher = subprocess.Popen(command, cwd=ROOT, stdout=handle,
                                         stderr=handle,
                                         creationflags=owner.WINDOWLESS)
        state.update(status="loading", launcher_pid=launcher.pid)
        owner.save_json(record, state)
        collection_cap = len(tasks) * (args.deadline + 5) + 30
        job_seconds = 600 + 600 + len(tasks) * 30 + collection_cap + 60
        session = context_tools.LiveSession(
            output, launcher, baseline, time.monotonic() + job_seconds)
        state["postlaunch_job_budget_seconds"] = job_seconds
        context_tools.wait_ready(session, profile, state)
        capacity = effective_context(profile, lab.read_json(output / "props.json"), native)
        calibration = session.measure("hi")
        require_reserve(calibration["count"], greeting_cap, capacity)
        owner.save_json(output / "greeting-input.json", calibration)
        state["hi-cold"] = owner.greeting(
            output, profile, launcher, False, greeting_cap)
        if (state["hi-cold"].get("usage") or {}).get("prompt_tokens") != calibration["count"]:
            raise ValueError("Greeting tokenizer calibration differs from actual usage")
        counts = {}
        for task in tasks:
            measured = session.measure(task["prompt"])
            require_reserve(measured["count"], args.max_tokens, capacity)
            counts[task["id"]] = measured["count"]
            owner.save_json(output / (task["id"] + "-input.json"), measured)
        state.update(status="collecting-coding", input_tokens=counts,
                     effective_context_tokens=capacity)
        command = collector_command(args, output, profile["alias"], frozen, tasks)
        state["collector_command"] = command
        state["collector_outer_cap_seconds"] = collection_cap
        owner.save_json(record, state)
        returncode = collect_owned(
            command, output, launcher, session.live(collection_cap))
        state["collection"] = collection_status(
            output / "coding", tasks, counts, args, returncode, profile["alias"])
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
        state["finished_utc"] = datetime.now(timezone.utc).isoformat()
        try:
            state["postflight"] = lab.memory_snapshot()
        except Exception as exc:
            state["postflight_error"] = str(exc)
        owner.save_json(record, state)
    print(json.dumps({key: state.get(key) for key in (
        "status", "reason", "collection", "cleanup_error")}, indent=2))
    return 0 if state["status"] == "collected" else 2


def main(argv: List[str] | None = None) -> int:
    """Require exact paths and current recovery authorization; default four cases."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", required=True)
    for name in ("runtime", "model-path", "output", "authorization"):
        parser.add_argument("--" + name, type=Path, required=True)
    parser.add_argument("--suite-file", type=Path, default=DEFAULT_SUITE)
    parser.add_argument("--tasks", default=DEFAULT_TASKS)
    parser.add_argument("--deadline", type=float, default=1200)
    parser.add_argument("--extended-diagnostic", action="store_true")
    parser.add_argument("--max-tokens", type=int, default=2048)
    parser.add_argument("--greeting-max-tokens", type=int, default=64)
    parser.add_argument("--reasoning-budget-tokens", type=int,
                        help="Finite own1.7B/new4B-Thinking nativeON512 per-block diagnostic; no field when absent")
    parser.add_argument("--temperature", type=float, default=0)
    parser.add_argument("--seed", type=int, default=73)
    try:
        return execute(parser.parse_args(argv))
    except (OSError, ValueError, KeyError, SyntaxError) as exc:
        print("Cannot start owned coding collection: " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
