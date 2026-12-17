"""Verify and grade one archived screenshot diagnostic without an inference call."""

from __future__ import annotations

import argparse
from base64 import b64decode
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.collect_indic_v1 import classify_response
from scripts.grade_indic_v1 import MAX_FILE_BYTES, strict_json
from scripts.review_media_log import review as review_media


EVIDENCE = ("request", "response", "events", "log", "job", "rubric")
OMITTED = {"diagnostics": [], "build_commit": None}
FENCE = re.compile(r"\s*```json[^\S\r\n]*\r?\n(?P<body>.*?)\r?\n```[^\S\r\n]*\s*", re.DOTALL | re.IGNORECASE)


def parse_object(answer: str) -> dict | None:
    """Accept only a JSON object, leaving all original field values untouched."""
    try:
        parsed = strict_json(answer)
    except ValueError:
        return None
    return parsed if isinstance(parsed, dict) else None


def score(result: dict, expected: dict) -> dict:
    predicted = result.get("diagnostics")
    if not isinstance(predicted, list):
        predicted = []
    wanted = expected["diagnostics"]
    totals = sum(map(len, wanted))
    hits = 0
    valid_rows = all(isinstance(row, dict) for row in predicted)
    for observed, required in zip(predicted, wanted):
        if isinstance(observed, dict):
            hits += sum(key in observed and type(observed[key]) is type(value) and observed[key] == value
                        for key, value in required.items())
    exact_rows = valid_rows and len(predicted) == len(wanted) and all(
        set(left) == set(right) for left, right in zip(predicted, wanted)
    )
    commit = result.get("build_commit")
    expected_commit = expected["build_commit"]
    exact_commit = ("build_commit" in result and type(commit) is type(expected_commit)
                    and commit == expected_commit)
    return {
        "diagnostic_fields_correct": hits,
        "diagnostic_fields_total": totals,
        "diagnostic_rows": len(predicted),
        "extra_rows": max(0, len(predicted) - len(wanted)),
        "missing_rows": max(0, len(wanted) - len(predicted)),
        "build_commit_exact": exact_commit,
        "exact": (
            set(result) == set(expected) and isinstance(result.get("diagnostics"), list)
            and exact_rows and hits == totals and exact_commit
        ),
    }


def check_stream(raw: str, response: dict, answer: str, deadline: float, *, require_usage: bool = True) -> bool:
    """Reassemble one direct chat-completion answer within the original deadline."""
    fragments = []
    finish_event = None
    usage_event = None
    previous_seconds = -1
    for line in raw.splitlines():
        row = strict_json(line)
        seconds = row["seconds"]
        if type(seconds) not in (float, int) or not 0 <= seconds <= deadline or seconds < previous_seconds:
            return False
        previous_seconds = seconds
        event = row["event"]
        if "error" in event:
            return False
        for choice in event.get("choices", []):
            delta = choice.get("delta", {})
            content = delta.get("content")
            if delta.get("tool_calls") or choice.get("index", 0) != 0 or finish_event is not None:
                return False
            if content is not None:
                if not isinstance(content, str):
                    return False
                fragments.append(content)
            reason = choice.get("finish_reason")
            if reason is not None:
                if reason != "stop":
                    return False
                finish_event = event
        if event.get("usage") is not None:
            usage_event = event
    if finish_event is None or "".join(fragments) != answer:
        return False
    if usage_event is not None:
        return usage_event["usage"] == response.get("usage") and usage_event.get("timings") == response.get("timings")
    # A request that omitted include_usage can carry timings on the stop event.
    choices = response.get("choices", [])
    return (not require_usage and response.get("usage") is None and len(choices) == 1
            and choices[0].get("finish_reason") == "stop" and isinstance(response.get("timings"), dict)
            and finish_event.get("timings") == response["timings"])


