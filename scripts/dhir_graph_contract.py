"""Validate only the pinned Dhir2B and Dhir5B metadata contracts.

Matching a header is not a model-load, tokenizer, kernel or quality result.
The guarded launcher still verifies complete artifact hashes before inference.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
from typing import Any, Dict, Mapping

from scripts import gguf_metadata

SOURCE_COMMIT = "4e70a3aa6f6f3511aff4985b4e45c1f88929651c"
NATIVE_CONTEXT = 16384
CONTRACT_VERSION = 1
CONTEXT_ENV_NAMES = (
    "LLAMA_ARG_CTX_SIZE", "LLAMA_ARG_CONTEXT_SHIFT",
    "LLAMA_ARG_KV_UNIFIED_PER_SLOT",
)
CONTEXT_ENV_PREFIXES = ("LLAMA_ARG_ROPE_", "LLAMA_ARG_YARN_")
MODELS = {
    "dhir-2b-q4": {
        "architecture": "dhir", "repo": "zenteiq-ai/Dhir-2B-GGUF",
        "revision": "47ec37e770738564032c7216d0223a2d349ef792",
        "filename": "Dhir-2B-Q4_K_M.gguf", "bytes": 1286077216,
        "sha256": "c3c36fe99e06fc768eac5a441359785188d6be621f5beb7b5b12a0b55a57dfeb",
        "file_type": 15,
    },
    "dhir-2b-q8": {
        "architecture": "dhir", "repo": "zenteiq-ai/Dhir-2B-GGUF",
        "revision": "47ec37e770738564032c7216d0223a2d349ef792",
        "filename": "Dhir-2B-Q8_0.gguf", "bytes": 2163767872,
        "sha256": "1576cf1d75a34af6c84349dd3fdbd9db1b7af313a19f323ab380b4233725c949",
        "file_type": 7,
    },
    "dhir-5b-q4": {
        "architecture": "dhirmoe", "repo": "zenteiq-ai/Dhir-5B-A1.7B-GGUF",
        "revision": "b5381fa9c861244b0295dbbfe6b444a430626ede",
        "filename": "Dhir-5B-A1.7B-Q4_K_M.gguf", "bytes": 3361673024,
        "sha256": "6e137eb3d1713419c73c9a4cad1ea6e851f6f9aa9c361c4715492c62cda5e1c9",
        "file_type": 15,
    },
    "dhir-5b-q8": {
        "architecture": "dhirmoe", "repo": "zenteiq-ai/Dhir-5B-A1.7B-GGUF",
        "revision": "b5381fa9c861244b0295dbbfe6b444a430626ede",
        "filename": "Dhir-5B-A1.7B-Q8_0.gguf", "bytes": 5422206560,
        "sha256": "864d24e8572c5d781272d740ca9f6b4e56343f496dc59442a44508ebcb8d1945",
        "file_type": 7,
    },
}
GRAPH_SCALARS = {
    "dhir": {
        "context_length": NATIVE_CONTEXT, "block_count": 28,
        "embedding_length": 2048, "attention.head_count": 16,
        "attention.head_count_kv": 8, "feed_forward_length": 8192,
    },
    "dhirmoe": {
        "context_length": NATIVE_CONTEXT, "block_count": 28,
        "embedding_length": 2560, "attention.head_count": 20,
        "attention.head_count_kv": 5, "expert_count": 12,
        "expert_used_count": 2,
    },
}


def fingerprint(value: Any) -> str:
    """Hash a reproducible metadata representation, not model tensor bytes."""
    raw = json.dumps(value, sort_keys=True, ensure_ascii=False,
                     separators=(",", ":"), allow_nan=False).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def model_contract(model_id: str) -> Dict[str, Any]:
    """Reject unknown IDs rather than treating a family prefix as support."""
    if not isinstance(model_id, str) or model_id not in MODELS:
        raise ValueError("No reviewed Dhir metadata contract for model ID")
    return dict(MODELS[model_id])


def profile_context(profile: dict) -> int:
    """Require one explicit unscaled4K/16K request for an exact known ID."""
    model_contract(profile.get("model"))
    args = profile.get("args")
    if (not isinstance(args, list)
            or any(not isinstance(value, str) for value in args)
            or args.count("--ctx-size") != 1
            or args.count("--no-context-shift") != 1
            or any("rope" in value or "yarn" in value for value in args)):
        raise ValueError("Explicit native context/no context shift required")
    for value in args:
        option = value.partition("=")[0]
        if (option in {"-c", "--context-shift", "--kv-unified-per-slot",
                       "-gan", "-gaw", "--grp-attn-n", "--grp-attn-w"}
                or (option in {"--ctx-size", "--no-context-shift"}
                    and option != value)):
            raise ValueError("Alternative/overriding context option is forbidden")
    index = args.index("--ctx-size") + 1
    if index >= len(args) or args[index] not in {"4096", "16384"}:
        raise ValueError("Dhir profile must request native4K or16K")
    return int(args[index])


def validate_environment(environ: Mapping[str, str]) -> Dict[str, Any]:
    """Refuse inherited context overrides without changing the owner's env."""
    # Windows names are case-insensitive. Even redundant/empty definitions
    # require review; do not depend on native parser ordering or log values.
    names = {name.upper() for name in environ}
    conflicts = sorted(name for name in names
                       if name in CONTEXT_ENV_NAMES
                       or name.startswith(CONTEXT_ENV_PREFIXES))
    if conflicts:
        raise ValueError("Inherited native-context settings require review: "
                         + ", ".join(conflicts))
    return {"status": "no-inherited-native-context-overrides",
            "checked_names": list(CONTEXT_ENV_NAMES),
            "checked_prefixes": list(CONTEXT_ENV_PREFIXES),
            "environment_values_recorded": False}


