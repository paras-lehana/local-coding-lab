"""Finite4B Q6 placement extension over the immutable V1 graph.

Retain CPU0/16K and GPU2/4K; propose GPU33 CPU4K/CPU16K/GPU16K KV.
No engine, full-weight hash, benchmark or generated-code execution lives here.
Root must review/adopt this module, profiles and collector patches before use.
"""
from __future__ import annotations

from copy import deepcopy
import hashlib
from pathlib import Path
from typing import Any, Dict, Mapping

from scripts import qwen35_4b_graph_contract as base


CONTRACT_VERSION = 3
CONTROL_KEY = "qwen35_4b_control"
BASE_SOURCE_SHA256 = (
    "6836ce19292848ab99db8f2816ec7f3f23b8f5a944c6678f06f419c858ec9a01"
)
MODELS = deepcopy(base.MODELS)
gguf_metadata = base.gguf_metadata
BASE_ARGS = (
    "--gpu-layers", "0", "--ctx-size", "4096",
    "--threads", "4", "--threads-batch", "4",
    "--cpu-mask", "0x5554", "--cpu-strict", "1",
    "--cpu-mask-batch", "0x5554", "--cpu-strict-batch", "1",
    "--batch-size", "32", "--ubatch-size", "32",
    "--flash-attn", "on",
    "--cache-type-k", "f16", "--cache-type-v", "f16",
    "--no-kv-offload", "--no-op-offload", "--no-host",
    "--load-mode", "mmap", "--no-repack", "--no-warmup",
    "--jinja", "--reasoning", "off", "--reasoning-format", "deepseek",
    "--predict", "1024", "--temp", "0", "--top-p", "1",
    "--top-k", "0", "--min-p", "0", "--repeat-penalty", "1",
    "--cache-ram", "0", "--ctx-checkpoints", "0",
    "--fit", "off", "--timeout", "1200", "--metrics",
    "--no-context-shift", "--offline", "--no-ui", "--verbosity", "4",
)
PROFILE_FIELDS = {
    "model", "alias", "locally_tested", "validation_status", "evidence",
    "load_min_ram_free_gib", "load_min_commit_available_gib",
    "load_min_vram_free_mib", "stop_min_ram_free_gib",
    "stop_min_commit_available_gib", "stop_min_vram_free_mib", "stop_gpu_c",
    "working_set_limit_gib", "working_set_reserve_gib", "runtime_variant",
    "template_kwargs", "template_probe", "args", CONTROL_KEY,
}
COMMON_CONTROLS = {
    "model": "qwen35-4b-q6", "locally_tested": False,
    "validation_status": "prepared-source-only-next-control-not-qualified",
    "stop_min_ram_free_gib": 2.5,
    "stop_min_commit_available_gib": 1,
    "stop_min_vram_free_mib": 400,
    "stop_gpu_c": 84,
    "working_set_limit_gib": 4.5,
    "working_set_reserve_gib": 3.5,
    "runtime_variant": base.RUNTIME_VARIANT,
    "template_kwargs": {"enable_thinking": False},
    "template_probe": {
        "contains": ["<|im_start|>assistant\n<think>\n\n</think>"],
        "excludes": [],
    },
}
CONTROLS = {
    "cpu16k-off": {
        "context": 16384, "gpu_layers": 0,
        "alias": "qwen35-4b-q6-cpu16k-lab",
        "load_min_ram_free_gib": 8.5,
        "load_min_commit_available_gib": 4,
        "load_min_vram_free_mib": 1024,
    },
    "gpu2-4k-off": {
        "context": 4096, "gpu_layers": 2,
        "alias": "qwen35-4b-q6-gpu2-4k-lab",
        "load_min_ram_free_gib": 8,
        "load_min_commit_available_gib": 4.5,
        "load_min_vram_free_mib": 2048,
    },
    "gpu33-4k-cpukv-off": {
        "context": 4096, "gpu_layers": 33, "kv_offload": False,
        "alias": "qwen35-4b-q6-gpu33-cpukv4k-lab",
        "load_min_ram_free_gib": 8,
        "load_min_commit_available_gib": 7,
        "load_min_vram_free_mib": 4864,
    },
    "gpu33-16k-cpukv-off": {
        "context": 16384, "gpu_layers": 33, "kv_offload": False,
        "alias": "qwen35-4b-q6-gpu33-cpukv16k-lab",
        "load_min_ram_free_gib": 8.5,
        "load_min_commit_available_gib": 7.5,
        "load_min_vram_free_mib": 4992,
    },
    "gpu33-16k-gpukv-off": {
        "context": 16384, "gpu_layers": 33, "kv_offload": True,
        "alias": "qwen35-4b-q6-gpu33-gpukv16k-lab",
        "load_min_ram_free_gib": 8.5,
        "load_min_commit_available_gib": 8.25,
        "load_min_vram_free_mib": 5504,
    },
}


