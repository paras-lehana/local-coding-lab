"""Collect independent Indic questions through the existing streamed worker.

The coordinator owns the guarded server. This client never launches/stops a
server, grades an answer, executes generated code, or reads the grader rubric.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess
import sys
import time
from typing import Any
import urllib.parse
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import benchmark  # noqa: E402

CASES = ROOT / "benchmarks/fixtures/indic-v1/cases.json"
WORKER = ROOT / "experiments/flint/collect_coding.py"


def digest(path: Path) -> str:
    """Hash small evidence/code files, never model weights."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save_json(path: Path, value: Any) -> None:
    """Replace only an owned receipt, atomically within the fresh run folder."""
    temporary = path.with_name(path.name + ".tmp")
    with temporary.open("x", encoding="utf-8", newline="\n") as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2, allow_nan=False)
        handle.write("\n")
    temporary.replace(path)


def validate_settings(endpoint: str, model: str, deadline: float,
                      temperature: float, max_tokens: int) -> str:
    """Reject external endpoints, nonfinite controls and ambiguous aliases."""
    endpoint = benchmark.validate_endpoint(endpoint)
    if urllib.parse.urlsplit(endpoint).port != 8081:
        raise ValueError("Indic collector requires the owned loopback port8081")
    if not model or model.strip() != model or any(c.isspace() for c in model):
        raise ValueError("Provide one exact model alias without whitespace")
    if not math.isfinite(deadline) or not 0 < deadline <= 1200:
        raise ValueError("Diagnostic deadline must be finite and within1..1200s")
    if not math.isfinite(temperature) or not 0 <= temperature <= 2:
        raise ValueError("Temperature must be finite and within0..2")
    if not 1 <= max_tokens <= 32768:
        raise ValueError("max_tokens must be within1..32768")
    return endpoint


def load_cases(path: Path = CASES) -> list[dict[str, str]]:
    """Read question-only public cases; never load expected answers or rubric."""
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("fixture_id") != "indic-v1" or data.get("version") != 1:
        raise ValueError("Unsupported question fixture")
    cases = data.get("cases")
    if not isinstance(cases, list) or len(cases) != 8:
        raise ValueError("Expected the eight Indic questions")
    seen = set()
    for case in cases:
        if not isinstance(case, dict) or set(case) != {"id", "prompt"}:
            raise ValueError("Question objects may contain only id and prompt")
        case_id, prompt = case["id"], case["prompt"]
        if (not isinstance(case_id, str)
                or not re.fullmatch(r"INDIC-\d{2}-[a-z-]+", case_id)
                or case_id in seen):
            raise ValueError("Invalid or duplicate case ID")
        if not isinstance(prompt, str) or not prompt.strip():
            raise ValueError("Empty/nontext question")
        seen.add(case_id)
    return cases


def make_payload(prompt: str, model: str, *, seed: int = 73,
                 temperature: float = 0, max_tokens: int = 1024) -> dict:
    """Create one user-only request without prior answers, tools or checks."""
    return {
        "model": model, "stream": True,
        "stream_options": {"include_usage": True},
        "max_tokens": max_tokens, "temperature": temperature,
        "top_p": 1.0, "top_k": 0, "min_p": 0,
        "seed": seed, "cache_prompt": False,
        "messages": [{"role": "user", "content": prompt}],
    }


def validate_ready(health: Any, models: Any, alias: str) -> None:
    """Require ready health and the exact advertised alias before each turn."""
    if not isinstance(health, dict) or health.get("status") != "ok":
        raise ValueError("Server health is not ready")
    entries = models.get("data") if isinstance(models, dict) else None
    if not isinstance(entries, list) or not any(
            isinstance(item, dict) and item.get("id") == alias
            for item in entries):
        raise ValueError("Requested alias is absent from /v1/models")


