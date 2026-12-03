"""Offline contract failures only: no weights, engines or network calls."""
from __future__ import annotations

import hashlib
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

from scripts import qwen35_graph_contract as contract

SYNTHETIC_TEMPLATE = "fixture only: {{ messages }} {{ enable_thinking }}"


def profile_fixture(model: str = "qwen35-9b-q4") -> dict:
    """Provide explicit first-arm controls without a launch command."""
    return {"model": model,
            "runtime_variant": dict(contract.RUNTIME_VARIANT),
            "template_kwargs": {"enable_thinking": False},
            "args": ["--ctx-size", "4096", "--no-context-shift", "--jinja",
                     "--reasoning", "off"]}


def metadata_fixture(quant: str = "q4") -> dict:
    """Use independently written dimensions; synthetic template is test-only."""
    dimensions = {
        "block_count": 32, "context_length": 262144,
        "embedding_length": 4096, "feed_forward_length": 12288,
        "attention.head_count": 16, "attention.head_count_kv": 4,
        "attention.key_length": 256, "attention.value_length": 256,
        "ssm.conv_kernel": 4, "ssm.state_size": 128, "ssm.group_count": 16,
        "ssm.time_step_rank": 32, "ssm.inner_size": 4096,
        "full_attention_interval": 4, "rope.dimension_count": 64,
        "rope.freq_base": 10000000.0,
        "attention.layer_norm_rms_epsilon": 9.999999974752427e-07,
        "rope.dimension_sections": [11, 11, 10, 0],
    }
    return {"general.architecture": "qwen35", "tensor_count": 427,
            "general.file_type": 15 if quant == "q4" else 17,
            **{"qwen35." + key: value for key, value in dimensions.items()},
            "tokenizer.ggml.model": "gpt2", "tokenizer.ggml.pre": "qwen35",
            "tokenizer.ggml.eos_token_id": 248046,
            "tokenizer.ggml.padding_token_id": 248055,
            "tokenizer.chat_template": SYNTHETIC_TEMPLATE}


