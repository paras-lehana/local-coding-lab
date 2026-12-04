"""Collect a bounded diagnostic using an exact reviewed model graph contract.

This is inline supplied-context collection, not a file-tool or quality grader.
Only the coordinator runs it after reviewing a recovery authorization. Inputs,
tokenizer evidence, streams and memory observations remain in a fresh directory.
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
from typing import Any, Callable, Optional
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import benchmark  # noqa: E402
import lab  # noqa: E402
import trial  # noqa: E402
from scripts import run_file_probe_candidate as file_probe  # noqa: E402
from scripts import run_indic_candidate as owner  # noqa: E402
from scripts import dhir_graph_contract as dhir_graph  # noqa: E402
from scripts import qwen35_graph_contract as qwen_graph  # noqa: E402
from scripts import qwen35_4b_graph_contract as qwen4_graph  # noqa: E402
from scripts import qwen35_4b_expansion_contract as qwen4_controls
from scripts import qwen3_dense_graph_contract as qwen3_dense_graph  # noqa: E402
from scripts import qwen25_coder7_graph_contract as coder7_graph  # noqa: E402
from scripts import qwen35_2b_graph_contract as qwen2b_graph  # noqa: E402
from scripts import qwen35_0p8b_graph_contract as qwen0p8b_graph  # noqa: E402

FIXTURE = ROOT / "benchmarks/fixtures/context-ladder-v1"
CHECKS = ROOT / "benchmarks/checks/context-ladder-v1.json"
TARGETS = (1024, 4096, 8192, 12288)
VARIANTS = ("cold", "repeat", "middle-edit", "omitted-history")
OUTPUT_TOKENS = 1024
THINKING_OUTPUT_OPTIONS = (3072, 8192)
THINKING_CONTEXT_PROFILES = {
    "thinking2507-gpu16k-q8-on": "qwen3-4b-thinking2507-q6-gpuall16k-q8-on-no-repack",
    "thinking2507-gpu10-cpukv16k-q8-on": "qwen3-4b-thinking2507-q6-gpu10-cpukv16k-q8-on-no-repack",
}
PUBLISHER_CONTEXT_SAMPLING = {"temperature": 0.6, "top_p": 0.95,
    "top_k": 20, "min_p": 0, "seed": 73}
DEFAULT_CONTEXT_SAMPLING = {"temperature": 0, "top_p": 1.0,
    "top_k": 0, "min_p": 0, "seed": 73}
MARGIN_TOKENS = 128
MAX_TOKENIZER_IDS = 65536  # Defensive response bound, not model context.
TOLERANCE = 32
FILLER_WORDS = (
    "archive", "paper", "stone", "window", "garden", "ribbon", "shelf",
    "cloud", "pencil", "basket", "meadow", "linen", "cabinet", "harbor",
    "notebook", "copper", "lantern", "willow", "canvas", "marble",
)


def text_hash(text: str) -> str:
    """Hash the exact UTF-8 text representation, without platform newlines."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def load_fixture() -> tuple[dict, str, dict]:
    """Load pinned public input strings; never expose the separate rubric."""
    pins = lab.read_json(FIXTURE / "fingerprints.json")
    if (pins.get("fixture_id") != "context-ladder-v1"
            or pins.get("version") != 1
            or set(pins.get("files", {})) != {"facts.json", "prompt.txt"}):
        raise ValueError("Unexpected context fixture fingerprint contract")
    for name, expected in pins["files"].items():
        path = owner.physical_path(FIXTURE / name)
        if lab.digest(path) != expected:
            raise ValueError("Context fixture bytes changed: " + name)
    if lab.digest(owner.physical_path(CHECKS)) != pins["grader_only_sha256"]:
        raise ValueError("Context fixture rubric fingerprint changed")
    facts = lab.read_json(FIXTURE / "facts.json")
    prompt = (FIXTURE / "prompt.txt").read_text(encoding="utf-8")
    if (facts.get("fixture_id") != "context-ladder-v1"
            or facts.get("version") != 1
            or set(facts.get("blocks", {})) != {"beginning", "middle", "end"}
            or not isinstance(facts.get("omitted_prompt"), str)
            or not facts["omitted_prompt"].strip() or not prompt.strip()):
        raise ValueError("Invalid context fixture source contract")
    paths = set()
    for block in facts["blocks"].values():
        if (not isinstance(block, dict) or set(block) != {"path", "text"}
                or any(not isinstance(v, str) or not v for v in block.values())
                or not re.fullmatch(r"docs/[a-z0-9/-]+\.md", block["path"])
                or block["path"] in paths):
            raise ValueError("Invalid or duplicate synthetic source path")
        paths.add(block["path"])
    edit = facts.get("middle_edit", {})
    if (set(edit) != {"old", "new"}
            or any(not isinstance(v, str) or not v for v in edit.values())
            or edit["old"] == edit["new"]
            or facts["blocks"]["middle"]["text"].count(edit["old"]) != 1
            or edit["new"] in json.dumps(facts["blocks"])):
        raise ValueError("Middle intervention must replace one exact fact")
    return facts, prompt, {
        "files": pins["files"], "grader_only_sha256": pins["grader_only_sha256"],
        "fingerprints_sha256": lab.digest(FIXTURE / "fingerprints.json"),
        "delivery": "inline supplied sources; no file tools",
    }


