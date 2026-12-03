"""Bind the actual Qwen3.5-4B Q6 header to one initial CPU4K control.

The4B source has426 tensors and tied embeddings; it is not the9B427-tensor
contract. This module checks metadata only. The launcher must independently
verify the complete artifact/runtime SHA256 before any guarded native load.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
from typing import Any, Dict, Mapping

from scripts import gguf_metadata


CONTRACT_VERSION = 1
SOURCE_COMMIT = "4231b23dc2c46661d01157aac5245bdcf03ce4b1"
NATIVE_CONTEXT = 262144
TENSOR_COUNT = 426
TEMPLATE_SHA256 = (
    "7f0e529032c25183bcd66c7f238da2d377f43be754a94e2725a58c4e16d2ed67"
)
HEADER_JSON_SHA256 = (
    "0106d7cc0d78176b2b729b5a69b48c207896708e23a6c585f362f1016d2f4f53"
)
RUNTIME_VARIANT = {
    "id": "b11838-noprefetch-v1",
    "llama_sha256":
        "10331e86ab5bd3f8c08c486f42d900f1dd09dbab218ce54a8684b7ec7b65c35f",
}
CATALOG_ARCHITECTURE = (
    "qwen35 (4B dense hybrid:32blocks,24Gated DeltaNet recurrent and8full "
    "attention; hidden2560,FFN9216,16Q/4KVheads,head256; tied embedding/output; "
    "426actualGGUFtensors,noMTP; native262144; source4231b23dc2c4)"
)
MODELS = {
    "qwen35-4b-q6": {
        "repo": "unsloth/Qwen3.5-4B-GGUF",
        "revision": "e87f176479d0855a907a41277aca2f8ee7a09523",
        "filename": "Qwen3.5-4B-Q6_K.gguf",
        "bytes": 3525956768,
        "sha256":
            "fdedd781c9ce676ab66b018ca247ff78e8a33c98098a822c1e2d5075e7718f66",
        "file_type": 18,
        "reviewed_header_json_sha256": HEADER_JSON_SHA256,
    },
}
GRAPH_INTS = {
    "block_count": 32, "context_length": NATIVE_CONTEXT,
    "embedding_length": 2560, "feed_forward_length": 9216,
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
    "LLAMA_ARG_THINK_BUDGET_MESSAGE", "LLAMA_ARG_N_GPU_LAYERS",
    "LLAMA_ARG_N_CPU_MOE", "LLAMA_ARG_N_CPU_FFN", "LLAMA_ARG_DEVICE",
    "LLAMA_ARG_SPLIT_MODE", "LLAMA_ARG_TENSOR_SPLIT", "LLAMA_ARG_MAIN_GPU",
    "LLAMA_ARG_KV_OFFLOAD", "LLAMA_ARG_REPACK", "LLAMA_ARG_LOAD_MODE",
    "LLAMA_ARG_CACHE_TYPE_K", "LLAMA_ARG_CACHE_TYPE_V",
}
CONTEXT_ENV_PREFIXES = ("LLAMA_ARG_ROPE_", "LLAMA_ARG_YARN_")


def fingerprint(value: Any) -> str:
    """Hash deterministic metadata JSON rather than model tensor payloads."""
    data = json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
        allow_nan=False,
    ).encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def exact(actual: Any, expected: Any) -> bool:
    """Reject bool/int and int/float coercions in metadata identity checks."""
    return type(actual) is type(expected) and actual == expected


def model_contract(model_id: str) -> Dict[str, Any]:
    """Accept only the one independently reviewed4B Q6 artifact."""
    if not isinstance(model_id, str) or model_id not in MODELS:
        raise ValueError("No reviewed Qwen3.5-4B Q6 contract for model ID")
    return dict(MODELS[model_id])


def profile_context(profile: dict) -> int:
    """Keep the initial source scope CPU0/4K/f16/nonthinking/no-repack."""
    model_contract(profile.get("model"))
    if profile.get("runtime_variant") != RUNTIME_VARIANT:
        raise ValueError("Qwen4 runtime differs from the reviewed variant")
    kwargs = profile.get("template_kwargs")
    if (
        not isinstance(kwargs, dict) or set(kwargs) != {"enable_thinking"}
        or kwargs["enable_thinking"] is not False
    ):
        raise ValueError("Initial Qwen4 contract requires thinking=false")
    flags = profile.get("args")
    if not isinstance(flags, list) or any(
        not isinstance(value, str) for value in flags
    ):
        raise ValueError("Qwen4 requires explicit string arguments")
    values = {
        "--ctx-size": "4096", "--gpu-layers": "0",
        "--cache-type-k": "f16", "--cache-type-v": "f16",
        "--load-mode": "mmap", "--reasoning": "off",
        "--batch-size": "32", "--ubatch-size": "32",
        "--cache-ram": "0", "--ctx-checkpoints": "0",
        "--threads": "4", "--threads-batch": "4",
        "--cpu-mask": "0x5554", "--cpu-strict": "1",
        "--cpu-mask-batch": "0x5554", "--cpu-strict-batch": "1",
        "--flash-attn": "on", "--reasoning-format": "deepseek",
        "--predict": "1024", "--temp": "0", "--top-p": "1",
        "--top-k": "0", "--min-p": "0", "--repeat-penalty": "1",
        "--fit": "off", "--timeout": "1200", "--verbosity": "4",
    }
    switches = {
        "--no-context-shift", "--jinja", "--no-kv-offload",
        "--no-op-offload", "--no-host", "--no-repack", "--no-warmup",
        "--metrics", "--offline", "--no-ui",
    }
    for flag in set(values) | switches:
        if flags.count(flag) != 1:
            raise ValueError("Qwen4 requires unique explicit control: " + flag)
        index = flags.index(flag)
        if flag in values and (
            index + 1 >= len(flags) or flags[index + 1] != values[flag]
        ):
            raise ValueError("Qwen4 initial control differs: " + flag)
    forbidden = {
        "-c", "-ngl", "--n-gpu-layers", "--context-shift",
        "--kv-unified-per-slot", "-gan", "-gaw", "--grp-attn-n",
        "--grp-attn-w", "-rea", "--no-jinja", "--chat-template",
        "--chat-template-file", "--chat-template-kwargs", "--reasoning-effort",
        "--reasoning-budget", "--reasoning-budget-message",
        "--reasoning-preserve", "--no-reasoning-preserve", "--in-prefix",
        "--in-suffix", "--override-tensor", "-ot", "--cpu-moe",
        "--n-cpu-moe", "--n-cpu-ffn", "--repack", "--kv-offload",
    }
    allowed_options = set(values) | switches
    for value in flags:
        option = value.partition("=")[0]
        if (
            option in forbidden or "rope" in option or "yarn" in option
            or (option in set(values) | switches and option != value)
            or (value.startswith("-") and option not in allowed_options)
        ):
            raise ValueError("Alternative Qwen4 placement/template denied")
    return 4096


def validate_environment(environ: Mapping[str, str]) -> Dict[str, Any]:
    """Reject inherited control changes without logging environment values."""
    names = {name.upper() for name in environ}
    conflicts = sorted(
        name for name in names if name in CONTEXT_ENV_NAMES
        or name.startswith(CONTEXT_ENV_PREFIXES)
    )
    if conflicts:
        raise ValueError("Inherited Qwen4 control requires review: "
                         + ", ".join(conflicts))
    return {"status": "no-inherited-context-or-placement-overrides",
            "checked_names": sorted(CONTEXT_ENV_NAMES),
            "checked_prefixes": list(CONTEXT_ENV_PREFIXES),
            "environment_values_recorded": False}


def expected_tensor_inventory() -> Dict[str, Any]:
    """Derive the426 observed4B tensors from the pinned native graph source."""
    expected = {
        "output_norm.weight": {"shape": [2560], "type": 0},
        "token_embd.weight": {"shape": [2560, 248320], "type": 14},
    }
    for block in range(32):
        tensors = {
            "attn_norm.weight": ([2560], 0),
            "post_attention_norm.weight": ([2560], 0),
            "ffn_down.weight": ([9216, 2560], 14),
            "ffn_gate.weight": ([2560, 9216], 14),
            "ffn_up.weight": ([2560, 9216], 14),
        }
        if (block + 1) % 4 == 0:
            tensors.update({
                "attn_q.weight": ([2560, 8192], 14),
                "attn_k.weight": ([2560, 1024], 14),
                "attn_v.weight": ([2560, 1024], 14),
                "attn_output.weight": ([4096, 2560], 14),
                "attn_q_norm.weight": ([256], 0),
                "attn_k_norm.weight": ([256], 0),
            })
        else:
            tensors.update({
                "attn_gate.weight": ([2560, 4096], 14),
                "attn_qkv.weight": ([2560, 8192], 14),
                "ssm_a": ([32], 0),
                "ssm_alpha.weight": ([2560, 32], 8),
                "ssm_beta.weight": ([2560, 32], 8),
                "ssm_conv1d.weight": ([4, 8192], 0),
                "ssm_dt.bias": ([32], 0),
                "ssm_norm.weight": ([128], 0),
                "ssm_out.weight": ([4096, 2560], 8),
            })
        expected.update({
            f"blk.{block}." + name: {"shape": shape, "type": kind}
            for name, (shape, kind) in tensors.items()
        })
    return expected


def validate_tensors(metadata: dict) -> Dict[str, Any]:
    """Reject wrong dimensions, duplicate names, missing ties and extra MTP."""
    inventory = metadata.get("tensors")
    expected = expected_tensor_inventory()
    if not isinstance(inventory, list) or len(inventory) != TENSOR_COUNT:
        raise ValueError("Qwen4 tensor inventory length differs")
    observed = {}
    for tensor in inventory:
        if not isinstance(tensor, dict):
            raise ValueError("Malformed Qwen4 tensor record")
        name = tensor.get("name")
        if not isinstance(name, str) or name in observed:
            raise ValueError("Qwen4 tensor name is malformed or duplicated")
        observed[name] = {key: tensor.get(key) for key in ("shape", "type")}
    if set(observed) != set(expected):
        raise ValueError("Qwen4 tensor names differ from the tied426 graph")
    for name, pin in expected.items():
        actual = observed[name]
        if (
            type(actual["shape"]) is not list
            or len(actual["shape"]) != len(pin["shape"])
            or any(not exact(a, b) for a, b in
                   zip(actual["shape"], pin["shape"]))
            or not exact(actual["type"], pin["type"])
        ):
            raise ValueError("Qwen4 tensor shape/type differs: " + name)
    return {"count": TENSOR_COUNT, "tied_embedding_output": True,
            "mtp_tensors": 0, "status": "source-shape-type-correspondence"}


def validate_metadata(metadata: dict, profile: dict) -> Dict[str, Any]:
    """Bind4B scalars,426 tensors, tokenizer observations and native template."""
    context = profile_context(profile)
    expected = {
        "general.architecture": "qwen35", "tensor_count": TENSOR_COUNT,
        "general.file_type": 18, "general.quantization_version": 2,
        **{"qwen35." + key: value for key, value in
           (GRAPH_INTS | GRAPH_FLOATS).items()},
    }
    checked = {}
    for key, value in expected.items():
        if not exact(metadata.get(key), value):
            raise ValueError("Actual Qwen4 graph scalar differs: " + key)
        checked[key] = value
    sections = metadata.get("qwen35.rope.dimension_sections")
    if (
        type(sections) is not list or len(sections) != 4
        or any(not exact(a, b) for a, b in zip(sections, [11, 11, 10, 0]))
    ):
        raise ValueError("Actual Qwen4 RoPE sections differ")
    checked["qwen35.rope.dimension_sections"] = list(sections)
    for key in metadata:
        if key.startswith("qwen35.") and key not in checked:
            raise ValueError("Unreviewed Qwen4 graph metadata: " + key)
    template = metadata.get("tokenizer.chat_template")
    if not isinstance(template, str) or hashlib.sha256(
        template.encode("utf-8")
    ).hexdigest() != TEMPLATE_SHA256:
        raise ValueError("Actual Qwen4 artifact chat template differs")
    tokenizer = {
        key: value for key, value in metadata.items()
        if key.startswith("tokenizer.") and key != "tokenizer.chat_template"
    }
    if set(tokenizer) != set(TOKENIZER_SCALARS) or any(
        not exact(tokenizer[key], value)
        for key, value in TOKENIZER_SCALARS.items()
    ):
        raise ValueError("Actual Qwen4 tokenizer scalars differ")
    tensors = validate_tensors(metadata)
    return {
        "contract_version": CONTRACT_VERSION,
        "model_catalog_id": profile["model"], "source_commit": SOURCE_COMMIT,
        "native_context_tokens": NATIVE_CONTEXT,
        "requested_context_tokens": context, "checked_scalars": checked,
        "chat_template_sha256": TEMPLATE_SHA256,
        "tokenizer_scalar_observations": tokenizer,
        "tokenizer_absence_note": "BOS/add-BOS/add-EOS scalars absent; "
            "effective native tokenization still requires calibration.",
        "requested_template_kwargs": {"enable_thinking": False},
        "tensor_review": tensors,
        "metadata_snapshot_sha256": fingerprint(metadata),
        "reviewed_header_json_sha256": HEADER_JSON_SHA256,
        "status": "header-contract-matched",
        "limitations": "Metadata correspondence only; no full-weight hash, "
            "native numerical/kernel/template qualification, quality or vision "
            "result. Future GPU/16K/thinking profiles require reviewed changes.",
    }


def inspect_profile_model(path: Path, profile: dict, spec: dict) -> Dict[str, Any]:
    """Bind catalog, actual bounded metadata and size before guarded launch."""
    environment = validate_environment(os.environ)
    contract = model_contract(profile.get("model"))
    keys = ("repo", "revision", "filename", "bytes", "sha256")
    if any(not exact(spec.get(key), contract[key]) for key in keys) or (
        spec.get("architecture") != CATALOG_ARCHITECTURE
    ):
        raise ValueError("Catalog differs from exact Qwen4 artifact contract")
    actual_bytes = path.stat().st_size
    if actual_bytes != contract["bytes"]:
        raise ValueError("Qwen4 file size differs from pinned artifact")
    metadata = gguf_metadata.inspect(
        path, total_bytes=actual_bytes, include_tokenizer_scalars=True
    )
    result = validate_metadata(metadata, profile)
    result["expected_artifact"] = {
        **{key: contract[key] for key in keys}, "architecture": "qwen35"
    }
    result["observed_file_bytes"] = actual_bytes
    result["environment_check"] = environment
    result["full_model_sha256_checked_here"] = False
    result["artifact_verification"] = (
        "The owned launcher must verify complete artifact/runtime SHA256 "
        "before loading; a16MiB prefix is not the full model."
    )
    return result
