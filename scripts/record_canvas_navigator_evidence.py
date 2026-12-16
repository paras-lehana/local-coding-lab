"""Seal source delivery and saved bytes for a completed Canvas editor turn."""
import argparse
from datetime import datetime
import json
from pathlib import Path

from prepare_canvas_navigator_trial import LOCAL, digest, git, read_frozen, write_receipt

MAX_WIRE_BYTES = 64 * 1024 * 1024
FILE_PATH_FIELDS = ("filepath", "filePath", "path")


def read_wire(path):
    if path.resolve(strict=True) != path or path.stat().st_size > MAX_WIRE_BYTES:
        raise ValueError(f"Invalid capture file: {path.name}")
    return path.read_bytes()


def text_parts(message):
    content = message.get("content")
    if isinstance(content, str):
        yield content
    elif isinstance(content, list):
        for part in content:
            if part.get("type") == "text" and isinstance(part.get("text"), str):
                yield part["text"]


def read_file_request(function):
    """Identify the requested file and all other tool arguments."""
    if function.get("name") != "read_file":
        return None
    try:
        args = json.loads(function.get("arguments") or "{}")
    except (TypeError, ValueError):
        return None
    if not isinstance(args, dict):
        return None
    path_args = [args[key] for key in FILE_PATH_FIELDS if key in args]
    if any(not isinstance(path, str) or not path for path in path_args):
        return None
    paths = {path.replace("\\", "/") for path in path_args}
    if len(paths) != 1:
        return None
    options = {key: value for key, value in args.items() if key not in FILE_PATH_FIELDS}
    return paths.pop(), json.dumps(options, sort_keys=True, separators=(",", ":"))


def read_file_path(function):
    request = read_file_request(function)
    return request[0] if request is not None else None


def completed_message(body):
    """Decode the visible final and tool calls from the exact response body."""
    if body.lstrip().startswith(b"{"):
        choice, = json.loads(body)["choices"]
        message = choice["message"]
        return (choice["finish_reason"], "".join(text_parts(message)),
                message.get("tool_calls") or [])

    finish = None
    content = []
    calls = {}
    events = [line[6:] for line in body.splitlines() if line.startswith(b"data: ")]
    if not events or events[-1] != b"[DONE]":
        raise ValueError("The streamed response has no terminal marker")
    for event in events[:-1]:
        for choice in json.loads(event).get("choices", []):
            if choice.get("index") != 0:
                raise ValueError("The trial expects one output choice")
            if choice.get("finish_reason"):
                finish = choice["finish_reason"]
            delta = choice.get("delta") or {}
            if delta.get("content"):
                content.append(delta["content"])
            for item in delta.get("tool_calls") or []:
                call = calls.setdefault(item["index"], {
                    "id": None, "function": {"name": "", "arguments": ""},
                })
                if item.get("id"):
                    if call["id"] not in (None, item["id"]):
                        raise ValueError("Conflicting response tool IDs")
                    call["id"] = item["id"]
                for key, text in (item.get("function") or {}).items():
                    if key in ("name", "arguments") and text:
                        call["function"][key] += text
    if finish is None:
        raise ValueError("The streamed response has no finish reason")
    return finish, "".join(content), [call for call in calls.values() if call["id"]]


def completed_response(body):
    """Reduce a verified server response to the existing Canvas evidence fields."""
    finish, text, calls = completed_message(body)
    return finish, bool(text.strip()), {
        call["id"]: read_file_path(call["function"]) for call in calls
    }


def matches_file_return(parts: tuple[str, ...], path: str, expected: str) -> bool:
    """Match the exact plain-text or wrapped file body sent to the model."""
    for part in parts:
        if part == expected:
            return True
        try:
            wrapped = json.loads(part)
        except ValueError:
            continue
        if (isinstance(wrapped, dict) and wrapped.get("path") == path
                and wrapped.get("content") == expected):
            return True
    return False


