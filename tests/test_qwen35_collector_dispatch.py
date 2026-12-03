"""Prepared offline tests; copy to tests only with reviewed collector patch.

Not executed during Dhir inference. No engine or model fixture is started.
"""
from __future__ import annotations

import unittest
from unittest.mock import patch

from scripts import run_context_ladder_candidate as context
from scripts import run_coding_candidate as coding
from scripts import dhir_graph_contract as dhir
from scripts import qwen35_graph_contract as qwen


def profile_fixture() -> dict:
    """Exact Qwen model controls plus existing required telemetry switches."""
    return {"model": "qwen35-9b-q4",
            "runtime_variant": dict(qwen.RUNTIME_VARIANT),
            "template_kwargs": {"enable_thinking": False},
            "args": ["--ctx-size", "4096", "--no-context-shift", "--jinja",
                     "--reasoning", "off", "--metrics", "--verbosity", "4"]}


class QwenCollectorDispatchTests(unittest.TestCase):
    """Family identity is explicit and independent of serving labels."""

    def test_exact_models_dispatch_to_their_own_contract(self) -> None:
        """Preserve all Dhir paths while introducing two exact Qwen IDs."""
        for model in dhir.MODELS:
            self.assertIs(context.graph_contract({"model": model}), dhir)
        for model in qwen.MODELS:
            self.assertIs(context.graph_contract({"model": model}), qwen)

    def test_unknown_model_alias_or_nonstring_is_not_support(self) -> None:
        """Similar names and malformed IDs must fail before any launch."""
        for model in (None, [], True, "qwen35-9b", "qwen35-27b-q4",
                      "dhir-5b-q4-copy"):
            with self.subTest(model=model), self.assertRaises(ValueError):
                context.graph_contract({"model": model})

    def test_coding_uses_selected_qwen_graph_not_dhir(self) -> None:
        """Dispatch is observable without supplying a fake model header."""
        profile = profile_fixture()
        with patch.object(qwen, "validate_metadata", return_value={
                "native_context_tokens": 262144}) as qwen_check, \
                patch.object(dhir, "validate_metadata") as dhir_check:
            self.assertEqual(coding.native_context({"fixture": True}, profile),
                             262144)
            qwen_check.assert_called_once_with({"fixture": True}, profile)
            dhir_check.assert_not_called()

    def test_actual_slot_and_output_reserve_still_control_input(self) -> None:
        """Native262K metadata cannot inflate the requested4K slot."""
        profile = profile_fixture()
        props = {"default_generation_settings": {"n_ctx": 4096},
                 "total_slots": 1}
        self.assertEqual(context.validate_capacity(profile, props, [1024]), 4096)
        for targets in ([4096], [8192], [12288]):
            with self.subTest(targets=targets), self.assertRaises(ValueError):
                context.validate_capacity(profile, props, targets)
        with self.assertRaises(ValueError):
            context.validate_capacity(profile, props | {"total_slots": True},
                                      [1024])
        with self.assertRaises(ValueError):
            context.validate_capacity(profile, {
                "default_generation_settings": {"n_ctx": 262144},
                "total_slots": 1}, [1024])

    def test_native16k_contract_retains_existing_input_target_set(self) -> None:
        """Only predeclared1K/4K/8K/12K synthetic targets are available."""
        profile = profile_fixture()
        profile["args"][1] = "16384"
        props = {"default_generation_settings": {"n_ctx": 16384},
                 "total_slots": 1}
        self.assertEqual(context.validate_capacity(
            profile, props, [1024, 4096, 8192, 12288]), 16384)
        for targets in ([16384], [262144], [4096, 1024], [1024, 1024]):
            with self.subTest(targets=targets), self.assertRaises(ValueError):
                context.validate_capacity(profile, props, targets)

    def test_metadata_cannot_be_relabelled_as_another_graph(self) -> None:
        """Calling the selector never replaces strict family metadata checks."""
        with self.assertRaises(ValueError):
            coding.native_context({"general.architecture": "dhirmoe"},
                                  profile_fixture())
        with self.assertRaises(ValueError):
            coding.native_context({"general.architecture": "qwen35"}, {
                "model": "dhir-5b-q4", "args": ["--ctx-size", "4096",
                                                "--no-context-shift"]})


if __name__ == "__main__":
    unittest.main(verbosity=2)