class Qwen35GraphContractTests(unittest.TestCase):
    """Synthetic checks cover admission semantics, not native model support."""

    def setUp(self) -> None:
        """Substitute only the synthetic template's expected fingerprint."""
        self.template_pin = patch.object(contract, "TEMPLATE_SHA256",
            hashlib.sha256(SYNTHETIC_TEMPLATE.encode()).hexdigest())
        self.template_pin.start()
        self.addCleanup(self.template_pin.stop)

    def test_exact_quant_context_pairs_keep_distinct_artifacts(self) -> None:
        """Both reviewed headers may be checked without claiming a load."""
        for quant in ("q4", "q5"):
            for context in (4096, 16384):
                profile = profile_fixture("qwen35-9b-" + quant)
                profile["args"][1] = str(context)
                result = contract.validate_metadata(metadata_fixture(quant),
                                                    profile)
                self.assertEqual(result["native_context_tokens"], 262144)
                self.assertEqual(result["requested_context_tokens"], context)
                self.assertFalse(result["requested_template_kwargs"][
                    "enable_thinking"])

    def test_wrong_graph_quant_and_unknown_alias_fail(self) -> None:
        """Dhir, MoE and larger Qwen names cannot borrow this contract."""
        for model in ("dhir-5b-q4", "qwen35-9b-q4-copy", "qwen35-27b-q4"):
            with self.subTest(model=model), self.assertRaises(ValueError):
                contract.validate_metadata(metadata_fixture(),
                                           profile_fixture(model))
        for change in ({"general.architecture": "dhirmoe"},
                       {"general.architecture": "qwen35moe"},
                       {"general.file_type": 17}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                contract.validate_metadata(metadata_fixture() | change,
                                           profile_fixture())

    def test_scalar_types_missing_values_and_hybrid_policy_fail(self) -> None:
        """Bool/int equivalence and omitted SSM dimensions cannot pass."""
        for key in ("tensor_count", "qwen35.ssm.group_count",
                    "qwen35.attention.key_length", "qwen35.context_length"):
            for value in (None, True, "32", 32.0):
                with self.subTest(key=key, value=value), \
                        self.assertRaises(ValueError):
                    contract.validate_metadata(metadata_fixture() | {key: value},
                                               profile_fixture())
        for change in ({"qwen35.expert_count": 16},
                       {"qwen35.full_attention_interval": 8},
                       {"qwen35.rope.dimension_sections": [11, 11, 10, False]}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                contract.validate_metadata(metadata_fixture() | change,
                                           profile_fixture())

    def test_tokenizer_ids_absence_and_exact_template_are_checked(self) -> None:
        """An inferred BOS policy or newer upstream template needs review."""
        for change in ({"tokenizer.ggml.eos_token_id": 248044},
                       {"tokenizer.ggml.padding_token_id": True},
                       {"tokenizer.ggml.add_bos_token": False},
                       {"tokenizer.ggml.bos_token_id": 2},
                       {"tokenizer.chat_template": SYNTHETIC_TEMPLATE + " "}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                contract.validate_metadata(metadata_fixture() | change,
                                           profile_fixture())

    def test_only_explicit_nonthinking_controls_are_currently_accepted(self):
        """No high/xhigh claim or bool/int coercion enters the first arm."""
        for kwargs in ({}, {"enable_thinking": True}, {"enable_thinking": 0},
                       {"enable_thinking": False, "reasoning_effort": "high"}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                contract.profile_context(profile_fixture() | {
                    "template_kwargs": kwargs})
        changed = profile_fixture()
        changed["args"][-1] = "on"
        with self.assertRaises(ValueError):
            contract.profile_context(changed)

    def test_context_template_aliases_and_overrides_are_rejected(self):
        """Argument order cannot smuggle native-context or template changes."""
        additions = (["-c", "65536"], ["--ctx-size=4096"],
            ["--context-shift"], ["--no-context-shift=false"],
            ["--rope-scale", "2"], ["--yarn-orig-ctx", "4096"],
            ["--chat-template-file", "other.jinja"],
            ["--chat-template-kwargs={}"], ["-rea", "on"],
            ["--no-jinja"], ["--reasoning-budget", "50"])
        for extra in additions:
            for prepended in (False, True):
                profile = profile_fixture()
                profile["args"] = (extra + profile["args"] if prepended
                                   else profile["args"] + extra)
                with self.subTest(extra=extra), self.assertRaises(ValueError):
                    contract.profile_context(profile)
        for value in ("262144", "65536", "0", "4096.0"):
            profile = profile_fixture()
            profile["args"][1] = value
            with self.subTest(value=value), self.assertRaises(ValueError):
                contract.profile_context(profile)

    def test_inherited_values_are_neither_accepted_nor_logged(self):
        """Case-insensitive native controls fail without exposing contents."""
        for key in ("llama_arg_ctx_size", "LLAMA_ARG_CHAT_TEMPLATE_KWARGS",
                    "LLAMA_ARG_REASONING", "LLAMA_ARG_YARN_ORIG_CTX"):
            env = {key: "private-test-value", "PATH": "fixture"}
            with self.subTest(key=key), self.assertRaises(ValueError) as error:
                contract.validate_environment(env)
            self.assertNotIn("private-test-value", str(error.exception))
            self.assertEqual(env[key], "private-test-value")

    def test_runtime_pin_cannot_switch_to_dhir_cuda_or_stock(self):
        """Family graph support does not authorize an unreviewed DLL closure."""
        for change in ({"id": "dhir-cuda"}, {"llama_sha256": "0" * 64}):
            profile = profile_fixture()
            profile["runtime_variant"].update(change)
            with self.subTest(change=change), self.assertRaises(ValueError):
                contract.profile_context(profile)

    def test_header_size_and_catalog_bind_before_inspection(self):
        """Mock paths avoid a multi-gigabyte file and never imply full SHA."""
        profile = profile_fixture()
        spec = contract.model_contract(profile["model"]) | {
            "architecture": contract.CATALOG_ARCHITECTURE}
        path = Mock(spec=Path)
        path.stat.return_value = SimpleNamespace(st_size=spec["bytes"])
        with patch.object(contract.gguf_metadata, "inspect",
                          return_value=metadata_fixture()) as inspect, \
                patch.dict(contract.os.environ, {}, clear=True):
            result = contract.inspect_profile_model(path, profile, spec)
            self.assertFalse(result["full_model_sha256_checked_here"])
            inspect.assert_called_once_with(path, total_bytes=spec["bytes"],
                                            include_tokenizer_scalars=True)
            for change in ({"sha256": "0" * 64}, {"bytes": True},
                           {"architecture": "qwen35moe"}):
                with self.subTest(change=change), self.assertRaises(ValueError):
                    contract.inspect_profile_model(path, profile, spec | change)
            path.stat.return_value = SimpleNamespace(st_size=spec["bytes"] - 1)
            with self.assertRaises(ValueError):
                contract.inspect_profile_model(path, profile, spec)


if __name__ == "__main__":
    unittest.main(verbosity=2)