def check_request(request: dict, pins: dict, *, supplied: bool) -> bool:
    payload = request["payload"]
    if payload.get("stream") is not True or payload.get("cache_prompt") is not False:
        return False
    messages = payload["messages"]
    if len(messages) != 1 or messages[0]["role"] != "user":
        return False
    parts = messages[0]["content"]
    if not isinstance(parts, list) or len(parts) != 1 + supplied or parts[0]["type"] != "text":
        return False
    if sha256(parts[0]["text"].encode("utf-8")).hexdigest() != pins["prompt_text"]:
        return False
    if not supplied:
        return True
    if parts[1]["type"] != "image_url":
        return False
    prefix, separator, encoded = parts[1]["image_url"]["url"].partition(",")
    return (prefix == "data:image/png;base64" and bool(separator)
            and sha256(b64decode(encoded, validate=True)).hexdigest() == pins["image"])


def review(files: dict[str, bytes], pins: dict, *, supplied: bool) -> dict:
    """Return a grade only after the pinned request, response and native evidence agree."""
    actual = {role: sha256(files[role]).hexdigest() for role in EVIDENCE}
    if any(actual[key] != pins[key] for key in EVIDENCE):
        raise ValueError("archived file digest differs from the supplied pin")
    body = {role: raw.decode("utf-8", errors="replace" if role == "log" else "strict")
            for role, raw in files.items()}
    request, response, job, rubric = (strict_json(body[k]) for k in ("request", "response", "job", "rubric"))
    deadline = request["deadline"]
    if type(deadline) not in (int, float) or deadline <= 0:
        raise ValueError("invalid whole-request deadline")
    job_closed = (job.get("resumed") is True and job.get("owned_job_empty") is True
                  and job.get("owned_process_exited") is True and job.get("cleanup_errors") == [])
    if not job_closed:
        raise ValueError("owned native job lacks clean closure")
    if not check_request(request, pins, supplied=supplied):
        raise ValueError("request does not match the frozen media case")
    native = review_media(body["log"], modality="image", media_supplied=supplied)
    delivery = classify_response(response, None)
    wall = response.get("benchmark", {}).get("wall_seconds")
    arrived = type(wall) in (int, float) and 0 <= wall <= deadline
    answer = delivery["answer"]
    complete = delivery["status"] == "complete" and arrived
    stream_verified = complete and check_stream(body["events"], response, answer, deadline)
    graded = stream_verified and native["media_matches_packet"]
    raw = parse_object(answer) if graded else None
    expected = rubric["expected"] if supplied else OMITTED
    fenced = FENCE.fullmatch(answer) if graded and raw is None else None
    inner = parse_object(fenced["body"]) if fenced else None
    direct = score(raw, expected) if raw is not None else None
    return {
        "files_sha256": actual,
        "image_supplied": supplied,
        "native_media": native,
        "terminal_answer_verified": stream_verified,
        "whole_request_seconds": wall,
        "strict_json_delivered": isinstance(raw, dict) if graded else None,
        "exact": direct["exact"] if direct is not None else (False if graded else None),
        "strict_result": direct,
        "unchanged_fence_diagnostic": score(inner, expected) if inner is not None else None,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pins", type=Path,
                        help="SHA-256 pins for all six files and for prompt_text and image")
    parser.add_argument("case", choices=["present", "omitted"])
    for role in EVIDENCE:
        parser.add_argument(f"--{role}", required=True, type=Path)
    args = parser.parse_args()
    try:
        paths = {role: getattr(args, role) for role in EVIDENCE}
        paths["pins"] = args.pins
        if any(path.stat().st_size > MAX_FILE_BYTES for path in paths.values()):
            raise ValueError("evidence file exceeds the offline reader's maximum size")
        pins = strict_json(paths.pop("pins").read_text(encoding="utf-8"))
        result = review({role: path.read_bytes() for role, path in paths.items()},
                        pins, supplied=args.case == "present")
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.exit(2, f"Cannot grade screenshot evidence: {error}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