def document(facts: dict, question: str, words: int,
             edited: bool = False) -> tuple[str, dict]:
    """Insert fixed source blocks in one deterministic neutral filler sequence."""
    if type(words) is not int or not 0 <= words <= 32768:
        raise ValueError("Invalid filler size")
    filler = [FILLER_WORDS[i % len(FILLER_WORDS)] for i in range(words)]
    cuts = (0, words * 5 // 100, words // 2, words * 95 // 100, words)
    pieces = ["Supplied source bundle. Archive padding is background text.\n"]
    offsets = {}
    for index, name in enumerate(("beginning", "middle", "end")):
        pieces.append(" ".join(filler[cuts[index]:cuts[index + 1]]) + "\n\n")
        block = facts["blocks"][name]
        text = block["text"]
        if name == "middle" and edited:
            text = text.replace(facts["middle_edit"]["old"],
                                facts["middle_edit"]["new"], 1)
        offsets[name] = len("".join(pieces))
        pieces.append(f"File: {block['path']}\n{text}\n\n")
    pieces.append(" ".join(filler[cuts[3]:cuts[4]]))
    pieces.append("\n\nEnd of supplied source bundle.\n\n" + question)
    return "".join(pieces), offsets


def fit_input(target: int, build: Callable[[int], tuple[str, dict]],
              measure: Callable[[str], dict]) -> tuple[str, dict, int]:
    """Use bounded tokenizer-backed search, then require declared tolerance."""
    if target not in TARGETS:
        raise ValueError("Only the four predeclared input targets are allowed")
    low, high = 0, target * 2
    best = None
    for _ in range(17):
        if low > high:
            break
        count = (low + high) // 2
        text, offsets = build(count)
        measured = measure(text)
        tokens = measured["count"]
        if abs(tokens - target) <= TOLERANCE:
            return text, measured | {"source_character_offsets": offsets}, count
        if tokens <= target:
            best = (text, measured | {"source_character_offsets": offsets},
                    count)
            low = count + 1
        else:
            high = count - 1
    if best is not None and abs(best[1]["count"] - target) <= TOLERANCE:
        return best
    raise ValueError("Could not fit rendered input within32tokens of target")


def graph_contract(profile: dict) -> Any:
    """Dispatch exact catalog IDs; never infer support from a model prefix."""
    model = profile.get("model")
    if qwen4_controls.has_control_marker(profile):
        qwen4_controls.profile_context(profile)
        return qwen4_controls
    if isinstance(model, str) and model in dhir_graph.MODELS:
        return dhir_graph
    if isinstance(model, str) and model in qwen_graph.MODELS:
        return qwen_graph
    if isinstance(model, str) and model in qwen4_graph.MODELS:
        return qwen4_graph
    if isinstance(model, str) and model in qwen3_dense_graph.MODELS:
        return qwen3_dense_graph
    if isinstance(model, str) and model in coder7_graph.MODELS:
        return coder7_graph
    if isinstance(model, str) and model in qwen2b_graph.MODELS:
        return qwen2b_graph
    if isinstance(model, str) and model in qwen0p8b_graph.MODELS:
        return qwen0p8b_graph
    raise ValueError("No reviewed graph contract for this model ID")


def context_output_budget(value: object = None, profile: Optional[dict] = None) -> int:
    """Opt in only to two ownThinking16K whole-output diagnostic allowances."""
    if value is None:
        return OUTPUT_TOKENS
    if type(value) is not int or value not in THINKING_OUTPUT_OPTIONS:
        raise ValueError("Context output override must be strict integer3072 or8192")
    if profile is not None:
        if (profile.get("model") != "qwen3-4b-thinking2507-q6"
                or profile.get("qwen3_dense_control") not in THINKING_CONTEXT_PROFILES
                or profile.get("template_kwargs") != {}
                or qwen3_dense_graph.profile_name(profile)
                    != THINKING_CONTEXT_PROFILES[profile["qwen3_dense_control"]]
                or qwen3_dense_graph.profile_context(profile) != 16384):
            raise ValueError("Context output override requires exact ownThinking2507 fullGPU or GPU10/CPUKV16K profile")
    return value


def context_sampling_recipe(value: object = None, output_override: object = None,
                             profile: Optional[dict] = None) -> Optional[dict]:
    """One explicit publisher recipe plus8192 whole-output on two own profiles."""
    if value is None:
        return None
    if (type(value) is not str or value != "publisher"
            or type(output_override) is not int or output_override != 8192):
        raise ValueError("Context sampling override must be explicit publisher with8192 total output")
    context_output_budget(output_override, profile)
    return dict(PUBLISHER_CONTEXT_SAMPLING)


def exact_sampling_recipe(actual: object, expected: dict) -> bool:
    """Prevent int/float/bool substitutions in saved effective sampling policy."""
    return (type(actual) is dict and set(actual) == set(expected)
        and all(type(actual[key]) is type(value) and actual[key] == value for key, value in expected.items()))


def context_output_cohort(extended: bool, override: object = None,
                          sampling: object = None) -> str:
    """Keep both old cohort strings exact unless the new allowance is explicit."""
    base = "extended-diagnostic" if extended else "diagnostic"
    sampled = context_sampling_recipe(sampling, override)
    if override is None:
        return base
    return (base + "-context-output" + str(context_output_budget(override))
            + ("-publisher-sampling" if sampled is not None else ""))


def validate_capacity(profile: dict, props: dict,
                      targets: list[int], output_override: object = None) -> int:
    """Require the selected graph's native bound and real one-slot capacity."""
    args = profile["args"]
    context = graph_contract(profile).profile_context(profile)
    output_tokens = context_output_budget(output_override, profile)
    actual = props.get("default_generation_settings", {}).get("n_ctx")
    if (type(actual) is not int or actual != context
            or type(props.get("total_slots")) is not int
            or props.get("total_slots") != 1
            or "--no-context-shift" not in args
            or "--metrics" not in args
            or args[args.index("--verbosity") + 1] != "4"
            or any("rope" in arg for arg in args)
            or not targets or targets != sorted(set(targets))
            or any(t not in TARGETS for t in targets)):
        raise ValueError("Native graph one-slot telemetry contract differs")
    if any(t + TOLERANCE + output_tokens + MARGIN_TOKENS > actual
           for t in targets):
        raise ValueError("Input target plus output reserve exceeds real slot")
    return actual


class LiveSession:
    """Check current ownership and shared finite budgets around every API call."""

    def __init__(self, output: Path, launcher: Any, baseline: str,
                 end_time: float) -> None:
        self.output = output
        self.launcher = launcher
        self.baseline = baseline
        self.end_time = end_time
        self.next_event_check = time.monotonic()

    def live(self, cap: float = 15) -> float:
        """Return a bounded remaining timeout, failing closed on guard loss."""
        if (self.launcher.poll() is not None
                or (self.output / "stop.request").exists()):
            raise RuntimeError("Owned engine unavailable during context ladder")
        if time.monotonic() >= self.next_event_check:
            lab.check_hardware_events(self.baseline)
            self.next_event_check = time.monotonic() + 30
        remaining = self.end_time - time.monotonic()
        if remaining <= 0:
            raise TimeoutError("Context ladder total job budget expired")
        return min(cap, remaining)

    def api(self, route: str, payload: Optional[dict] = None) -> Any:
        """Use loopback-only, no-proxy/no-redirect existing JSON requests."""
        value = trial.request_json(owner.ENDPOINT, route, payload,
                                   timeout=self.live())
        self.live()
        return value

    def tokens(self, text: str, *, add_special: bool = False) -> list[int]:
        """Use native special-token policy only for complete rendered inputs."""
        result = self.api("/tokenize", {"content": text,
                                        "add_special": add_special,
                                        "parse_special": True})
        ids = result.get("tokens")
        if (not isinstance(ids, list) or len(ids) > MAX_TOKENIZER_IDS
                or any(type(t) is not int or t < 0 for t in ids)):
            raise ValueError("Tokenizer returned invalid token IDs")
        return ids

    def measure(self, text: str) -> dict:
        """Count all rendered chat/template tokens before sending a request."""
        rendered = self.api("/apply-template", {
            "messages": [{"role": "user", "content": text}]})
        prompt = rendered.get("prompt")
        if not isinstance(prompt, str) or not prompt:
            raise ValueError("Template endpoint returned no rendered prompt")
        # Both pinned Dhir and b11838 chat completion paths tokenize rendered
        # input with add_special=true/parse_special=true. Calibration checks
        # the actual prompt usage for each native runtime/model combination.
        # The vocabulary decides BOS/EOS insertion; do not add a numeric offset.
        # Dhir's add_bos_token=true accounts for the earlier5-versus6 mismatch.
        ids = self.tokens(prompt, add_special=True)
        return {"count": len(ids), "token_ids": ids, "rendered": prompt,
                "rendered_sha256": text_hash(prompt),
                "input_text_sha256": text_hash(text),
                "tokenizer_policy": "rendered; add_special=true; "
                                    "parse_special=true"}


def wait_ready(session: LiveSession, profile: dict, state: dict) -> None:
    """Bound readiness by both the600s stage and remaining job allowance."""
    started = time.monotonic()
    old_end = session.end_time
    session.end_time = min(old_end, started + 600)
    try:
        while True:
            session.live()
            try:
                health = session.api("/health")
                models = session.api("/v1/models")
            except (OSError, ValueError):
                time.sleep(min(1, session.live()))
                continue
            if health.get("status") != "ok":
                time.sleep(min(1, session.live()))
                continue
            owner.indic.validate_ready(health, models, profile["alias"])
            native = owner.owned_server_record(session.output, session.launcher)
            state["listener_ownership"] = owner.assert_owned_listener(native)
            state["native_process"] = native
            break
        state["load_seconds"] = time.monotonic() - started
        owner.save_json(session.output / "props.json", session.api("/props"))
        rendered = session.api("/apply-template", {
            "messages": [{"role": "user", "content": "hi"}]})
        owner.record_template_probe(session.output, profile, rendered, state)
    finally:
        session.end_time = old_end


def snapshot(session: LiveSession, native_pid: int, path: Path) -> dict:
    """Keep allocator capacity, retained tokens and physical counters distinct."""
    session.live()
    result = {"captured_utc": datetime.now(timezone.utc).isoformat(),
              "system": lab.memory_snapshot(),
              "server_process": lab.process_memory(native_pid),
              "occupancy_note": "Slot n_prompt_tokens is a retained-token "
                                "proxy, not physical KV-used bytes"}
    for name, route in (("slots", "/slots"), ("props", "/props")):
        try:
            result[name] = session.api(route)
        except (OSError, ValueError) as exc:
            result[name + "_unavailable"] = str(exc)
    try:
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}),
                                             benchmark.NoRedirect())
        with opener.open(owner.ENDPOINT.removesuffix("/v1") + "/metrics",
                         timeout=session.live()) as response:
            raw = response.read(2 * 1024 * 1024 + 1)
        if len(raw) > 2 * 1024 * 1024:
            raise ValueError("Metrics response exceeds2MiB")
        metrics = raw.decode("utf-8")
        metrics_path = path.with_suffix(".metrics.txt")
        with metrics_path.open("x", encoding="utf-8", newline="\n") as out:
            out.write(metrics)
        result["metrics"] = {"path": metrics_path.name,
                             "sha256": text_hash(metrics)}
    except (OSError, ValueError) as exc:
        result["metrics_unavailable"] = str(exc)
    session.live()
    owner.save_json(path, result)
    return result


