"""Compare archived native answers to one exact user message, offline.

Give audit_case the original request file and the expected message list.
It opens only the local sibling output and enclosing native Job evidence.
No request is dispatched, and no reasoning or answer content is returned.
"""

from hashlib import sha256
import json
from math import isfinite
from pathlib import Path
from typing import Any


def canonical_hash(data: Any) -> str:
    """Match the lab's canonical command and decoded message fingerprints."""
    body = json.dumps(data, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), allow_nan=False)
    return sha256(body.encode("utf-8")).hexdigest()


def _require(value: bool, problem: str) -> None:
    if not value:
        raise ValueError(problem)


def _digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def _load(path: Path) -> Any:
    return json.loads(path.read_bytes())


def literal_outcome(expected: str, choice: dict, wire: dict,
                    deadline: float | None) -> str:
    """Classify only completed visible replies. Never trim or repair them."""
    _require(isinstance(expected, str) and bool(expected), "Empty target")
    finish = choice.get("finish_reason")
    message = choice.get("message", {})
    visible = message.get("content")
    _require(visible is None or isinstance(visible, str), "Unexpected content")
    if deadline is not None:
        elapsed = wire.get("wall_seconds")
        _require(all(type(n) in (float, int) and isfinite(n) and n > 0
                     for n in (elapsed, deadline)), "Missing or invalid time")
        if elapsed > deadline:
            return "late"
    if finish == "length":
        return "limited"
    if finish != "stop" or message.get("tool_calls"):
        return "unfinished"
    if not visible:
        return "empty"
    if wire.get("error"):
        return "worker-error"
    if visible == expected:
        return "exact"
    if visible.strip() == expected:
        return "extra-whitespace"
    if expected in visible:
        return "extra-text"
    return "changed"


def _scope(request: Path) -> Path:
    """Require the Job to be colocated with the case or its direct parent."""
    for base in (request.parent, request.parent.parent):
        if (base / "native/receipt.json").is_file():
            return base
    raise ValueError("Missing native Job receipt")


def _verify_job(base: Path, alias: str) -> tuple[dict, list, str]:
    receipt = base / "native/receipt.json"
    job = _load(receipt)
    _require(job.get("resumed") is True
             and job.get("owned_job_empty") is True
             and job.get("owned_process_exited") is True
             and job.get("cleanup_errors") == [], "Unclosed native Job")
    argv = _load(base / "command.json")
    _require(isinstance(argv, list)
             and canonical_hash(argv) == job["argv_sha256"]
             and "--alias" in argv and argv[argv.index("--alias") + 1] == alias,
             "Native command differs")
    _require(_load(base / "events-before.json")
             == _load(base / "events-after.json"), "Event history changed")
    return job, argv, _digest(receipt)


def _case(result: dict, request: Path, request_hash: str) -> dict:
    """Separate earlier name-only cases from exact request digest matches."""
    cases = result["cases"]
    matches = [row for row in cases.values()
               if row.get("request_sha256") == request_hash]
    if not matches:
        name = request.name.removesuffix(".request.json")
        row = cases.get(name, {})
        _require(bool(row) and "request_sha256" not in row,
                 "Request digest differs")
        return row
    _require(len(matches) == 1, "Ambiguous request digest")
    return matches[0]


def audit_case(request: Path, messages: list[dict], expected: str) -> dict:
    """Verify one native case. Label limits, missing data and legacy pins."""
    _require(request.name == "request.json"
             or request.name.endswith(".request.json"), "Not a request")
    packet = _load(request)
    payload = packet.get("payload", packet)
    _require(bool(messages) and payload["messages"] == messages,
             "Different messages")
    base = _scope(request)
    job, argv, receipt_hash = _verify_job(base, payload["model"])
    result = base / "result.json"
    digest = _digest(request)
    row = _case(_load(result), request, digest)
    reply = request.with_name(request.name[:-len("request.json")]
                              + "response.json")
    evidence = {
        "request_sha256": digest, "job_sha256": receipt_hash,
        "result_sha256": _digest(result),
        "command_sha256": job["argv_sha256"],
        "message_sha256": canonical_hash(messages),
        "original_request_pinned": row.get("request_sha256") == digest,
        "deadline_s": packet.get("deadline"),
        "scope_stop": job["stop_reason"],
        "max_tokens": payload.get("max_tokens"),
        "seed": payload.get("seed"),
        "temperature": payload.get("temperature"),
        "requested_template_thinking":
            payload.get("chat_template_kwargs", {}).get("enable_thinking"),
        "requested_budget": payload.get("reasoning_budget_tokens"),
        "requested_template_effort":
            payload.get("chat_template_kwargs", {}).get("reasoning_effort"),
        "requested_budget_message": "reasoning_budget_message" in payload,
    }
    for option in ("ctx-size", "cache-type-k", "cache-type-v", "gpu-layers",
                   "reasoning", "reasoning-effort", "reasoning-budget"):
        flag = "--" + option
        if flag in argv:
            evidence[option] = argv[argv.index(flag) + 1]
    if not reply.exists():
        _require(not row.get("response_sha256")
                 and not row.get("finish_reason") and not row.get("finish")
                 and row.get("status") in {
                     "incomplete", "infrastructure_error", "deadline"},
                 "Missing previously recorded response")
        return evidence | {"outcome": "no-response", "finish": None,
                           "recorded_status": row["status"]}
    response = _load(reply)
    _require(len(response["choices"]) == 1, "Ambiguous response")
    choice = response["choices"][0]
    wire = response.get("benchmark", {})
    visible = choice["message"].get("content") or ""
    pinned = row.get("response_sha256")
    reply_hash = _digest(reply)
    if pinned is not None:
        _require(reply_hash == pinned, "Response digest differs")
    else:
        _require(evidence["original_request_pinned"] and bool(wire)
                 and row["visible"] == visible and row["wire"] == wire
                 and row["timings"] == response["timings"],
                 "Response fields differ")
    finish = choice["finish_reason"]
    _require(finish == row.get("finish", row.get("finish_reason"))
             and response["usage"] == row["usage"]
             and wire.get("finish_reason", finish) == finish,
             "Finish or usage differs")
    return evidence | {
        "response_sha256": reply_hash,
        "response_binding": "sha256" if pinned else "original-fields",
        "visible_sha256": sha256(visible.encode()).hexdigest(),
        "outcome": literal_outcome(expected, choice, wire,
                                   evidence["deadline_s"]),
        "finish": finish, "input_tokens": response["usage"]["prompt_tokens"],
        "output_tokens": response["usage"]["completion_tokens"],
        "wall_s": wire.get("wall_seconds", row.get("wall_seconds")),
        "first_visible_s": wire.get("first_content_seconds"),
    }
