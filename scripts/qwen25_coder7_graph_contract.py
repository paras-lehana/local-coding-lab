"""Exact Coder7 Q4 metadata/profile contract; native proof remains separate.

Checks the reviewed artifact's own tensor layout and template. Source storage
forecasts do not establish loading, inference quality or editor reliability.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re

from scripts import gguf_metadata

ROOT = Path(__file__).resolve().parents[1]
SOURCE_COMMIT = "4231b23dc2c46661d01157aac5245bdcf03ce4b1"
RUNTIME = {"id": "b11838-noprefetch-v1", "llama_sha256":
    "10331e86ab5bd3f8c08c486f42d900f1dd09dbab218ce54a8684b7ec7b65c35f"}
MODEL_ID = "qwen25-coder7b-q4"
MODELS = {MODEL_ID: {
    "repo": "Qwen/Qwen2.5-Coder-7B-Instruct-GGUF",
    "revision": "13fb94bfda8c8cf22497dc57b78f391a9acb426a",
    "filename": "qwen2.5-coder-7b-instruct-q4_k_m.gguf",
    "bytes": 4683073536,
    "sha256": "509287f78cb4d4cf6b3843734733b914b2c158e43e22a7f4bf5e963800894d3c",
}}
PROFILE = "qwen25-coder7b-q4-gpu5-cpukv16k-q8-off-ws5-no-repack"
CONTROL = "coder7-q4-gpu5-cpukv16k-q8-off-ws5"
ALIAS = "qwen25-coder7b-q4-partialgpu-cpu16k-lab"
HEADER = "catalog/qwen25-coder-headers/qwen25-coder7-q4.json"
ARTIFACT_FIELDS = ("repo", "revision", "filename", "bytes", "sha256")
GPU_STORAGE_BUDGET_BYTES = 1073741824
KV_CAPACITY_BYTES = 499122176
TENSOR_STORAGE_BYTES = 4677120000
GPU5_STORAGE_BYTES = 1043533824
CPU5_STORAGE_BYTES = 3633586176
HI_SUFFIX = "<|im_start|>user\nhi<|im_end|>\n<|im_start|>assistant\n"
EVIDENCE = (
    "Prepared own Qwen2.5-Coder-7B-Instruct Q4_K_M GPU5/16K CPUq8KV "
    "control from actual339-tensor header. Untied output/norm plus blocks24-27 "
    "store1043533824B (995.191MiB), below1GiB; CPU stored3633586176B plus "
    "499122176B CPUKV predicts3.848885GiB, leaving1.151115GiB within WS5. "
    "GGUF context131072 differs from publisher config32768; initial request "
    "stays16384 without rope override or128K retention claim. Own decoded "
    "Jinja has54LF and32backslash-n sequences; serialized escapes alone "
    "do not prove broken rendering. Native own template proof is required. "
    "GPU host-charge.972+KV.465+runtime1+workspace.5+uncertainty.75+stop1+"
    "desktop.5 predicts5.187GiB, rounded to a separate5.5GiB commit gate. "
    "RAM8.5 equals WS5+reserve3.5; freeGPU3072MiB and all stops preserved. "
    "These are new source forecasts, not measured fit or old gate reductions. "
    "Explicit no-op-offload bounds remaining host operations; a default-op "
    "contrast requires separate review. No native response, quality, high/ultra "
    "effort or normal IDE claim."
)

# Root supplied the actual own header pin; source/profile approval stays external.
HEADER_SHA256 = "25b7b75053d47c0b65b9478089250e951a2716381a49a563136f870663b52447"
PROFILE_SHA256 = "7f595ac40c4a8d2414ccb78ea102bf26e040137febed2077ab19686ad6b615d0"
GPU_LAYERS = 5
QWEN2_SCALARS = {
    "qwen2.block_count": 28, "qwen2.context_length": 131072,
    "qwen2.embedding_length": 3584, "qwen2.feed_forward_length": 18944,
    "qwen2.attention.head_count": 28, "qwen2.attention.head_count_kv": 4,
    "qwen2.rope.freq_base": 1000000.0,
    "qwen2.attention.layer_norm_rms_epsilon": 9.999999974752427e-07}
TOKENIZER_SCALARS = {"tokenizer.ggml.model": "gpt2",
    "tokenizer.ggml.pre": "qwen2", "tokenizer.ggml.eos_token_id": 151645,
    "tokenizer.ggml.padding_token_id": 151643,
    "tokenizer.ggml.bos_token_id": 151643,
    "tokenizer.ggml.add_bos_token": False}
# Exact type14 matrices observed in the own header; all other matrices are12.
Q6_DOWN_BLOCKS = (0, 1, 2, 5, 7, 12, 14, 17, 20, 23, 24, 25, 26, 27)
Q6_VALUE_BLOCKS = (0, 1, 2, 5, 9, 11, 14, 17, 20, 23, 24, 25, 26, 27)
# Source-derived own default-system rendering, not a native measurement.
NATIVE_HI_PROMPT = (
    "<|im_start|>system\nYou are Qwen, created by Alibaba Cloud. "
    "You are a helpful assistant.<|im_end|>\n" + HI_SUFFIX)


def require(value: bool, message: str) -> None:
    if not value:
        raise ValueError(message)


def fingerprint(value: object) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True,
        ensure_ascii=False, separators=(",", ":"),
        allow_nan=False).encode("utf-8")).hexdigest()


def same(actual: object, expected: object) -> bool:
    return fingerprint(actual) == fingerprint(expected)


def selected_gpu_layers() -> int:
    require(type(GPU_LAYERS) is int and 1 <= GPU_LAYERS <= 28,
            "Root-selected partial-GPU layer count is not sealed")
    return GPU_LAYERS


def expected_args() -> list[str]:
    return ["--gpu-layers", str(selected_gpu_layers()),
        "--ctx-size", "16384", "--threads", "4", "--threads-batch", "4",
        "--cpu-mask", "0x5554", "--cpu-strict", "1",
        "--cpu-mask-batch", "0x5554", "--cpu-strict-batch", "1",
        "--batch-size", "16", "--ubatch-size", "16", "--flash-attn", "on",
        "--cache-type-k", "q8_0", "--cache-type-v", "q8_0",
        "--no-kv-offload", "--no-op-offload", "--no-host", "--load-mode", "mmap",
        "--no-repack", "--no-warmup", "--jinja", "--reasoning", "off",
        "--reasoning-format", "deepseek", "--predict", "2048",
        "--temp", "0", "--top-p", "1", "--top-k", "0", "--min-p", "0",
        "--repeat-penalty", "1", "--cache-ram", "0",
        "--ctx-checkpoints", "0", "--fit", "off", "--timeout", "1200",
        "--metrics", "--no-context-shift", "--offline", "--no-ui",
        "--verbosity", "4"]


def profile_skeleton() -> dict:
    return {"model": MODEL_ID, "alias": ALIAS, "locally_tested": False,
        "validation_status": "prepared-qwen2-coder-not-native-qualified",
        "evidence": EVIDENCE, "load_min_ram_free_gib": 8.5,
        "load_min_commit_available_gib": 5.5, "load_min_vram_free_mib": 3072,
        "working_set_limit_gib": 5, "working_set_reserve_gib": 3.5,
        "stop_min_ram_free_gib": 2.5, "stop_min_commit_available_gib": 1,
        "stop_min_vram_free_mib": 400, "stop_gpu_c": 84,
        "runtime_variant": dict(RUNTIME), "template_kwargs": {},
        "template_probe": {"contains": [HI_SUFFIX], "excludes": []},
        "args": expected_args(), "qwen25_coder_control": CONTROL}


def profile_context(profile: dict) -> int:
    require(type(PROFILE_SHA256) is str
        and re.fullmatch(r"[a-f0-9]{64}", PROFILE_SHA256) is not None,
        "Root-reviewed whole profile pin is unset")
    require(same(profile, profile_skeleton())
        and fingerprint(profile) == PROFILE_SHA256,
        "Exact model, gates, mode, placement or flags differ")
    return 16384


def reviewed_header() -> dict:
    require(type(HEADER_SHA256) is str
        and re.fullmatch(r"[a-f0-9]{64}", HEADER_SHA256) is not None,
        "Own root-reviewed header pin is unset")
    path = ROOT / HEADER
    require(path.is_file() and path.stat().st_size < 128 * 1024,
            "Bounded own header is missing")
    require(all(not node.is_symlink() and (not node.exists()
        or not getattr(node.lstat(), "st_file_attributes", 0) & 0x400)
        for node in (path, *path.parents)), "Redirected header refused")
    raw = path.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == HEADER_SHA256,
            "Own complete header bytes changed")
    result = json.loads(raw.decode("utf-8-sig"))
    require(type(result) is dict, "Header must be an object")
    return result


def expected_shapes() -> dict[str, list[int]]:
    result = {"token_embd.weight": [3584, 152064],
        "output.weight": [3584, 152064], "output_norm.weight": [3584]}
    block = {"attn_norm.weight": [3584], "ffn_norm.weight": [3584],
        "attn_q.weight": [3584, 3584], "attn_k.weight": [3584, 512],
        "attn_v.weight": [3584, 512], "attn_q.bias": [3584],
        "attn_k.bias": [512], "attn_v.bias": [512],
        "attn_output.weight": [3584, 3584],
        "ffn_gate.weight": [3584, 18944],
        "ffn_up.weight": [3584, 18944],
        "ffn_down.weight": [18944, 3584]}
    for index in range(28):
        result.update({f"blk.{index}." + name: shape
                       for name, shape in block.items()})
    return result


def expected_types() -> dict[str, int]:
    result = {name: 12 if len(shape) == 2 else 0
              for name, shape in expected_shapes().items()}
    result["output.weight"] = 14
    for index in Q6_DOWN_BLOCKS:
        result[f"blk.{index}.ffn_down.weight"] = 14
    for index in Q6_VALUE_BLOCKS:
        result[f"blk.{index}.attn_v.weight"] = 14
    return result


def expected_span(shape: list[int], quant_type: int) -> int:
    elements = shape[0] * (shape[1] if len(shape) == 2 else 1)
    if quant_type == 0:
        return elements * 4
    require(elements % 256 == 0 and quant_type in (12, 14),
            "Own GGML quant storage geometry differs")
    return elements // 256 * (144 if quant_type == 12 else 210)


def validate_metadata(metadata: dict, profile: dict) -> dict:
    context = profile_context(profile)
    require(same(metadata, reviewed_header()),
            "Actual own full metadata, offsets or mixed types changed")
    core = {"qwen2.block_count": 28, "qwen2.context_length": 131072,
        "qwen2.embedding_length": 3584, "qwen2.feed_forward_length": 18944,
        "qwen2.attention.head_count": 28, "qwen2.attention.head_count_kv": 4,
        "qwen2.rope.freq_base": 1000000.0,
        "qwen2.attention.layer_norm_rms_epsilon": 9.999999974752427e-07}
    require(type(QWEN2_SCALARS) is dict and bool(QWEN2_SCALARS)
        and all(same(QWEN2_SCALARS.get(k), v) for k, v in core.items()),
        "Own complete qwen2 scalar review is missing or source-inconsistent")
    require(same({k: v for k, v in metadata.items()
        if k.startswith("qwen2.")}, QWEN2_SCALARS),
        "Exact own graph scalars differ")
    for key, value in {"gguf_version": 3, "general.architecture": "qwen2",
        "general.quantization_version": 2, "general.file_type": 15,
        "tensor_count": 339}.items():
        require(same(metadata.get(key), value), "GGUF scalar differs: " + key)
    tokenizer = {k: v for k, v in metadata.items()
        if k.startswith("tokenizer.") and k != "tokenizer.chat_template"}
    require(type(TOKENIZER_SCALARS) is dict and bool(TOKENIZER_SCALARS)
        and TOKENIZER_SCALARS.get("tokenizer.ggml.model") == "gpt2"
        and TOKENIZER_SCALARS.get("tokenizer.ggml.pre") == "qwen2"
        and type(TOKENIZER_SCALARS.get("tokenizer.ggml.eos_token_id")) is int
        and TOKENIZER_SCALARS["tokenizer.ggml.eos_token_id"] == 151645
        and TOKENIZER_SCALARS.get("tokenizer.ggml.add_bos_token") is False,
        "Own tokenizer review is missing or publisher-inconsistent")
    require(same(tokenizer, TOKENIZER_SCALARS), "Own tokenizer differs")
    rows = metadata.get("tensors")
    require(type(rows) is list and len(rows) == 339, "Wrong tensor count")
    observed = {}
    for row in rows:
        require(type(row) is dict and type(row.get("name")) is str
            and row["name"] not in observed, "Invalid/duplicate tensor")
        observed[row["name"]] = row
    shapes = expected_shapes()
    require(set(observed) == set(shapes), "Own untied split-QKV names differ")
    types = expected_types()
    for name, row in observed.items():
        require(same(row.get("shape"), shapes[name])
            and type(row.get("type")) is int
            and row["type"] == types[name]
            and type(row.get("storage_span_bytes")) is int
            and row["storage_span_bytes"] == expected_span(shapes[name], types[name]),
            "Own tensor shape/type differs: " + name)
    require(all(type(row.get("offset")) is int for row in rows),
            "Own tensor offset type differs")
    ordered = sorted(rows, key=lambda row: row.get("offset", -1))
    end = 0
    for row in ordered:
        require(type(row.get("offset")) is int and row["offset"] == end
            and type(row.get("storage_span_bytes")) is int
            and row["storage_span_bytes"] > 0, "Tensor spans not contiguous")
        end += row["storage_span_bytes"]
    require(type(metadata.get("tensor_data_start")) is int
        and metadata["tensor_data_start"] == 5953536
        and end == TENSOR_STORAGE_BYTES
        and end + metadata["tensor_data_start"] == MODELS[MODEL_ID]["bytes"],
        "Own complete tensor spans do not cover exact artifact")
    # b11838: output is il28; GPU N owns output + trailing N-1 blocks.
    # Input embedding remains CPU. Storage spans include alignment padding.
    first_block = 29 - selected_gpu_layers()
    gpu_names = {name for name in observed
        if name in ("output.weight", "output_norm.weight")
        or (name.startswith("blk.")
            and int(name.split(".")[1]) >= first_block)}
    gpu_bytes = sum(observed[name]["storage_span_bytes"]
                    for name in gpu_names)
    require(0 < gpu_bytes <= GPU_STORAGE_BUDGET_BYTES,
            "Own partial-GPU tensor span exceeds1GiB")
    require(gpu_bytes == GPU5_STORAGE_BYTES
        and end - gpu_bytes == CPU5_STORAGE_BYTES,
        "Own exact GPU5/CPU spans differ")
    template = metadata.get("tokenizer.chat_template")
    require(type(template) is str and bool(template)
        and "enable_thinking" not in template
        and template.count("\n") == 54 and template.count("\\n") == 32,
        "Own non-thinking Qwen2 template required")
    return {"status": "header-contract-matched", "contract_version": 2,
        "model_catalog_id": MODEL_ID, "source_commit": SOURCE_COMMIT,
        "native_context_tokens": 131072, "publisher_config_context_tokens": 32768,
        "requested_context_tokens": context,
        "context_metadata_mismatch": True,
        "context_beyond_requested_profile_qualified": False,
        "requested_gpu_layers": selected_gpu_layers(),
        "source_gpu_tensor_storage_span_bytes": gpu_bytes,
        "source_gpu_tensor_count": len(gpu_names),
        "source_cpu_tensor_storage_span_bytes": end - gpu_bytes,
        "source_total_tensor_storage_span_bytes": end,
        "source_cpu_tensors_plus_kv_bytes": end - gpu_bytes + KV_CAPACITY_BYTES,
        "source_ws5_remaining_after_stored_cpu_and_kv_bytes":
            5 * 1024**3 - (end - gpu_bytes + KV_CAPACITY_BYTES),
        "source_attention_kv_capacity_bytes": KV_CAPACITY_BYTES,
        "source_attention_kv_backend": "CPU",
        "source_attention_kv_type_k": "q8_0",
        "source_attention_kv_type_v": "q8_0",
        "source_recurrent_capacity_bytes": 0,
        "tensor_review": {"count": 339, "tied_embedding_output": False,
            "qkv_biases": True, "qk_norms": False,
            "exact_mixed_types_from_own_header": True},
        "trained_thinking_switch_supported": False,
        "template_actual_linefeed_count": 54,
        "template_literal_backslash_n_count": 32,
        "template_rendering_observed_here": False,
        "reasoning_effort": None, "physical_kv_occupancy_bytes": None,
        "placement_predictions_are_native_measurements": False,
        "metadata_snapshot_sha256": fingerprint(metadata),
        "chat_template_sha256": hashlib.sha256(
            template.encode("utf-8")).hexdigest(),
        "limitations": "Source capacities/spans only; actual placement, "
            "private commit, artifact/runtime verification, native rendering, "
            "code quality and normal IDE controls remain separate."}


def inspect_profile_model(path: Path, profile: dict, spec: dict) -> dict:
    profile_context(profile)
    blocked = {"GGML_CUDA_ENABLE_UNIFIED_MEMORY", "GGML_CUDA_NO_PINNED",
               "GGML_CUDA_REGISTER_HOST"}
    require(not any(name.upper().startswith("LLAMA_ARG_")
        or name.upper() in blocked for name in os.environ),
        "Inherited allocation/LLAMA_ARG override requires separate review")
    rule = MODELS[MODEL_ID]
    require(all(same(spec.get(key), rule[key]) for key in ARTIFACT_FIELDS)
        and spec.get("architecture") == "qwen2", "Own catalog differs")
    require(path.name == rule["filename"]
        and path.stat().st_size == rule["bytes"], "Own filename/size differs")
    metadata = gguf_metadata.inspect(path, total_bytes=rule["bytes"],
        include_tokenizer_scalars=True)
    result = validate_metadata(metadata, profile)
    result.update(expected_artifact=dict(rule),
        full_model_sha256_checked_here=False,
        artifact_verification="Owned launcher must verify full artifact/runtime")
    return result


def validate_native_probe(profile: dict, rendered: dict) -> dict:
    profile_context(profile)
    require(type(NATIVE_HI_PROMPT) is str
        and NATIVE_HI_PROMPT.endswith(HI_SUFFIX),
        "Own complete reviewed native hi rendering is unset")
    require(type(rendered) is dict and rendered.get("prompt") == NATIVE_HI_PROMPT,
            "Exact native Coder7 rendering differs")
    return {"status": "exact-native-render-matched", "model_catalog_id": MODEL_ID,
        "rendered_prompt_sha256": hashlib.sha256(
            NATIVE_HI_PROMPT.encode("utf-8")).hexdigest(),
        "enable_thinking": None, "reasoning_effort": None,
        "scope": "Own /apply-template hi only; no high/ultra or IDE claim"}