def allocation_evidence(output: Path) -> dict:
    """Extract raw logged KV capacity lines without fabricating occupied bytes."""
    logs = list((output / "server/runs").glob("*/server.log"))
    if len(logs) != 1:
        return {"status": "unavailable", "reason": "No unique server log"}
    lines = logs[0].read_text(encoding="utf-8", errors="replace").splitlines()
    selected = [{"line": i + 1, "text": line}
                for i, line in enumerate(lines)
                if "KV buffer size" in line
                or ("llama_kv_cache:" in line and "cells" in line)]
    return {"status": "observed" if selected else "unavailable",
            "log": str(logs[0].relative_to(output)),
            "log_sha256_at_capture": lab.digest(logs[0]), "lines": selected,
            "note": "Allocation log evidence only; no physical used-byte "
                    "gauge or attribution of system-memory deltas"}


def require_collected_greeting(receipt: dict) -> None:
    """Distinguish completed output from failed measurement/cache controls."""
    if receipt.get("status") == "collected":
        return
    if receipt.get("token_count_error"):
        raise RuntimeError(
            "Greeting token-count calibration failed: rendered="
            f"{receipt.get('input_tokens_measured')}, reported="
            f"{receipt.get('reported_prompt_tokens')}; response completion "
            "remains recorded separately")
    if receipt.get("cache_control_error"):
        raise RuntimeError(
            "Greeting cache-control check failed; response completion "
            "remains recorded separately")
    if receipt.get("classification", {}).get("status") != "complete":
        raise RuntimeError(
            "Greeting did not produce a complete response; inspect its "
            "classification and declared caps")
    raise RuntimeError("Greeting collection control failed; inspect receipt")