def match_deliveries(messages, prompt, expected, server_calls, read_returns=None):
    user_index = next((idx for idx in range(len(messages) - 1, -1, -1)
                       if messages[idx]["role"] == "user"), None)
    if user_index is None:
        raise ValueError("Current user turn is missing")
    current = messages[user_index:]
    user_texts = list(text_parts(current[0]))
    if not any(prompt in text for text in user_texts):
        raise ValueError("The current request does not contain the expected trial prompt")
    attachments = set()
    for path, text in expected.items():
        labels = (path, path.replace("/", "\\"))
        if any(f"```{label}\n{text}\n```" in part for label in labels for part in user_texts):
            attachments.add(path)

    in_history = {}
    reads = set()
    for message in current[1:]:
        if message["role"] == "assistant":
            for tool in message.get("tool_calls") or []:
                identifier = tool.get("id")
                if identifier not in server_calls:
                    continue
                if identifier in in_history:
                    raise ValueError("The current history repeats an issued model tool ID")
                request = read_file_request(tool.get("function") or {})
                in_history[identifier] = request[0] if request is not None and server_calls[identifier] == request else None
        if message["role"] == "tool":
            identifier = message.get("tool_call_id")
            path = in_history.get(identifier)
            if path is None or (path not in expected and read_returns is None):
                continue
            parts = tuple(text_parts(message))
            if read_returns is not None:
                read_returns.append((identifier, path, parts))
            if path in expected and matches_file_return(parts, path, expected[path]):
                reads.add(path)
    return attachments, reads


def verify_wire(wire, first, last, alias, prompt, expected, *, trace=None):
    union_attachments = set()
    union_reads = set()
    server_calls = {}
    receipts = []
    for num in range(first, last + 1):
        folder = wire / f"request-{num:04d}"
        receipt = json.loads(read_wire(folder / "receipt.json"))
        request = read_wire(folder / "request.body.bin")
        response = read_wire(folder / "response.body.bin")
        if (receipt["method"] != "POST" or receipt["route"] != "/v1/chat/completions"
                or receipt["status"] != "forwarded-complete" or receipt["upstream_status"] != 200):
            raise ValueError(f"Capture {num} is outside the completed chat cohort")
        for label, raw in (("request", request), ("response", response)):
            if receipt[f"{label}_bytes"] != len(raw) or receipt[f"{label}_sha256"] != digest(raw):
                raise ValueError(f"Capture {num} {label} differs from its wire receipt")
        call = json.loads(request)
        if call["model"] != alias or not isinstance(call["messages"], list):
            raise ValueError(f"Capture {num} does not match the trial model")
        returns = [] if trace is not None else None
        attachments, reads = match_deliveries(call["messages"], prompt, expected, server_calls, returns)
        finish, text, tools = completed_message(response)
        if trace is not None:
            trace(num, call["messages"], returns, reads, text, tools, attachments)
        for tool in tools:
            identifier = tool["id"]
            if identifier in server_calls:
                raise ValueError(f"Capture {num} reused an earlier model tool ID")
            server_calls[identifier] = read_file_request(tool["function"])
        union_attachments |= attachments
        union_reads |= reads
        receipts.append({
            "request_number": num,
            "request_sha256": digest(request),
            "response_sha256": digest(response),
            "started_utc": receipt["started_utc"],
            "finished_utc": receipt["finished_utc"],
            "finish_reason": finish,
            "visible_text_present": bool(text.strip()),
            "exact_attachment_paths": sorted(attachments),
            "verified_model_read_paths": sorted(reads),
        })
    window = (datetime.fromisoformat(receipts[-1]["finished_utc"]) -
              datetime.fromisoformat(receipts[0]["started_utc"])).total_seconds()
    if window < 0:
        raise ValueError("Capture times run backwards")
    return union_attachments, union_reads, receipts, round(window, 6)


