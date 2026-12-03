"""Check the exact Qwen3.5-9B Q4/Q5 graph before a guarded diagnostic.

This module does not start an engine or prove native compatibility. The two
bounded headers were reviewed independently; the guarded launcher must still
verify full artifact/runtime bytes. Full tensor-shape review is a separate
source receipt, not a repeated per-request check. Current scope is text-only,
explicit matching native thinking booleans and native4K/16K allocation, not
native262K capacity. Native probe and quality checks remain separately required.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
from typing import Any, Dict, Mapping

from scripts import gguf_metadata

CONTRACT_VERSION = 2
SOURCE_COMMIT = "4231b23dc2c46661d01157aac5245bdcf03ce4b1"
NATIVE_CONTEXT = 262144
RUNTIME_VARIANT = {
    "id": "b11838-noprefetch-v1",
    "llama_sha256":
        "10331e86ab5bd3f8c08c486f42d900f1dd09dbab218ce54a8684b7ec7b65c35f",
}
TEMPLATE_SHA256 = (
    "7f0e529032c25183bcd66c7f238da2d377f43be754a94e2725a58c4e16d2ed67")
REPO = "unsloth/Qwen3.5-9B-GGUF"
REVISION = "3885219b6810b007914f3a7950a8d1b469d598a5"
CATALOG_ARCHITECTURE = (
    "qwen35 (dense hybrid: 32 blocks, Gated DeltaNet linear attention with "
    "full attention every 4th block; hidden 4096, FFN 12288, 16 heads / "
    "4 KV heads, head dim 256; native context 262144); supported by b11562 "
    "(LLM_ARCH_QWEN35, same arch as the Qwen3.5-0.8B draft)")
MODELS = {
    "qwen35-9b-q4": {
        "repo": REPO, "revision": REVISION,
        "filename": "Qwen3.5-9B-Q4_K_M.gguf", "bytes": 5680522464,
        "sha256":
            "03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8",
        "file_type": 15,
        "reviewed_header_json_sha256":
            "ed90584a53124282515834bd446095edbbcda39ad4ed994f0de9d9b30438839d",
    },
    "qwen35-9b-q5": {
        "repo": REPO, "revision": REVISION,
        "filename": "Qwen3.5-9B-Q5_K_M.gguf", "bytes": 6577841376,
        "sha256":
            "dc2a39aef291f91a9116ad214058da0d86eb648743a124bd8c333787c4b9c91c",
        "file_type": 17,
        "reviewed_header_json_sha256":
            "938685f9088cbd0ba160cd566fc852ebc98b9b84a823772addf8679602da7e5a",
    },
}
GRAPH_INTS = {
    "block_count": 32, "context_length": NATIVE_CONTEXT,
    "embedding_length": 4096, "feed_forward_length": 12288,
    "attention.head_count": 16, "attention.head_count_kv": 4,
    "attention.key_length": 256, "attention.value_length": 256,
    "ssm.conv_kernel": 4, "ssm.state_size": 128, "ssm.group_count": 16,
    "ssm.time_step_rank": 32, "ssm.inner_size": 4096,
    "full_attention_interval": 4, "rope.dimension_count": 64,
}
GRAPH_FLOATS = {
    "rope.freq_base": 10000000.0,
    "attention.layer_norm_rms_epsilon": 9.999999974752427e-07,
}
TOKENIZER_SCALARS = {
    "tokenizer.ggml.model": "gpt2", "tokenizer.ggml.pre": "qwen35",
    "tokenizer.ggml.eos_token_id": 248046,
    "tokenizer.ggml.padding_token_id": 248055,
}
CONTEXT_ENV_NAMES = {
    "LLAMA_ARG_CTX_SIZE", "LLAMA_ARG_CONTEXT_SHIFT",
    "LLAMA_ARG_KV_UNIFIED_PER_SLOT", "LLAMA_ARG_JINJA",
    "LLAMA_ARG_CHAT_TEMPLATE", "LLAMA_ARG_CHAT_TEMPLATE_FILE",
    "LLAMA_ARG_CHAT_TEMPLATE_KWARGS", "LLAMA_ARG_REASONING",
    "LLAMA_ARG_REASONING_EFFORT", "LLAMA_ARG_REASONING_PRESERVE",
    "LLAMA_ARG_THINK", "LLAMA_ARG_THINK_BUDGET",
    "LLAMA_ARG_THINK_BUDGET_MESSAGE",
}
CONTEXT_ENV_PREFIXES = ("LLAMA_ARG_ROPE_", "LLAMA_ARG_YARN_")


def fingerprint(value: Any) -> str:
    """Hash deterministic metadata JSON, never model tensor payloads."""
    text = json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def exact(actual: Any, expected: Any) -> bool:
    """Keep integer, boolean and floating-point identities distinct."""
    return type(actual) is type(expected) and actual == expected


def model_contract(model_id: str) -> Dict[str, Any]:
    """Return pins for one named artifact; never accept a family prefix."""
    if not isinstance(model_id, str) or model_id not in MODELS:
        raise ValueError("No reviewed Qwen3.5-9B contract for model ID")
    return dict(MODELS[model_id])


def profile_context(profile: dict) -> int:
    """Require native4K/16K and a matching explicit boolean/CLI thinking mode."""
    model_contract(profile.get("model"))
    if profile.get("runtime_variant") != RUNTIME_VARIANT:
        raise ValueError("Qwen runtime variant differs from reviewed source")
    kwargs = profile.get("template_kwargs")
    if (not isinstance(kwargs, dict) or set(kwargs) != {"enable_thinking"}
            or type(kwargs["enable_thinking"]) is not bool):
        raise ValueError("Qwen requires only explicit boolean thinking")
    flags = profile.get("args")
    required = ("--ctx-size", "--no-context-shift", "--jinja", "--reasoning")
    if (not isinstance(flags, list)
            or any(not isinstance(value, str) for value in flags)
            or any(flags.count(flag) != 1 for flag in required)):
        raise ValueError("Explicit unique Qwen native context/template required")
    forbidden = {
        "-c", "--context-shift", "--kv-unified-per-slot", "-gan", "-gaw",
        "--grp-attn-n", "--grp-attn-w", "-rea", "--no-jinja",
        "--chat-template", "--chat-template-file", "--chat-template-kwargs",
        "--reasoning-effort", "--reasoning-budget",
        "--reasoning-budget-message", "--reasoning-preserve",
        "--no-reasoning-preserve", "--in-prefix", "--in-suffix",
    }
    for value in flags:
        option = value.partition("=")[0]
        if (option in forbidden or "rope" in option or "yarn" in option
                or (option in required and option != value)):
            raise ValueError("Alternative Qwen context/template option denied")
    context_index = flags.index("--ctx-size") + 1
    thinking_index = flags.index("--reasoning") + 1
    if (context_index >= len(flags)
            or flags[context_index] not in {"4096", "16384"}
            or thinking_index >= len(flags)
            or flags[thinking_index] != (
                "on" if kwargs["enable_thinking"] else "off")):
        raise ValueError("Qwen requires native4K/16K and matching reasoning")
    return int(flags[context_index])


def validate_native_probe(profile: dict, rendered: dict) -> Dict[str, Any]:
    """Check the actual simple-hi generation suffix for the declared mode.

    Controllers must call this after saving their native /apply-template probe.
    This verifies rendering, not trained effort, delivered reasoning or quality.
    Existing false-only export helpers must remain false-only.
    """
    profile_context(profile)
    prompt = rendered.get("prompt") if isinstance(rendered, dict) else None
    thinking = profile["template_kwargs"]["enable_thinking"]
    suffix = "<|im_start|>assistant\n<think>\n"
    if not thinking:
        suffix += "\n</think>\n\n"
    if not isinstance(prompt, str) or not prompt.endswith(suffix):
        raise ValueError("Actual Qwen native thinking suffix differs")
    return {"enable_thinking": thinking,
            "generation_suffix_sha256": hashlib.sha256(
                suffix.encode("utf-8")).hexdigest(),
            "rendered_prompt_sha256": hashlib.sha256(
                prompt.encode("utf-8")).hexdigest(),
            "effort_level": None,
            "scope": "Simple native probe rendering only; no quality claim"}


def validate_environment(environ: Mapping[str, str]) -> Dict[str, Any]:
    """Reject inherited context/template changes without logging values."""
    names = {name.upper() for name in environ}
    conflicts = sorted(name for name in names if name in CONTEXT_ENV_NAMES
                       or name.startswith(CONTEXT_ENV_PREFIXES))
    if conflicts:
        raise ValueError("Inherited Qwen control requires review: "
                         + ", ".join(conflicts))
    return {"status": "no-inherited-context-or-template-overrides",
            "checked_names": sorted(CONTEXT_ENV_NAMES),
            "checked_prefixes": list(CONTEXT_ENV_PREFIXES),
            "environment_values_recorded": False}


def validate_metadata(metadata: dict, profile: dict) -> Dict[str, Any]:
    """Bind hybrid scalars, native template and observed tokenizer metadata."""
    requested = profile_context(profile)
    contract = model_contract(profile["model"])
    expected = {"general.architecture": "qwen35", "tensor_count": 427,
                "general.file_type": contract["file_type"]}
    expected.update({"qwen35." + key: value for key, value in
                     (GRAPH_INTS | GRAPH_FLOATS).items()})
    checked = {}
    for key, value in expected.items():
        if not exact(metadata.get(key), value):
            raise ValueError("Actual Qwen graph scalar differs: " + key)
        checked[key] = value
    sections = metadata.get("qwen35.rope.dimension_sections")
    if (not isinstance(sections, list) or len(sections) != 4
            or any(not exact(a, b) for a, b in
                   zip(sections, [11, 11, 10, 0]))):
        raise ValueError("Actual Qwen RoPE sections differ")
    checked["qwen35.rope.dimension_sections"] = list(sections)
    for key in metadata:
        if key.startswith("qwen35.") and key not in checked:
            raise ValueError("Unreviewed Qwen graph metadata: " + key)
    template = metadata.get("tokenizer.chat_template")
    if (not isinstance(template, str) or hashlib.sha256(
            template.encode("utf-8")).hexdigest() != TEMPLATE_SHA256):
        raise ValueError("Actual Qwen artifact chat template differs")
    observed_tokenizer = {
        key: value for key, value in metadata.items()
        if key.startswith("tokenizer.") and key != "tokenizer.chat_template"}
    if (set(observed_tokenizer) != set(TOKENIZER_SCALARS)
            or any(not exact(observed_tokenizer[key], value)
                   for key, value in TOKENIZER_SCALARS.items())):
        raise ValueError("Actual Qwen tokenizer scalars differ")
    return {
        "contract_version": CONTRACT_VERSION,
        "model_catalog_id": profile["model"], "source_commit": SOURCE_COMMIT,
        "native_context_tokens": NATIVE_CONTEXT,
        "requested_context_tokens": requested, "checked_scalars": checked,
        "chat_template_sha256": TEMPLATE_SHA256,
        "tokenizer_scalar_observations": observed_tokenizer,
        "tokenizer_absence_note": "No BOS/add-BOS/add-EOS scalar observed; "
            "do not infer effective native special-token behavior from absence.",
        "requested_template_kwargs": dict(profile["template_kwargs"]),
        "metadata_snapshot_sha256": fingerprint(metadata),
        "reviewed_header_json_sha256": contract["reviewed_header_json_sha256"],
        "status": "header-contract-matched",
        "limitations": "Header and scalar match only. Full artifact hashes, "
            "source tensor-shape review, native template/token calibration, "
            "allocation and quality need separate qualification. No vision "
            "or thinking quality result follows from this check.",
    }


def inspect_profile_model(path: Path, profile: dict,
                          spec: dict) -> Dict[str, Any]:
    """Inspect bounded metadata/size; guarded launch remains the full-SHA gate."""
    environment = validate_environment(os.environ)
    contract = model_contract(profile.get("model"))
    keys = ("repo", "revision", "filename", "bytes", "sha256")
    if (any(not exact(spec.get(key), contract[key]) for key in keys)
            or spec.get("architecture") != CATALOG_ARCHITECTURE):
        raise ValueError("Catalog differs from exact Qwen artifact contract")
    actual_bytes = path.stat().st_size
    if actual_bytes != contract["bytes"]:
        raise ValueError("Qwen file size differs from pinned artifact")
    metadata = gguf_metadata.inspect(
        path, total_bytes=actual_bytes, include_tokenizer_scalars=True)
    result = validate_metadata(metadata, profile)
    result["expected_artifact"] = {
        **{key: contract[key] for key in keys}, "architecture": "qwen35"}
    result["observed_file_bytes"] = actual_bytes
    result["environment_check"] = environment
    result["full_model_sha256_checked_here"] = False
    result["artifact_verification"] = (
        "This check binds catalog pins, actual metadata and size. The owned "
        "launcher must verify complete artifact/runtime SHA256 before load.")
    return result