def collect_case(session: LiveSession, native_pid: int, name: str,
                 text: str, measured: dict, alias: str, context: int,
                 deadline: float, cache: bool,
                 output_tokens: int = OUTPUT_TOKENS,
                 cohort: str = "diagnostic",
                 sampling_override: Optional[str] = None) -> dict:
    """Freeze and bound a whole streamed request; partial work stays unscored."""
    if measured["count"] + output_tokens + MARGIN_TOKENS > context:
        raise ValueError("Actual rendered input plus reserve exceeds slot")
    recipe = context_sampling_recipe(sampling_override, output_tokens)
    if recipe is not None and (name == "greeting"
            or cohort not in {context_output_cohort(False, output_tokens, sampling_override),
                              context_output_cohort(True, output_tokens, sampling_override)}):
        raise ValueError("Sampled context requires its own labelled cohort; greeting stays T0")
    case = session.output / "cases" / name
    case.mkdir(parents=True, exist_ok=False)
    owner.save_json(case / "tokens.json", measured)
    payload = owner.indic.make_payload(text, alias, max_tokens=output_tokens)
    payload["cache_prompt"] = cache
    if recipe is not None:
        payload.update(recipe)
    seconds = session.live(deadline)
    request = case / "request.json"
    response = case / "response.json"
    owner.save_json(request, {"endpoint": owner.ENDPOINT, "payload": payload,
                             "deadline": seconds,
                             "response_file": str(response)})
    snapshot(session, native_pid, case / "before.json")
    started = time.monotonic()
    receipt = {"id": name, "status": "running", "scored": False,
               "cohort": cohort,
               "input_tokens_measured": measured["count"],
               "request_sha256": lab.digest(request),
               "tokens_sha256": lab.digest(case / "tokens.json"),
               "cache_requested": cache, "max_output_tokens": output_tokens,
               "declared_case_deadline_seconds": deadline,
               "worker_socket_timeout_seconds": seconds}
    if recipe is not None:
        receipt.update(context_sampling_override=sampling_override, context_sampling_recipe=dict(recipe),
            context_sampling_schema="thinking-context-sampling-v1",
            context_sampling_scope="Publisher recipe on context request only; separate greeting keeps default T0 recipe")
    owner.save_json(case / "collection.json", receipt)
    try:
        outer_cap = session.live(deadline)
        receipt["enforced_outer_cap_seconds"] = outer_cap
        receipt["deadline_scope"] = (
            "remaining-job-budget" if outer_cap < deadline else "whole-case")
        owner.save_json(case / "collection.json", receipt)
        code = owner.collect_child(
            [sys.executable, "-u", str(owner.WORKER), "--worker", str(request)],
            case / "worker.log", session.launcher,
            session.output / "stop.request", outer_cap)
        body = lab.read_json(response) if response.exists() else None
        classified = owner.indic.classify_response(
            body, f"worker_exit_{code}" if code else None)
        usage = body.get("usage", {}) if isinstance(body, dict) else {}
        usage = usage if isinstance(usage, dict) else {}
        actual = usage.get("prompt_tokens")
        calibrated = type(actual) is int and actual == measured["count"]
        receipt.update(
            status="collected" if classified["status"] == "complete"
            and calibrated else "collection-stopped",
            classification=classified, worker_returncode=code,
            token_count_calibrated=calibrated, reported_prompt_tokens=actual,
            usage=usage, timings=body.get("timings") if body else None,
            benchmark=body.get("benchmark") if body else None,
            response_sha256=lab.digest(response) if response.exists() else None,
            limitation="Completion is not correctness; no grading performed")
        if not calibrated:
            receipt["token_count_error"] = (
                "Usage and rendered count differ; stop, inspect policy, "
                "do not silently relabel the rung")
        details = usage.get("prompt_tokens_details")
        cached = (details.get("cached_tokens")
                  if isinstance(details, dict) else None)
        if type(cached) is not int:
            timings = body.get("timings") if isinstance(body, dict) else None
            cached = timings.get("cache_n") if isinstance(timings, dict) else None
        receipt["observed_cached_tokens"] = cached
        receipt["reuse_observation"] = (
            "reuse-observed" if type(cached) is int and cached > 0
            else "reuse-not-observed" if cached == 0 else "unavailable")
        receipt["cold_cache_control_verified"] = (
            cached == 0 if not cache else None)
        if not cache and (type(cached) is not int or cached != 0):
            receipt.update(status="collection-stopped", cache_control_error=
                           "Cold-request cache count is missing or nonzero")
    except BaseException as exc:
        receipt.update(status=("job-budget-exhausted"
                       if receipt.get("deadline_scope") == "remaining-job-budget"
                       else "deadline") if isinstance(exc, TimeoutError)
                       else "infrastructure-stopped",
                       reason=f"{type(exc).__name__}: {exc}")
        raise
    finally:
        receipt["wall_seconds"] = time.monotonic() - started
        receipt["before_sha256"] = lab.digest(case / "before.json")
        try:
            snapshot(session, native_pid, case / "after.json")
            receipt["after_sha256"] = lab.digest(case / "after.json")
        except Exception as exc:
            receipt["after_unavailable"] = str(exc)
        owner.save_json(case / "collection.json", receipt)
    return receipt


