"""Offline rejection checks against a bounded actual4B header source fixture.

No model weights, native process, network, generated code or inference is used.
These tests are prepared for the coordinator's offline validation window.
"""
from __future__ import annotations

from copy import deepcopy
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

from scripts import qwen35_4b_graph_contract as contract


ROOT = Path(__file__).resolve().parents[1]
HEADER = ROOT / "tests/fixtures/qwen35-4b-q6-header.json"
PROFILE = ROOT / "profiles/qwen35-4b-q6-cpu0-cpukv4k-no-repack.json"


def actual_header() -> dict:
    """Load the exact parsed source header, not a model tensor payload."""
    raw = HEADER.read_bytes()
    expected = (
        "0106d7cc0d78176b2b729b5a69b48c207896708e23a6c585f362f1016d2f4f53"
    )
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError("Actual source fixture changed without review")
    return json.loads(raw)


def profile_fixture() -> dict:
    """Use the proposed canonical CPU0/4K control without starting it."""
    return json.loads(PROFILE.read_text(encoding="utf-8-sig"))


class Qwen35FourBGraphTests(unittest.TestCase):
    """Stop9B shapes, untied output and unqualified controls borrowing4B pins."""

    def setUp(self) -> None:
        """Read independent actual source evidence before each mutation case."""
        self.metadata = actual_header()
        self.profile = profile_fixture()

    def test_actual426_tied_header_matches_only_initial_cpu4k(self) -> None:
        """The real4B header binds its own shapes, recipe and native context."""
        result = contract.validate_metadata(self.metadata, self.profile)
        self.assertEqual(result["native_context_tokens"], 262144)
        self.assertEqual(result["requested_context_tokens"], 4096)
        self.assertEqual(result["tensor_review"]["count"], 426)
        self.assertTrue(result["tensor_review"]["tied_embedding_output"])
        self.assertEqual(self.metadata["qwen35.embedding_length"], 2560)
        self.assertEqual(self.metadata["qwen35.feed_forward_length"], 9216)

    def test_9b_scalar_and_artifact_substitution_is_rejected(self) -> None:
        """A shared qwen35 family name does not permit a different checkpoint."""
        for key, value in (
            ("tensor_count", 427), ("qwen35.embedding_length", 4096),
            ("qwen35.feed_forward_length", 12288),
            ("general.file_type", 15),
        ):
            changed = deepcopy(self.metadata)
            changed[key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                contract.validate_metadata(changed, self.profile)
        for model in ("qwen35-9b-q4", "qwen35-4b-q8", "qwen35-4b-q6-copy"):
            with self.subTest(model=model), self.assertRaises(ValueError):
                contract.model_contract(model)

    def test_untied_output_extra_mtp_and_duplicate_names_are_rejected(
        self,
    ) -> None:
        """The source has no stored output matrix or block32MTP tensors."""
        for replacement in ("output.weight", "blk.32.attn_q.weight"):
            changed = deepcopy(self.metadata)
            changed["tensors"][0]["name"] = replacement
            with self.subTest(name=replacement), self.assertRaises(ValueError):
                contract.validate_metadata(changed, self.profile)
        changed = deepcopy(self.metadata)
        changed["tensors"][1] = deepcopy(changed["tensors"][0])
        with self.assertRaises(ValueError):
            contract.validate_metadata(changed, self.profile)

    def test_attention_gate_shape_and_higher_precision_ssm_recipe_are_bound(
        self,
    ) -> None:
        """Q projection includes a gate and Q6 files retain some Q8 tensors."""
        for name, field, value in (
            ("blk.3.attn_q.weight", "shape", [2560, 4096]),
            ("blk.0.ssm_out.weight", "type", 14),
            ("blk.0.ffn_down.weight", "shape", [2560, 9216]),
            ("token_embd.weight", "shape", [2560, 248319]),
        ):
            changed = deepcopy(self.metadata)
            tensor = next(t for t in changed["tensors"] if t["name"] == name)
            tensor[field] = value
            with self.subTest(name=name), self.assertRaises(ValueError):
                contract.validate_metadata(changed, self.profile)

    def test_boolean_shapes_and_missing_inventory_do_not_pass(self) -> None:
        """Python bool/int equality must not authorize malformed dimensions."""
        for value in (None, [], self.metadata["tensors"][:-1]):
            changed = deepcopy(self.metadata)
            changed["tensors"] = value
            with self.subTest(value_type=type(value)), \
                    self.assertRaises(ValueError):
                contract.validate_metadata(changed, self.profile)
        changed = deepcopy(self.metadata)
        changed["tensors"][0]["shape"] = [True]
        with self.assertRaises(ValueError):
            contract.validate_metadata(changed, self.profile)

    def test_extra_moe_or_recurrent_policy_and_token_ids_are_rejected(
        self,
    ) -> None:
        """Dense hybrid routing and observed stop/padding IDs stay exact."""
        for key, value in (
            ("qwen35.expert_count", 8),
            ("qwen35.full_attention_interval", 8),
            ("qwen35.ssm.group_count", True),
            ("tokenizer.ggml.eos_token_id", 248044),
            ("tokenizer.ggml.add_bos_token", False),
        ):
            changed = deepcopy(self.metadata)
            changed[key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                contract.validate_metadata(changed, self.profile)

    def test_publisher_or_modified_template_cannot_silently_replace_export(
        self,
    ) -> None:
        """The newer publisher template is a different source identity."""
        changed = deepcopy(self.metadata)
        changed["tokenizer.chat_template"] += " "
        with self.assertRaises(ValueError):
            contract.validate_metadata(changed, self.profile)
        for kwargs in ({}, {"enable_thinking": True}, {"enable_thinking": 0}):
            changed_profile = deepcopy(self.profile)
            changed_profile["template_kwargs"] = kwargs
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                contract.profile_context(changed_profile)

    def test_future_gpu16k_thinking_and_kv_arms_require_review(self) -> None:
        """Prepared future experiments do not expand initial graph acceptance."""
        for flag, value in (
            ("--ctx-size", "16384"), ("--gpu-layers", "2"),
            ("--reasoning", "on"), ("--cache-type-k", "q8_0"),
            ("--batch-size", "64"),
        ):
            changed = deepcopy(self.profile)
            changed["args"][changed["args"].index(flag) + 1] = value
            with self.subTest(flag=flag), self.assertRaises(ValueError):
                contract.profile_context(changed)

    def test_control_aliases_duplicate_flags_and_overrides_are_rejected(
        self,
    ) -> None:
        """Equivalent CLI spellings cannot bypass the explicit first arm."""
        for extra in (
            ["-ngl", "0"], ["--gpu-layers=0"], ["--ctx-size", "4096"],
            ["--cache-type-k=q8_0"], ["-ctv", "q8_0"],
            ["--rope-scale", "2"], ["--override-tensor", "x=CUDA0"],
            ["--chat-template-file", "other.jinja"], ["--repack"],
        ):
            changed = deepcopy(self.profile)
            changed["args"] += extra
            with self.subTest(extra=extra), self.assertRaises(ValueError):
                contract.profile_context(changed)

    def test_runtime_and_inherited_values_cannot_change_placement(self) -> None:
        """Inheritance is rejected without displaying its potentially private value."""
        changed = deepcopy(self.profile)
        changed["runtime_variant"]["llama_sha256"] = "0" * 64
        with self.assertRaises(ValueError):
            contract.profile_context(changed)
        for key in ("llama_arg_n_gpu_layers", "LLAMA_ARG_REPACK"):
            with self.subTest(key=key), self.assertRaises(ValueError) as error:
                contract.validate_environment({key: "private-fixture-value"})
            self.assertNotIn("private-fixture-value", str(error.exception))

    def test_actual_file_size_and_full_sha_delegation_are_explicit(
        self,
    ) -> None:
        """Bounded metadata success cannot masquerade as complete weight hashing."""
        spec = contract.model_contract("qwen35-4b-q6")
        spec["architecture"] = contract.CATALOG_ARCHITECTURE
        model = Mock()
        model.stat.return_value = SimpleNamespace(st_size=3525956768)
        with patch.dict("os.environ", {}, clear=True), patch.object(
            contract.gguf_metadata, "inspect", return_value=self.metadata
        ):
            result = contract.inspect_profile_model(model, self.profile, spec)
        self.assertFalse(result["full_model_sha256_checked_here"])
        model.stat.return_value = SimpleNamespace(st_size=16777216)
        with patch.dict("os.environ", {}, clear=True), \
                self.assertRaises(ValueError):
            contract.inspect_profile_model(model, self.profile, spec)


if __name__ == "__main__":
    unittest.main()
