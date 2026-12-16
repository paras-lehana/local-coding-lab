"""Own one guarded Windows diagnostic: greetings, Indic collection, stop.

The coordinator executes this script only after authoring a fresh recovery
authorization JSON. No download, grading, generated-code execution or global
process-name termination occurs here. The existing lab launcher owns inference.
"""
from __future__ import annotations

import argparse
import base64
from datetime import datetime, timedelta, timezone
import errno
import json
import math
from pathlib import Path
import re
import socket
import stat
import subprocess
import sys
import time
from typing import Any, Dict, List, Optional
import urllib.error
import uuid

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import lab  # noqa: E402
import trial  # noqa: E402
from scripts import collect_indic_v1 as indic  # noqa: E402
from scripts import qwen35_graph_contract as qwen_graph  # noqa: E402
from scripts import qwen35_4b_expansion_contract as qwen4_controls
from scripts import qwen3_dense_graph_contract as qwen3_dense_graph  # noqa: E402
from scripts import qwen25_coder7_graph_contract as coder7_graph  # noqa: E402
from scripts import qwen35_2b_graph_contract as qwen2b_graph  # noqa: E402
from scripts import qwen35_0p8b_graph_contract as qwen0p8b_graph  # noqa: E402

ENDPOINT = "http://127.0.0.1:8081/v1"
PORT = 8081
WINDOWLESS = getattr(subprocess, "CREATE_NO_WINDOW", 0)
WORKER = ROOT / "experiments/flint/collect_coding.py"
COLLECTOR = ROOT / "scripts/collect_indic_v1.py"


def guard_python() -> Path:
    """Bypass Windows venv redirectors so the guard PID is Popen's own PID."""
    executable = Path(getattr(sys, "_base_executable", sys.executable))
    if not executable.is_file():
        raise ValueError("Direct base Python interpreter is unavailable")
    # lab.py has only stdlib dependencies. This reuses an existing interpreter;
    # it does not install anything outside E:. Isolated mode ignores user site.
    return executable.resolve()


def save_json(path: Path, value: Any) -> None:
    """Atomically checkpoint, tolerating brief Windows reader sharing locks.

    Retry only replacement of the same fully serialized temporary file. Up to
    20 attempts add at most1.9seconds of scheduled delay; filesystem calls
    themselves are synchronous. A persistent failure propagates and preserves
    both the prior receipt and temporary evidence, as before.
    """
    temporary = path.with_name(path.name + "." + uuid.uuid4().hex + ".tmp")
    with temporary.open("x", encoding="utf-8", newline="\n") as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2, allow_nan=False)
        handle.write("\n")
    for attempt in range(20):
        try:
            temporary.replace(path)
            return
        except OSError as exc:
            if (sys.platform != "win32"
                    or getattr(exc, "winerror", None) not in (5, 32, 33)
                    or attempt == 19):
                raise
            time.sleep(0.1)


def utc_time(value: Any, field: str) -> datetime:
    """Require an explicitly timezone-aware recovery timestamp."""
    if not isinstance(value, str):
        raise ValueError(field + " must be an ISO timestamp")
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError(field + " must include its timezone")
    return parsed.astimezone(timezone.utc)


def validate_authorization(document: dict, profile: str,
                           now: Optional[datetime] = None) -> str:
    """Bind this run to a recent reviewed baseline, never an old queue stamp."""
    now = now or datetime.now(timezone.utc)
    if (not isinstance(document, dict)
            or type(document.get("schema_version")) is not int
            or document.get("schema_version") != 1
            or document.get("status") != "authorized"
            or not isinstance(document.get("owner_authorization"), str)
            or not document["owner_authorization"].strip()):
        raise ValueError("Recovery document lacks explicit authorization")
    profiles = document.get("profiles")
    if (not isinstance(profiles, list) or not profiles
            or any(not isinstance(p, str) for p in profiles)
            or profile not in profiles):
        raise ValueError("Recovery document does not authorize this profile")
    authored = utc_time(document.get("authored_utc"), "authored_utc")
    baseline = utc_time(document.get("reviewed_baseline_since"),
                        "reviewed_baseline_since")
    if not now - timedelta(hours=24) <= baseline <= authored <= now:
        raise ValueError("Recovery baseline/authorship must be ordered and "
                         "within the previous24hours")
    if "profile_sha256" in document:
        pins = document["profile_sha256"]
        if (not isinstance(pins, dict) or set(pins) != set(profiles)
                or any(not isinstance(pin, str)
                       or re.fullmatch(r"[0-9a-f]{64}", pin) is None
                       for pin in pins.values())):
            raise ValueError("Recovery profile SHA256 map is malformed")
        if re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.-]*", profile) is None:
            raise ValueError("Pinned profile must be a plain profile name")
        if lab.digest(ROOT / "profiles" / (profile + ".json")) != pins[profile]:
            raise ValueError("Authorized profile bytes changed")
    return baseline.isoformat()