def validate_metadata(metadata: dict, profile: dict) -> Dict[str, Any]:
    """Check actual graph scalars; preserve absent-vs-derived dimensions."""
    requested = profile_context(profile)
    contract = model_contract(profile["model"])
    architecture = contract["architecture"]
    if metadata.get("general.architecture") != architecture:
        raise ValueError("Actual Dhir architecture differs from model ID")
    expected = {
        architecture + "." + key: value
        for key, value in GRAPH_SCALARS[architecture].items()}
    expected["general.file_type"] = contract["file_type"]
    checked = {"general.architecture": architecture}
    for key, expected_value in expected.items():
        value = metadata.get(key)
        if type(value) is not int or value != expected_value:
            raise ValueError("Actual Dhir scalar differs: " + key)
        checked[key] = value
    derived = {}
    # The fork defaults absent K/V head widths to n_embd / n_head. A present
    # contradictory value is always rejected, never replaced by this default.
    for suffix in ("attention.key_length", "attention.value_length"):
        key = architecture + "." + suffix
        if key in metadata:
            if type(metadata[key]) is not int or metadata[key] != 128:
                raise ValueError("Actual Dhir head dimension differs: " + key)
            checked[key] = metadata[key]
        else:
            width = checked[architecture + ".embedding_length"]
            heads = checked[architecture + ".attention.head_count"]
            if width % heads or width // heads != 128:
                raise ValueError("Cannot derive native Dhir head dimension")
            derived[key] = {"value": 128,
                            "basis": "embedding_length / attention.head_count"}
    if architecture == "dhir":
        for suffix in ("expert_count", "expert_used_count"):
            key = architecture + "." + suffix
            if key in metadata:
                if type(metadata[key]) is not int or metadata[key] != 0:
                    raise ValueError("Dense Dhir declares nonzero experts")
                checked[key] = metadata[key]
    template = metadata.get("tokenizer.chat_template")
    if (not isinstance(template, str) or not template.strip()
            or any(marker not in template for marker in (
                "<|assistant|>", "<|nothink|>", "<|end_of_turn|>"))):
        raise ValueError("Native Dhir nothink template metadata differs")
    return {
        "contract_version": CONTRACT_VERSION,
        "model_catalog_id": profile["model"],
        "source_commit": SOURCE_COMMIT,
        "native_context_tokens": NATIVE_CONTEXT,
        "requested_context_tokens": requested,
        "checked_scalars": checked,
        "derived_head_dimensions": derived,
        "chat_template_sha256": hashlib.sha256(
            template.encode("utf-8")).hexdigest(),
        "metadata_snapshot_sha256": fingerprint(metadata),
        "status": "header-contract-matched",
        "limitations": "Header match only; tensor semantics, tokenizer, "
                       "rendered template, kernel compatibility and model "
                       "quality still require separate qualification.",
    }


def inspect_profile_model(path: Path, profile: dict,
                          spec: dict) -> Dict[str, Any]:
    """Bind actual header/size to reviewed pins before the guarded load."""
    environment = validate_environment(os.environ)
    contract = model_contract(profile.get("model"))
    keys = ("repo", "revision", "filename", "bytes", "sha256", "architecture")
    for key in keys:
        if type(spec.get(key)) is not type(contract[key]) \
                or spec[key] != contract[key]:
            raise ValueError("Catalog differs from Dhir artifact contract: " + key)
    if spec.get("required_runtime") != "zenteiq-research/llama.cpp " + SOURCE_COMMIT:
        raise ValueError("Catalog does not require the pinned Dhir runtime")
    actual_bytes = path.stat().st_size
    if actual_bytes != contract["bytes"]:
        raise ValueError("Dhir file size differs from pinned artifact")
    metadata = gguf_metadata.inspect(
        path, total_bytes=actual_bytes, include_tokenizer_scalars=True)
    result = validate_metadata(metadata, profile)
    result["expected_artifact"] = {key: contract[key] for key in keys}
    result["observed_file_bytes"] = actual_bytes
    result["environment_check"] = environment
    result["tokenizer_scalar_observations"] = {
        key: value for key, value in metadata.items()
        if key.startswith("tokenizer.") and key != "tokenizer.chat_template"
        and isinstance(value, (str, bool, int, float))}
    result["metadata_reader_mode"] = (
        "New receipt with tokenizer scalars retained; vocab/merge arrays "
        "omitted. Observations do not establish tokenizer equivalence.")
    result["full_model_sha256_checked_here"] = False
    result["artifact_verification"] = (
        "Catalog pins and actual header/size checked here. The owned guarded "
        "launcher must separately verify the full artifact SHA256 before load.")
    return result
