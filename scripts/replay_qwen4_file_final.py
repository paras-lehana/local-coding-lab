"""Collect one calibrated six-file Qwen4 handoff in a fresh owned slot."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys
import time
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
if __package__ in {None, ""}:
    sys.path.insert(0, str(ROOT))

import benchmark
import lab
import trial
from scripts.file_probe_final_budget import exact_read_paths
from scripts.grade_file_probe_final import grade_final
from scripts.run_indic_candidate import assert_owned_listener

FIXTURE = ROOT / "benchmarks/fixtures/file-probe-v1"
REPORTS = ROOT / "reports"
PREFLIGHT = REPORTS / "2026-12-13-qwen4-six-file-native-handoff-preflight.json"
CALIBRATION = REPORTS / "2026-12-13-qwen4-six-file-native-token-calibration.json"
CAP = 1200


def digest(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def sources() -> dict[str, str]:
    """Verify the public synthetic fixture source snapshot before matching returns."""
    pins = lab.read_json(FIXTURE / "fingerprints.json")
    source_map = (FIXTURE / "file-map.json").read_bytes()
    if digest(source_map) != pins["file_map_sha256"]:
        raise ValueError("The frozen file map changed")
    files = {}
    for name in json.loads(source_map)["allowed_paths"]:
        raw = (FIXTURE / name).read_bytes()
        if digest(raw) != pins["files"][name]:
            raise ValueError("A frozen source file changed")
        files[name] = raw.decode("utf-8").replace("\r\n", "\n")
    return files


def prepare(directory: Path, cache_state: str, arm: str) -> dict:
    """Bind the input packets and exact delivered files to the calibrated arm."""
    preflight_raw = PREFLIGHT.read_bytes()
    preflight = json.loads(preflight_raw)
    calibration = lab.read_json(CALIBRATION)
    if digest(preflight_raw) != calibration["preflight_sha256"]:
        raise ValueError("The replay preflight and token calibration disagree")
    pinned = preflight["arms"][cache_state][arm]
    fixture = sources()
    rows = [("measured", directory / f"{cache_state}-{arm}.json",
             pinned["request_sha256"], calibration["rows"][arm],
             pinned["exact_file_returns"])]
    if cache_state == "warm":
        rows.insert(0, ("primer", directory / "warm-primer.json",
                        preflight["warm_primer_sha256"], calibration["rows"]["warm-primer"],
                        calibration["warm_primer_verified_file_returns"]))

    alias = None
    packets = []
    for label, path, pin, render, expected_files in rows:
        raw = path.read_bytes()
        if digest(raw) != pin:
            raise ValueError("A requested replay packet changed")
        request = json.loads(raw)
        found = exact_read_paths(request["messages"], fixture)
        if (len(found) != expected_files or
                (label == "measured" and found != fixture.keys())):
            raise ValueError("The replay did not supply the expected exact file returns")
        if (request.get("stream") is not True
                or request.get("stream_options", {}).get("include_usage") is not True):
            raise ValueError("The pinned request must report streamed usage")
        if type(request.get("model")) is not str or not request["model"]:
            raise ValueError("A model alias is required")
        if alias is None:
            alias = request["model"]
        if alias != request["model"]:
            raise ValueError("Replay packets name different model aliases")
        packets.append({"label": label, "raw": raw, "sha256": pin, "request": request,
                        "render": render, "delivered": sorted(found)})
    return {"build": preflight["pinned_native_server"], "alias": alias,
            "template_sha256": calibration["template_sha256"], "packets": packets,
            "slot_tokens": preflight["context_slot"], "case": f"{cache_state}.{arm}"}


def native_input(api, packet: dict, capacity: int) -> dict:
    """Measure the exact server-rendered input without sending any generation."""
    request = packet["request"]
    rendered = api("/apply-template", request).get("prompt")
    expected = packet["render"]
    if not isinstance(rendered, str) or digest(rendered.encode()) != expected["input_sha256"]:
        raise ValueError("The server-side rendered prompt differs")
    ids = api("/tokenize", {"content": rendered, "add_special": True,
                            "parse_special": True}).get("tokens")
    if (not isinstance(ids, list) or len(ids) != expected["input_tokens"]
            or any(type(token) is not int or token < 0 for token in ids)):
        raise ValueError("The server-side input count differs")
    token_sha = digest(json.dumps(ids, separators=(",", ":")).encode())
    if token_sha != expected["token_vector_sha256"]:
        raise ValueError("The server-side token vector differs")
    if len(ids) + request["max_tokens"] > capacity:
        raise ValueError("The input and requested output exceed the slot")
    return {"request_sha256": packet["sha256"], "prompt_tokens": len(ids),
            "token_vector_sha256": token_sha, "template_output_sha256": expected["input_sha256"]}


def native_usage(packet: dict, turn: dict, *, allow_warm_cache_miss: bool = False) -> dict:
    """Validate the measured cache count against the staged input."""
    usage = turn.get("usage") or {}
    prompt = usage.get("prompt_tokens")
    cached = usage.get("prompt_tokens_details", {}).get("cached_tokens")
    expected = packet["render"]
    if type(prompt) is not int or prompt != expected["input_tokens"] or type(cached) is not int:
        raise ValueError("Generation did not report the calibrated input and cache usage")
    warm = packet["label"] == "measured" and packet["request"]["cache_prompt"]
    if warm:
        minimum = 0 if allow_warm_cache_miss else 1
        if not minimum <= cached <= min(prompt, expected["prefix_tokens_with_staged_warm_primer"] + 1):
            raise ValueError("Measured warm reuse is outside the staged primer bound")
    elif cached != 0:
        raise ValueError("A fresh cold request reused tokens")
    return usage


def collect(prepared: dict, endpoint: str, pid: int, output: Path, *,
            allow_warm_cache_miss: bool = False) -> dict:
    """Collect one previously validated arm. The owner bounds the whole process."""
    endpoint = benchmark.validate_endpoint(endpoint)
    port = urlsplit(endpoint).port or 80
    assert_owned_listener({"pid": pid}, port)
    deadline = time.monotonic() + CAP

    def remaining(cap: float) -> float:
        available = deadline - time.monotonic()
        if available <= 0:
            raise TimeoutError("The owned replay allowance expired")
        return min(available, cap)

    def api(route: str, payload: dict | None = None) -> dict:
        return trial.request_json(endpoint, route, payload, timeout=remaining(15))

    props = api("/props")
    alias = prepared["alias"]
    template = props.get("chat_template")
    if (props.get("build_info") != prepared["build"] or props.get("model_alias") != alias
            or props.get("total_slots") != 1
            or props.get("default_generation_settings", {}).get("n_ctx") != prepared["slot_tokens"]
            or not isinstance(template, str) or digest(template.encode()) != prepared["template_sha256"]):
        raise ValueError("The owned server does not match the frozen one-slot replay profile")
    inputs = {p["label"]: native_input(api, p, prepared["slot_tokens"]) for p in prepared["packets"]}
    lab.save_json(output / "preflight.json", inputs)

    result = {"case": prepared["case"], "model_alias": alias, "server_pid": pid, "turns": {}}
    for packet in prepared["packets"]:
        assert_owned_listener({"pid": pid}, port)
        label = packet["label"]
        started = time.monotonic()
        turn = benchmark.stream_turn(endpoint, packet["raw"], output / f"{label}.sse.jsonl",
                                     started, timeout=remaining(CAP), require_done=True)
        wall = time.monotonic() - started
        remaining(CAP)
        lab.save_json(output / f"{label}.turn.json", turn)
        if label == "primer" and turn["finish_reason"] not in {"stop", "length"}:
            raise ValueError("The one-token primer did not finish")
        usage = native_usage(packet, turn, allow_warm_cache_miss=allow_warm_cache_miss)
        row = {key: turn[key] for key in
               ("first_event_seconds", "first_final_seconds", "finish_reason", "timings")}
        row.update(usage=usage, wall_seconds=wall, request_sha256=packet["sha256"])
        if label == "measured":
            cached = usage["prompt_tokens_details"]["cached_tokens"]
            cache_observation = "cold"
            if packet["request"]["cache_prompt"]:
                cache_observation = "warm-hit" if cached else "warm-miss"
            row["cache_observation"] = cache_observation
            row["grade"] = grade_final(turn["content"], turn["finish_reason"],
                                       len(turn["tool_calls"]), packet["delivered"])
        result["turns"][label] = row
    lab.save_json(output / "result.json", result)
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache_state", choices=("cold", "warm"))
    parser.add_argument("arm", choices=("auto", "none", "none-no-catalog", "none-final-cue"))
    parser.add_argument("--requests", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--endpoint", required=True)
    parser.add_argument("--owned-pid", type=int, required=True)
    args = parser.parse_args()
    prepared = prepare(args.requests, args.cache_state, args.arm)
    args.output.mkdir(exist_ok=False)
    collect(prepared, args.endpoint, args.owned_pid, args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