def has_control_marker(profile: Any) -> bool:
    """Presence, including null/unknown, prevents falling back to V1."""
    return isinstance(profile, dict) and CONTROL_KEY in profile


def _same(actual: Any, expected: Any) -> bool:
    """Reject nested bool/int/float coercions in admitted control values."""
    if type(actual) is not type(expected):
        return False
    if isinstance(expected, dict):
        return set(actual) == set(expected) and all(
            _same(actual[key], value) for key, value in expected.items()
        )
    if isinstance(expected, (list, tuple)):
        return len(actual) == len(expected) and all(
            _same(a, b) for a, b in zip(actual, expected)
        )
    return actual == expected


def _verify_base_source() -> None:
    """Bind only the small reviewed Python source, never a model binary."""
    observed = hashlib.sha256(Path(base.__file__).read_bytes()).hexdigest()
    if observed != BASE_SOURCE_SHA256:
        raise ValueError("Immutable Qwen4 V1 source changed; new review needed")


def expected_args(control_id: str) -> list[str]:
    """Permit only the finite reviewed layer/context/cache-placement recipe."""
    if not isinstance(control_id, str) or control_id not in CONTROLS:
        raise ValueError("Unknown exact Qwen4 expansion control")
    rule = CONTROLS[control_id]
    flags = list(BASE_ARGS)
    for flag, value in (
        ("--ctx-size", rule["context"]),
        ("--gpu-layers", rule["gpu_layers"]),
    ):
        flags[flags.index(flag) + 1] = str(value)
    if rule.get("kv_offload", False):
        flags[flags.index("--no-kv-offload")] = "--kv-offload"
    return flags


def profile_context(profile: dict) -> int:
    """Accept only five exact control shapes/gates, without widening V1."""
    _verify_base_source()
    if not isinstance(profile, dict) or set(profile) != PROFILE_FIELDS:
        raise ValueError("Qwen4 expansion profile fields differ")
    control_id = profile[CONTROL_KEY]
    flags = expected_args(control_id)
    rule = CONTROLS[control_id]
    expected = dict(COMMON_CONTROLS)
    expected.update({key: rule[key] for key in (
        "alias", "load_min_ram_free_gib", "load_min_commit_available_gib",
        "load_min_vram_free_mib",
    )})
    for key, value in expected.items():
        if not _same(profile.get(key), value):
            raise ValueError("Qwen4 expansion control differs: " + key)
    if not _same(profile["args"], flags):
        raise ValueError("Qwen4 expansion arguments differ from exact control")
    if (
        not isinstance(profile["evidence"], str)
        or not 1 <= len(profile["evidence"]) <= 4096
    ):
        raise ValueError("Qwen4 expansion needs bounded source rationale")
    base.profile_context(_base_projection(profile))
    return rule["context"]


def _base_projection(profile: dict) -> dict:
    """Validate graph identity through V1's original CPU4K scope only."""
    projected = deepcopy(profile)
    projected.pop(CONTROL_KEY, None)
    projected["args"] = list(BASE_ARGS)
    return projected


def model_contract(model_id: str) -> Dict[str, Any]:
    """A new placement never admits a different quant/checkpoint."""
    _verify_base_source()
    return base.model_contract(model_id)


def validate_environment(environ: Mapping[str, str]) -> Dict[str, Any]:
    """Reuse strict V1 environment rejection without printing values."""
    _verify_base_source()
    return base.validate_environment(environ)