def physical_path(path: Path, *, must_exist: bool = True,
                  base: Path = Path("E:/llm")) -> Path:
    """Keep all experiment paths under physical E:/llm without reparse hops."""
    absolute = path.absolute()
    for node in (absolute, *absolute.parents):
        if not node.exists():
            continue
        info = node.lstat()
        if (node.is_symlink() or getattr(info, "st_file_attributes", 0)
                & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400)):
            raise ValueError("Reparse/symlink path rejected: " + str(node))
    resolved = absolute.resolve(strict=must_exist)
    if not resolved.is_relative_to(base.resolve()):
        raise ValueError("Path must stay under physical E:/llm: " + str(path))
    return resolved


def powershell_json(script: str) -> Any:
    """Run a fixed read-only inventory query, refusing unknown/error output."""
    encoded = base64.b64encode(script.encode("utf-16-le")).decode("ascii")
    try:
        reply = subprocess.run(
            ["powershell.exe", "-NoProfile", "-NonInteractive",
             "-EncodedCommand", encoded], capture_output=True, timeout=15,
            creationflags=WINDOWLESS, check=False)
    except subprocess.TimeoutExpired as exc:
        raise RuntimeError("PowerShell inventory exceeded15seconds") from exc
    if reply.returncode:
        detail = reply.stderr.decode("utf-8-sig", errors="replace")[-1500:]
        raise RuntimeError(
            f"PowerShell inventory exited{reply.returncode}: {detail.strip()}")
    try:
        return json.loads(reply.stdout.decode("utf-8-sig"))
    except (UnicodeError, ValueError) as exc:
        raise ValueError("PowerShell inventory returned invalid JSON") from exc


def engine_inventory() -> dict:
    """Detect known native/Python engines without copying all command lines."""
    script = r"""
$ErrorActionPreference='Stop'
function Test-PythonInference([string]$CommandLine) {
  $family='strata(?:_cli|_control|_serve)?|vllm|sglang|text_generation_server'
  $tokens=@([regex]::Matches($CommandLine, '"[^"]*"|[^\s"]+') |
    ForEach-Object { $_.Value.Trim('"') })
  for ($index=1; $index -lt $tokens.Count; $index++) {
    $token=$tokens[$index]
    if ($token -eq '-m') {
      if ($index+1 -ge $tokens.Count) { break }
      $module=$tokens[$index+1]
      if ($module -eq 'uvicorn') { return ($CommandLine -match $family) }
      return ($module -match ('^(?:'+$family+'|serve\.server)(?:\.|$)'))
    }
    if ($token -eq '-c') { return ($CommandLine -match $family) }
    if ($token -eq '-W' -or $token -eq '-X') { $index++; continue }
    if ($token -eq '--') {
      $index++
      if ($index -ge $tokens.Count) { break }
      $token=$tokens[$index]
    } elseif ($token.StartsWith('-')) {
      continue
    }
    # Match engine entrypoints, without treating their parent directories or
    # data arguments as evidence of an inference process.
    if ($token -match '(?:^|[\\/])(?:terminal[\\/])?serve[\\/]server\.py$') { return $true }
    if ($token -match ('(?:^|[\\/])(?:'+$family+')(?:[._-]server)?\.py$')) { return $true }
    if ($token -match '(?:^|[\\/])(?:vllm|sglang|text_generation_server)[\\/].+\.py$') { return $true }
    return $false
  }
  return ($CommandLine -match $family)
}
$rows=@(Get-CimInstance Win32_Process)
$engines=@($rows | Where-Object {
  $_.Name -match '^(llama-(server|cli|bench)|strata.*|ollama_llama_server|vllm|text-generation-server)\.exe$' -or
  ($_.Name -match '^python(w|[0-9.]*)?\.exe$' -and (Test-PythonInference $_.CommandLine)) -or
  ($_.Name -eq 'ollama.exe' -and $_.CommandLine -match '\brunner\b')
} | ForEach-Object { [pscustomobject]@{
  pid=[int]$_.ProcessId; name=$_.Name
  created_utc=$_.CreationDate.ToUniversalTime().ToString('o')
} })
$ollama=@($rows | Where-Object { $_.Name -eq 'ollama.exe' })
[pscustomobject]@{engines=$engines; ollama_process_count=$ollama.Count} | ConvertTo-Json -Depth 5 -Compress
"""
    result = powershell_json(script)
    if (not isinstance(result, dict)
            or not isinstance(result.get("engines"), list)
            or type(result.get("ollama_process_count")) is not int):
        raise ValueError("Process inventory is unavailable or invalid")
    return result