def ladder(session: LiveSession, state: dict, facts: dict, question: str,
           targets: list[int], context: int, deadline: float,
           checkpoint: Callable[[], None]) -> None:
    """Run cold/repeat/edit/omission sequentially, checkpointing each outcome."""
    pid, alias = state["native_process"]["pid"], state["profile"]["alias"]
    output_tokens = state.get("output_tokens", OUTPUT_TOKENS)
    if type(output_tokens) is not int:
        raise ValueError("Context output receipt must retain an integer allowance")
    sampling = state.get("context_sampling_override")
    recipe = context_sampling_recipe(sampling,
        output_tokens if output_tokens != OUTPUT_TOKENS else None, state["profile"])
    if output_tokens != OUTPUT_TOKENS:
        context_output_budget(output_tokens, state["profile"])
        if state.get("cohort") != context_output_cohort(
                state.get("extended_diagnostic", False), output_tokens, sampling):
            raise ValueError("Context output diagnostic cohort does not match its allowance")
    if recipe is not None and (type(state.get("requested_temperature")) is not float
            or state["requested_temperature"] != recipe["temperature"]
            or not exact_sampling_recipe(state.get("context_sampling_recipe"), recipe)
            or not exact_sampling_recipe(state.get("greeting_sampling_recipe"), DEFAULT_CONTEXT_SAMPLING)
            or state.get("context_sampling_schema") != "thinking-context-sampling-v1"):
        raise ValueError("Context sampling provenance must match actual effective recipes")
    state["planned_cases"] = [f"{t}-{v}" for t in targets for v in VARIANTS]
    state["cases"] = []
    state["not_run"] = list(state["planned_cases"])
    checkpoint()
    (session.output / "prepared").mkdir(exist_ok=False)
    for target in targets:
        # A separate preparation deadline cannot consume the generation budget.
        previous_end = session.end_time
        session.end_time = min(previous_end, time.monotonic() + 180)
        try:
            text, measured, words = fit_input(
                target, lambda n: document(facts, question, n), session.measure)
            measured["target"] = target
            measured["filler_words"] = words
            positions = {}
            # Source positions are standalone user-text prefix token counts.
            # Adding BOS/EOS to each substring would distort these positions.
            user_tokens = len(session.tokens(text, add_special=False))
            bundle_end = text.index("\n\nEnd of supplied source bundle.")
            source_tokens = len(session.tokens(
                text[:bundle_end], add_special=False))
            measured["source_bundle_tokens"] = source_tokens
            measured["source_position_tokenizer_policy"] = (
                "user-text prefixes; add_special=false; parse_special=true")
            for key, offset in measured["source_character_offsets"].items():
                position = len(session.tokens(
                    text[:offset], add_special=False))
                positions[key] = {"prefix_tokens": position,
                                  "fraction_of_user_text":
                                  position / max(1, user_tokens),
                                  "fraction_of_source_bundle":
                                  position / max(1, source_tokens)}
            measured["fact_positions"] = positions
            edited, _ = document(facts, question, words, edited=True)
            edited_measure = session.measure(edited)
            edited_measure["edit_delta_tokens"] = (
                edited_measure["count"] - measured["count"])
            omitted_measure = session.measure(facts["omitted_prompt"])
        finally:
            session.end_time = previous_end
        prepared = session.output / "prepared" / f"{target}.json"
        owner.save_json(prepared, {
            "target": target, "cold_repeat_text": text,
            "cold_repeat_measurement": measured, "middle_edit_text": edited,
            "middle_edit_measurement": edited_measure,
            "omitted_text": facts["omitted_prompt"],
            "omitted_measurement": omitted_measure,
            "grading": "not performed; no expected answers loaded"})
        state.setdefault("prepared_inputs", []).append({
            "target": target, "sha256": lab.digest(prepared)})
        checkpoint()
        for variant in VARIANTS:
            name = f"{target}-{variant}"
            selected_text, selected_measure = (
                (edited, edited_measure) if variant == "middle-edit" else
                (facts["omitted_prompt"], omitted_measure)
                if variant == "omitted-history" else (text, measured))
            state["current_case"] = name
            checkpoint()
            if output_tokens != OUTPUT_TOKENS:
                measured_count = selected_measure.get("count")
                if type(measured_count) is not int or measured_count < 0:
                    raise ValueError("Actual rendered diagnostic token count is invalid")
                if measured_count + output_tokens + MARGIN_TOKENS > context:
                    state.update(status="input-reserve-rejected", input_reserve_rejection={
                        "id": name, "input_tokens_measured": measured_count,
                        "max_output_tokens": output_tokens, "context_margin": MARGIN_TOKENS,
                        "actual_context_tokens": context, "request_sent": False,
                        "scored": False,
                        "note": "No request/case receipt created; this and later cases stay not_run"})
                    checkpoint()
                    return
            try:
                options = {"output_tokens": output_tokens, "cohort": state["cohort"]}
                if recipe is not None:
                    options["sampling_override"] = sampling
                result = collect_case(
                    session, pid, name, selected_text, selected_measure, alias,
                    context, deadline, variant in {"repeat", "middle-edit"},
                    **options)
            except BaseException:
                receipt = session.output / "cases" / name / "collection.json"
                if receipt.exists():
                    state["cases"].append(lab.read_json(receipt))
                    state["not_run"].remove(name)
                checkpoint()
                raise
            state["cases"].append(result)
            state["not_run"].remove(name)
            state.pop("current_case", None)
            checkpoint()
            if result["status"] != "collected":
                state["status"] = "collection-stopped"
                return
    state["status"] = "collected"


