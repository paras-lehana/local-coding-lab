"""Source-only proposed full12 adapter; whole-source root review before use.

No collector, checker or generated source executes on import. Completed,
explicitly reviewed final code runs only in the pinned Linux namespace runner.
The public four-task adapter and frozen checks remain unchanged.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path
import re
import shutil
import sys

ROOT = Path(__file__).resolve().parents[2]
FIXTURE = "frozen-coding-v1-full12-reviewed"
TASKS = ("intervals", "ttl_lru", "dag", "csv_stream", "schedule", "inventory_fix",
         "multi_file", "sql_report", "sql_islands", "ts_validation", "js_pool", "js_merge")
LANGUAGES = ("python", "python", "python", "python", "python", "python",
             "multifile", "sql", "sql", "typescript", "javascript", "javascript")
EXPECTED = dict(zip(TASKS, (105, 34, 64, 120, 61, 10, 15, 20, 20, 26, 11, 8)))
PINS = {
    "suite": "d69a90527dc9939d32c7a7751bb080064fcc24acfeeef97ab8c1fada84bceea5",
    "python": "bf64b9d20732ba3dba8caf4a48012fad0d77719d5b44058790077b1738dd217c",
    "javascript": "8d82f5384f037ead61b9f3dd69db3ac07622059146905480ca83f49a019e19c2",
    "isolation": "a018e24f6143348c9e7e0d8f3abd0ef52b51d85643f59dd81a7feb7a2a5f0fe2",
}
HELPER_SHA = "c9b58e86affce4cae5d550c7717866c27c60b6a86085fc872ed96b15f6dab28e"
NODE_SHA = "67ca5783febb8bf85736c79fcdd92c8d6d465a0eb2a082672bcdfa76a506751c"
MAX_JSON = 4 * 1024**2


def require(condition, message):
    """Stop metadata drift before any generated code is exposed to a runtime."""
    if not condition:
        raise ValueError(message)


def digest(path):
    """Hash only explicitly selected trusted tools or small evidence files."""
    result = hashlib.sha256()
    with path.open("rb") as source:
        while block := source.read(1024**2):
            result.update(block)
    return result.hexdigest()


def read(path):
    """Read bounded regular JSON, accepting BOM bytes without changing hashes."""
    require(path.is_file() and not path.is_symlink() and path.stat().st_size <= MAX_JSON,
            "Need bounded regular JSON evidence")
    def pairs(items):
        output = {}
        for key, value in items:
            require(key not in output, "Duplicate JSON source key")
            output[key] = value
        return output
    def bad_constant(_value):
        raise ValueError("Nonfinite JSON source constant")
    with path.open("rb") as source:
        value = source.read(MAX_JSON + 1)
    require(len(value) <= MAX_JSON, "JSON changed beyond approved bound")
    return json.loads(value.decode("utf-8-sig"), object_pairs_hook=pairs, parse_constant=bad_constant)


def fingerprint(value):
    """Bind exact JSON types and controls rather than coercing values."""
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
        separators=(",", ":"), allow_nan=False).encode()).hexdigest()


def trusted_helpers():
    """Reuse only immutable data I/O helpers without changing its task globals."""
    path = ROOT / "experiments/coding/grade_reviewed.py"
    require(digest(path) == HELPER_SHA, "Pinned four-task helper changed")
    spec = importlib.util.spec_from_file_location("full12_frozen_io_helpers", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    require(module.PINS == PINS and tuple(module.TASKS) == ("intervals", "ttl_lru", "js_pool", "js_merge"),
            "Unexpected immutable helper constants")
    return module


def frozen_questions(path):
    """Extract literal prompts without importing or executing suite/check code."""
    require(digest(path) == PINS["suite"], "Frozen suite changed")
    tree = ast.parse(path.read_text(encoding="utf-8-sig"))
    values = [node.value for node in tree.body if isinstance(node, ast.Assign)
              and any(isinstance(target, ast.Name) and target.id == "TASKS" for target in node.targets)]
    require(len(values) == 1 and isinstance(values[0], ast.List), "Need one frozen task literal")
    questions = []
    for node in values[0].elts:
        require(isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                and node.func.id == "dict" and not node.args
                and all(entry.arg is not None for entry in node.keywords), "Unexpected task expression")
        questions.append({entry.arg: ast.literal_eval(entry.value) for entry in node.keywords})
    require(tuple(row["id"] for row in questions) == TASKS
            and tuple(row["language"] for row in questions) == LANGUAGES, "Frozen full12 order/route differs")
    return questions


def selected_source(content, selection):
    """Extract a root-reviewed final replacement; never repair or guess a fence."""
    if selection == {"kind": "whole-answer"}:
        require("```" not in content, "Fenced answer requires explicit fence index")
        return content.strip()
    require(set(selection) == {"kind", "index"} and selection["kind"] == "fence"
            and type(selection["index"]) is int and selection["index"] >= 0, "Need explicit source selection")
    blocks = re.findall(r"```(?:python|py|sql|json|typescript|ts|javascript|js)?\s*\n(.*?)```",
                        content, re.S | re.I)
    require(selection["index"] < len(blocks), "Reviewed fence not found")
    return blocks[selection["index"]].strip()


def classify(outcome, task):
    """Keep isolated limits, screening and broken grade delivery null."""
    blank = {"task_pass": None, "checks_passed": None, "checks_run": None}
    if outcome.get("status") == "timeout" or outcome.get("returncode") in {-9, -24}:
        return blank | {"status": "unscored-isolated-execution-limit"}
    if (outcome.get("status") != "exited" or type(outcome.get("returncode")) is not int
            or outcome.get("returncode") != 0):
        return blank | {"status": "unscored-infrastructure"}
    try:
        checks = json.loads(outcome["stdout"].strip().splitlines()[-1])
        entries = checks.get("checks")
        valid = (isinstance(entries, list) and bool(entries)
                 and all(isinstance(item, dict) and type(item.get("passed")) is bool for item in entries)
                 and type(checks.get("total")) is int and checks["total"] == len(entries)
                 and type(checks.get("passed")) is int
                 and checks["passed"] == sum(item["passed"] for item in entries))
    except (ValueError, KeyError, IndexError, AttributeError, TypeError):
        valid = False
    if not valid:
        return blank | {"status": "unscored-grader-output"}
    screening = ("disallowed import", "disallowed from-import", "introspection is not allowed",
                 "disallowed built-in", "Pure code task attempted an external or dynamic capability")
    if any(any(text in str(item.get("error", "")) for text in screening) for item in entries):
        return blank | {"status": "screening-review-required"}
    if task == "ts_validation":
        compilation = [item for item in entries if item.get("label") == "TypeScript strict compilation"]
        if len(compilation) != 1:
            return blank | {"status": "unscored-compiler-receipt"}
        if not compilation[0]["passed"]:
            diagnostic = str(compilation[0].get("error", "")).strip()
            launch_or_resource = ("eagain", "enomem", "etimedout", "heap out of memory",
                "allocation failed", "fatal error", "error: cannot find module", "module_not_found", "spawn ")
            if not diagnostic or any(marker in diagnostic.lower() for marker in launch_or_resource):
                return blank | {"status": "unscored-compiler-launch-or-resource"}
            if re.search(r"\berror TS[0-9]+:", diagnostic) is None:
                return blank | {"status": "unscored-compiler-unclassified-diagnostic"}
    passed = checks["passed"] == checks["total"]
    if checks["total"] > EXPECTED[task] or (passed and checks["total"] != EXPECTED[task]):
        return blank | {"status": "unscored-unexpected-check-count"}
    return {"status": "graded", "task_pass": passed, "checks_passed": checks["passed"],
            "checks_run": checks["total"], "all_frozen_checks_reached": checks["total"] == EXPECTED[task]}


def full_score(rows):
    """A full12 score needs observed outcomes for every exact task, not a subset."""
    complete = (tuple(row.get("task") for row in rows) == TASKS
                and all(row.get("status") == "graded" and type(row.get("task_pass")) is bool for row in rows))
    return sum(row["task_pass"] for row in rows) if complete else None


def verify_typescript(directory, manifest):
    """Verify every existing compiler source file; no archive extraction/install."""
    require(directory.is_dir() and not directory.is_symlink() and isinstance(manifest, list)
            and 0 < len(manifest) <= 1000, "Need reviewed TypeScript file closure")
    found = {}
    for path in directory.rglob("*"):
        require(not path.is_symlink(), "Compiler tree cannot contain redirects")
        require(path.is_dir() or path.is_file(), "Compiler tree cannot contain special filesystem objects")
        if path.is_file():
            found[path.relative_to(directory).as_posix()] = path
    names = [item.get("path") for item in manifest]
    require(all(isinstance(name, str) and name and "\\" not in name
                and not name.startswith("/") and all(part not in ("", ".", "..") for part in name.split("/"))
                for name in names) and len(set(names)) == len(names)
            and set(names) == set(found) and "tsc.js" in found, "Compiler inventory differs")
    total = 0
    for item in manifest:
        path = found[item["path"]]
        require(type(item.get("bytes")) is int and 0 < item["bytes"] <= 16 * 1024**2
                and path.stat().st_size == item["bytes"]
                and re.fullmatch(r"[a-f0-9]{64}", item.get("sha256", ""))
                and digest(path) == item["sha256"], "Reviewed compiler source bytes differ")
        total += item["bytes"]
    require(total <= 64 * 1024**2, "Compiler closure exceeds approved bound")
    return {"version": "5.9.3", "files": len(manifest), "bytes": total,
            "manifest_sha256": fingerprint(manifest)}


def reviewed_reasoning_cap(state, collected):
    """Permit only the separately recorded original1.7B GPU16K ON512 arm.

    This is a per-thinking-block request cap, never a new trained effort level.
    Missing/None override retains the original uncapped payload and control shape.
    """
    cap = state.get("reasoning_budget_request_override")
    parent = "diagnostic-frozen-coding-questions-reasoning-budget512"
    child = "diagnostic-reasoning-budget512"
    if cap is None:
        require("reasoning_budget_tokens" not in collected
                and state.get("cohort") != parent and collected.get("cohort") != child,
                "Mixed uncapped/capped collector provenance")
        return None
    profile = state.get("profile") or {}
    flags = profile.get("args")
    require(type(cap) is int and cap == 512
            and type(collected.get("reasoning_budget_tokens")) is int
            and collected["reasoning_budget_tokens"] == cap
            and state.get("cohort") == parent and collected.get("cohort") == child
            and state.get("collection", {}).get("raw_child_cohort") == child
            and state.get("collection", {}).get("parent_cohort") == parent,
            "Only exact typed512 state/collector cohort binding is supported")
    require(state.get("profile_name") == "qwen3-1.7b-q6-gpuall16k-f16-on-no-repack"
            and profile.get("model") == "qwen3-1.7b-q6"
            and profile.get("alias") == collected.get("model") == "qwen3-1.7b-q6-gpu16k-thinking-lab"
            and profile.get("qwen3_dense_control") == "gpu16k-f16-on"
            and fingerprint(profile.get("template_kwargs")) == fingerprint({"enable_thinking": True})
            and type(flags) is list and all(type(flag) is str for flag in flags),
            "Own original1.7B ON profile/template required for512")
    artifact = state.get("expected_model_spec") or {}
    require(fingerprint({key: artifact.get(key) for key in ("repo", "revision", "filename", "bytes", "sha256")})
            == fingerprint({"repo": "unsloth/Qwen3-1.7B-GGUF", "revision": "d7f544eead698dbd1f15126ef60b45a1e1933222",
                "filename": "Qwen3-1.7B-Q6_K.gguf", "bytes": 1417755200,
                "sha256": "6a9cadec4883df6f3efcf337103479dcc6a3efa9f5f8cc64a904dba57808207a"}),
            "Exact own1.7B Q6 artifact identity required for512")
    for name, expected in (("--gpu-layers", "29"), ("--ctx-size", "16384"),
                           ("--reasoning", "on"), ("--predict", "2048"),
                           ("--cache-type-k", "f16"), ("--cache-type-v", "f16")):
        require(flags.count(name) == 1 and flags.index(name) + 1 < len(flags)
                and flags[flags.index(name) + 1] == expected, "Own512 CLI mode/context differs")
    require(not any(flag in flags for flag in ("--reasoning-budget", "--reasoning-budget-tokens",
            "--no-kv-offload")), "Request512 cannot borrow a native cap or CPU cache arm")
    require(type(state.get("effective_context_tokens")) is int and state["effective_context_tokens"] == 16384
            and type(state.get("native_context_tokens")) is int and state["native_context_tokens"] == 40960
            and type(state.get("max_tokens")) is int and state["max_tokens"] == 2048
            and type(collected.get("max_tokens")) is int and collected["max_tokens"] == 2048
            and type(collected.get("temperature")) is float and collected["temperature"] == 0.0
            and type(collected.get("seed")) is int and collected["seed"] == 73
            and type(collected.get("deadline")) in (int, float) and collected["deadline"] == 1200
            and type(state.get("deadline_seconds_per_case")) in (int, float)
            and state["deadline_seconds_per_case"] == 1200
            and type(state.get("greeting_max_tokens")) is int and state["greeting_max_tokens"] == 1024,
            "Exact512 full12 context/sampling/output/deadline controls required")
    probe = state.get("native_template_probe") or {}
    prefix = "<|im_start|>user\nhi<|im_end|>\n<|im_start|>assistant\n"
    require(probe.get("status") == "exact-native-render-matched"
            and probe.get("model_catalog_id") == profile["model"]
            and probe.get("enable_thinking") is True and probe.get("reasoning_effort") is None
            and probe.get("rendered_prompt_sha256") == hashlib.sha256(prefix.encode()).hexdigest(),
            "Own original1.7B true native renderer receipt required")
    return cap


def review_plan(run, review):
    """Bind a finished full12 run and explicit whole-final-source approvals."""
    state_path, collect_path = run / "owned-coding.json", run / "coding/collect.json"
    state, collected = read(state_path), read(collect_path)
    stop = state.get("owned_stop") or {}
    require(review.get("fixture_id") == FIXTURE and review.get("approved_for_isolated_grading") is True
            and isinstance(review.get("reviewer"), str) and review["reviewer"].strip()
            and review.get("controller_sha256") == digest(state_path)
            and review.get("collector_sha256") == digest(collect_path)
            and state.get("collection", {}).get("receipt_sha256") == digest(collect_path)
            and state.get("finished_utc") and state.get("new_hardware_event") is False
            and state.get("hardware_error") is None and state.get("cleanup_error") is None
            and state.get("status") not in {"cleanup-required", "hardware-review-required"}
            and stop.get("receipt") == {"status": "requested_stop"} and stop.get("launcher_returncode") == 0
            and state.get("requested_tasks") == list(TASKS), "Need exact reviewed finished owned full12 run")
    stopped = list((run / "server/runs").glob("*/stop.json"))
    require(len(stopped) == 1 and digest(stopped[0]) == stop.get("receipt_sha256")
            and read(stopped[0]) == stop["receipt"], "Actual owned stop receipt differs")
    require(state.get("suite_sha256") == collected.get("suite_sha256") == PINS["suite"], "Suite pin differs")
    profile = ROOT / "profiles" / (state["profile_name"] + ".json")
    require(re.fullmatch(r"[a-z0-9]+(?:[.-][a-z0-9]+)*", state["profile_name"])
            and digest(profile) == state["profile_sha256"] == review.get("profile_sha256")
            and fingerprint(read(profile)) == fingerprint(state["profile"]), "Exact reviewed profile differs")
    reasoning_cap = reviewed_reasoning_cap(state, collected)
    controls = {key: state.get(key) for key in (
        "profile_name", "cohort", "max_tokens", "deadline_seconds_per_case", "request_sampling",
        "effective_context_tokens", "native_context_tokens")}
    if reasoning_cap is not None:
        controls["reasoning_budget_request_override"] = reasoning_cap
    require(fingerprint(review.get("recorded_controls")) == fingerprint(controls),
            "Reviewed collector controls differ")
    questions = frozen_questions(run / "frozen-suite.py")
    require(collected.get("questions") == questions, "Selected full12 prompts differ")
    deadline = collected.get("deadline")
    require(type(deadline) in (int, float) and math.isfinite(deadline) and 0 < deadline <= 21600
            and deadline == state.get("deadline_seconds_per_case")
            and (deadline <= 1200 or collected.get("cohort") == "extended-diagnostic")
            and collected.get("max_tokens") == state.get("max_tokens"), "Recorded case budget differs")
    # The launcher's integer default is parsed as a float by the collector.
    sampling = state.get("request_sampling")
    temperature = collected.get("temperature")
    require(isinstance(sampling, dict)
            and type(sampling.get("temperature")) in (int, float)
            and type(temperature) in (int, float)
            and sampling["temperature"] == temperature,
            "Recorded temperature differs")
    expected_sampling = {"temperature": temperature, "top_p": 0.95,
                         "top_k": 20, "min_p": 0, "seed": collected.get("seed")}
    require(type(collected["max_tokens"]) is int and collected["max_tokens"] > 0
            and fingerprint(sampling | {"temperature": temperature})
            == fingerprint(expected_sampling), "Recorded sampling/cap differs")
    raw_rows = collected.get("tasks", [])
    require(isinstance(raw_rows, list) and tuple(row.get("task") for row in raw_rows) == TASKS[:len(raw_rows)],
            "Collected full12 task order differs")
    rows = []
    for index, task in enumerate(TASKS):
        row = {"task": task, "language": LANGUAGES[index], "status": "unscored", "task_pass": None,
               "checks_passed": None, "checks_run": None, "expected_frozen_checks": EXPECTED[task]}
        rows.append(row)
        if index >= len(raw_rows):
            row["reason"] = "not-run"
            continue
        entry = raw_rows[index]
        request_path, response_path = run / "coding/requests" / (task + ".json"), run / "coding/responses" / (task + ".json")
        request = read(request_path)
        expected = {"model": collected["model"], "stream": True, "stream_options": {"include_usage": True},
                    "max_tokens": collected["max_tokens"], "temperature": collected["temperature"], "top_p": 0.95,
                    "top_k": 20, "min_p": 0, "seed": collected["seed"], "cache_prompt": False,
                    "messages": [{"role": "user", "content": questions[index]["prompt"]}]}
        if reasoning_cap is not None:
            expected["reasoning_budget_tokens"] = reasoning_cap
        require(request.get("endpoint") == "http://127.0.0.1:8081/v1" and request.get("deadline") == deadline
                and fingerprint(request.get("payload")) == fingerprint(expected), "Exact frozen request differs")
        row["request_sha256"] = digest(request_path)
        if not response_path.exists():
            row["reason"] = "response-missing-unscored"
            continue
        response = read(response_path)
        row["response_sha256"] = digest(response_path)
        choices = response.get("choices") or []
        choice = choices[0] if len(choices) == 1 else {}
        message, benchmark = choice.get("message") or {}, response.get("benchmark") or {}
        wall = entry.get("wall_seconds")
        reported_input = (response.get("usage") or {}).get("prompt_tokens")
        if reported_input is not None:
            require(type(reported_input) is int and reported_input == state.get("input_tokens", {}).get(task),
                    "Recorded input calibration differs")
        if (entry.get("error") or benchmark.get("error") or entry.get("finish_reason") != "stop"
                or choice.get("finish_reason") != "stop" or type(wall) not in (int, float)
                or not math.isfinite(wall) or not 0 <= wall <= deadline
                or not isinstance(message.get("content"), str) or not message["content"].strip() or message.get("tool_calls")
                or type(reported_input) is not int):
            row["reason"] = "incomplete-or-failed-transport"
            continue
        approval = review.get("tasks", {}).get(task, {})
        if approval.get("approved_for_isolated_grading") is not True:
            row["reason"] = "source-review-pending"
            continue
        require(approval.get("whole_final_source_reviewed") is True
                and approval.get("response_sha256") == row["response_sha256"]
                and approval.get("request_sha256") == row["request_sha256"], "Whole final source review differs")
        source = selected_source(message["content"], approval["selection"])
        require(source and hashlib.sha256(source.encode()).hexdigest() == approval.get("source_sha256"),
                "Reviewed extracted source changed")
        row.update(status="reviewed-ready", source=source, source_sha256=approval["source_sha256"], selection=approval["selection"])
    return state, rows


def execute(args):
    """Run sequentially only after root review and all inference engines stop."""
    require(sys.platform == "linux" and shutil.which("bwrap"), "Existing Linux/WSL bubblewrap required; no host fallback")
    run, output = args.run.resolve(), args.output.resolve()
    require(output.is_relative_to(run) and output != run and not output.exists(), "Need fresh grading subdirectory")
    require(digest(args.review) == args.review_sha256, "Root-reviewed manifest bytes differ")
    review = read(args.review)
    state, rows = review_plan(run, review)
    helper = trusted_helpers()
    sources = {"suite": ROOT / "benchmarks/checks/coding-v1/suite.py", "python": args.python_evaluator.resolve(),
               "javascript": args.js_evaluator.resolve(), "isolation": ROOT / "scripts/run_isolated.py"}
    helper.validate_grader_names(sources)
    for name, path in sources.items():
        require(path.is_file() and not path.is_symlink() and digest(path) == PINS[name], "Pinned grading source differs")
    runtime = review.get("runtime_pins") or {}
    require(args.node.is_file() and not args.node.is_symlink() and runtime.get("node_sha256") == NODE_SHA
            and digest(args.node) == NODE_SHA, "Exact reviewed Linux Node required")
    ts_metadata = verify_typescript(args.typescript, runtime.get("typescript_files_sha256"))
    sys.path.insert(0, str(sources["isolation"].parent))
    from run_isolated import base_command, bounded
    output.mkdir()
    record = {"fixture_id": FIXTURE, "status": "grading", "raw_parent_cohort": state["cohort"],
              "review_sha256": digest(args.review), "controller_sha256": digest(run / "owned-coding.json"),
              "adapter_sha256": digest(Path(__file__)), "grader_pins": PINS, "node_sha256": NODE_SHA,
              "typescript_closure": ts_metadata, "overall_twelve_task_score": None, "weighted_campaign_score": None,
              "tasks": [{key: value for key, value in row.items() if key != "source"} for row in rows]}
    for item in record["tasks"]:
        if item["status"] == "reviewed-ready":
            item["status"] = "unscored-isolation-pending"
    current = None
    try:
        for row, item in zip(rows, record["tasks"]):
            current = item
            if row["status"] != "reviewed-ready":
                continue
            folder = output / row["task"]
            folder.mkdir()
            selected = folder / "selected-response.json"
            helper.save(selected, {"choices": [{"message": {"content": row["source"]}}]})
            js, ts = row["language"] in {"javascript", "typescript"}, row["language"] == "typescript"
            files = [sources["javascript"]] if ts else ([sources["javascript"], selected] if js else [sources["suite"], sources["python"], selected])
            base = base_command(files)
            answer = "/work/selected-response.json"
            if js:
                base += ["--ro-bind", str(args.node.resolve()), "/node"]
            if ts:
                answer = "/tmp/answer/selected-response.json"
                base += ["--dir", "/tmp/answer", "--ro-bind", str(selected), answer,
                         "--ro-bind", str(args.typescript.resolve()), "/typescript", "--setenv", "TSC", "/typescript/tsc.js"]
            names = sorted(path.name for path in files)
            outside_net = os.readlink("/proc/self/ns/net")
            allowed = {"HOME", "PATH", "LC_CTYPE", "PWD"} | ({"TSC"} if ts else set())
            probe = ("import json,os,pathlib; "
                     "assert all(not pathlib.Path(p).exists() for p in ['/home','/mnt','/root']); "
                     f"assert os.readlink('/proc/self/ns/net') != {outside_net!r}; "
                     f"assert set(os.environ) <= {allowed!r}; "
                     f"assert sorted(p.name for p in pathlib.Path('/work').iterdir()) == {names!r}; "
                     "assert all(os.statvfs(p).f_flag & os.ST_RDONLY for p in pathlib.Path('/work').iterdir()); "
                     + ("assert os.environ.get('TSC') == '/typescript/tsc.js'; "
                        "assert sorted(p.name for p in pathlib.Path('/tmp/answer').iterdir()) == ['selected-response.json']; "
                        "assert os.statvfs('/tmp/answer/selected-response.json').f_flag & os.ST_RDONLY; " if ts else "")
                     + "print(json.dumps({'namespace_probe': True}))")
            proof = bounded(base + ["/usr/bin/python3", "-B", "-c", probe])
            helper.save(folder / "probe.json", proof)
            if proof["status"] != "exited" or proof["returncode"] != 0 or proof["stdout"].strip() != '{"namespace_probe": true}':
                item["status"], record["status"] = "unscored-isolation-preflight", "stopped-isolation-preflight"
                break
            if ts:
                version = bounded(base + ["/node", "--max-old-space-size=384", "/typescript/tsc.js", "--version"],
                                  address_space_mib=8192, cpu_seconds=60, wall_seconds=90)
                helper.save(folder / "compiler-probe.json", version)
                if version["status"] != "exited" or version["returncode"] != 0 or version["stdout"].strip() != "Version 5.9.3":
                    item["status"], record["status"] = "unscored-compiler-preflight", "stopped-compiler-preflight"
                    break
            limits = dict(address_space_mib=8192, cpu_seconds=60, wall_seconds=90) if js else dict(address_space_mib=768, cpu_seconds=20, wall_seconds=40)
            command = base + (["/node", "--max-old-space-size=384", "/work/evaluate_js.cjs"] if js else ["/usr/bin/python3", "-B", "/work/evaluate.py"])
            outcome = bounded(command + [row["task"], answer], **limits)
            helper.save(folder / "outcome.json", outcome | {"limits": limits})
            item.update(classify(outcome, row["task"]), isolated_status=outcome["status"], isolated_returncode=outcome["returncode"],
                        outcome_sha256=digest(folder / "outcome.json"), probe_sha256=digest(folder / "probe.json"))
    except BaseException as exc:
        if current is not None and current["status"] != "graded":
            current["status"] = "unscored-infrastructure-exception"
        record.update(status="stopped-infrastructure-exception", exception_type=type(exc).__name__, reason=str(exc))
        raise
    finally:
        if record["status"] == "grading":
            record["status"] = "finished-reviewed-full12-attempt"
        record["overall_twelve_task_score"] = full_score(record["tasks"])
        record["graded_task_count"] = sum(row["status"] == "graded" for row in record["tasks"])
        helper.save(output / "reviewed-full12-grades.json", record)
    return record["status"] == "finished-reviewed-full12-attempt"


def main():
    """Require exact reviewed inputs; no installation or automatic fallback."""
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("run", "review", "output", "python-evaluator", "js-evaluator", "node", "typescript"):
        parser.add_argument("--" + name, type=Path, required=True)
    parser.add_argument("--review-sha256", required=True)
    return 0 if execute(parser.parse_args()) else 2


if __name__ == "__main__":
    raise SystemExit(main())