def ensure_no_engines(output: Path) -> dict:
    """Reject active engines or unknown Ollama state; never unload anything."""
    # This WMI inventory covers the native names checked by the launcher
    # and also recognizes other engines. The launcher scans again before
    # starting its native child.
    inventory = engine_inventory()
    save_json(output / "engine-inventory.json", inventory)
    if inventory["engines"]:
        raise ValueError("An inference engine is already present")
    try:
        ollama = trial.request_json("http://127.0.0.1:11434", "/api/ps",
                                    timeout=5)
    except urllib.error.URLError as exc:
        reason = exc.reason
        refused = (isinstance(reason, OSError)
                   and (reason.errno in {errno.ECONNREFUSED, 10061}
                        or getattr(reason, "winerror", None) == 10061))
        if inventory["ollama_process_count"] or not refused:
            raise ValueError("Ollama inventory unavailable") from exc
        ollama = {"models": [], "daemon": "absent-connection-refused"}
    save_json(output / "ollama-inventory.json", ollama)
    if not isinstance(ollama.get("models"), list) or ollama["models"]:
        raise ValueError("Ollama loaded-model inventory is not empty")
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", PORT))
    return inventory


def owned_server_record(output: Path, launcher: Any) -> dict:
    """Require exactly one native child receipt bound to this launcher."""
    records = list((output / "server/runs").glob("*/process.json"))
    if len(records) != 1:
        raise ValueError("Expected one owned native server process receipt")
    record = lab.read_json(records[0])
    if (record.get("launcher_pid") != launcher.pid
            or type(record.get("pid")) is not int or record["pid"] <= 0
            or Path(record.get("stop_file", "")).resolve() !=
            (output / "stop.request").resolve()):
        raise ValueError("Server process receipt is not owned by this run")
    return record


def assert_owned_listener(record: dict, port: int = PORT) -> dict:
    """Bind an HTTP-ready endpoint to its PID without a TCP state enum."""
    if (type(port) is not int or not 1 <= port <= 65535
            or type(record.get("pid")) is not int or record["pid"] <= 0):
        raise ValueError("Listener ownership requires a valid port/native PID")
    rows = powershell_json(
        "$ErrorActionPreference='Stop'; "
        f"$p=@(Get-NetTCPConnection -LocalPort {port} -ErrorAction Stop | "
        "Select-Object LocalAddress,LocalPort,RemoteAddress,RemotePort,"
        "State,OwningProcess); "
        "ConvertTo-Json -InputObject $p -Depth 3 -Compress")
    if not isinstance(rows, list) or any(not isinstance(r, dict) for r in rows):
        raise ValueError("TCP endpoint inventory is unavailable or invalid")
    # On this host CIM reports a reachable listening socket as State=1
    # (Closed). HTTP readiness is checked first by the caller. An unconnected
    # bound socket has RemotePort=0; accepted connections must not count.
    bound = [r for r in rows if r.get("LocalPort") == port
             and r.get("RemotePort") == 0
             and r.get("RemoteAddress") in {"0.0.0.0", "::"}
             and r.get("LocalAddress") in {"127.0.0.1", "0.0.0.0", "::1",
                                           "::", "::ffff:127.0.0.1"}]
    if (not bound or any(type(r.get("OwningProcess")) is not int
                         or r["OwningProcess"] != record["pid"] for r in bound)):
        raise ValueError(f"Port{port} bound endpoint is not the owned process")
    return {"method": "HTTP readiness plus unconnected TCP endpoint PID",
            "port": port, "bound_endpoints": bound}


