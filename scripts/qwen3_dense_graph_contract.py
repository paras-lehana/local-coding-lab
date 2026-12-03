"""Finite original1.7B controls plus distinct4B-Instruct2507 GPU16K q8KV.

Preserve every existing1.7B profile/metadata result. Only the new4B profile
fingerprint remains unset pending root review; no new native result is claimed.
No native, download, source approval, fallback or generated-code execution.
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
MODEL_ID = "qwen3-1.7b-q6"
INSTRUCT_ID = "qwen3-4b-instruct2507-q6"
MODELS = {MODEL_ID: {
    "repo": "unsloth/Qwen3-1.7B-GGUF",
    "revision": "d7f544eead698dbd1f15126ef60b45a1e1933222",
    "filename": "Qwen3-1.7B-Q6_K.gguf", "bytes": 1417755200,
    "sha256": "6a9cadec4883df6f3efcf337103479dcc6a3efa9f5f8cc64a904dba57808207a",
    "header": "catalog/qwen3-dense-headers/qwen3-1.7b-q6.json",
    "layers": 28, "hidden": 2048, "ffn": 6144, "query_heads": 16,
    "native_context": 40960, "rope_theta": 1000000.0,
    "weight_type": 14, "file_type": 18, "tensor_count": 310,
}, INSTRUCT_ID: {
    "repo": "unsloth/Qwen3-4B-Instruct-2507-GGUF",
    "revision": "a06e946bb6b655725eafa393f4a9745d460374c9",
    "filename": "Qwen3-4B-Instruct-2507-Q6_K.gguf", "bytes": 3306261600,
    "sha256": "cd7b21b38b3e71400587c184b6a9b04d3beb4d13fdae6464d4075dee4f1bc5ad",
    "header": "catalog/qwen3-dense-headers/qwen3-4b-instruct2507-q6.json",
    "layers": 36, "hidden": 2560, "ffn": 9728, "query_heads": 32,
    "native_context": 262144, "rope_theta": 5000000.0,
    "weight_type": 14, "file_type": 18, "tensor_count": 398,
}}
GPU_PROFILE = "qwen3-1.7b-q6-gpuall16k-f16-off-no-repack"
CPU_PROFILE = "qwen3-1.7b-q6-cpu0-cpukv16k-f16-off-no-repack"
ON_PROFILE = "qwen3-1.7b-q6-gpuall16k-f16-on-no-repack"
INSTRUCT_PROFILE = "qwen3-4b-instruct2507-q6-gpuall16k-q8-off-no-repack"
INSTRUCT_CONTROL = "instruct2507-gpu16k-q8-off"
CONTROLS = {
    "gpu16k-f16-off": {"profile": GPU_PROFILE,
        "alias": "qwen3-1.7b-q6-gpu16k-lab", "gpu_layers": 29,
        "load_min_ram_free_gib": 8, "load_min_commit_available_gib": 7,
        "load_min_vram_free_mib": 5120},
    "cpu16k-f16-off": {"profile": CPU_PROFILE,
        "alias": "qwen3-1.7b-q6-cpu16k-lab", "gpu_layers": 0,
        "load_min_ram_free_gib": 8.5, "load_min_commit_available_gib": 5.25,
        "load_min_vram_free_mib": 1024},
    "gpu16k-f16-on": {"profile": ON_PROFILE,
        "alias": "qwen3-1.7b-q6-gpu16k-thinking-lab", "gpu_layers": 29,
        "load_min_ram_free_gib": 8, "load_min_commit_available_gib": 7,
        "load_min_vram_free_mib": 5120},
    INSTRUCT_CONTROL: {"profile": INSTRUCT_PROFILE,
        "alias": "qwen3-4b-instruct2507-q6-gpu16k-q8-lab", "gpu_layers": 37,
        "load_min_ram_free_gib": 8, "load_min_commit_available_gib": 7.5,
        "load_min_vram_free_mib": 5760},
}
# Retain both reviewed OFF canonical fingerprints. Root computes the new ON
# fingerprint only after reading its exact profile/source/resource rationale.
PROFILE_FINGERPRINTS = {'qwen3-1.7b-q6-cpu0-cpukv16k-f16-off-no-repack': 'f3020b345cee31f879f783a95bc2991bdd37426968a77848c7d88de01f8dc726', 'qwen3-1.7b-q6-gpuall16k-f16-off-no-repack': 'c336b651bb00a30bd4445e406992eed7406da506f30cd2e42e8346bd767f572a'}
PROFILE_FINGERPRINTS[ON_PROFILE] = '0afd2ce0281708042f40b3881e384e96164ec77eb61da7c21ad30acff40cbbdd'  # Root fills only after actual source/profile review.
PROFILE_FINGERPRINTS[INSTRUCT_PROFILE] = 'fbb98b674a760d4d2078554054627c70f88a7ffd3c695ef9925f84e209214542'  # Root review; never auto-filled.
HEADER_SHA256 = "c0c47659fc1a98b49f8483a84194593ebc5b00abaf3743d8b79b39f23fdef717"
INSTRUCT_HEADER_SHA256 = "3830403840ff1b9af368e7b5c3e219b9382900cb4c4a9e51b88ada523a0872a1"
ARTIFACT_FIELDS = ("repo", "revision", "filename", "bytes", "sha256")
USER_PREFIX = "<|im_start|>user\nhi<|im_end|>\n<|im_start|>assistant\n"
CLOSED_THINK = "<think>\n\n</think>\n\n"
ON_EVIDENCE = (
    " NativeON is a distinct source-only arm: reasoningon and enable_thinkingtrue, "
    "same GPU29/16K/f16 placement, gates and output cap. Own embedded template "
    "renders assistant prefix only when true; model-generated think blocks and "
    "actual budget activation/forced close must be observed separately. "
    "No trained high/xhigh/ultra effort or reasoning-quality guarantee."
)
EVIDENCE = (
    "Prepared original Qwen3-1.7B Q6 finite16K f16 baseline; no native fit, quality or IDE claim. "
    "GPU29 includes28 repeating layers plus tied output; CPU embedding remains mapped. "
    "CPU0 is a separately authorized fallback worksheet, never automatic. "
    "Dense f16 attention KV capacity is1792MiB at16K, with no hybrid recurrent state. "
    "Provisional root-directed admission budgets include uncertainty and require fresh actual admission; "
    "whole-profile fingerprint and source review remain mandatory."
)
INSTRUCT_EVIDENCE = (
    "Prepared distinct Qwen3-4B-Instruct-2507 Q6 GPU37/16K q8_0 K/V arm; "
    "no native fit, quality or IDE claim. Own398-tensor dense graph has36 layers "
    "plus tied GPU output while input embedding remains CPU mapped. Source tensor "
    "spans3147.416MiB plus q8 attention KV1224MiB are capacity forecasts, not "
    "observed allocation/residency/host commit. Non-thinking-only checkpoint; "
    "no enable_thinking switch, no trained high/ultra effort. Separate7.5GiB "
    "commit/5760MiB VRAM gates include provisional driver/host/workspace reserves; "
    "fresh admission and native allocation evidence remain mandatory. Different "
    "KV precision from1.7B f16 prevents an unqualified model-only comparison."
)


def require(value: bool, message: str) -> None:
    if not value:
        raise ValueError(message)


def fingerprint(value: object) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
        separators=(",", ":"), allow_nan=False).encode("utf-8")).hexdigest()


def same(actual: object, expected: object) -> bool:
    return fingerprint(actual) == fingerprint(expected)


def model_contract(model_id: str) -> dict:
    require(type(model_id) is str and model_id in MODELS,
            "Only exact original1.7B Q6 or4B-Instruct2507 Q6 is accepted")
    return dict(MODELS[model_id])


def control_contract(control_id: str) -> dict:
    require(type(control_id) is str and control_id in CONTROLS,
            "Only the four exact model/mode/16K controls are accepted")
    return dict(CONTROLS[control_id])


def control_model(control_id: str) -> str:
    """Bind the new control to its own trained identity, never a family wildcard."""
    control_contract(control_id)
    return INSTRUCT_ID if control_id == INSTRUCT_CONTROL else MODEL_ID


def expected_args(control_id: str) -> list[str]:
    rule = control_contract(control_id)
    flags = ["--gpu-layers", str(rule["gpu_layers"]), "--ctx-size", "16384", "--threads", "4",
        "--threads-batch", "4", "--cpu-mask", "0x5554", "--cpu-strict", "1",
        "--cpu-mask-batch", "0x5554", "--cpu-strict-batch", "1",
        "--batch-size", "16", "--ubatch-size", "16", "--flash-attn", "on",
        "--cache-type-k", "q8_0" if control_id == INSTRUCT_CONTROL else "f16",
        "--cache-type-v", "q8_0" if control_id == INSTRUCT_CONTROL else "f16"]
    if control_id == "cpu16k-f16-off":
        flags += ["--no-kv-offload", "--no-op-offload"]
    return flags + ["--no-host", "--load-mode", "mmap", "--no-repack",
        "--no-warmup", "--jinja", "--reasoning", "on" if control_id == "gpu16k-f16-on" else "off", "--reasoning-format",
        "deepseek", "--predict", "2048", "--temp", "0", "--top-p", "1",
        "--top-k", "0", "--min-p", "0", "--repeat-penalty", "1",
        "--cache-ram", "0", "--ctx-checkpoints", "0", "--fit", "off",
        "--timeout", "1200", "--metrics", "--no-context-shift", "--offline",
        "--no-ui", "--verbosity", "4"]


def profile_skeleton(control_id: str) -> dict:
    rule = control_contract(control_id)
    thinking = control_id == "gpu16k-f16-on"
    instruct = control_id == INSTRUCT_CONTROL
    return {"model": control_model(control_id), "alias": rule["alias"], "locally_tested": False,
        "validation_status": "prepared-dense16k-not-native-qualified",
        "evidence": INSTRUCT_EVIDENCE if instruct else EVIDENCE + (ON_EVIDENCE if thinking else ""),
        **{key: rule[key] for key in ("load_min_ram_free_gib",
            "load_min_commit_available_gib", "load_min_vram_free_mib")},
        "working_set_limit_gib": 4.5, "working_set_reserve_gib": 3.5,
        "stop_min_ram_free_gib": 2.5, "stop_min_commit_available_gib": 1,
        "stop_min_vram_free_mib": 400, "stop_gpu_c": 84,
        "runtime_variant": dict(RUNTIME), "template_kwargs": {} if instruct else {"enable_thinking": thinking},
        "template_probe": {"contains": [USER_PREFIX + ("" if thinking or instruct else CLOSED_THINK)], "excludes": []},
        "args": expected_args(control_id), "qwen3_dense_control": control_id}


def profile_name(profile: dict) -> str:
    require(type(profile) is dict and type(profile.get("model")) is str
        and profile["model"] in MODELS,
            "Exact own-model profile required")
    control = profile.get("qwen3_dense_control")
    require(profile["model"] == control_model(control), "Control belongs to a different trained identity")
    return control_contract(control)["profile"]


def profile_context(profile: dict) -> int:
    name = profile_name(profile)
    pin = PROFILE_FINGERPRINTS[name]
    require(type(pin) is str and re.fullmatch(r"[a-f0-9]{64}", pin)
        and fingerprint(profile) == pin, "Root-reviewed complete profile fingerprint unset or changed")
    require(same(profile, profile_skeleton(profile["qwen3_dense_control"])),
            "Exact finite profile, resource gates or numeric types differ")
    return 16384


def reviewed_header(model_id: str) -> dict:
    path = ROOT / model_contract(model_id)["header"]
    require(path.is_file() and path.stat().st_size < 128 * 1024,
            "Bounded root-reviewed dense header required")
    require(all(not node.is_symlink() and (not node.exists()
        or not getattr(node.lstat(), "st_file_attributes", 0) & 0x400)
        for node in (path, *path.parents)), "Redirected dense header refused")
    raw = path.read_bytes()
    expected_pin = INSTRUCT_HEADER_SHA256 if model_id == INSTRUCT_ID else HEADER_SHA256
    require(hashlib.sha256(raw).hexdigest() == expected_pin,
            "Exact complete dense header bytes changed")
    return json.loads(raw.decode("utf-8-sig"))


def validate_environment(environ: dict) -> dict:
    blocked = {"GGML_CUDA_ENABLE_UNIFIED_MEMORY", "GGML_CUDA_NO_PINNED",
               "GGML_CUDA_REGISTER_HOST"}
    conflicts = sorted({name.upper() for name in environ
        if name.upper().startswith("LLAMA_ARG_") or name.upper() in blocked})
    require(not conflicts, "Inherited allocation/runtime control requires separate review: "
            + ", ".join(conflicts))
    return {"status": "no-inherited-allocation-or-llama-arg-overrides",
            "environment_values_recorded": False}


def expected_tensors(model_id: str) -> dict:
    rule = model_contract(model_id)
    hidden, ffn, kind = rule["hidden"], rule["ffn"], rule["weight_type"]
    qwidth, kvwidth = rule["query_heads"] * 128, 8 * 128
    result = {"output_norm.weight": {"shape": [hidden], "type": 0},
        "token_embd.weight": {"shape": [hidden, 151936], "type": kind}}
    for block in range(rule["layers"]):
        rows = {"attn_norm.weight": ([hidden], 0), "ffn_norm.weight": ([hidden], 0),
            "attn_q_norm.weight": ([128], 0), "attn_k_norm.weight": ([128], 0),
            "attn_q.weight": ([hidden, qwidth], kind),
            "attn_k.weight": ([hidden, kvwidth], kind),
            "attn_v.weight": ([hidden, kvwidth], kind),
            "attn_output.weight": ([qwidth, hidden], kind),
            "ffn_gate.weight": ([hidden, ffn], kind),
            "ffn_down.weight": ([ffn, hidden], kind),
            "ffn_up.weight": ([hidden, ffn], kind)}
        result.update({f"blk.{block}." + name: {"shape": shape, "type": quant}
                       for name, (shape, quant) in rows.items()})
    return result


def validate_metadata(metadata: dict, profile: dict) -> dict:
    context = profile_context(profile)
    rule = model_contract(profile["model"])
    require(same(metadata, reviewed_header(profile["model"])),
            "Actual complete metadata/tensor offsets differ from sealed root header")
    graph = {"qwen3.block_count": rule["layers"], "qwen3.context_length": rule["native_context"],
        "qwen3.embedding_length": rule["hidden"], "qwen3.feed_forward_length": rule["ffn"],
        "qwen3.attention.head_count": rule["query_heads"], "qwen3.attention.head_count_kv": 8,
        "qwen3.attention.key_length": 128, "qwen3.attention.value_length": 128,
        "qwen3.rope.freq_base": rule["rope_theta"],
        "qwen3.attention.layer_norm_rms_epsilon": 9.999999974752427e-07}
    require(same({key: value for key, value in metadata.items() if key.startswith("qwen3.")}, graph),
            "Source-reviewed dense Qwen3 geometry differs")
    for key, value in {"gguf_version": 3, "general.architecture": "qwen3",
            "general.quantization_version": 2, "general.file_type": rule["file_type"],
            "tensor_count": rule["tensor_count"]}.items():
        require(same(metadata.get(key), value), "GGUF identity scalar differs: " + key)
    tokenizer = {key: value for key, value in metadata.items()
                 if key.startswith("tokenizer.") and key != "tokenizer.chat_template"}
    require(same(tokenizer, {"tokenizer.ggml.model": "gpt2", "tokenizer.ggml.pre": "qwen2",
        "tokenizer.ggml.eos_token_id": 151645, "tokenizer.ggml.padding_token_id": 151654,
        "tokenizer.ggml.add_bos_token": False}), "Exact tokenizer scalars differ")
    rows = metadata.get("tensors")
    require(type(rows) is list and len(rows) == rule["tensor_count"], "Tensor count differs")
    observed = {}
    for row in rows:
        require(type(row) is dict and type(row.get("name")) is str
            and row["name"] not in observed, "Malformed or duplicated tensor")
        observed[row["name"]] = {key: row.get(key) for key in ("shape", "type")}
    require(same(observed, expected_tensors(profile["model"])), "Exact tied dense tensors differ")
    template = metadata.get("tokenizer.chat_template")
    require(type(template) is str and bool(template), "Missing exact embedded template")
    control = control_contract(profile["qwen3_dense_control"])
    return {"status": "header-contract-matched", "contract_version": 3,
        "model_catalog_id": profile["model"], "source_commit": SOURCE_COMMIT,
        "native_context_tokens": rule["native_context"], "requested_context_tokens": context,
        "requested_gpu_layers": control["gpu_layers"],
        "source_expected_attention_kv_capacity_bytes":
            1283457024 if profile["model"] == INSTRUCT_ID else 1879048192,
        "source_expected_attention_kv_backend": "CUDA0" if control["gpu_layers"] else "CPU",
        "source_expected_recurrent_capacity_bytes": 0,
        "placement_predictions_are_native_measurements": False,
        "chat_template_sha256": hashlib.sha256(template.encode("utf-8")).hexdigest(),
        "metadata_snapshot_sha256": fingerprint(metadata),
        "tensor_review": {"count": rule["tensor_count"], "tied_embedding_output": True,
            "mtp_tensors": 0, "status": "source-shape-type-correspondence"},
        "tokenizer_scalar_observations": tokenizer,
        **({"source_expected_attention_kv_type_k": "q8_0",
            "source_expected_attention_kv_type_v": "q8_0",
            "source_tensor_storage_span_bytes": 3300304384,
            "source_cpu_input_embedding_span_bytes": 319065600,
            "source_kv_block_bytes": 34, "source_kv_block_elements": 32,
            "trained_thinking_switch_supported": False}
           if profile["model"] == INSTRUCT_ID else {}),
        "limitations": "Metadata and source geometry only; actual buffers/residency, admission, "
            "full artifact/runtime verification, native rendering, quality and IDE remain separate."}


def inspect_profile_model(path: Path, profile: dict, spec: dict) -> dict:
    environment = validate_environment(os.environ)
    rule = model_contract(profile.get("model"))
    require(all(same(spec.get(key), rule[key]) for key in ARTIFACT_FIELDS)
        and spec.get("architecture") == "qwen3", "Exact catalog artifact differs")
    require(path.name == rule["filename"] and path.stat().st_size == rule["bytes"],
            "Exact model filename/size differs")
    metadata = gguf_metadata.inspect(path, total_bytes=rule["bytes"], include_tokenizer_scalars=True)
    result = validate_metadata(metadata, profile)
    result.update(environment_check=environment,
        expected_artifact={key: rule[key] for key in ARTIFACT_FIELDS},
        full_model_sha256_checked_here=False,
        artifact_verification="Owned launcher must verify full artifact/runtime before load")
    return result


def validate_native_probe(profile: dict, rendered: dict) -> dict:
    profile_context(profile)
    thinking = profile["qwen3_dense_control"] == "gpu16k-f16-on"
    instruct = profile["model"] == INSTRUCT_ID
    # Own embedded Jinja emits no open think tag in true mode. Never borrow
    # Qwen3.5's different suffix or treat this renderer proof as generated CoT.
    expected = USER_PREFIX + ("" if thinking or instruct else CLOSED_THINK)
    require(type(rendered) is dict and type(rendered.get("prompt")) is str
        and rendered["prompt"] == expected, "Exact actual own-model native hi rendering differs")
    return {"status": "exact-native-render-matched", "model_catalog_id": profile["model"],
        "rendered_prompt_sha256": hashlib.sha256(expected.encode("utf-8")).hexdigest(),
        "enable_thinking": None if instruct else thinking, "reasoning_effort": None,
        "scope": "Actual own-model /apply-template hi; no high/ultra, quality or IDE claim"}
