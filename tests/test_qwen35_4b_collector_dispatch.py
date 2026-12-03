"""Prepared exact-model dispatch regressions; never start an engine."""
from __future__ import annotations

import json
from pathlib import Path
import unittest

from scripts import dhir_graph_contract as dhir
from scripts import qwen35_4b_graph_contract as qwen4
from scripts import qwen35_graph_contract as qwen9
from scripts import run_coding_candidate as coding
from scripts import run_context_ladder_candidate as context


ROOT = Path(__file__).resolve().parents[1]


class Qwen35FourBDispatchTests(unittest.TestCase):
    """Adding4B must preserve old families and respect the real4K slot."""

    def test_only_exact_model_dispatches_to_its_independent_contract(
        self,
    ) -> None:
        """Similar aliases and different quants never inherit model support."""
        self.assertIs(context.graph_contract({"model": "qwen35-4b-q6"}), qwen4)
        for module in (dhir, qwen9):
            for model in module.MODELS:
                self.assertIs(context.graph_contract({"model": model}), module)
        for model in (None, True, [], "qwen35-4b", "qwen35-4b-q8"):
            with self.subTest(model=model), self.assertRaises(ValueError):
                context.graph_contract({"model": model})

    def test_native_metadata_cannot_expand_the_actual_slot(self) -> None:
        """A262K source architecture is not a262K configured/tested context."""
        profile = json.loads((ROOT / "profiles" /
            "qwen35-4b-q6-cpu0-cpukv4k-no-repack.json").read_text())
        props = {"default_generation_settings": {"n_ctx": 4096},
                 "total_slots": 1}
        self.assertEqual(context.validate_capacity(profile, props, [1024]), 4096)
        for targets in ([4096], [8192]):
            with self.subTest(targets=targets), self.assertRaises(ValueError):
                context.validate_capacity(profile, props, targets)
        with self.assertRaises(ValueError):
            context.validate_capacity(profile, props | {"total_slots": True},
                                      [1024])

    def test_coding_uses_actual4b_header_instead_of9b_scalar_acceptance(
        self,
    ) -> None:
        """Existing collectors share4B validation without changing questions."""
        profile = json.loads((ROOT / "profiles" /
            "qwen35-4b-q6-cpu0-cpukv4k-no-repack.json").read_text())
        metadata = json.loads((ROOT / "tests/fixtures" /
            "qwen35-4b-q6-header.json").read_text())
        self.assertEqual(coding.native_context(metadata, profile), 262144)


if __name__ == "__main__":
    unittest.main()
