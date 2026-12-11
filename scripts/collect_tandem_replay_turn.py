"""Send one frozen request under a parent-owned Tandem or stock server scope."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
import time

from prepare_tandem_replay import LOCAL, SEEDS, digest, frozen_inputs, packets, wire
from benchmark import stream_turn, validate_endpoint


TURNS = ("cold", "repeat", "middle-edit")
INPUT_TOKENS = 2125
MAX_EDIT_PREFIX = 1254
SOCKET_LIMIT_SECONDS = 1200


def read_frozen_request(scope: Path, seed: int, turn: str) -> bytes:
    label = "cold" if turn == "repeat" else turn
    filename = f"seed-{seed}-{label}.json"
    manifest = json.loads((scope / "manifest.json").read_bytes())["seeds"][str(seed)][turn]
    raw = (scope / filename).read_bytes()
    canonical = packets(seed, *frozen_inputs())[label]
    if manifest["file"] != filename or manifest["sha256"] != digest(raw) or raw != canonical:
        raise ValueError("Request bytes do not match the frozen replay")
    return raw


def analyze_turn(turn: str, response: dict) -> dict:
    """Keep generation completion and the matched-cache controls independent."""
    usage = response.get("usage") or {}
    timings = response.get("timings") or {}
    details = usage.get("prompt_tokens_details") or {}
    cached = details.get("cached_tokens")
    fresh = timings.get("prompt_n")
    reported = usage.get("prompt_tokens")
    timed_cache = timings.get("cache_n")
    controls = {
        "expected_input_count": type(reported) is int and reported == INPUT_TOKENS,
        "matching_cache_counters": type(cached) is int and type(timed_cache) is int
        and cached == timed_cache,
        "full_input_accounted_for": type(fresh) is int and type(cached) is int
        and 0 <= cached < INPUT_TOKENS and fresh + cached == INPUT_TOKENS,
        "drafting_unused": timings.get("draft_n", 0) == 0,
    }
    if turn == "cold":
        controls["cold_slot"] = type(cached) is int and cached == 0
    elif turn == "middle-edit":
        controls["shared_prefix_bound"] = type(cached) is int and 0 <= cached <= MAX_EDIT_PREFIX
    return {
        "complete_final": response.get("finish_reason") == "stop"
        and bool(response.get("content", "").strip()) and not response.get("tool_calls"),
        "fresh_input_tokens": fresh,
        "cached_input_tokens": cached,
        "cache_controls": controls,
        "matches_token_controls": all(controls.values()),
    }


def collect(scope: Path, seed: int, turn: str, endpoint: str, output: Path) -> int:
    endpoint = validate_endpoint(endpoint)
    body = read_frozen_request(scope, seed, turn)
    output.mkdir()
    (output / "request.json").write_bytes(body)
    receipt = {"seed": seed, "turn": turn, "request_sha256": digest(body),
               "answered": False, "scored": False, "status": "started"}
    receipt_file = output / "collection.json"
    receipt_file.write_bytes(wire(receipt))
    started = time.monotonic()
    try:
        response = stream_turn(endpoint, body, output / "stream.jsonl", started,
                               timeout=SOCKET_LIMIT_SECONDS, require_done=True)
        result = analyze_turn(turn, response)
        response_path = output / "response.json"
        response_path.write_bytes(wire(response))
        receipt.update(result, status="received", answered=result["complete_final"],
                       response_sha256=digest(response_path.read_bytes()))
        return 0 if result["complete_final"] and result["matches_token_controls"] else 2
    except Exception as exc:
        receipt.update(status="transport-or-collection-error", error=f"{type(exc).__name__}: {exc}")
        raise
    finally:
        receipt["wall_seconds"] = time.monotonic() - started
        events = output / "stream.jsonl"
        if events.is_file():
            receipt["stream_sha256"] = digest(events.read_bytes())
        receipt_file.write_bytes(wire(receipt))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scope", type=Path, help="Prepared replay scope under local-data")
    parser.add_argument("seed", type=int, choices=SEEDS)
    parser.add_argument("turn", choices=TURNS)
    parser.add_argument("endpoint", help="Loopback /v1 endpoint of the verified owned server")
    parser.add_argument("output", type=Path, help="New turn directory under local-data")
    args = parser.parse_args()
    scope, output = args.scope.resolve(), args.output.resolve()
    if any(path == LOCAL or not path.is_relative_to(LOCAL) for path in (scope, output)):
        parser.error("Both the input and the new output scope must be under local-data")
    return collect(scope, args.seed, args.turn, args.endpoint, output)


if __name__ == "__main__":
    sys.exit(main())
