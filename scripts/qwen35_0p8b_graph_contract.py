"""Exact independently read320-tensor0.8B Q8 graph; source-only until adopted.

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
HEADER_JSON_SHA256 = "130ed1ed729c218527a58639b5d246b5f659693f69b73899bde5b8a8757004a6"
TEMPLATE_SHA256 = "7f0e529032c25183bcd66c7f238da2d377f43be754a94e2725a58c4e16d2ed67"
CONTROL_KEY = "qwen35_0p8b_control"
CONTROL = "gpu25-cpukv16k-q8-off"
MODEL_ID = "qwen35-0p8b-q8"
PROFILE_NAME = "qwen35-0p8b-q8-gpu25-cpukv16k-q8-off-no-repack"
PROFILE = PROFILE_NAME
CPU_PROFILE_NAME = "qwen35-0p8b-q8-cpu0-cpukv16k-q8-off-no-repack"
CPU_CONTROL = "cpu0-cpukv16k-q8-off"
CPU_EVIDENCE = (
    "Independent source-only own0.8B Q8_0 CPU0/CPUq8KV16K/OFF control. "
    "Same artifact/header/template, no GPU weight assignment requested; "
    "the unchanged CUDA runtime still initializes. One whole artifact box "
    "plus KV/recurrent/runtime/workspace/uncertainty/stop margins forecasts "
    "4.6245GiB commit; own gate4.75GiB is provisional, not a fit claim. "
    "RAM6.0=WS2.5+reserve3.5; freeVRAM2048MiB. All original stop floors "
    "remain. CPU mapped/backend buffers, tied reuse, private commit and "
    "native tokenizer/render/quality require own guarded measurements. "
    "No GPU profile gate, authority or historical evidence is replaced."
)
RUNTIME_VARIANT = {
    "id": "b11838-noprefetch-v1",
    "llama_sha256": "10331e86ab5bd3f8c08c486f42d900f1dd09dbab218ce54a8684b7ec7b65c35f",
}
CATALOG_ARCHITECTURE = (
    "qwen35 (0.8B dense hybrid:24blocks,18Gated DeltaNet recurrent and6full "
    "attention; hidden1024,FFN3584,8Q/2KVheads,head256; linear16K/16Vheads "
    "of128,inner2048; tied embedding/output;320GGUFtensors,noMTP; "
    "native262144; source4231b23dc2c4)"
)
MODELS = {
    "qwen35-0p8b-q8": {
        "repo": "unsloth/Qwen3.5-0.8B-GGUF",
        "revision": "6ab461498e2023f6e3c1baea90a8f0fe38ab64d0",
        "filename": "Qwen3.5-0.8B-Q8_0.gguf", "bytes": 811843840,
        "sha256": "0ad885ffd4bb022fc4f0d33a3308fa108ef8613159d3b3a67e23abca056b7a6c",
        "file_type": 7,
    },
}
GRAPH_INTS = {
    "block_count": 24, "context_length": NATIVE_CONTEXT,
    "embedding_length": 1024, "feed_forward_length": 3584,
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
    "Source-only own0.8B320-tensor Q8_0/16K/CPUq8KV/OFF control. "
    "Root supplied own verified artifact/header/template pins; native is unrun. "
    "GPU25 means24blocks plus tied output; CPU embedding270172160B and "
    "GPU output duplicate270172160B are separate assignments. "
    "Own RAM6.5/commit5.5/freeVRAM3072/WS3/reserve3.5 gates are conservative "
    "source budgets, not fit/native/quality proof. CPUKV102MiB and one recurrent "
    "row19.265625MiB are capacities, not physical occupancy/growth. "
    "Publisher EOS248044/MTP1 differs from own GGUF EOS248046/noMTP; "
    "conversion provenance and native stop/tokenizer behavior remain separate."
)


def expected_profile() -> dict:
    """Return the sole independent proposed control, including exact gates."""
    return {
        "model": "qwen35-0p8b-q8", "alias": "qwen35-0p8b-q8-gpu25-cpukv16k-lab",
        "locally_tested": False,
        "validation_status": "prepared-source-only-own0p8b-not-qualified",
        "evidence": EVIDENCE, CONTROL_KEY: CONTROL,
        "load_min_ram_free_gib": 6.5,
        "load_min_commit_available_gib": 5.5,
        "load_min_vram_free_mib": 3072,
        "stop_min_ram_free_gib": 2.5,
        "stop_min_commit_available_gib": 1,
        "stop_min_vram_free_mib": 400, "stop_gpu_c": 84,
        "working_set_limit_gib": 3, "working_set_reserve_gib": 3.5,
        "runtime_variant": dict(RUNTIME_VARIANT),
        "template_kwargs": {"enable_thinking": False},
        "template_probe": {"contains": [
            "<|im_start|>assistant\n<think>\n\n</think>"], "excludes": []},
        "args": list(ARGS),
    }


def expected_cpu_profile() -> dict:
    """One independently budgeted CPU placement, not a relaxed GPU profile."""
    result = expected_profile()
    args = list(ARGS)
    args[args.index("--gpu-layers") + 1] = "0"
    result.update(alias="qwen35-0p8b-q8-cpu0-cpukv16k-lab",
        evidence=CPU_EVIDENCE, load_min_ram_free_gib=6.0,
        load_min_commit_available_gib=4.75, load_min_vram_free_mib=2048,
        working_set_limit_gib=2.5, args=args)
    result[CONTROL_KEY] = CPU_CONTROL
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
            raise ValueError("Own0p8B final header/template root review missing")


def fingerprint(value: Any) -> str:
    """Hash finite metadata JSON only, never model weights."""
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
        separators=(",", ":"), allow_nan=False).encode("utf-8")).hexdigest()


def model_contract(model_id: str) -> dict:
    """Accept one exact independently identified checkpoint/quant."""
    if type(model_id) is not str or model_id not in MODELS:
        raise ValueError("No reviewed own0p8B Q8_0 model contract")
    return {**MODELS[model_id], "reviewed_header_json_sha256": HEADER_JSON_SHA256}


def profile_context(profile: dict) -> int:
    """Reject every whole profile except the frozen GPU or own CPU control."""
    if not (_same(profile, expected_profile())
            or _same(profile, expected_cpu_profile())):
        raise ValueError("Own0p8B profile differs from the two exact controls")
    return 16384


def profile_mode(profile: dict) -> bool:
    """Only the own exact OFF profile is admitted; true is not inferred."""
    profile_context(profile)
    return False


def validate_environment(environ: Mapping[str, str]) -> dict:
    """Reject inherited CLI/placement/allocation changes, log no values."""
    names = {name.upper() for name in environ}
    blocked = sorted(name for name in names if name.startswith(ENV_PREFIXES)
                     or name in ENV_NAMES)
    if blocked:
        raise ValueError("Inherited own0p8B control requires review: "
                         + ", ".join(blocked))
    return {"status": "no-inherited-cli-or-allocation-overrides",
            "checked_names": sorted(ENV_NAMES),
            "checked_prefixes": list(ENV_PREFIXES),
            "environment_values_recorded": False}


def expected_tensor_inventory() -> dict:
    """Bind all320 own header shapes/types/order;133F32 and187Q8_0."""
    expected = {
        "output_norm.weight": {"shape": [1024], "type": 0},
        "token_embd.weight": {"shape": [1024, 248320], "type": 8},
    }
    for block in range(24):
        rows = {
            "attn_norm.weight": ([1024], 0),
            "post_attention_norm.weight": ([1024], 0),
            "ffn_down.weight": ([3584, 1024], 8),
            "ffn_gate.weight": ([1024, 3584], 8),
            "ffn_up.weight": ([1024, 3584], 8),
        }
        if (block + 1) % 4 == 0:
            rows.update({
                "attn_q.weight": ([1024, 4096], 8),
                "attn_k.weight": ([1024, 512], 8),
                "attn_v.weight": ([1024, 512], 8),
                "attn_output.weight": ([2048, 1024], 8),
                "attn_q_norm.weight": ([256], 0),
                "attn_k_norm.weight": ([256], 0),
            })
        else:
            rows.update({
                "attn_gate.weight": ([1024, 2048], 8),
                "attn_qkv.weight": ([1024, 6144], 8),
                "ssm_a": ([16], 0),
                "ssm_alpha.weight": ([1024, 16], 8),
                "ssm_beta.weight": ([1024, 16], 8),
                "ssm_conv1d.weight": ([4, 6144], 0),
                "ssm_dt.bias": ([16], 0),
                "ssm_norm.weight": ([128], 0),
                "ssm_out.weight": ([2048, 1024], 8),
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
        span = elements * 4 if kind == 0 else elements // 32 * 34
        row.update(offset=offset, storage_span_bytes=span)
        offset += span
    return expected


def validate_tensors(metadata: dict) -> dict:
    """Reject any missing/extra, reordered, reshaped or changed-type tensor."""
    rows = metadata.get("tensors")
    expected = expected_tensor_inventory()
    if type(rows) is not list or len(rows) != TENSOR_COUNT:
        raise ValueError("Own0p8B tensor inventory length differs")
    for actual, (name, pin) in zip(rows, expected.items()):
        if type(actual) is not dict or actual.get("name") != name or any(
                not _same(actual.get(key), value) for key, value in pin.items()):
            raise ValueError("Own0p8B tensor name/shape/type/span differs: " + name)
    for key, value in (("gguf_version", 3), ("tensor_count", 320), ("metadata_end_bytes", 10943082),
                       ("tensor_data_start", 10961920)):
        if not _same(metadata.get(key), value):
            raise ValueError("Own0p8B bounded header/data boundary differs")
    end = rows[-1]["offset"] + rows[-1]["storage_span_bytes"]
    if end != 800881920 or metadata["tensor_data_start"] + end != MODELS[MODEL_ID]["bytes"]:
        raise ValueError("Own0p8B final tensor/complete EOF bound differs")
    return {"count": TENSOR_COUNT, "tied_embedding_output": True,
        "mtp_tensors": 0, "stored_tensor_span_bytes": 800881920,
        "cpu_input_embedding_span_bytes": 270172160,
        "gpu_tied_output_duplicate_span_bytes": 270172160,
        "gpu_all24_blocks_plus_output_span_bytes": 800881920,
        "combined_cpu_embedding_and_gpu_tensor_spans_bytes": 1071054080,
        "status": "source-shape-type-storage-correspondence",
        "runtime_allocations_or_unique_physical_bytes": False}


def cpu_tensor_assignment_review(metadata: dict) -> dict:
    """Keep exact storage validation; do not report GPU placement for CPU0."""
    review = validate_tensors(metadata)
    omitted = {"gpu_tied_output_duplicate_span_bytes",
        "gpu_all24_blocks_plus_output_span_bytes",
        "combined_cpu_embedding_and_gpu_tensor_spans_bytes"}
    return {key: value for key, value in review.items() if key not in omitted} | {
        "source_requested_weight_backend": "CPU",
        "cpu_all_stored_tensor_span_bytes": 800881920,
        "cpu_tied_embedding_output_same_buffer_reuse_expected": True,
        "actual_backend_buffers_or_private_commit_verified": False}

def validate_metadata(metadata: dict, profile: dict) -> dict:
    """Bind own320 tensors/scalars/tokenizer and final root-reviewed template."""
    _review_pins()
    context = profile_context(profile)
    if type(metadata) is not dict:
        raise ValueError("Own0p8B metadata must be an object")
    expected = {"general.architecture": "qwen35", "general.file_type": 7,
        "general.quantization_version": 2,
        **{"qwen35." + key: value for key, value in
           (GRAPH_INTS | GRAPH_FLOATS).items()},
        "qwen35.rope.dimension_sections": [11, 11, 10, 0]}
    if any(not _same(metadata.get(key), value) for key, value in expected.items()):
        raise ValueError("Actual own0p8B graph scalars differ")
    if any(key.startswith("qwen35.") and key not in expected for key in metadata):
        raise ValueError("Unreviewed own0p8B graph scalar")
    tokenizer = {key: value for key, value in metadata.items()
        if key.startswith("tokenizer.") and key != "tokenizer.chat_template"}
    if not _same(tokenizer, TOKENIZER_SCALARS):
        raise ValueError("Actual own0p8B tokenizer scalar observations differ")
    template = metadata.get("tokenizer.chat_template")
    if type(template) is not str or hashlib.sha256(
            template.encode("utf-8")).hexdigest() != TEMPLATE_SHA256:
        raise ValueError("Actual own0p8B embedded template differs")
    return {"contract_version": CONTRACT_VERSION, "source_commit": SOURCE_COMMIT,
        "model_catalog_id": profile["model"],
        "native_context_tokens": NATIVE_CONTEXT,
        "requested_context_tokens": context, "checked_scalars": expected,
        "chat_template_sha256": TEMPLATE_SHA256,
        "tokenizer_scalar_observations": tokenizer,
        "tokenizer_absence_note": "No BOS/add-BOS/add-EOS scalar observed; native tokenizer calibration remains required.",
        "requested_template_kwargs": {"enable_thinking": False},
        "reviewed_header_json_sha256": HEADER_JSON_SHA256,
        "metadata_snapshot_sha256": fingerprint(metadata),
        "tensor_review": (cpu_tensor_assignment_review(metadata)
            if profile[CONTROL_KEY] == CPU_CONTROL else validate_tensors(metadata)),
        "source_expected_cpu_attention_q8_kv_capacity_bytes": 106954752,
        "source_expected_one_f32_recurrent_row_bytes": 20201472,
        "source_expected_kv_recurrent_backend": "CPU",
        "requested_op_offload": False, "requested_context_checkpoints": 0,
        "physical_kv_occupied_bytes": None, "physical_kv_growth_bytes": None,
        "status": "header-contract-matched",
        "publisher_gguf_discrepancy": "Publisher config EOS248044/MTP1 versus own GGUF EOS248046 and noMTP tensors; exact upstream conversion input/command unverified. Do not overwrite own tokenizer scalars from publisher assumptions.",
        "limitations": "Own0.8B Q8_0 OFF source/header correspondence only. Guarded complete artifact/runtime verification, own native closed-think/tokenizer/backend buffers, memory fit, quality and normal editor qualification remain separate. No Q6, nativeON, checkpoint2, projector/vision, larger context, request reasoning cap or trained high/ultra effort admitted."}


def inspect_profile_model(path: Path, profile: dict, spec: dict) -> dict:
    """Inspect bounded own metadata/size; launcher remains full-hash gate."""
    _review_pins()
    profile_context(profile)
    environment = validate_environment(os.environ)
    contract = model_contract(profile.get("model"))
    keys = ("repo", "revision", "filename", "bytes", "sha256")
    if any(not _same(spec.get(key), contract[key]) for key in keys) or (
            spec.get("architecture") != CATALOG_ARCHITECTURE):
        raise ValueError("Catalog differs from exact own0p8B Q8_0 artifact")
    if path.stat().st_size != contract["bytes"]:
        raise ValueError("Own0p8B artifact size differs")
    result = validate_metadata(gguf_metadata.inspect(path,
        total_bytes=contract["bytes"], include_tokenizer_scalars=True), profile)
    result.update(expected_artifact={key: contract[key] for key in keys},
        observed_file_bytes=contract["bytes"], environment_check=environment,
        full_model_sha256_checked_here=False,
        artifact_verification="Owned launcher must verify full artifact/runtime SHA256 before load; a provisional/header-prefix read is not full verification.")
    return result


def validate_native_probe(profile: dict, rendered: dict) -> dict:
    """Require the actual OFF rendering, separately from an embedded hash."""
    _review_pins()
    profile_context(profile)
    prompt = rendered.get("prompt") if type(rendered) is dict else None
    suffix = "<|im_start|>assistant\n<think>\n\n</think>\n\n"
    if type(prompt) is not str or not prompt.endswith(suffix):
        raise ValueError("Actual own0p8B native OFF suffix differs")
    return {"enable_thinking": False, "effort_level": None,
        "generation_suffix_sha256": hashlib.sha256(suffix.encode()).hexdigest(),
        "rendered_prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(),
        "scope": "Native simple-hi rendering only; not tool/numerical/quality proof"}