def stop_owned_worker(child: Any) -> None:
    """Stop only this Popen's live PID tree, including its network worker."""
    if child.poll() is not None:
        return
    if sys.platform == "win32":
        subprocess.run(["taskkill.exe", "/PID", str(child.pid), "/T", "/F"],
                       capture_output=True, timeout=15, check=True,
                       creationflags=WINDOWLESS)
    else:
        child.kill()
    child.wait(timeout=10)


def watch_worker(child: Any, launcher: Any, stop: Path,
                 deadline: float) -> int:
    """Bound collection while detecting launcher loss or requested stop."""
    started = time.monotonic()
    try:
        while True:
            if launcher.poll() is not None:
                raise RuntimeError("Guarded launcher stopped during collection")
            if stop.exists():
                raise RuntimeError("Owned stop was requested during collection")
            if time.monotonic() - started >= deadline:
                raise TimeoutError("Owned collector exceeded its wall budget")
            code = child.poll()
            if code is not None:
                return code
            time.sleep(0.5)
    except BaseException:
        stop_owned_worker(child)
        raise


def collect_child(command: List[str], log: Path, launcher: Any,
                  stop: Path, deadline: float) -> int:
    """Launch one owned collector only while its guarded server is alive."""
    if launcher.poll() is not None or stop.exists():
        raise RuntimeError("Owned engine is not available for a new request")
    with log.open("xb") as handle:
        child = subprocess.Popen(command, cwd=ROOT, stdout=handle,
                                 stderr=handle, creationflags=WINDOWLESS)
        return watch_worker(child, launcher, stop, deadline)


def greeting_token_cap(value: Any = 64) -> int:
    """Keep explicit greeting caps bounded without boolean/int coercion."""
    if type(value) is not int or not 1 <= value <= 4096:
        raise ValueError("Greeting output cap must be an integer1..4096")
    return value


def record_template_probe(output: Path, profile: dict, rendered: dict,
                          state: dict) -> None:
    """Save actual rendering, then enforce declared and exact Qwen modes."""
    save_json(output / "default-template-probe.json", rendered)
    prompt = rendered.get("prompt")
    probe = profile.get("template_probe", {})
    if (not isinstance(prompt, str) or not prompt
            or any(s not in prompt for s in probe.get("contains", []))
            or any(s in prompt for s in probe.get("excludes", []))):
        raise ValueError("Effective template does not match profile probe")
    model = profile.get("model")
    if isinstance(model, str) and model in qwen_graph.MODELS:
        state["native_template_probe"] = qwen_graph.validate_native_probe(
            profile, rendered)
    elif qwen4_controls.has_control_marker(profile):
        state["native_template_probe"] = qwen4_controls.validate_native_probe(
            profile, rendered)
    elif qwen3_dense_graph.accepts_profile(profile):
        state["native_template_probe"] = qwen3_dense_graph.validate_native_probe(
            profile, rendered)
    elif isinstance(model, str) and model in coder7_graph.MODELS:
        state["native_template_probe"] = coder7_graph.validate_native_probe(
            profile, rendered)
    elif isinstance(model, str) and model in qwen2b_graph.MODELS:
        state["native_template_probe"] = qwen2b_graph.validate_native_probe(
            profile, rendered)
    elif isinstance(model, str) and model in qwen0p8b_graph.MODELS:
        state["native_template_probe"] = qwen0p8b_graph.validate_native_probe(
            profile, rendered)
    else:
        state["native_template_probe"] = {
            "status": "profile-probe-matched", "qwen_native_mode": None}


