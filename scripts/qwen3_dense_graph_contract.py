"""Finite own original0.6B CPU-subset16K addition; SOURCE ONLY/UNRUN.

Preserve the seven adopted controls/profiles/metadata outputs. Only the new whole
profile fingerprint awaits root review; no load, fallback or automatic approval.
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
THINK_ID = "qwen3-4b-thinking2507-q6"
TINY_ID = "qwen3-0.6b-q8"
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
}, THINK_ID: {
    "repo": "unsloth/Qwen3-4B-Thinking-2507-GGUF",
    "revision": "f40adb104d4d44aee52f398b60597c5866a973a3",
    "filename": "Qwen3-4B-Thinking-2507-Q6_K.gguf", "bytes": 3306261632,
    "sha256": "1e849aece19183640fb2a0401e14e28cab540e67f28d495879b04ad5a94a2b16",
    "header": "catalog/qwen3-dense-headers/qwen3-4b-thinking2507-q6.json",
    "layers": 36, "hidden": 2560, "ffn": 9728, "query_heads": 32,
    "native_context": 262144, "rope_theta": 5000000.0,
    "weight_type": 14, "file_type": 18, "tensor_count": 398,
}, TINY_ID: {
    "repo": "unsloth/Qwen3-0.6B-GGUF",
    "revision": "50968a4468ef4233ed78cd7c3de230dd1d61a56b",
    "filename": "Qwen3-0.6B-Q8_0.gguf", "bytes": 639447744,
    "sha256": "e150ed544dfe6016930c026a93913a5e3184181ebfe6ab2223ae01dd0491784c",
    "header": "catalog/qwen3-dense-headers/qwen3-0.6b-q8.json",
    "layers": 28, "hidden": 1024, "ffn": 3072, "query_heads": 16,
    "native_context": 40960, "rope_theta": 1000000.0,
    "weight_type": 8, "file_type": 7, "tensor_count": 310,
}}
TINY_CPU_PROFILE = "qwen3-0.6b-q8-cpu-subset-cpukv16k-off-no-repack"
TINY_CPU_CONTROL = "original06b-cpu-subset16k-q8-off"
TINY_RUNTIME = {"id": "b11838-noprefetch-cpu-v1",
    "llama_sha256": RUNTIME["llama_sha256"]}
TINY_HEADER_SHA256 = "1334b9597962a8955461860a31803bbd8e31b8b79a3c965bcfa3b5be1ad4ec8f"
GPU_PROFILE = "qwen3-1.7b-q6-gpuall16k-f16-off-no-repack"
CPU_PROFILE = "qwen3-1.7b-q6-cpu0-cpukv16k-f16-off-no-repack"
ON_PROFILE = "qwen3-1.7b-q6-gpuall16k-f16-on-no-repack"
INSTRUCT_PROFILE = "qwen3-4b-instruct2507-q6-gpuall16k-q8-off-no-repack"
INSTRUCT_CONTROL = "instruct2507-gpu16k-q8-off"
INSTRUCT_CPU_PROFILE = "qwen3-4b-instruct2507-q6-cpu0-cpukv16k-q8-off-no-repack"
INSTRUCT_CPU_CONTROL = "instruct2507-cpu16k-q8-off"
INSTRUCT_PARTIAL_PROFILE = "qwen3-4b-instruct2507-q6-gpu10-cpukv16k-q8-off-no-repack"
INSTRUCT_PARTIAL_CONTROL = "instruct2507-gpu10-cpukv16k-q8-off"
THINK_PROFILE = "qwen3-4b-thinking2507-q6-gpuall16k-q8-on-no-repack"
THINK_CONTROL = "thinking2507-gpu16k-q8-on"
THINK_PARTIAL_PROFILE = "qwen3-4b-thinking2507-q6-gpu10-cpukv16k-q8-on-no-repack"
THINK_PARTIAL_CONTROL = "thinking2507-gpu10-cpukv16k-q8-on"
CONTROLS = {
    TINY_CPU_CONTROL: {"profile": TINY_CPU_PROFILE,
        "alias": "qwen3-0.6b-q8-cpu-subset16k-lab", "gpu_layers": 0,
        "load_min_ram_free_gib": 5.25,
        "load_min_commit_available_gib": 3.5,
        "load_min_vram_free_mib": 1024},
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
    THINK_CONTROL: {"profile": THINK_PROFILE,
        "alias": "qwen3-4b-thinking2507-q6-gpu16k-q8-lab", "gpu_layers": 37,
        "load_min_ram_free_gib": 8, "load_min_commit_available_gib": 7.5,
        "load_min_vram_free_mib": 5760},
    INSTRUCT_CPU_CONTROL: {"profile": INSTRUCT_CPU_PROFILE,
        "alias": "qwen3-4b-instruct2507-q6-cpu16k-q8-lab", "gpu_layers": 0,
        "load_min_ram_free_gib": 9.25, "load_min_commit_available_gib": 4.625,
        "load_min_vram_free_mib": 1024},
    THINK_PARTIAL_CONTROL: {"profile": THINK_PARTIAL_PROFILE,
        "alias": "qwen3-4b-thinking2507-q6-gpu10-cpukv16k-q8-lab", "gpu_layers": 10,
        "load_min_ram_free_gib": 8.0, "load_min_commit_available_gib": 5.5,
        "load_min_vram_free_mib": 3072},
    INSTRUCT_PARTIAL_CONTROL: {"profile": INSTRUCT_PARTIAL_PROFILE,
        "alias": "qwen3-4b-instruct2507-q6-gpu10-cpukv16k-q8-lab", "gpu_layers": 10,
        "load_min_ram_free_gib": 8.0, "load_min_commit_available_gib": 5.5,
        "load_min_vram_free_mib": 3072},
}
# Retain both reviewed OFF canonical fingerprints. Root computes the new ON
# fingerprint only after reading its exact profile/source/resource rationale.
PROFILE_FINGERPRINTS = {'qwen3-1.7b-q6-cpu0-cpukv16k-f16-off-no-repack': 'f3020b345cee31f879f783a95bc2991bdd37426968a77848c7d88de01f8dc726', 'qwen3-1.7b-q6-gpuall16k-f16-off-no-repack': 'c336b651bb00a30bd4445e406992eed7406da506f30cd2e42e8346bd767f572a'}
PROFILE_FINGERPRINTS[ON_PROFILE] = '0afd2ce0281708042f40b3881e384e96164ec77eb61da7c21ad30acff40cbbdd'  # Root fills only after actual source/profile review.
PROFILE_FINGERPRINTS[INSTRUCT_PROFILE] = 'fbb98b674a760d4d2078554054627c70f88a7ffd3c695ef9925f84e209214542'  # Root review; never auto-filled.
PROFILE_FINGERPRINTS[THINK_PROFILE] = '28fdc7c4232226927628867cd96c3bd776071871a170144d8496695e7b1fd0e4'  # Own full profile review required.
PROFILE_FINGERPRINTS[INSTRUCT_CPU_PROFILE] = '9ebc0661c430f210dad386a8b3d5012a441e5dc2c170760583825102ec2d2904'  # Separate CPU source/profile review.
PROFILE_FINGERPRINTS[THINK_PARTIAL_PROFILE] = '4ee1fcdf5c0d465234f2c7d7fb0ac422af9c4461357b360743c4840c2acf220e'  # Root fills after actual whole-source/profile review.
PROFILE_FINGERPRINTS[INSTRUCT_PARTIAL_PROFILE] = 'e62af121c839e4987df1caef3dcee62b2a5b1b968b66f1df8777ec09407104a8'  # Root fills after whole-source/profile/resource review.
PROFILE_FINGERPRINTS[TINY_CPU_PROFILE] = 'ef0c87979900e77a39b76706098c2328b54833ee1dcc0b9cd0d1aa36ee65304a'  # Root whole-profile/source/resource review.
HEADER_SHA256 = "c0c47659fc1a98b49f8483a84194593ebc5b00abaf3743d8b79b39f23fdef717"
INSTRUCT_HEADER_SHA256 = "3830403840ff1b9af368e7b5c3e219b9382900cb4c4a9e51b88ada523a0872a1"
# No copied Instruct header, invented GGUF tokenizer IDs or guessed own pin.
# Root fills both only after its actual Thinking artifact/header source review.
THINK_HEADER_SHA256 = '01b3fbcf14e38cd79f22794bbd60ff2ea2cae9ed6b68d62941137c28cf8da07f'
THINK_TOKENIZER_SCALARS = {'tokenizer.ggml.model': 'gpt2', 'tokenizer.ggml.pre': 'qwen2', 'tokenizer.ggml.eos_token_id': 151645, 'tokenizer.ggml.padding_token_id': 151654, 'tokenizer.ggml.add_bos_token': False}
ARTIFACT_FIELDS = ("repo", "revision", "filename", "bytes", "sha256")
USER_PREFIX = "<|im_start|>user\nhi<|im_end|>\n<|im_start|>assistant\n"
CLOSED_THINK = "<think>\n\n</think>\n\n"
OPEN_THINK = "<think>\n"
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
THINK_EVIDENCE = (
    "Prepared distinct Qwen3-4B-Thinking-2507 Q6 GPU37/16K q8_0 K/V arm; "
    "no native fit, quality or IDE claim. Publisher36-layer dense geometry "
    "predicts398 tensors, tied output and1224MiB q8 attention KV; own actual "
    "GGUF header/tokenizer/template and complete artifact remain mandatory. "
    "Thinking-only checkpoint; empty enable_thinking kwargs, explicit reasoningon "
    "and own actual open-think native rendering, with no high/ultra effort claim. "
    "Admission8GiB RAM/7.5GiB commit/5760MiB VRAM is provisional geometry plus "
    "completed Instruct allocation calibration, not borrowed qualification. "
    "Publisher recommends much larger output;2048-total truncation is not a "
    "semantic failure. Frozen T0 and publisher T0.6 remain separate arms."
)
INSTRUCT_CPU_EVIDENCE = (
    "Prepared separate Qwen3-4B-Instruct-2507 Q6 CPU0/16K q8_0 K/V placement control. "
    "Same trained nonthinking checkpoint,16K context, q8KV precision and2048 output; "
    "only CPU weights/KV/host-op placement differs from GPU37. No native fit, speed, "
    "code, long-context or IDE claim. CPU2K153MiB to16K1224MiB adds1071MiB source "
    "cache capacity; provisional RAM9.25GiB/commit4.625GiB/VRAM1024MiB admission adds "
    "headroom to the older CPU2K planning gates, not measured usage. CPU0 still "
    "initializes CUDA; mmap/file-backed residency differs from private commit. "
    "Preserve WS4.5/reserve3.5 and all stop floors; actual source-bound CPU qualification "
    "and settled-frontend admission required. GPU7.5GiB gate is unchanged; no automatic fallback."
)
THINK_PARTIAL_EVIDENCE = (
    "Prepared separate own Qwen3-4B-Thinking-2507 Q6 GPU10/16K CPUq8KV control; "
    "no native fit, speed, quality, context or IDE claim. Pinned loader counts output: "
    "9 repeating blocks27-35 plus tied output/norm predict1015.075MiB GPU tensors; "
    "input embedding remains CPU mapped. CPUq8KV predicts1224MiB, no recurrent state. "
    "CPU16K Instruct measured1.748875GiB process private is same-geometry calibration, "
    "not Thinking admission proof or CUDA host accounting. Adding0.991284GiB GPU spans,"
    "1GiB CUDA/staging uncertainty,1GiB live floor and0.5GiB desktop gives5.240159GiB; "
    "provisional commit5.5GiB rounds up, RAM8.0GiB equals WS4.5 plus reserve3.5. "
    "CPU stored spans2.379517GiB plus CPUq8KV1.195313GiB leave0.925170GiB inside WS4.5 "
    "before compute/runtime/other residency; mmap totals are not private commit. "
    "FreeVRAM3072MiB retains provisional compute/driver reserves. Original fullGPU7.5GiB "
    "and CPU9.25GiB RAM gates are unchanged. GPU10 and CPU KV/op placement both differ "
    "from fullGPU; this is a capacity diagnostic, not a one-factor model comparison. "
    "Keep WS4.5/reserve3.5 and all stops; exact own open-think/null-toggle rendering "
    "and fresh source/history/admission/full-artifact/runtime proof remain mandatory."
)
INSTRUCT_PARTIAL_EVIDENCE = (
    "Prepared separate own Qwen3-4B-Instruct-2507 Q6 GPU10/16K CPUq8KV control; "
    "no own native fit, speed, quality or IDE claim. Own398-tensor header and pinned "
    "loader predict9 GPU repeating blocks27-35 plus tied output/norm1015.075MiB, "
    "CPU stored spans2.379517GiB and CPUq8KV1.195313GiB. Their3.574830GiB sum leaves "
    "0.925170GiB within unchanged WS4.5 before compute/runtime/other residency. "
    "Mmap spans are not private commit or measured resident bytes. CPU Instruct "
    "private peak1.748875GiB plus0.991284GiB GPU spans,1GiB CUDA uncertainty,1GiB live "
    "commit floor and0.5GiB desktop gives5.240159GiB; independent provisional "
    "commit5.5GiB rounds up, RAM8.0 equals WS4.5 plus reserve3.5, freeVRAM3072MiB. "
    "Thinking GPU10 private around2.94GiB is cross-checkpoint calibration only. "
    "Original CPU9.25GiB RAM and fullGPU7.5GiB commit gates remain unchanged. "
    "Own nonthinking/off/emptykwargs template renders plain assistant prefix; "
    "actual9-token hi/native probe, fresh admission/source/history/full artifact/runtime "
    "and all original stop floors remain mandatory. No fallback or promotion."
)
TINY_CPU_EVIDENCE = (
    "Prepared separate original Qwen3-0.6B Q8 CPU-subset16K/q8KV/OFF control. "
    "Same artifact/runtime/t4/b16 placement as the measured2K greeting control; "
    "context, output allowance and independently budgeted gates change. "
    "Actual2K whole-run private peak0.2258872985839844GiB is calibration only. "
    "Source16K q8KV952MiB minus2K119MiB adds0.8134765625GiB; adding0.25GiB "
    "output/workspace,0.5GiB uncertainty,1GiB live commit floor and0.5GiB desktop "
    "gives3.2893638610839844GiB, rounded up to3.5GiB. WS2.75 plus reserve2.5 "
    "sets RAM5.25GiB; freeGPU1024MiB and every stop floor remain. These are "
    "provisional admission allowances, not a measured16K fit or causal memory "
    "saving. Existing2K2.25GiB and CUDA2.875GiB gates are unchanged. "
    "CPU-only25-file closure/staticPE/native environment and actual owned loaded "
    "modules at readiness and after requests remain mandatory. Fresh own13-token "
    "OFF render/calibration,16K single-slot props,2048output and12K-input reserve "
    "checks must precede claims. No quality transfer, trained effort tier, "
    "automatic fallback, coding pass, long-context retention or IDE claim."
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
            "Only exact original1.7B or4B-Instruct/Thinking2507 Q6 is accepted")
    return dict(MODELS[model_id])


def control_contract(control_id: str) -> dict:
    require(type(control_id) is str and control_id in CONTROLS,
            "Only the six exact model/mode/placement16K controls are accepted")
    return dict(CONTROLS[control_id])


def control_model(control_id: str) -> str:
    """Bind the new control to its own trained identity, never a family wildcard."""
    control_contract(control_id)
    if control_id == TINY_CPU_CONTROL:
        return TINY_ID
    if control_id in (THINK_CONTROL, THINK_PARTIAL_CONTROL):
        return THINK_ID
    return INSTRUCT_ID if control_id in (INSTRUCT_CONTROL, INSTRUCT_CPU_CONTROL, INSTRUCT_PARTIAL_CONTROL) else MODEL_ID


def expected_args(control_id: str) -> list[str]:
    rule = control_contract(control_id)
    if control_id == TINY_CPU_CONTROL:
        # Keep the old2K CPU profile untouched; this is a separate finite arm.
        return ["--device", "none", "--gpu-layers", "0", "--ctx-size", "16384",
            "--threads", "4", "--threads-batch", "4", "--cpu-mask", "0x5554",
            "--cpu-strict", "1", "--cpu-mask-batch", "0x5554",
            "--cpu-strict-batch", "1", "--batch-size", "16", "--ubatch-size", "16",
            "--flash-attn", "on", "--cache-type-k", "q8_0",
            "--cache-type-v", "q8_0", "--no-kv-offload", "--no-op-offload",
            "--no-host", "--load-mode", "mmap", "--no-repack", "--no-warmup",
            "--jinja", "--reasoning", "off", "--reasoning-format", "deepseek",
            "--predict", "2048", "--temp", "0", "--top-p", "1", "--top-k", "0",
            "--min-p", "0", "--repeat-penalty", "1", "--cache-ram", "0",
            "--ctx-checkpoints", "0", "--fit", "off", "--timeout", "1200",
            "--metrics", "--no-context-shift", "--offline", "--no-ui",
            "--verbosity", "4"]
    flags = ["--gpu-layers", str(rule["gpu_layers"]), "--ctx-size", "16384", "--threads", "4",
        "--threads-batch", "4", "--cpu-mask", "0x5554", "--cpu-strict", "1",
        "--cpu-mask-batch", "0x5554", "--cpu-strict-batch", "1",
        "--batch-size", "16", "--ubatch-size", "16", "--flash-attn", "on",
        "--cache-type-k", "q8_0" if control_id in (INSTRUCT_CONTROL, INSTRUCT_CPU_CONTROL, INSTRUCT_PARTIAL_CONTROL, THINK_CONTROL, THINK_PARTIAL_CONTROL) else "f16",
        "--cache-type-v", "q8_0" if control_id in (INSTRUCT_CONTROL, INSTRUCT_CPU_CONTROL, INSTRUCT_PARTIAL_CONTROL, THINK_CONTROL, THINK_PARTIAL_CONTROL) else "f16"]
    if control_id in ("cpu16k-f16-off", INSTRUCT_CPU_CONTROL, INSTRUCT_PARTIAL_CONTROL, THINK_PARTIAL_CONTROL):
        flags += ["--no-kv-offload", "--no-op-offload"]
    return flags + ["--no-host", "--load-mode", "mmap", "--no-repack",
        "--no-warmup", "--jinja", "--reasoning", "on" if control_id in ("gpu16k-f16-on", THINK_CONTROL, THINK_PARTIAL_CONTROL) else "off", "--reasoning-format",
        "deepseek", "--predict", "2048", "--temp", "0", "--top-p", "1",
        "--top-k", "0", "--min-p", "0", "--repeat-penalty", "1",
        "--cache-ram", "0", "--ctx-checkpoints", "0", "--fit", "off",
        "--timeout", "1200", "--metrics", "--no-context-shift", "--offline",
        "--no-ui", "--verbosity", "4"]


def profile_skeleton(control_id: str) -> dict:
    rule = control_contract(control_id)
    if control_id == TINY_CPU_CONTROL:
        return {"model": TINY_ID, "alias": rule["alias"],
            "locally_tested": False,
            "validation_status": "prepared-cpu-subset16k-not-native-qualified",
            "evidence": TINY_CPU_EVIDENCE,
            **{key: rule[key] for key in ("load_min_ram_free_gib",
                "load_min_commit_available_gib", "load_min_vram_free_mib")},
            "working_set_limit_gib": 2.75, "working_set_reserve_gib": 2.5,
            "stop_min_ram_free_gib": 2.5, "stop_min_commit_available_gib": 1,
            "stop_min_vram_free_mib": 400, "stop_gpu_c": 84,
            "runtime_variant": dict(TINY_RUNTIME),
            "template_kwargs": {"enable_thinking": False},
            "template_probe": {"contains": [USER_PREFIX + CLOSED_THINK],
                "excludes": []}, "args": expected_args(control_id),
            "qwen3_dense_control": TINY_CPU_CONTROL}
    thinking = control_id == "gpu16k-f16-on"
    instruct = control_id in (INSTRUCT_CONTROL, INSTRUCT_CPU_CONTROL, INSTRUCT_PARTIAL_CONTROL)
    thinking_only = control_id in (THINK_CONTROL, THINK_PARTIAL_CONTROL)
    return {"model": control_model(control_id), "alias": rule["alias"], "locally_tested": False,
        "validation_status": "prepared-dense16k-not-native-qualified",
        "evidence": INSTRUCT_PARTIAL_EVIDENCE if control_id == INSTRUCT_PARTIAL_CONTROL else (THINK_PARTIAL_EVIDENCE if control_id == THINK_PARTIAL_CONTROL else (INSTRUCT_CPU_EVIDENCE if control_id == INSTRUCT_CPU_CONTROL else
            (THINK_EVIDENCE if thinking_only else (INSTRUCT_EVIDENCE if instruct else EVIDENCE + (ON_EVIDENCE if thinking else ""))))),
        **{key: rule[key] for key in ("load_min_ram_free_gib",
            "load_min_commit_available_gib", "load_min_vram_free_mib")},
        "working_set_limit_gib": 4.5, "working_set_reserve_gib": 3.5,
        "stop_min_ram_free_gib": 2.5, "stop_min_commit_available_gib": 1,
        "stop_min_vram_free_mib": 400, "stop_gpu_c": 84,
        "runtime_variant": dict(RUNTIME), "template_kwargs": {} if instruct or thinking_only else {"enable_thinking": thinking},
        "template_probe": {"contains": [USER_PREFIX + (OPEN_THINK if thinking_only else ("" if thinking or instruct else CLOSED_THINK))], "excludes": []},
        "args": expected_args(control_id), "qwen3_dense_control": control_id}


def profile_name(profile: dict) -> str:
    require(type(profile) is dict and type(profile.get("model")) is str
        and profile["model"] in MODELS,
            "Exact own-model profile required")
    control = profile.get("qwen3_dense_control")
    require(profile["model"] == control_model(control), "Control belongs to a different trained identity")
    return control_contract(control)["profile"]


def accepts_profile(profile: dict) -> bool:
    """Preserve legacy0.6B2K routing; only its declared16K marker opts in.

    This is a dispatcher selector, not approval. profile_context still requires
    the exact complete root-pinned profile. Historical private2K profiles have
    no qwen3_dense_control marker and retain their previous owner fallback.
    """
    return (type(profile) is dict and type(profile.get("model")) is str
        and profile["model"] in MODELS
        and (profile["model"] != TINY_ID
             or "qwen3_dense_control" in profile))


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
    expected_pin = TINY_HEADER_SHA256 if model_id == TINY_ID else (
        THINK_HEADER_SHA256 if model_id == THINK_ID else (
        INSTRUCT_HEADER_SHA256 if model_id == INSTRUCT_ID else HEADER_SHA256)
        )
    require(type(expected_pin) is str and re.fullmatch(r"[a-f0-9]{64}", expected_pin),
            "Own root-reviewed header pin unset or malformed")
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
    expected_tokenizer = {"tokenizer.ggml.model": "gpt2", "tokenizer.ggml.pre": "qwen2",
        "tokenizer.ggml.eos_token_id": 151645, "tokenizer.ggml.padding_token_id": 151654,
        "tokenizer.ggml.add_bos_token": False}
    if profile["model"] == THINK_ID:
        require(type(THINK_TOKENIZER_SCALARS) is dict and bool(THINK_TOKENIZER_SCALARS),
                "Own Thinking GGUF tokenizer scalar review is missing")
        expected_tokenizer = THINK_TOKENIZER_SCALARS
        require(expected_tokenizer.get("tokenizer.ggml.model") == "gpt2"
            and expected_tokenizer.get("tokenizer.ggml.pre") == "qwen2"
            and type(expected_tokenizer.get("tokenizer.ggml.eos_token_id")) is int
            and expected_tokenizer["tokenizer.ggml.eos_token_id"] == 151645
            and expected_tokenizer.get("tokenizer.ggml.add_bos_token") is False,
            "Publisher-aligned own GGUF tokenizer contract differs")
    require(same(tokenizer, expected_tokenizer), "Exact tokenizer scalars differ")
    rows = metadata.get("tensors")
    require(type(rows) is list and len(rows) == rule["tensor_count"], "Tensor count differs")
    observed = {}
    for row in rows:
        require(type(row) is dict and type(row.get("name")) is str
            and row["name"] not in observed, "Malformed or duplicated tensor")
        observed[row["name"]] = {key: row.get(key) for key in ("shape", "type")}
    require(same(observed, expected_tensors(profile["model"])), "Exact tied dense tensors differ")
    if profile["model"] == THINK_ID:
        require(all(type(row.get("storage_span_bytes")) is int
            and row["storage_span_bytes"] > 0 for row in rows)
            and sum(row["storage_span_bytes"] for row in rows) == 3300304384,
            "Own actual tensor spans must match the source Q6 geometry forecast")
    template = metadata.get("tokenizer.chat_template")
    require(type(template) is str and bool(template), "Missing exact embedded template")
    if profile["model"] == THINK_ID:
        require("enable_thinking" not in template
            and "'<|im_start|>assistant\\n<think>\\n'" in template,
            "Own thinking-only open-think generation template required")
    control = control_contract(profile["qwen3_dense_control"])
    return {"status": "header-contract-matched", "contract_version": 3,
        "model_catalog_id": profile["model"], "source_commit": SOURCE_COMMIT,
        "native_context_tokens": rule["native_context"], "requested_context_tokens": context,
        "requested_gpu_layers": control["gpu_layers"],
        "source_expected_attention_kv_capacity_bytes":
            998244352 if profile["model"] == TINY_ID else (
                1283457024 if profile["model"] in (INSTRUCT_ID, THINK_ID) else 1879048192),
        "source_expected_attention_kv_backend": "CPU" if profile["qwen3_dense_control"] in (THINK_PARTIAL_CONTROL, INSTRUCT_PARTIAL_CONTROL) else ("CUDA0" if control["gpu_layers"] else "CPU"),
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
           if profile["model"] in (INSTRUCT_ID, THINK_ID) else {}),
        **({"trained_thinking_mode": "thinking-only", "requested_reasoning_cli": "on"}
           if profile["model"] == THINK_ID else {}),
        **({"source_expected_attention_kv_type_k": "q8_0",
            "source_expected_attention_kv_type_v": "q8_0",
            "source_kv_block_bytes": 34, "source_kv_block_elements": 32,
            "source_cpu_only_runtime": dict(TINY_RUNTIME),
            "cpu_runtime_native_qualification":
                "separate-actual-owned-module-observation-required",
            "trained_thinking_switch_supported": True}
           if profile["model"] == TINY_ID else {}),
        **({"source_expected_gpu_tensor_storage_bytes": 1064382976,
            "source_expected_cpu_tensor_storage_bytes": 2554987008,
            "source_expected_gpu_repeating_blocks": list(range(27, 36)),
            "source_expected_output_backend": "CUDA0",
            "source_expected_input_embedding_backend": "CPU",
            "source_tensor_spans_are_runtime_allocations": False}
           if profile["qwen3_dense_control"] in (THINK_PARTIAL_CONTROL, INSTRUCT_PARTIAL_CONTROL) else {}),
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
    thinking_only = profile["model"] == THINK_ID
    # Own embedded Jinja emits no open think tag in true mode. Never borrow
    # Qwen3.5's different suffix or treat this renderer proof as generated CoT.
    expected = USER_PREFIX + (OPEN_THINK if thinking_only else ("" if thinking or instruct else CLOSED_THINK))
    require(type(rendered) is dict and type(rendered.get("prompt")) is str
        and rendered["prompt"] == expected, "Exact actual own-model native hi rendering differs")
    return {"status": "exact-native-render-matched", "model_catalog_id": profile["model"],
        "rendered_prompt_sha256": hashlib.sha256(expected.encode("utf-8")).hexdigest(),
        "enable_thinking": None if instruct or thinking_only else thinking, "reasoning_effort": None,
        **({"trained_thinking_mode": "thinking-only", "requested_reasoning_cli": "on"}
           if thinking_only else {}),
        "scope": "Actual own-model /apply-template hi; no high/ultra, quality or IDE claim"}