def check_endpoint(endpoint: str, alias: str, output: Path) -> None:
    """Save bounded health/alias observations without proxies or redirects."""
    opener = urllib.request.build_opener(
        urllib.request.ProxyHandler({}), benchmark.NoRedirect())
    result: dict[str, Any] = {"model": alias, "checks": []}
    started = time.monotonic()
    try:
        for url in (endpoint.removesuffix("/v1") + "/health",
                    endpoint + "/models"):
            request_started = time.monotonic()
            with opener.open(url, timeout=5) as response:
                raw = response.read(1024 * 1024 + 1)
                if len(raw) > 1024 * 1024:
                    raise ValueError("Preflight response exceeds1MiB")
                body = json.loads(raw.decode("utf-8"))
                result["checks"].append({
                    "url": url, "http_status": response.status,
                    "body": body, "sha256": hashlib.sha256(raw).hexdigest(),
                    "seconds": time.monotonic() - request_started,
                })
        validate_ready(result["checks"][0]["body"],
                       result["checks"][1]["body"], alias)
        result["ready"] = True
    except Exception as exc:
        result["ready"] = False
        result["error"] = f"{type(exc).__name__}: {exc}"
        raise
    finally:
        result["wall_seconds"] = time.monotonic() - started
        save_json(output, result)


def classify_response(body: Any, worker_error: str | None) -> dict:
    """Recognize only nonempty, tool-free stop output as a completed answer."""
    result = {"status": "infrastructure_error", "answer": "",
              "finish_reason": None, "error": worker_error}
    choice = None
    if isinstance(body, dict):
        choices = body.get("choices")
        if isinstance(choices, list) and len(choices) == 1:
            choice = choices[0]
    if not isinstance(choice, dict):
        result["error"] = worker_error or "missing_or_invalid_response"
        if worker_error in {"whole_prompt_deadline", "collector_interrupted"}:
            result["status"] = "incomplete"
        return result
    message = choice.get("message")
    if not isinstance(message, dict):
        result["error"] = worker_error or "invalid_message"
        return result
    content = message.get("content")
    if isinstance(content, str):
        result["answer"] = content
    result["finish_reason"] = choice.get("finish_reason")
    details = body.get("benchmark")
    declared_error = (details.get("error")
                      if isinstance(details, dict) else None)
    result["error"] = worker_error or declared_error
    if worker_error in {"whole_prompt_deadline", "collector_interrupted"}:
        result["status"] = "incomplete"
    elif (declared_error in {"unexpected_finish_reason",
                             "empty_or_tool_only_answer"}
          and worker_error in {None, "worker_exit_2"}):
        result["status"] = "incomplete"
    elif result["error"]:
        result["status"] = "infrastructure_error"
    elif (result["finish_reason"] == "stop" and isinstance(content, str)
          and content.strip() and not message.get("tool_calls")):
        result["status"] = "complete"
    else:
        result["status"] = "incomplete"
        result["error"] = "output_limit_or_empty_or_nonfinal_answer"
    return result


def run_worker(request: Path, deadline: float) -> tuple[int | None, str | None]:
    """Bound only this owned network-worker process; never kill the server."""
    started = time.monotonic()
    with request.with_suffix(".worker.log").open("xb") as log:
        child = subprocess.Popen(
            [sys.executable, str(WORKER), "--worker", str(request)],
            stdout=log, stderr=log,
            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
        )
        try:
            remaining = max(0, deadline - (time.monotonic() - started))
            code = child.wait(timeout=remaining)
            if time.monotonic() - started > deadline:
                return code, "whole_prompt_deadline"
            return code, f"worker_exit_{code}" if code else None
        except subprocess.TimeoutExpired:
            child.kill()
            child.wait(timeout=5)
            return child.returncode, "whole_prompt_deadline"
        except BaseException:
            if child.poll() is None:
                child.kill()
                child.wait(timeout=5)
            raise