def validate_options(args: argparse.Namespace) -> None:
    """Keep ordinary budgets unchanged; longer collection is explicitly labelled."""
    maximum_case = 3600 if args.extended_diagnostic else 600
    maximum_job = 21600 if args.extended_diagnostic else 10800
    owner.greeting_token_cap(getattr(args, "greeting_max_tokens", 64))
    context_output_budget(getattr(args, "context_output_tokens", None))
    sampled = context_sampling_recipe(getattr(args, "context_sampling", None),
        getattr(args, "context_output_tokens", None))
    if sampled is not None and getattr(args, "greeting_max_tokens", 64) != 1024:
        raise ValueError("Sampled Thinking context requires a separate T0/1024 greeting")
    if (not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.-]*", args.profile)
            or not math.isfinite(args.deadline)
            or not 0 < args.deadline <= maximum_case
            or not math.isfinite(args.job_seconds)
            or not 1200 <= args.job_seconds <= maximum_job):
        raise ValueError(
            "Require valid profile and finite budgets; ordinary case<=600s/"
            "job<=10800s, explicit extended case<=3600s/job<=21600s")


def execute(args: argparse.Namespace) -> int:
    """Own the guard lifetime, preserve every attempt, then request normal stop."""
    if sys.platform != "win32":
        raise ValueError("Owned context controller requires Windows")
    validate_options(args)
    greeting_cap = owner.greeting_token_cap(
        getattr(args, "greeting_max_tokens", 64))
    profile_path = ROOT / "profiles" / (args.profile + ".json")
    profile = lab.read_json(profile_path)
    output_override = getattr(args, "context_output_tokens", None)
    output_tokens = context_output_budget(output_override, profile)
    sampling_override = getattr(args, "context_sampling", None)
    sampling_recipe = context_sampling_recipe(sampling_override,
        output_override, profile)
    requested_ctx = int(profile["args"][
        profile["args"].index("--ctx-size") + 1])
    # The same validation repeats with real /props after load.
    validate_capacity(profile, {"default_generation_settings": {
        "n_ctx": requested_ctx}, "total_slots": 1}, args.targets, output_override)
    auth_path = owner.physical_path(args.authorization)
    authorization = lab.read_json(auth_path)
    baseline = owner.validate_authorization(authorization, args.profile)
    runtime = owner.physical_path(args.runtime)
    model = owner.physical_path(args.model_path)
    output = owner.physical_path(args.output, must_exist=False)
    if not runtime.is_dir() or not model.is_file():
        raise ValueError("Runtime directory/model file missing")
    engines = list(runtime.rglob("llama-server.exe"))
    if len(engines) != 1:
        raise ValueError("Runtime must contain exactly one server executable")
    binaries = [engines[0], *engines[0].parent.glob("*.dll")]
    for binary in binaries:
        owner.physical_path(binary)
    lab.check_stop_floors(profile)
    lab.check_reasoning_settings(profile)
    spec = lab.model_spec(profile["model"])
    for artifact, _ in lab.model_artifact_paths(model, spec):
        owner.physical_path(artifact)
    graph = graph_contract(profile)
    graph_metadata = graph.inspect_profile_model(model, profile, spec)
    facts, question, pins = load_fixture()
    output.mkdir(parents=True, exist_ok=False)
    record = output / "owned-context-ladder.json"
    state = {
        "status": "preflight", "started_utc": datetime.now(
            timezone.utc).isoformat(), "fixture_id": "context-ladder-v1",
        "cohort": context_output_cohort(args.extended_diagnostic, output_override, sampling_override),
        "extended_diagnostic": args.extended_diagnostic,
        "greeting_deadline_seconds": 600,
        "greeting_max_output_tokens": greeting_cap,
        "greeting_cap_cohort": "default64" if greeting_cap == 64
            else "explicit-capped-diagnostic",
        "profile_name": args.profile,
        "profile": profile, "profile_sha256": lab.digest(profile_path),
        "authorization": authorization,
        "authorization_sha256": lab.digest(auth_path), "fixture_pins": pins,
        "model_path": str(model), "runtime_path": str(runtime),
        "expected_model_spec": spec, "deadline_seconds": args.deadline,
        "graph_metadata_validation": graph_metadata,
        "job_seconds": args.job_seconds, "targets": args.targets,
        "normal_stop_reserve_seconds": 90,
        "output_tokens": output_tokens, "context_margin": MARGIN_TOKENS,
        "requested_seed": 73, "requested_temperature": 0,
        "reasoning_budget": None, "grading": "not performed",
        "planned_cases": [f"{t}-{v}" for t in args.targets for v in VARIANTS],
        "not_run": [f"{t}-{v}" for t in args.targets for v in VARIANTS],
        "cases": [],
        "resume": "Fresh directory only; completed receipts immutable. "
                  "No automatic retries or promotion.",
        "code_hashes": {str(p.relative_to(ROOT)): lab.digest(p) for p in (
            Path(__file__), Path(owner.__file__), Path(file_probe.__file__),
            ROOT / "lab.py", ROOT / "benchmark.py", owner.WORKER,
            Path(graph.__file__), Path(graph.gguf_metadata.__file__))},
    }
    if output_override is not None:
        state.update(context_output_override_tokens=output_override,
            context_output_scope="Whole sampled context answer: reasoning plus final; greeting cap unchanged",
            context_output_diagnostic=True)
    if sampling_recipe is not None:
        state.update(requested_temperature=sampling_recipe["temperature"],
            context_sampling_override=sampling_override, context_sampling_recipe=dict(sampling_recipe),
            greeting_sampling_recipe=dict(DEFAULT_CONTEXT_SAMPLING),
            context_sampling_schema="thinking-context-sampling-v1",
            context_sampling_scope="Context requests only; whole sampled answer includes reasoning plus final, greeting keeps default T0 recipe")
    if qwen4_controls.has_control_marker(profile):
        base_source = Path(qwen4_graph.__file__)
        state["code_hashes"][str(base_source.relative_to(ROOT))] = lab.digest(base_source)
    owner.save_json(record, state)
    launcher = None
    # Reserve the existing guard's45s normal-stop allowance plus telemetry.
    job_end = time.monotonic() + args.job_seconds - 90

    def budget_digest(path: Path) -> str:
        """Check budget around each finite local file hash before any launch."""
        if time.monotonic() >= job_end:
            raise TimeoutError("Preflight exhausted the job budget")
        value = lab.digest(path)
        if time.monotonic() >= job_end:
            raise TimeoutError("Preflight hash exhausted the job budget")
        return value

    try:
        owner.ensure_no_engines(output)
        lab.check_hardware_events(baseline)
        state["preflight"] = lab.memory_snapshot()
        lab.check_memory(state["preflight"], profile, loading=True)
        state["runtime_binary_sha256"] = {
            path.name: budget_digest(path) for path in binaries}
        state["catalog_sha256"] = {
            name: budget_digest(ROOT / "catalog" / name)
            for name in ("models.json", "runtime.json")}
        interpreter = owner.guard_python()
        state["guard_python"] = {"path": str(interpreter),
                                 "sha256": budget_digest(interpreter)}
        command = [str(interpreter), "-I", "-u", str(ROOT / "lab.py"),
                   "--data-dir", str(output / "server"), "run", "--profile",
                   args.profile, "--runtime-dir", str(runtime), "--model-path",
                   str(model), "--port", str(owner.PORT), "--stop-file",
                   str(output / "stop.request"), "--experimental", "--apply"]
        state["launcher_command"] = command
        owner.save_json(record, state)
        if time.monotonic() >= job_end:
            raise TimeoutError("Preflight exhausted the job budget")
        with (output / "launcher.log").open("xb") as handle:
            launcher = subprocess.Popen(command, cwd=ROOT, stdout=handle,
                                         stderr=handle,
                                         creationflags=owner.WINDOWLESS)
        state.update(status="loading", launcher_pid=launcher.pid)
        owner.save_json(record, state)
        session = LiveSession(output, launcher, baseline, job_end)
        wait_ready(session, profile, state)
        context = validate_capacity(profile, lab.read_json(
            output / "props.json"), args.targets, output_override)
        session.live()
        snapshot(session, state["native_process"]["pid"],
                 output / "loaded-empty.json")
        owner.save_json(output / "allocation-loaded.json",
                        allocation_evidence(output))
        # Greeting has its own explicit cap; the600s whole-case gate is fixed.
        state["hi-cold"] = collect_case(
            session, state["native_process"]["pid"], "greeting", "hi",
            session.measure("hi"), profile["alias"], context, 600, False,
            greeting_cap)
        require_collected_greeting(state["hi-cold"])
        state["status"] = "collecting-context-ladder"
        owner.save_json(record, state)
        ladder(session, state, facts, question, args.targets, context,
               args.deadline, lambda: owner.save_json(record, state))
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
            state["allocation_evidence"] = allocation_evidence(output)
        except Exception as exc:
            state["allocation_evidence"] = {"status": "unavailable",
                                            "reason": str(exc)}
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
        "status", "reason", "cleanup_error", "hardware_error", "not_run")},
                     indent=2))
    return 0 if state["status"] == "collected" else 2


