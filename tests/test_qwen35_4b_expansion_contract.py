"""Prepared offline checks; root reviews/adopts before running these tests.

Actual source metadata only. No weights, native commands, network or generated
code execute here. These public-import variants expect the reviewed files to
have been adopted at their proposed repository paths first.
"""
from __future__ import annotations

from copy import deepcopy
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

from scripts import qwen35_4b_graph_contract as base
from scripts import qwen35_4b_expansion_contract as control
from scripts import run_context_ladder_candidate as context


ROOT = Path(__file__).resolve().parents[1]
PROFILE_PINS = {
    "cpu16k-off": (
        "qwen35-4b-q6-cpu0-cpukv16k-no-repack.json",
        "04c2e78ce3bc121c29e8d812a2bdd50bd3b20621085c30b710e114d47e11ab4b",
    ),
    "gpu2-4k-off": (
        "qwen35-4b-q6-gpu2-cpukv4k-no-repack.json",
        "621ff3cedd2d4bc06bb3944b8ed611659609bd958807a3e963e9e96e31659dca",
    ),
    "gpu33-4k-cpukv-off": (
        "qwen35-4b-q6-gpu33-cpukv4k-no-repack.json",
        "e290228d629b5404222a7aafd9c572e781d3339854323161b6bb637ebf9c7409",
    ),
    "gpu33-16k-cpukv-off": (
        "qwen35-4b-q6-gpu33-cpukv16k-no-repack.json",
        "6b8bf2a691da1e6fe7e127148dc9c9a5328a4c0b60124b1adce7115eb9821724",
    ),
    "gpu33-16k-gpukv-off": (
        "qwen35-4b-q6-gpu33-gpukv16k-no-repack.json",
        "9e4a7794d069f3fb5362d06d36a0ef5da5bfb4b4623e2c064c51825e279c7aa0",
    ),
}
V1_PROFILE = ROOT / "profiles/qwen35-4b-q6-cpu0-cpukv4k-no-repack.json"
V1_PROFILE_SHA = (
    "3c9d13b8390406f2e985d9f7021dbba3be47371a0202a253b1c7128fd31655b1"
)
HEADER_SHA = (
    "0106d7cc0d78176b2b729b5a69b48c207896708e23a6c585f362f1016d2f4f53"
)


def pinned_json(path: Path, expected: str) -> dict:
    """Only read small checked-in source/profile fixtures."""
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError("Prepared source fixture bytes changed")
    return json.loads(raw.decode("utf-8-sig"))


def profile(control_id: str = "cpu16k-off") -> dict:
    """Read the exact proposed public profile bytes."""
    name, digest = PROFILE_PINS[control_id]
    return pinned_json(ROOT / "profiles" / name, digest)


def header() -> dict:
    """Use the actual independent426-tensor parsed4B header."""
    return pinned_json(ROOT / "tests/fixtures/qwen35-4b-q6-header.json",
                       HEADER_SHA)


def change_flag(document: dict, name: str, value: str) -> dict:
    """Make one explicit control mutation without changing the fixture."""
    changed = deepcopy(document)
    changed["args"][changed["args"].index(name) + 1] = value
    return changed


