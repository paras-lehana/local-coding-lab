"""Exact independently read320-tensor2B Q6 graph; source-only until adopted.

Own final verified header matches the earlier complete provisional region.
Header/template pins below were supplied by root, not computed by this agent.
This module starts no engine and never verifies full model tensor payloads.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
from typing import Any, Mapping

from scripts import gguf_metadata

CONTRACT_VERSION = 1
SOURCE_COMMIT = "4231b23dc2c46661d01157aac5245bdcf03ce4b1"
NATIVE_CONTEXT = 262144
TENSOR_COUNT = 320
HEADER_JSON_SHA256 = "73ee8355c69e0cba09bcbc5b46fc163fd33ae2a1437903d6dfcd26400f432d63"
TEMPLATE_SHA256 = "7f0e529032c25183bcd66c7f238da2d377f43be754a94e2725a58c4e16d2ed67"
CONTROL_KEY = "qwen35_2b_control"
CONTROL = "gpu25-cpukv16k-q8-off"
MODEL_ID = "qwen35-2b-q6"
PROFILE_NAME = "qwen35-2b-q6-gpu25-cpukv16k-q8-off-no-repack"
PROFILE = PROFILE_NAME
ON_CONTROL = "gpu25-cpukv16k-q8-on"
ON_PROFILE_NAME = "qwen35-2b-q6-gpu25-cpukv16k-q8-on-no-repack"
CHECKPOINT_CONTROL = "gpu25-cpukv16k-q8-off-checkpoints2"
CHECKPOINT_PROFILE_NAME = "qwen35-2b-q6-gpu25-cpukv16k-q8-off-checkpoints2-no-repack"
Q8_MODEL_ID = "qwen35-2b-q8"
Q8_CONTROL = "q8-gpu25-cpukv16k-q8-off"
Q8_PROFILE_NAME = "qwen35-2b-q8-gpu25-cpukv16k-q8-off-no-repack"
Q8_HEADER_JSON_SHA256 = "d15504602c04269f1ec3d81f36201c982e3b5820b1e487db411b1fc222275f1d"
Q8_TEMPLATE_SHA256 = "7f0e529032c25183bcd66c7f238da2d377f43be754a94e2725a58c4e16d2ed67"  # Independently supplied by root for the actual own Q8 header.
Q8_TOKENIZER_SCALARS = {
    "tokenizer.ggml.model": "gpt2", "tokenizer.ggml.pre": "qwen35",
    "tokenizer.ggml.eos_token_id": 248046,
    "tokenizer.ggml.padding_token_id": 248055,
}
RUNTIME_VARIANT = {
    "id": "b11838-noprefetch-v1",
    "llama_sha256": "10331e86ab5bd3f8c08c486f42d900f1dd09dbab218ce54a8684b7ec7b65c35f",
}
CATALOG_ARCHITECTURE = (
    "qwen35 (2B dense hybrid:24blocks,18Gated DeltaNet recurrent and6full "
    "attention; hidden2048,FFN6144,8Q/2KVheads,head256; linear16K/16Vheads "
    "of128,inner2048; tied embedding/output;320GGUFtensors,noMTP; "
    "native262144; source4231b23dc2c4)"
)
MODELS = {
    "qwen35-2b-q6": {
        "repo": "unsloth/Qwen3.5-2B-GGUF",
        "revision": "f6d5376be1edb4d416d56da11e5397a961aca8ae",
        "filename": "Qwen3.5-2B-Q6_K.gguf", "bytes": 1574961408,
        "sha256": "fc90339420b4298887aafb307a4291c55440b730133bbffe6ba9630503dcb548",
        "file_type": 18,
    },
    "qwen35-2b-q8": {
        "repo": "unsloth/Qwen3.5-2B-GGUF",
        "revision": "f6d5376be1edb4d416d56da11e5397a961aca8ae",
        "filename": "Qwen3.5-2B-Q8_0.gguf", "bytes": 2012012800,
        "sha256": "1b04acba824817554f4ce23639bc8495ff70453b8fcb047900c731521021f2c1",
        "file_type": 7,
    },
}
GRAPH_INTS = {
    "block_count": 24, "context_length": NATIVE_CONTEXT,
    "embedding_length": 2048, "feed_forward_length": 6144,
    "attention.head_count": 8, "attention.head_count_kv": 2,
    "attention.key_length": 256, "attention.value_length": 256,
    "ssm.conv_kernel": 4, "ssm.state_size": 128, "ssm.group_count": 16,
    "ssm.time_step_rank": 16, "ssm.inner_size": 2048,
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
ENV_PREFIXES = ("LLAMA_ARG_",)
ENV_NAMES = {
    "GGML_CUDA_ENABLE_UNIFIED_MEMORY", "GGML_CUDA_NO_PINNED",
    "GGML_CUDA_REGISTER_HOST",
    "GGML_CUDA_FORCE_MMQ", "GGML_CUDA_FORCE_CUBLAS",
    "GGML_CUDA_DISABLE_GRAPHS", "GGML_CUDA_PEER_MAX_BATCH_SIZE",
    "CUDA_VISIBLE_DEVICES", "CUDA_DEVICE_ORDER",
}
ARGS = (
    "--gpu-layers", "25", "--ctx-size", "16384",
    "--threads", "4", "--threads-batch", "4",
    "--cpu-mask", "0x5554", "--cpu-strict", "1",
    "--cpu-mask-batch", "0x5554", "--cpu-strict-batch", "1",
    "--batch-size", "16", "--ubatch-size", "16", "--flash-attn", "on",
    "--cache-type-k", "q8_0", "--cache-type-v", "q8_0",
    "--no-kv-offload", "--no-op-offload", "--no-host",
    "--load-mode", "mmap", "--no-repack", "--no-warmup",
    "--jinja", "--reasoning", "off", "--reasoning-format", "deepseek",
    "--predict", "1024", "--temp", "0", "--top-p", "1",
    "--top-k", "0", "--min-p", "0", "--repeat-penalty", "1",
    "--cache-ram", "0", "--ctx-checkpoints", "0", "--fit", "off",
    "--timeout", "1200", "--metrics", "--no-context-shift",
    "--offline", "--no-ui", "--verbosity", "4",
)
EVIDENCE = (
    "Source-only own2B320-tensor Q6/16K/CPUq8KV/OFF proposal. "
    "Root supplied final verified header/template pins; native is unrun. "
    "GPU25 means24blocks plus tied output; CPU embedding417177600B and "
    "GPU output duplicate417177600B are separate assignments. "
    "Proposed commit6/RAM7.5/VRAM4096 gates are conservative short-load "
    "budgets, not fit/native/quality proof. CPUKV102MiB and one recurrent "
    "row19.265625MiB are capacities, not physical occupancy/growth."
)


def expected_profile() -> dict:
    """Return the sole independent proposed control, including exact gates."""
    return {
        "model": "qwen35-2b-q6", "alias": "qwen35-2b-q6-gpu25-cpukv16k-lab",
        "locally_tested": False,
        "validation_status": "prepared-source-only-own2b-not-qualified",
        "evidence": EVIDENCE, CONTROL_KEY: CONTROL,
        "load_min_ram_free_gib": 7.5,
        "load_min_commit_available_gib": 6,
        "load_min_vram_free_mib": 4096,
        "stop_min_ram_free_gib": 2.5,
        "stop_min_commit_available_gib": 1,
        "stop_min_vram_free_mib": 400, "stop_gpu_c": 84,
        "working_set_limit_gib": 4, "working_set_reserve_gib": 3.5,
        "runtime_variant": dict(RUNTIME_VARIANT),
        "template_kwargs": {"enable_thinking": False},
        "template_probe": {"contains": [
            "<|im_start|>assistant\n<think>\n\n</think>"], "excludes": []},
        "args": list(ARGS),
    }


def expected_on_profile() -> dict:
    """Add one exact nativeON arm; every non-mode inference flag stays fixed."""
    result = expected_profile()
    result.update(alias="qwen35-2b-q6-gpu25-cpukv16k-on-lab",
        validation_status="prepared-source-only-own2b-nativeon-not-qualified",
        evidence="Separate own2B Q6 nativeON proposal, not measured. Same exact artifact/header, GPU25/CPUq8KV16K/no-op-offload/cache0/checkpoints0/resource gates as OFF; native open terminal suffix and final completion must be independently established. No trained high/ultra effort or request reasoning budget admitted. Source capacities do not measure physical occupancy.",
        template_kwargs={"enable_thinking": True},
        template_probe={"contains": ["<|im_start|>assistant\n<think>\n"], "excludes": []})
    result[CONTROL_KEY] = ON_CONTROL
    args = result["args"]
    if args.count("--reasoning") != 1 or args[args.index("--reasoning") + 1] != "off":
        raise ValueError("Own2B immutable OFF reasoning flag differs")
    args[args.index("--reasoning") + 1] = "on"
    return result


def expected_checkpoint_profile() -> dict:
    """One OFF checkpoint-count control with64MiB extra admission allowance."""
    result = expected_profile()
    result.update(alias="qwen35-2b-q6-gpu25-cpukv16k-cp2-lab",
        validation_status="prepared-source-only-own2b-checkpoints2-not-qualified",
        evidence="Separate own2B Q6 OFF checkpoints2 proposal, not measured. Only inference argument change from OFF is ctx-checkpoints0 to2; min-step remains native default8192, cache-ram0, GPU25/CPUq8KV16K/no-op-offload and sampling unchanged. Source one-row recurrent tensor payload19.265625MiB; two38.53125MiB plus metadata/allocator uncertainty receive64MiB additional RAM and commit admission allowance. Native serialized sizes/positions/restoration must be observed; no physical occupied KV or latency improvement claim.",
        load_min_ram_free_gib=7.5625, load_min_commit_available_gib=6.0625)
    result[CONTROL_KEY] = CHECKPOINT_CONTROL
    args = result["args"]
    if args.count("--ctx-checkpoints") != 1 or args[args.index("--ctx-checkpoints") + 1] != "0":
        raise ValueError("Own2B immutable OFF checkpoint flag differs")
    args[args.index("--ctx-checkpoints") + 1] = "2"
    return result


def expected_q8_profile() -> dict:
    """Own Q8-only OFF/CP0 arm; do not inherit Q6 fit as qualification."""
    result = expected_profile()
    result.update(model=Q8_MODEL_ID, alias="qwen35-2b-q8-gpu25-cpukv16k-lab",
        validation_status="prepared-source-only-own2b-q8-not-qualified",
        evidence="Own Q8_0 artifact/header320-row source control, not native/fit/quality proof. Same OFF/GPU25/CPUq8KV16K/no-op-offload/cache0/checkpoints0 sampler and WS4/reserve3.5 as original Q6. Own stored spans2001050880B plus CPU input embedding540344320B are assignments, not unique residency. Separate conservative admission8RAM/6.75commit/4608VRAM includes larger weights and staging/driver uncertainty. Actual own backend/token/native template and memory qualification required; higher precision need not fix instruction/citation/semantic failures.",
        load_min_ram_free_gib=8.0, load_min_commit_available_gib=6.75,
        load_min_vram_free_mib=4608)
    result[CONTROL_KEY] = Q8_CONTROL
    return result


def _same(actual: Any, expected: Any) -> bool:
    """Distinguish nested bool/int/float and all field/list identities."""
    if type(actual) is not type(expected):
        return False
    if isinstance(expected, dict):
        return set(actual) == set(expected) and all(
            _same(actual[key], value) for key, value in expected.items())
    if isinstance(expected, list):
        return len(actual) == len(expected) and all(
            _same(a, b) for a, b in zip(actual, expected))
    return actual == expected


def _review_pins() -> None:
    """Unfilled review pins never admit this provisional contract."""
    for value in (HEADER_JSON_SHA256, TEMPLATE_SHA256):
        if (type(value) is not str or len(value) != 64
                or any(char not in "0123456789abcdef" for char in value)):
            raise ValueError("Own2B final header/template root review missing")


def _q8_review_pins() -> None:
    """Q8-only pending template pin never blocks or changes Q6 contracts."""
    for value in (Q8_HEADER_JSON_SHA256, Q8_TEMPLATE_SHA256):
        if (type(value) is not str or len(value) != 64
                or any(char not in "0123456789abcdef" for char in value)):
            raise ValueError("Own2B Q8 final header/template root review missing")


def fingerprint(value: Any) -> str:
    """Hash finite metadata JSON only, never model weights."""
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
        separators=(",", ":"), allow_nan=False).encode("utf-8")).hexdigest()


def model_contract(model_id: str) -> dict:
    """Accept one exact independently identified checkpoint/quant."""
    if type(model_id) is not str or model_id not in MODELS:
        raise ValueError("No reviewed own2B Q6 model contract")
    header = Q8_HEADER_JSON_SHA256 if model_id == Q8_MODEL_ID else HEADER_JSON_SHA256
    return {**MODELS[model_id], "reviewed_header_json_sha256": header}


def profile_context(profile: dict) -> int:
    """Reject all unreviewed quants, modes, gates, placements and flags."""
    profile_mode(profile)
    return 16384


def profile_mode(profile: dict) -> bool:
    """Accept four finite whole profiles; Q8 adds only its own OFF control."""
    if _same(profile, expected_profile()):
        return False
    if _same(profile, expected_on_profile()):
        return True
    if _same(profile, expected_checkpoint_profile()):
        return False
    if _same(profile, expected_q8_profile()):
        return False
    raise ValueError("Own2B profile differs from the four finite exact controls")


def validate_environment(environ: Mapping[str, str]) -> dict:
    """Reject inherited CLI/placement/allocation changes, log no values."""
    names = {name.upper() for name in environ}
    blocked = sorted(name for name in names if name.startswith(ENV_PREFIXES)
                     or name in ENV_NAMES)
    if blocked:
        raise ValueError("Inherited own2B control requires review: "
                         + ", ".join(blocked))
    return {"status": "no-inherited-cli-or-allocation-overrides",
            "checked_names": sorted(ENV_NAMES),
            "checked_prefixes": list(ENV_PREFIXES),
            "environment_values_recorded": False}


def expected_tensor_inventory() -> dict:
    """Bind320 actual provisional shapes/types in actual on-disk order."""
    expected = {
        "output_norm.weight": {"shape": [2048], "type": 0},
        "token_embd.weight": {"shape": [2048, 248320], "type": 14},
    }
    for block in range(24):
        rows = {
            "attn_norm.weight": ([2048], 0),
            "post_attention_norm.weight": ([2048], 0),
            "ffn_down.weight": ([6144, 2048], 14),
            "ffn_gate.weight": ([2048, 6144], 14),
            "ffn_up.weight": ([2048, 6144], 14),
        }
        if (block + 1) % 4 == 0:
            rows.update({
                "attn_q.weight": ([2048, 4096], 14),
                "attn_k.weight": ([2048, 512], 14),
                "attn_v.weight": ([2048, 512], 14),
                "attn_output.weight": ([2048, 2048], 14),
                "attn_q_norm.weight": ([256], 0),
                "attn_k_norm.weight": ([256], 0),
            })
        else:
            rows.update({
                "attn_gate.weight": ([2048, 2048], 14),
                "attn_qkv.weight": ([2048, 6144], 14),
                "ssm_a": ([16], 0),
                "ssm_alpha.weight": ([2048, 16], 8),
                "ssm_beta.weight": ([2048, 16], 8),
                "ssm_conv1d.weight": ([4, 6144], 0),
                "ssm_dt.bias": ([16], 0),
                "ssm_norm.weight": ([128], 0),
                "ssm_out.weight": ([2048, 2048], 8),
            })
        expected.update({f"blk.{block}." + name:
            {"shape": rows[name][0], "type": rows[name][1]}
            for name in sorted(rows)})
    offset = 0
    for row in expected.values():
        shape, kind = row["shape"], row["type"]
        elements = 1
        for size in shape:
            elements *= size
        span = elements * 4 if kind == 0 else (
            elements // 32 * 34 if kind == 8 else elements // 256 * 210)
        row.update(offset=offset, storage_span_bytes=span)
        offset += span
    return expected


def expected_q8_tensor_inventory() -> dict:
    """Own z-b inventory:133F32+187Q8_0 rows, not a guessed Q6 type rewrite."""
    expected = {
        "output_norm.weight": {"shape": [2048], "type": 0},
        "token_embd.weight": {"shape": [2048, 248320], "type": 8},
    }
    for block in range(24):
        rows = {
            "attn_norm.weight": ([2048], 0),
            "post_attention_norm.weight": ([2048], 0),
            "ffn_down.weight": ([6144, 2048], 8),
            "ffn_gate.weight": ([2048, 6144], 8),
            "ffn_up.weight": ([2048, 6144], 8),
        }
        if (block + 1) % 4 == 0:
            rows.update({"attn_q.weight": ([2048, 4096], 8),
                "attn_k.weight": ([2048, 512], 8), "attn_v.weight": ([2048, 512], 8),
                "attn_output.weight": ([2048, 2048], 8),
                "attn_q_norm.weight": ([256], 0), "attn_k_norm.weight": ([256], 0)})
        else:
            rows.update({"attn_gate.weight": ([2048, 2048], 8),
                "attn_qkv.weight": ([2048, 6144], 8), "ssm_a": ([16], 0),
                "ssm_alpha.weight": ([2048, 16], 8), "ssm_beta.weight": ([2048, 16], 8),
                "ssm_conv1d.weight": ([4, 6144], 0), "ssm_dt.bias": ([16], 0),
                "ssm_norm.weight": ([128], 0), "ssm_out.weight": ([2048, 2048], 8)})
        expected.update({f"blk.{block}." + name: {"shape": rows[name][0], "type": rows[name][1]}
            for name in sorted(rows)})
    offset = 0
    for row in expected.values():
        elements = 1
        for size in row["shape"]:
            elements *= size
        span = elements * 4 if row["type"] == 0 else elements // 32 * 34
        row.update(offset=offset, storage_span_bytes=span)
        offset += span
    return expected


def validate_tensors(metadata: dict, model_id: str = MODEL_ID) -> dict:
    """Reject any missing/extra, reordered, reshaped or changed-type tensor."""
    rows = metadata.get("tensors")
    if type(model_id) is not str or model_id not in MODELS:
        raise ValueError("Own2B quant-specific tensor identity differs")
    q8 = model_id == Q8_MODEL_ID
    expected = expected_q8_tensor_inventory() if q8 else expected_tensor_inventory()
    if type(rows) is not list or len(rows) != TENSOR_COUNT:
        raise ValueError("Own2B tensor inventory length differs")
    for actual, (name, pin) in zip(rows, expected.items()):
        if type(actual) is not dict or actual.get("name") != name or any(
                not _same(actual.get(key), value) for key, value in pin.items()):
            raise ValueError("Own2B tensor name/shape/type/span differs: " + name)
    for key, value in (("tensor_count", 320), ("metadata_end_bytes", 10943081),
                       ("tensor_data_start", 10961920)):
        if not _same(metadata.get(key), value):
            raise ValueError("Own2B bounded header/data boundary differs")
    if q8:
        end = rows[-1]["offset"] + rows[-1]["storage_span_bytes"]
        if end != 2001050880 or metadata["tensor_data_start"] + end != MODELS[Q8_MODEL_ID]["bytes"]:
            raise ValueError("Own Q8 final tensor/complete EOF bound differs")
        return {"count": TENSOR_COUNT, "tied_embedding_output": True, "mtp_tensors": 0,
            "stored_tensor_span_bytes": 2001050880,
            "cpu_input_embedding_span_bytes": 540344320,
            "gpu_tied_output_duplicate_span_bytes": 540344320,
            "gpu_all24_blocks_plus_output_span_bytes": 2001050880,
            "combined_cpu_embedding_and_gpu_tensor_spans_bytes": 2541395200,
            "status": "source-shape-type-storage-correspondence",
            "runtime_allocations_or_unique_physical_bytes": False}
    return {"count": TENSOR_COUNT, "tied_embedding_output": True,
        "mtp_tensors": 0, "stored_tensor_span_bytes": 1563999488,
        "cpu_input_embedding_span_bytes": 417177600,
        "gpu_tied_output_duplicate_span_bytes": 417177600,
        "gpu_all24_blocks_plus_output_span_bytes": 1563999488,
        "combined_cpu_embedding_and_gpu_tensor_spans_bytes": 1981177088,
        "status": "source-shape-type-storage-correspondence",
        "runtime_allocations_or_unique_physical_bytes": False}


def validate_metadata(metadata: dict, profile: dict) -> dict:
    """Bind own320 tensors/scalars/tokenizer and final root-reviewed template."""
    _review_pins()
    context = profile_context(profile)
    thinking = profile_mode(profile)
    checkpoint2 = _same(profile, expected_checkpoint_profile())
    q8 = profile["model"] == Q8_MODEL_ID
    if q8:
        _q8_review_pins()
    if type(metadata) is not dict:
        raise ValueError("Own2B metadata must be an object")
    expected = {"general.architecture": "qwen35", "general.file_type": 7 if q8 else 18,
        "general.quantization_version": 2,
        **{"qwen35." + key: value for key, value in
           (GRAPH_INTS | GRAPH_FLOATS).items()},
        "qwen35.rope.dimension_sections": [11, 11, 10, 0]}
    if any(not _same(metadata.get(key), value) for key, value in expected.items()):
        raise ValueError("Actual own2B graph scalars differ")
    if any(key.startswith("qwen35.") and key not in expected for key in metadata):
        raise ValueError("Unreviewed own2B graph scalar")
    tokenizer = {key: value for key, value in metadata.items()
        if key.startswith("tokenizer.") and key != "tokenizer.chat_template"}
    if not _same(tokenizer, Q8_TOKENIZER_SCALARS if q8 else TOKENIZER_SCALARS):
        raise ValueError("Actual own2B tokenizer scalar observations differ")
    template = metadata.get("tokenizer.chat_template")
    if type(template) is not str or hashlib.sha256(
            template.encode("utf-8")).hexdigest() != (Q8_TEMPLATE_SHA256 if q8 else TEMPLATE_SHA256):
        raise ValueError("Actual own2B embedded template differs")
    result = {"contract_version": CONTRACT_VERSION, "source_commit": SOURCE_COMMIT,
        "model_catalog_id": profile["model"],
        "native_context_tokens": NATIVE_CONTEXT,
        "requested_context_tokens": context, "checked_scalars": expected,
        "chat_template_sha256": Q8_TEMPLATE_SHA256 if q8 else TEMPLATE_SHA256,
        "tokenizer_scalar_observations": tokenizer,
        "tokenizer_absence_note": "No BOS/add-BOS/add-EOS scalar observed; native tokenizer calibration remains required.",
        "requested_template_kwargs": {"enable_thinking": thinking},
        "reviewed_header_json_sha256": Q8_HEADER_JSON_SHA256 if q8 else HEADER_JSON_SHA256,
        "metadata_snapshot_sha256": fingerprint(metadata),
        "tensor_review": validate_tensors(metadata, profile["model"]),
        "source_expected_cpu_attention_q8_kv_capacity_bytes": 106954752,
        "source_expected_one_f32_recurrent_row_bytes": 20201472,
        "source_expected_kv_recurrent_backend": "CPU",
        "requested_op_offload": False, "requested_context_checkpoints": 0,
        "physical_kv_occupied_bytes": None, "physical_kv_growth_bytes": None,
        "status": "header-contract-matched",
        "limitations": "Own source/header correspondence only; guarded full artifact/runtime verification, actual backend buffers/kernel/tokenizer/template proof, memory fit, quality and editor checks remain separate. No Q8, nativeON, vision, larger context or high/ultra effort admitted."}
    if thinking:
        result.update(contract_version=2,
            limitations="Own source/header correspondence for the separate exact nativeON control only. Guarded full artifact/runtime verification and actual native open-think/rendered kwargs, memory fit, final-answer quality and editor checks remain separate. No Q8, vision, larger context, request reasoning budget or trained high/ultra effort admitted.")
    if checkpoint2:
        result.update(contract_version=3, requested_context_checkpoints=2,
            source_expected_checkpoint_recurrent_tensor_payload_bytes=20201472,
            source_expected_two_checkpoint_recurrent_tensor_payload_bytes=40402944,
            provisional_additional_checkpoint_admission_bytes=67108864,
            limitations="Separate OFF checkpoints2 source/header contract only. PARTIAL_ONLY is expected to save one current recurrent row per checkpoint and omit non-SWA attention KV; no draft/PLE/multisequence state is admitted. Native serialized sizes/positions/restoration, cache counters, timing, fit and final correctness require observation. The extra64MiB RAM/commit admission allowance is provisional; physical occupied KV/growth is not measured. All old modes remain separate; no Q8, vision, changed spacing, larger context or trained effort admitted.")
    if q8:
        result.update(contract_version=4,
            limitations="Own Q8_0 OFF/CP0 source/header geometry only. Complete artifact/runtime and own native closed-think/tokenizer/backend/memory/final quality qualification remain required. Same trained identity as Q6, separate precision configuration; larger weights do not guarantee syntax/citation/semantic improvement. No Q8ON, Q8checkpoints2, vision, larger context, request reasoning cap or trained effort admitted. Source spans/capacities are not unique physical occupancy.")
    return result


def inspect_profile_model(path: Path, profile: dict, spec: dict) -> dict:
    """Inspect bounded own metadata/size; launcher remains full-hash gate."""
    _review_pins()
    profile_context(profile)
    environment = validate_environment(os.environ)
    contract = model_contract(profile.get("model"))
    keys = ("repo", "revision", "filename", "bytes", "sha256")
    if any(not _same(spec.get(key), contract[key]) for key in keys) or (
            spec.get("architecture") != CATALOG_ARCHITECTURE):
        raise ValueError("Catalog differs from exact own2B Q6 artifact")
    if path.stat().st_size != contract["bytes"]:
        raise ValueError("Own2B artifact size differs")
    result = validate_metadata(gguf_metadata.inspect(path,
        total_bytes=contract["bytes"], include_tokenizer_scalars=True), profile)
    result.update(expected_artifact={key: contract[key] for key in keys},
        observed_file_bytes=contract["bytes"], environment_check=environment,
        full_model_sha256_checked_here=False,
        artifact_verification="Owned launcher must verify full artifact/runtime SHA256 before load; a provisional/header-prefix read is not full verification.")
    return result


def validate_native_probe(profile: dict, rendered: dict) -> dict:
    """Require this profile's terminal native suffix, not an earlier substring."""
    _review_pins()
    profile_context(profile)
    thinking = profile_mode(profile)
    if profile["model"] == Q8_MODEL_ID:
        _q8_review_pins()
    prompt = rendered.get("prompt") if type(rendered) is dict else None
    suffix = ("<|im_start|>assistant\n<think>\n" if thinking else
        "<|im_start|>assistant\n<think>\n\n</think>\n\n")
    if type(prompt) is not str or not prompt.endswith(suffix):
        raise ValueError("Actual own2B native selected mode suffix differs")
    return {"enable_thinking": thinking, "effort_level": None,
        "generation_suffix_sha256": hashlib.sha256(suffix.encode()).hexdigest(),
        "rendered_prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(),
        "scope": "Native simple-hi rendering only; not tool/numerical/quality proof"}