def greeting(output: Path, profile: dict, launcher: Any, cache: bool,
             max_tokens: int) -> dict:
    """Collect a plain hi without instructions, with a600second wall limit."""
    name = "hi-repeat" if cache else "hi-cold"
    greeting_token_cap(max_tokens)
    request, response = (output / (name + suffix)
                         for suffix in ("-request.json", "-response.json"))
    payload = indic.make_payload("hi", profile["alias"], max_tokens=max_tokens)
    payload["cache_prompt"] = cache
    save_json(request, {"endpoint": ENDPOINT, "payload": payload,
                        "deadline": 600, "response_file": str(response)})
    code = collect_child(
        [sys.executable, str(WORKER), "--worker", str(request)],
        output / (name + ".log"), launcher, output / "stop.request", 600)
    body = lab.read_json(response) if response.exists() else None
    classified = indic.classify_response(body, f"worker_exit_{code}"
                                         if code else None)
    save_json(output / (name + "-classification.json"), classified)
    save_json(output / (name + "-memory.json"), lab.memory_snapshot())
    if classified["status"] != "complete":
        raise RuntimeError(
            "Greeting incomplete under declared output/time caps; inspect "
            "classification before attributing intrinsic model latency")
    return {"response_sha256": lab.digest(response),
            "request_sha256": lab.digest(request),
            "benchmark": body.get("benchmark"), "usage": body.get("usage"),
            "timings": body.get("timings"), "status": "complete"}


def stop_server(output: Path, launcher: Any) -> dict:
    """Request the owned guard's normal stop; never kill the launcher."""
    if launcher.poll() is None:
        (output / "stop.request").touch(exist_ok=True)
        launcher.wait(timeout=45)
    owned = owned_server_record(output, launcher)
    records = list((output / "server/runs").glob("*/stop.json"))
    if len(records) != 1:
        raise ValueError("Missing or ambiguous owned stop receipt")
    receipt = lab.read_json(records[0])
    if receipt.get("status") != "requested_stop" or launcher.returncode != 0:
        raise ValueError("Owned server did not finish with a normal stop")
    return {"native_pid": owned["pid"], "launcher_pid": launcher.pid,
            "launcher_returncode": launcher.returncode, "receipt": receipt,
            "receipt_sha256": lab.digest(records[0])}


def validate_collection(path: Path) -> dict:
    """Require the eight exact complete cases; never interpret answer quality."""
    result = lab.read_json(path / "collect.json")
    expected = {case["id"] for case in indic.load_cases()}
    tasks = result.get("tasks", [])
    if (result.get("fixture_id") != "indic-v1"
            or result.get("cohort") != "diagnostic"
            or len(tasks) != 8 or {t.get("id") for t in tasks} != expected
            or any(t.get("status") != "complete" for t in tasks)
            or result.get("not_run") != []):
        raise ValueError("Indic collection incomplete or fixture IDs differ")
    return {"cases": 8, "completed": 8, "graded": False,
            "receipt_sha256": lab.digest(path / "collect.json")}