def _extend_result(result: dict, profile: dict) -> dict:
    """Separate source placement predictions from native allocation evidence."""
    rule = CONTROLS[profile[CONTROL_KEY]]
    gpu_layers = rule["gpu_layers"]
    gpu_model = (3514988544 if gpu_layers == 33 else
                 609671168 if gpu_layers == 2 else 0)
    result.update({
        # Historical two-control metadata remains unchanged in future calls.
        "contract_version": 2 if gpu_layers in (0, 2) else CONTRACT_VERSION,
        "base_contract_version": base.CONTRACT_VERSION,
        "base_contract_source_sha256": BASE_SOURCE_SHA256,
        "control_id": profile[CONTROL_KEY],
        "requested_context_tokens": rule["context"],
        "requested_gpu_layers": rule["gpu_layers"],
        "source_expected_attention_kv_capacity_bytes":
            rule["context"] * 8 * 4 * 256 * 2 * 2,
        "source_expected_recurrent_capacity_bytes": 52690944,
        "source_expected_gpu_stored_tensor_span_bytes":
            gpu_model,
        "source_tied_gpu_embedding_duplicate_bytes":
            521472000 if gpu_layers > 0 else 0,
        "source_expected_cpu_stored_tensor_span_bytes":
            521472000 if gpu_layers == 33 else
            3426789376 if gpu_layers == 2 else 3514988544,
        "placement_predictions_are_native_measurements": False,
        "limitations": "Exact source/header contract only. Guarded full "
            "artifact/runtime verification, actual buffer placement, memory "
            "qualification, quality and editor checks remain separate. "
            "GPU2 plus16K, thinking, other quants/KV and extra flags denied.",
    })
    if gpu_layers == 33:
        attention_bytes = rule["context"] * 8 * 4 * 256 * 2 * 2
        offload = rule["kv_offload"]
        result.update({
            "source_expected_attention_kv_backend": "CUDA0" if offload else "CPU",
            "source_expected_recurrent_backend": "CUDA0" if offload else "CPU",
            "source_expected_cpu_attention_kv_capacity_bytes":
                0 if offload else attention_bytes,
            "source_expected_gpu_attention_kv_capacity_bytes":
                attention_bytes if offload else 0,
            "source_expected_cpu_recurrent_capacity_bytes":
                0 if offload else 52690944,
            "source_expected_gpu_recurrent_capacity_bytes":
                52690944 if offload else 0,
            "requested_op_offload": False,
            "requested_context_checkpoints": 0,
            "limitations": "Exact source/header contract only. GPU33 includes "
                "all32 repeating blocks plus output; CPU input embedding stays "
                "mapped and tied GPU output copy is included. KV offload moves "
                "both attention and recurrent state when all layers are CUDA. "
                "Backend allocation, scheduler path, Windows accounting, "
                "fresh admission, quality and editor use remain unmeasured. "
                "Operation offload, checkpoints, thinking, other quants/KV "
                "and extra flags are denied.",
        })
    return result


def validate_metadata(metadata: dict, profile: dict) -> Dict[str, Any]:
    """Keep actual426 tied tensors and all tokenizer/template pins unchanged."""
    profile_context(profile)
    result = base.validate_metadata(metadata, _base_projection(profile))
    return _extend_result(result, profile)


def inspect_profile_model(path: Path, profile: dict, spec: dict) -> Dict[str, Any]:
    """Use the existing bounded header inspection/full-SHA delegation contract."""
    profile_context(profile)
    result = base.inspect_profile_model(path, _base_projection(profile), spec)
    return _extend_result(result, profile)


def validate_native_probe(profile: dict, rendered: dict) -> Dict[str, Any]:
    """Verify actual false-mode suffix without inventing a trained effort knob."""
    profile_context(profile)
    prompt = rendered.get("prompt") if isinstance(rendered, dict) else None
    suffix = "<|im_start|>assistant\n<think>\n\n</think>\n\n"
    if not isinstance(prompt, str) or not prompt.endswith(suffix):
        raise ValueError("Actual Qwen4 expansion false-mode suffix differs")
    return {
        "enable_thinking": False, "effort_level": None,
        "generation_suffix_sha256": hashlib.sha256(
            suffix.encode("utf-8")).hexdigest(),
        "rendered_prompt_sha256": hashlib.sha256(
            prompt.encode("utf-8")).hexdigest(),
        "scope": "Native false-mode rendering only; no quality claim",
    }