def main(argv: Optional[list[str]] = None) -> int:
    """Require explicit identities; a4K profile must select only target1024."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", required=True)
    for name in ("runtime", "model-path", "output", "authorization"):
        parser.add_argument("--" + name, type=Path, required=True)
    parser.add_argument("--targets", type=int, nargs="+", default=list(TARGETS))
    parser.add_argument("--deadline", type=float, default=600)
    parser.add_argument("--greeting-max-tokens", type=int, default=64)
    parser.add_argument("--context-output-tokens", type=int, choices=THINKING_OUTPUT_OPTIONS,
                        help="OwnThinking2507 fullGPU/GPU10 CPUKV16K whole-output3072/8192; default1024 unchanged")
    parser.add_argument("--context-sampling", choices=("publisher",),
                        help="Explicit context-only publisher T0.6/p0.95/k20/minp0/seed73, only with8192 output; greeting/default T0 unchanged")
    parser.add_argument("--extended-diagnostic", action="store_true",
                        help="Label a fresh arm; allow case<=3600s and "
                             "job<=21600s. Greeting remains600s with its own cap.")
    parser.add_argument("--job-seconds", type=float, default=10800)
    try:
        return execute(parser.parse_args(argv))
    except (OSError, ValueError, KeyError, IndexError) as exc:
        print("Cannot start context ladder: " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