def collect(args: argparse.Namespace) -> int:
    """Collect until the first error/incompletion; preserve remaining IDs unrun."""
    endpoint = validate_settings(args.endpoint, args.model, args.deadline,
                                 args.temperature, args.max_tokens)
    cases = load_cases()
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=False)
    for name in ("requests", "responses", "preflight"):
        (output / name).mkdir()
    answers: dict[str, Any] = {"fixture_id": "indic-v1", "answers": {}}
    manifest: dict[str, Any] = {
        "fixture_id": "indic-v1", "cohort": "diagnostic",
        "model": args.model, "endpoint": endpoint,
        "temperature": args.temperature, "seed": args.seed,
        "max_tokens": args.max_tokens, "deadline_seconds": args.deadline,
        "cache_prompt": False, "independent_user_prompts": True,
        "collector_sha256": digest(Path(__file__)),
        "worker_sha256": digest(WORKER),
        "stream_client_sha256": digest(ROOT / "benchmark.py"),
        "questions_sha256": digest(CASES), "questions": cases,
        "server_lifecycle": "external guarded coordinator",
        "grading": "not performed", "tasks": [],
        "not_run": [case["id"] for case in cases],
    }
    save_json(output / "collect.json", manifest)
    save_json(output / "answers.json", answers)
    for index, case in enumerate(cases):
        case_id = case["id"]
        response = output / "responses" / f"{case_id}.json"
        request = output / "requests" / f"{case_id}.json"
        request_spec = {
            "endpoint": endpoint, "deadline": args.deadline,
            "response_file": str(response),
            "payload": make_payload(
                case["prompt"], args.model, seed=args.seed,
                temperature=args.temperature, max_tokens=args.max_tokens),
        }
        save_json(request, request_spec)
        row: dict[str, Any] = {"id": case_id, "request_sha256": digest(request)}
        row["payload_sha256"] = hashlib.sha256(json.dumps(
            request_spec["payload"], ensure_ascii=True,
            sort_keys=True).encode("utf-8")).hexdigest()
        started = time.monotonic()
        worker_error = None
        try:
            check_endpoint(endpoint, args.model,
                           output / "preflight" / f"{case_id}.json")
            inference_started = time.monotonic()
            code, worker_error = run_worker(request, args.deadline)
            row["worker_exit_code"] = code
            row["request_wall_seconds"] = time.monotonic() - inference_started
        except KeyboardInterrupt:
            worker_error = "collector_interrupted"
        except Exception as exc:
            worker_error = f"{type(exc).__name__}: {exc}"
        body = None
        if response.exists():
            row["response_sha256"] = digest(response)
            try:
                body = json.loads(response.read_text(encoding="utf-8"))
            except (ValueError, UnicodeError) as exc:
                worker_error = worker_error or f"invalid_response:{exc}"
        receipt = classify_response(body, worker_error)
        answers["answers"][case_id] = receipt
        row.update({key: value for key, value in receipt.items()
                    if key != "answer"})
        row["wall_seconds_including_preflight"] = time.monotonic() - started
        row["answer_sha256"] = hashlib.sha256(
            receipt["answer"].encode("utf-8")).hexdigest()
        if isinstance(body, dict):
            row["usage"] = body.get("usage")
            row["timings"] = body.get("timings")
            row["stream_benchmark"] = body.get("benchmark")
        events = request.with_suffix(".events.jsonl")
        if events.exists():
            row["events_sha256"] = digest(events)
        manifest["tasks"].append(row)
        manifest["not_run"] = [item["id"] for item in cases[index + 1:]]
        save_json(output / "answers.json", answers)
        if receipt["status"] != "complete":
            manifest["stop_reason"] = receipt["error"] or receipt["status"]
            manifest["next_action"] = (
                "Coordinator must inspect server cancellation/liveness before "
                "another request; collector does not stop or restart server."
            )
        save_json(output / "collect.json", manifest)
        print(case_id, receipt["status"], flush=True)
        if receipt["status"] != "complete":
            return 2
    return 0


def main(argv: list[str] | None = None) -> int:
    """Parse declared sampling and output settings without changing server state."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--endpoint", default="http://127.0.0.1:8081/v1")
    parser.add_argument("--model", required=True)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--temperature", type=float, default=0)
    parser.add_argument("--seed", type=int, default=73)
    parser.add_argument("--max-tokens", type=int, default=1024)
    parser.add_argument("--deadline", type=float, default=600)
    args = parser.parse_args(argv)
    try:
        return collect(args)
    except (OSError, ValueError) as exc:
        parser.exit(2, f"Cannot collect Indic questions: {exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())