def current_assets(scope, phase, plan, freeze, blobs):
    workspace = scope / "workspace"
    name = "initial.json" if phase == "initial" else "changed-rule.json"
    packet = json.loads((scope / name).read_bytes())
    initial = json.loads((scope / "initial.json").read_bytes())
    if (workspace.resolve(strict=True) != workspace or (workspace / ".git").resolve(strict=True) != workspace / ".git"
            or packet["workspace"] != str(workspace) or initial["plan_sha256"] != freeze["plan_sha256"]
            or git(workspace, "rev-parse", "HEAD").decode().strip() != initial["commit"]
            or packet["commit"] != initial["commit"]):
        raise ValueError("The workspace root, plan or starting commit changed")
    output = plan["output_file"]
    edit = plan["followup_operator_edit"]
    rule = edit["path"]
    expected = dict(blobs)
    if phase == "changed-rule":
        earlier = read_wire(scope / "initial-navigator.saved.js")
        if digest(earlier) != packet["preserved_first_edit_sha256"]:
            raise ValueError("The first saved source does not match the operator transition")
        expected[output] = earlier
        old = blobs[rule].decode("utf-8")
        new = old.replace(edit["before"], edit["after"], 1).encode("utf-8")
        if digest(new) != freeze["changed_keyboard_sha256"] or packet["current_rule_sha256"] != digest(new):
            raise ValueError("Current rule bytes do not match their freeze")
        expected[rule] = new

    allowed = {f" M {output}"}
    if phase == "changed-rule":
        allowed.add(f" M {rule}")
    status = set(git(workspace, "status", "--porcelain", "--untracked-files=all").decode().splitlines())
    scope_changes = sorted(status - allowed)
    for path, body in expected.items():
        file = workspace / path
        if file.resolve(strict=True) != file:
            raise ValueError("Redirected workspace file")
        actual = file.read_bytes()
        if path == output:
            saved = actual
        elif actual != body:
            scope_changes.append(f"bytes changed: {path}")
    return packet, expected, saved, scope_changes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("initial", "changed-rule"))
    parser.add_argument("scope", type=Path)
    parser.add_argument("wire", type=Path, help="Private editor proxy capture directory")
    parser.add_argument("--first-request", type=int, required=True)
    parser.add_argument("--last-request", type=int, required=True)
    parser.add_argument("--model", required=True, help="Exact loaded endpoint alias")
    args = parser.parse_args()
    scope, wire = args.scope.resolve(strict=True), args.wire.resolve(strict=True)
    if not all(path.is_relative_to(LOCAL) and path != LOCAL for path in (scope, wire)):
        parser.error("Scope and wire capture must be within local-data")
    if not (1 <= args.first_request <= args.last_request <= 9999 and args.last_request - args.first_request < 32):
        parser.error("Provide one contiguous window of at most 32 requests")
    output = scope / f"{args.phase}-wire-evidence.json"
    snapshot = scope / f"{args.phase}-navigator.saved.js"
    if output.exists() or snapshot.exists():
        raise ValueError("Refusing to overwrite saved trial evidence")

    plan, freeze, blobs = read_frozen()
    if args.phase == "changed-rule":
        first_evidence = json.loads(read_wire(scope / "initial-wire-evidence.json"))
        if (first_evidence["wire_scope"] != wire.relative_to(LOCAL).as_posix()
                or first_evidence["model"] != args.model
                or first_evidence["wire_requests"][-1]["request_number"] + 1 != args.first_request
                or first_evidence["saved_script_sha256"] != digest(read_wire(scope / "initial-navigator.saved.js"))):
            raise ValueError("Changed-rule capture must follow the sealed first turn on the same endpoint and wire")
    packet, expected, saved, unrelated = current_assets(scope, args.phase, plan, freeze, blobs)
    texts = {name: data.decode("utf-8") for name, data in expected.items()}
    attach, reads, receipts, wire_window = verify_wire(
        wire, args.first_request, args.last_request, args.model, packet["prompt"], texts,
    )
    with snapshot.open("xb") as out:
        out.write(saved)
    rule = plan["followup_operator_edit"]["path"]
    baseline = (blobs[plan["output_file"]] if args.phase == "initial"
                else read_wire(scope / "initial-navigator.saved.js"))
    result = {
        "phase": args.phase,
        "delivery_route": packet["route"],
        "model": args.model,
        "wire_scope": wire.relative_to(LOCAL).as_posix(),
        "wire_requests": receipts,
        "recorded_wire_window_seconds": wire_window,
        "visible_final_observed": receipts[-1]["visible_text_present"] and receipts[-1]["finish_reason"] == "stop",
        "exact_attachment_paths": sorted(attach),
        "verified_model_read_paths": sorted(reads),
        "current_rule_sha256": digest(expected[rule]),
        "current_rule_verified_fresh_read": rule in reads,
        "current_rule_seen_via_attachment": rule in attach,
        "saved_script_sha256": digest(saved),
        "saved_script_changed_from_turn_start": saved != baseline,
        "unexpected_workspace_changes": unrelated,
        "browser_behavior_grade": None,
    }
    write_receipt(output, result)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