class QwenFourBExpansionTests(unittest.TestCase):
    """Protect V1 and deny cross-factor, other-model and hidden overrides."""

    def test_exact_two_profiles_bind_actual_graph_and_separate_predictions(self):
        """Source arithmetic must remain distinguishable from native buffers."""
        for name, ctx, gpu, kv in (
            ("cpu16k-off", 16384, 0, 536870912),
            ("gpu2-4k-off", 4096, 2, 134217728),
        ):
            with self.subTest(name=name):
                result = control.validate_metadata(header(), profile(name))
                self.assertEqual(result["requested_context_tokens"], ctx)
                self.assertEqual(result["requested_gpu_layers"], gpu)
                self.assertEqual(result["tensor_review"]["count"], 426)
                self.assertEqual(
                    result["source_expected_attention_kv_capacity_bytes"], kv)
                self.assertFalse(
                    result["placement_predictions_are_native_measurements"])
                self.assertEqual(result["source_expected_recurrent_capacity_bytes"],
                                 52690944)

    def test_only_one_inference_argument_differs_in_each_arm(self):
        """Budget/profile metadata changes cannot hide a second CLI factor."""
        original = pinned_json(V1_PROFILE, V1_PROFILE_SHA)
        self.assertEqual(original["args"], list(control.BASE_ARGS))
        for name, flag, value in (
            ("cpu16k-off", "--ctx-size", "16384"),
            ("gpu2-4k-off", "--gpu-layers", "2"),
        ):
            expected = change_flag(original, flag, value)["args"]
            self.assertEqual(profile(name)["args"], expected)

    def test_v1_bytes_and_scope_are_unchanged(self):
        """The previous CPU4K contract still rejects both new conditions."""
        original = pinned_json(V1_PROFILE, V1_PROFILE_SHA)
        self.assertEqual(hashlib.sha256(Path(base.__file__).read_bytes()).hexdigest(),
                         control.BASE_SOURCE_SHA256)
        self.assertEqual(base.CONTRACT_VERSION, 1)
        self.assertEqual(base.profile_context(original), 4096)
        self.assertFalse(control.has_control_marker(original))
        for name in PROFILE_PINS:
            with self.subTest(name=name), self.assertRaises(ValueError):
                base.profile_context(profile(name))

    def test_unrelated_checkpoint_quant_and_alias_are_rejected(self):
        """The qwen35 architecture name alone never grants support."""
        for model in ("qwen35-9b-q4", "qwen35-4b-q4", "qwen35-4b-q8", True):
            changed = profile()
            changed["model"] = model
            with self.subTest(model=model), self.assertRaises(ValueError):
                control.profile_context(changed)
            with self.subTest(contract=model), self.assertRaises(ValueError):
                control.model_contract(model)
        changed = profile()
        changed["alias"] = "unreviewed-serving-alias"
        with self.assertRaises(ValueError):
            control.profile_context(changed)

    def test_thinking_booleans_effort_and_mode_override_are_denied(self):
        """These are false-only arms, never high/ultra reasoning support."""
        for kwargs in ({"enable_thinking": True}, {"enable_thinking": 0}, {},
                       {"enable_thinking": False, "reasoning_effort": "high"}):
            changed = profile()
            changed["template_kwargs"] = kwargs
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                control.profile_context(changed)
        with self.assertRaises(ValueError):
            control.profile_context(change_flag(profile(), "--reasoning", "on"))

    def test_combined_gpu16k_and_unreviewed_contexts_are_rejected(self):
        """No implicit2x2 expansion follows the two one-factor controls."""
        for name, flag, value in (
            ("cpu16k-off", "--gpu-layers", "2"),
            ("gpu2-4k-off", "--ctx-size", "16384"),
            ("cpu16k-off", "--ctx-size", "32768"),
            ("gpu2-4k-off", "--gpu-layers", "6"),
        ):
            with self.subTest(name=name, flag=flag), self.assertRaises(ValueError):
                control.profile_context(change_flag(profile(name), flag, value))

    def test_alias_duplicate_unknown_and_positional_flags_are_denied(self):
        """Exact ordered args also close stray positional/equals spellings."""
        for extra in (
            ["-ngl", "0"], ["--ctx-size=16384"], ["--ctx-size", "16384"],
            ["--override-tensor", "x=CUDA0"], ["--repack"],
            ["--reasoning-budget", "256"], ["--cache-type-k=q8_0"],
            ["--rope-scale", "2"], ["--unknown-option"], ["stray-positional"],
        ):
            changed = profile()
            changed["args"] += extra
            with self.subTest(extra=extra), self.assertRaises(ValueError):
                control.profile_context(changed)

    def test_kv_repack_batch_threads_and_execution_flags_remain_fixed(self):
        """Capacity growth is not also a cache/kernel/thread experiment."""
        for flag, value in (
            ("--cache-type-k", "q8_0"), ("--cache-type-v", "q4_0"),
            ("--load-mode", "malloc"), ("--batch-size", "64"),
            ("--threads", "12"), ("--cpu-mask", "0xffff"),
        ):
            with self.subTest(flag=flag), self.assertRaises(ValueError):
                control.profile_context(change_flag(profile(), flag, value))
        for flag in ("--no-kv-offload", "--no-op-offload", "--no-host",
                     "--no-repack", "--no-context-shift"):
            changed = profile()
            changed["args"].remove(flag)
            with self.subTest(flag=flag), self.assertRaises(ValueError):
                control.profile_context(changed)

    def test_exact_admission_floors_ws_and_boolean_types_are_bound(self):
        """A prepared profile cannot silently lower load or stop gates."""
        for name in PROFILE_PINS:
            for key, value in (
                ("load_min_ram_free_gib", 7),
                ("load_min_commit_available_gib", 2),
                ("load_min_vram_free_mib", 400),
                ("stop_min_commit_available_gib", False),
                ("stop_min_ram_free_gib", float("nan")),
                ("working_set_limit_gib", 7),
                ("working_set_reserve_gib", 0),
                ("locally_tested", True),
            ):
                changed = profile(name)
                changed[key] = value
                with self.subTest(name=name, key=key), self.assertRaises(ValueError):
                    control.profile_context(changed)

    def test_unknown_marker_missing_fields_and_extra_launch_fields_fail(self):
        """Unknown extension metadata must not fall back into V1 acceptance."""
        for marker in (None, True, "cpu4k-off", "gpu2-16k-off"):
            changed = profile()
            changed[control.CONTROL_KEY] = marker
            self.assertTrue(control.has_control_marker(changed))
            with self.subTest(marker=marker), self.assertRaises(ValueError):
                control.profile_context(changed)
        changed = profile()
        del changed[control.CONTROL_KEY]
        with self.assertRaises(ValueError):
            control.profile_context(changed)
        changed = profile()
        changed["extra_args"] = ["--repack"]
        with self.assertRaises(ValueError):
            control.profile_context(changed)

    def test_runtime_probe_and_evidence_shape_are_exact(self):
        """A different runtime or template needs a separately reviewed arm."""
        for key, value in (
            ("runtime_variant", base.RUNTIME_VARIANT | {"llama_sha256": "0" * 64}),
            ("template_probe", {"contains": [], "excludes": []}),
            ("evidence", ""), ("evidence", "x" * 4097),
        ):
            changed = profile()
            changed[key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                control.profile_context(changed)

    def test_9b_shapes_missing_tie_and_unrelated_recipe_still_fail(self):
        """The new context/placement never weakens the exact4B tensor check."""
        for key, value in (("qwen35.embedding_length", 4096),
                           ("general.file_type", 15), ("tensor_count", 427)):
            changed = header()
            changed[key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                control.validate_metadata(changed, profile())
        changed = header()
        changed["tensors"][0]["name"] = "output.weight"
        with self.assertRaises(ValueError):
            control.validate_metadata(changed, profile())

    def test_gpu_span_prediction_includes_tied_output_duplicate(self):
        """Stored CPU embedding survives while another buffer gets its copy."""
        actual = header()
        spans = {t["name"]: t["storage_span_bytes"] for t in actual["tensors"]}
        selected = spans["token_embd.weight"] + spans["output_norm.weight"]
        selected += sum(size for name, size in spans.items() if name.startswith("blk.31."))
        result = control.validate_metadata(actual, profile("gpu2-4k-off"))
        self.assertEqual(selected, 609671168)
        self.assertEqual(result["source_expected_gpu_stored_tensor_span_bytes"], selected)
        self.assertEqual(result["source_tied_gpu_embedding_duplicate_bytes"], 521472000)
        self.assertEqual(result["source_expected_cpu_stored_tensor_span_bytes"],
                         3426789376)
        self.assertNotIn("output.weight", spans)

    def test_validation_does_not_mutate_inputs_or_old_source_contract(self):
        """A V1 projection is a copy, never a mutation of the caller's profile."""
        actual, proposed = header(), profile()
        before = deepcopy((actual, proposed, base.MODELS, base.RUNTIME_VARIANT))
        control.validate_metadata(actual, proposed)
        self.assertEqual((actual, proposed, base.MODELS, base.RUNTIME_VARIANT), before)

    def test_small_base_source_pin_is_checked_before_delegation(self):
        """An amended V1 source cannot silently broaden this extension."""
        with patch.object(control, "BASE_SOURCE_SHA256", "0" * 64), \
                self.assertRaises(ValueError):
            control.profile_context(profile())

    def test_bounded_header_inspection_retains_full_sha_delegation(self):
        """Mock metadata I/O only; never load or hash a full weight artifact."""
        spec = base.model_contract("qwen35-4b-q6")
        spec["architecture"] = base.CATALOG_ARCHITECTURE
        model = Mock()
        model.stat.return_value = SimpleNamespace(st_size=3525956768)
        with patch.dict("os.environ", {}, clear=True), patch.object(
            base.gguf_metadata, "inspect", return_value=header()
        ) as inspect:
            result = control.inspect_profile_model(model, profile(), spec)
        self.assertFalse(result["full_model_sha256_checked_here"])
        self.assertEqual(result["requested_context_tokens"], 16384)
        inspect.assert_called_once()
        model.stat.return_value = SimpleNamespace(st_size=16777216)
        with patch.dict("os.environ", {}, clear=True), self.assertRaises(ValueError):
            control.inspect_profile_model(model, profile(), spec)

    def test_catalog_substitution_and_private_environment_are_rejected(self):
        """Catalog lineage and inherited device changes are fail-closed."""
        spec = base.model_contract("qwen35-4b-q6")
        spec["architecture"] = base.CATALOG_ARCHITECTURE
        spec["revision"] = "0" * 40
        with patch.dict("os.environ", {}, clear=True), self.assertRaises(ValueError):
            control.inspect_profile_model(Mock(), profile(), spec)
        with self.assertRaises(ValueError) as error:
            control.validate_environment({"LLAMA_ARG_N_GPU_LAYERS": "private-value"})
        self.assertNotIn("private-value", str(error.exception))

    def test_exact_false_probe_is_not_an_effort_or_quality_result(self):
        """Verify the whole generation suffix, not a contained closed-think tag."""
        suffix = "<|im_start|>assistant\n<think>\n\n</think>\n\n"
        result = control.validate_native_probe(profile(), {"prompt": "fixture" + suffix})
        self.assertIs(result["enable_thinking"], False)
        self.assertIsNone(result["effort_level"])
        for value in (None, {"prompt": suffix + "unexpected"},
                      {"prompt": "<|im_start|>assistant\n<think>\n"}):
            with self.subTest(value=value), self.assertRaises(ValueError):
                control.validate_native_probe(profile(), value)

    def test_narrow_dispatch_preserves_old_profile_and_selects_only_marked_arms(self):
        """Requires the separately reviewed context dispatcher patch."""
        original = pinned_json(V1_PROFILE, V1_PROFILE_SHA)
        self.assertIs(context.graph_contract(original), base)
        for name in PROFILE_PINS:
            self.assertIs(context.graph_contract(profile(name)), control)
        changed = profile()
        changed[control.CONTROL_KEY] = "unknown"
        with self.assertRaises(ValueError):
            context.graph_contract(changed)
        changed = profile()
        changed["model"] = "qwen35-9b-q4"
        with self.assertRaises(ValueError):
            context.graph_contract(changed)

    def test_real_slot_and_output_reserve_remain_required(self):
        """The native262K header cannot expand either configured one-slot arm."""
        cpu = profile()
        props = {"default_generation_settings": {"n_ctx": 16384},
                 "total_slots": 1}
        self.assertEqual(context.validate_capacity(cpu, props, [1024, 4096, 8192, 12288]),
                         16384)
        for actual in (4096, 262144, True):
            changed = props | {"default_generation_settings": {"n_ctx": actual}}
            with self.subTest(actual=actual), self.assertRaises(ValueError):
                context.validate_capacity(cpu, changed, [1024])
        gpu = profile("gpu2-4k-off")
        small = {"default_generation_settings": {"n_ctx": 4096},
                 "total_slots": 1}
        self.assertEqual(context.validate_capacity(gpu, small, [1024]), 4096)
        with self.assertRaises(ValueError):
            context.validate_capacity(gpu, small, [4096])

    def test_full_gpu_controls_separate_layers_context_and_cache_placement(self):
        """A placement comparison cannot hide a second inference change."""
        expected = deepcopy(profile("gpu2-4k-off")["args"])
        expected[expected.index("--gpu-layers") + 1] = "33"
        self.assertEqual(profile("gpu33-4k-cpukv-off")["args"], expected)
        expected[expected.index("--ctx-size") + 1] = "16384"
        self.assertEqual(profile("gpu33-16k-cpukv-off")["args"], expected)
        expected[expected.index("--no-kv-offload")] = "--kv-offload"
        self.assertEqual(profile("gpu33-16k-gpukv-off")["args"], expected)

    def test_full_gpu_source_spans_and_both_cache_backends_are_explicit(self):
        """Keep input/output duplication and recurrent state out of fit claims."""
        for name, gpu_kv, attention in (
            ("gpu33-4k-cpukv-off", False, 134217728),
            ("gpu33-16k-cpukv-off", False, 536870912),
            ("gpu33-16k-gpukv-off", True, 536870912),
        ):
            with self.subTest(name=name):
                result = control.validate_metadata(header(), profile(name))
                self.assertEqual(result["contract_version"], 3)
                self.assertEqual(result["source_expected_gpu_stored_tensor_span_bytes"],
                                 3514988544)
                self.assertEqual(result["source_expected_cpu_stored_tensor_span_bytes"],
                                 521472000)
                self.assertEqual(result["source_expected_attention_kv_backend"],
                                 "CUDA0" if gpu_kv else "CPU")
                self.assertEqual(result["source_expected_recurrent_backend"],
                                 "CUDA0" if gpu_kv else "CPU")
                self.assertEqual(result["source_expected_gpu_attention_kv_capacity_bytes"],
                                 attention if gpu_kv else 0)
                self.assertEqual(result["source_expected_gpu_recurrent_capacity_bytes"],
                                 52690944 if gpu_kv else 0)
                self.assertFalse(result["placement_predictions_are_native_measurements"])
                self.assertFalse(result["requested_op_offload"])
                self.assertIs(context.graph_contract(profile(name)), control)


if __name__ == "__main__":
    unittest.main()