def execute(args: argparse.Namespace) -> int:
    """Validate, launch the existing guard, collect, checkpoint and stop."""
    if sys.platform != "win32":
        raise ValueError("This owned diagnostic controller requires Windows")
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.-]*", args.profile):
        raise ValueError("Profile must be a plain repository profile name")
    if (not math.isfinite(args.deadline) or not 0 < args.deadline <= 600
            or not 1 <= args.max_tokens <= 32768):
        raise ValueError("Use a finite1..600s case cap and valid output budget")
    greeting_cap = greeting_token_cap(getattr(args, "greeting_max_tokens", 64))
    profile_path = ROOT / "profiles" / (args.profile + ".json")
    profile = lab.read_json(profile_path)
    flags = profile["args"]
    context = int(flags[flags.index("--ctx-size") + 1])
    if max(args.max_tokens, greeting_cap) > context - 1024:
        raise ValueError("Output budget must leave at least1024context tokens")
    authorization_path = physical_path(args.authorization)
    authorization = lab.read_json(authorization_path)
    baseline = validate_authorization(authorization, args.profile)
    runtime = physical_path(args.runtime)
    model = physical_path(args.model_path)
    output = physical_path(args.output, must_exist=False)
    if not runtime.is_dir() or not model.is_file():
        raise ValueError("Runtime directory/model file missing")
    executables = list(runtime.rglob("llama-server.exe"))
    if len(executables) != 1:
        raise ValueError("Runtime must contain exactly one llama-server.exe")
    for binary in [executables[0], *executables[0].parent.glob("*.dll")]:
        physical_path(binary)
    lab.check_stop_floors(profile)
    lab.check_reasoning_settings(profile)
    spec = lab.model_spec(profile["model"])
    for artifact, _ in lab.model_artifact_paths(model, spec):
        physical_path(artifact)
    graph_metadata = None
    if qwen4_controls.has_control_marker(profile):
        graph_metadata = qwen4_controls.inspect_profile_model(model, profile, spec)
    elif qwen3_dense_graph.accepts_profile(profile):
        graph_metadata = qwen3_dense_graph.inspect_profile_model(model, profile, spec)
    elif profile.get("model") in coder7_graph.MODELS:
        graph_metadata = coder7_graph.inspect_profile_model(model, profile, spec)
    elif profile.get("model") in qwen2b_graph.MODELS:
        graph_metadata = qwen2b_graph.inspect_profile_model(model, profile, spec)
    elif profile.get("model") in qwen0p8b_graph.MODELS:
        graph_metadata = qwen0p8b_graph.inspect_profile_model(model, profile, spec)
    output.mkdir(parents=True, exist_ok=False)
    record = output / "owned-indic.json"
    state: Dict[str, Any] = {
        "status": "preflight", "started_utc": datetime.now(
            timezone.utc).isoformat(), "cohort": "diagnostic",
        "profile_name": args.profile, "profile": profile,
        "profile_sha256": lab.digest(profile_path),
        "authorization": authorization,
        "authorization_sha256": lab.digest(authorization_path),
        "runtime_path": str(runtime), "model_path": str(model),
        "expected_model_spec": spec, "deadline_seconds": args.deadline,
        "max_tokens": args.max_tokens, "requested_seed": 73,
        "greeting_max_tokens": greeting_cap,
        "greeting_cap_cohort": "default64" if greeting_cap == 64
            else "explicit-capped-diagnostic",
        "greeting_policy": "New capped diagnostic; length is incomplete, "
                           "not an intrinsic latency verdict",
        "requested_temperature": 0, "grading": "not performed",
        "file_tool_probe": "not performed; root must qualify separately",
        "code_hashes": {str(p.relative_to(ROOT)): lab.digest(p)
                        for p in (Path(__file__), ROOT / "lab.py", WORKER,
                                  COLLECTOR, ROOT / "benchmark.py",
                                  Path(qwen_graph.__file__))},
    }
    if graph_metadata is not None:
        state["graph_metadata_validation"] = graph_metadata
        if profile.get("model") in qwen0p8b_graph.MODELS:
            modules = (qwen0p8b_graph,)
        else:
            modules = ((qwen4_controls, qwen4_controls.base)
                       if qwen4_controls.has_control_marker(profile) else
                       ((qwen2b_graph,) if profile.get("model") in qwen2b_graph.MODELS
                        else ((coder7_graph,) if profile.get("model") in coder7_graph.MODELS
                              else (qwen3_dense_graph,))))
        for module in modules:
            source = Path(module.__file__)
            state["code_hashes"][str(source.relative_to(ROOT))] = lab.digest(source)
    save_json(record, state)
    launcher = None
    try:
        ensure_no_engines(output)
        lab.check_hardware_events(baseline)
        state["preflight"] = lab.memory_snapshot()
        lab.check_memory(state["preflight"], profile, loading=True)
        state["runtime_binary_sha256"] = {
            p.name: lab.digest(p) for p in
            [executables[0], *executables[0].parent.glob("*.dll")]}
        state["catalog_sha256"] = {
            name: lab.digest(ROOT / "catalog" / name)
            for name in ("models.json", "runtime.json")}
        interpreter = guard_python()
        state["guard_python"] = {
            "path": str(interpreter), "sha256": lab.digest(interpreter),
            "controller_python": sys.executable,
            "reason": "Direct isolated stdlib guard; no venv PID redirector"}
        command = [str(interpreter), "-I", "-u", str(ROOT / "lab.py"),
                   "--data-dir", str(output / "server"), "run", "--profile",
                   args.profile, "--runtime-dir", str(runtime), "--model-path",
                   str(model), "--port", str(PORT), "--stop-file",
                   str(output / "stop.request"), "--experimental", "--apply"]
        state["launcher_command"] = command
        save_json(record, state)
        with (output / "launcher.log").open("xb") as handle:
            launcher = subprocess.Popen(command, cwd=ROOT, stdout=handle,
                                         stderr=handle,
                                         creationflags=WINDOWLESS)
        state.update(status="loading", launcher_pid=launcher.pid)
        save_json(record, state)
        started = time.monotonic()
        next_events = started + 30
        while time.monotonic() - started < 600:
            if launcher.poll() is not None:
                raise RuntimeError("Guarded launcher stopped before readiness")
            if time.monotonic() >= next_events:
                lab.check_hardware_events(baseline)
                next_events = time.monotonic() + 30
            try:
                health = trial.request_json(ENDPOINT, "/health", timeout=3)
                models = trial.request_json(ENDPOINT, "/v1/models", timeout=3)
            except (OSError, ValueError):
                time.sleep(1)
                continue
            indic.validate_ready(health, models, profile["alias"])
            owned = owned_server_record(output, launcher)
            state["listener_ownership"] = assert_owned_listener(owned)
            state["native_process"] = owned
            break
        else:
            raise TimeoutError("Guarded load/readiness exceeded600seconds")
        state["load_seconds"] = time.monotonic() - started
        save_json(output / "props.json", trial.request_json(
            ENDPOINT, "/props", timeout=10))
        rendered = trial.request_json(
            ENDPOINT, "/apply-template",
            {"messages": [{"role": "user", "content": "hi"}]}, timeout=15)
        record_template_probe(output, profile, rendered, state)
        state["status"] = "greetings"
        save_json(record, state)
        for cache in (False, True):
            name = "hi-repeat" if cache else "hi-cold"
            state[name] = greeting(output, profile, launcher, cache,
                                   greeting_cap)
            save_json(record, state)
        if args.greeting_only:
            state["status"] = "greetings-collected"
        else:
            state["status"] = "collecting-indic"
            save_json(record, state)
            command = [sys.executable, "-u", str(COLLECTOR), "--endpoint",
                       ENDPOINT, "--model", profile["alias"], "--output",
                       str(output / "indic"), "--temperature", "0", "--seed",
                       "73", "--max-tokens", str(args.max_tokens),
                       "--deadline", str(args.deadline)]
            code = collect_child(command, output / "collector.log", launcher,
                                 output / "stop.request",
                                 8 * (args.deadline + 20) + 30)
            state["collector_returncode"] = code
            if code:
                state["status"] = "collection-stopped"
                state["reason"] = "Collector stopped; inspect raw receipts"
            else:
                state["collection"] = validate_collection(output / "indic")
                state["status"] = "collected"
    except BaseException as exc:
        state.update(status="failed", reason=f"{type(exc).__name__}: {exc}")
    finally:
        if launcher is not None:
            try:
                state["owned_stop"] = stop_server(output, launcher)
            except Exception as exc:
                state["cleanup_error"] = f"{type(exc).__name__}: {exc}"
                state["status"] = "cleanup-required"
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
        save_json(record, state)
    print(json.dumps({key: state.get(key) for key in
                      ("status", "reason", "cleanup_error", "hardware_error",
                       "load_seconds", "collection")}, indent=2))
    return 0 if state["status"] in {
        "collected", "greetings-collected"} else 2


def main(argv: Optional[List[str]] = None) -> int:
    """Require explicit runtime/model/profile/output/recovery identities."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", required=True)
    for name in ("runtime", "model-path", "output", "authorization"):
        parser.add_argument("--" + name, type=Path, required=True)
    parser.add_argument("--deadline", type=float, default=600)
    parser.add_argument("--max-tokens", type=int, default=1024)
    parser.add_argument("--greeting-max-tokens", type=int, default=64)
    parser.add_argument("--greeting-only", action="store_true")
    try:
        return execute(parser.parse_args(argv))
    except (OSError, ValueError, KeyError) as exc:
        print("Cannot start owned diagnostic: " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
