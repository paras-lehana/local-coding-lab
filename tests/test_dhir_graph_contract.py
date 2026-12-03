"""Check pinned graph identity without reading weights or starting inference."""
from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

from scripts import dhir_graph_contract as contract


def metadata_fixture(moe: bool = False, quant: str = "q4") -> dict:
    """Provide independent publisher-shaped metadata, never model weights."""
    architecture = "dhirmoe" if moe else "dhir"
    result = {
        "general.architecture": architecture,
        "general.file_type": 15 if quant == "q4" else 7,
        architecture + ".context_length": 16384,
        architecture + ".block_count": 28,
        architecture + ".embedding_length": 2560 if moe else 2048,
        architecture + ".attention.head_count": 20 if moe else 16,
        architecture + ".attention.head_count_kv": 5 if moe else 8,
        architecture + ".attention.key_length": 128,
        architecture + ".attention.value_length": 128,
        "tokenizer.chat_template": (
            "<|assistant|><|nothink|>{{ content }}<|end_of_turn|>"),
    }
    if moe:
        result.update({"dhirmoe.expert_count": 12,
                       "dhirmoe.expert_used_count": 2})
    else:
        result["dhir.feed_forward_length"] = 8192
    return result


def profile_fixture(model: str = "dhir-2b-q4") -> dict:
    """Keep the request contract small and explicit for metadata tests."""
    return {"model": model,
            "args": ["--ctx-size", "4096", "--no-context-shift"]}


class DhirGraphContractTests(unittest.TestCase):
    """Separate expected source pins, observed headers and live qualification."""

    def test_exact_dense_and_moe_quant_pairs_are_supported_as_metadata(self):
        """Four named artifacts match their own graph, with no load claim."""
        for size, moe in (("2b", False), ("5b", True)):
            for quant in ("q4", "q8"):
                with self.subTest(size=size, quant=quant):
                    model_id = f"dhir-{size}-{quant}"
                    result = contract.validate_metadata(
                        metadata_fixture(moe, quant), profile_fixture(model_id))
                    self.assertEqual(result["model_catalog_id"], model_id)
                    self.assertEqual(result["status"], "header-contract-matched")
                    self.assertEqual(result["native_context_tokens"], 16384)
                    self.assertEqual(result["requested_context_tokens"], 4096)
                    self.assertEqual(len(result["metadata_snapshot_sha256"]), 64)

    def test_crossed_graph_quant_and_unknown_family_are_rejected(self):
        """A convenient alias cannot substitute another artifact or graph."""
        for metadata, profile in (
            (metadata_fixture(), profile_fixture("dhir-5b-q4")),
            (metadata_fixture(True), profile_fixture("dhir-2b-q4")),
            (metadata_fixture(True), profile_fixture("dhir-5b-q8")),
            (metadata_fixture(), profile_fixture("dhir-2b-q4-unreviewed")),
        ):
            with self.subTest(profile=profile), self.assertRaises(ValueError):
                contract.validate_metadata(metadata, profile)

    def test_missing_wrong_and_boolean_graph_scalars_fail_closed(self):
        """Native context, widths and routing must be exact integer values."""
        base = metadata_fixture(True)
        scalar_keys = [key for key in base if key.startswith("dhirmoe.")]
        scalar_keys += ["general.file_type"]
        for key in scalar_keys:
            for bad in (None, True, False, 1, "28", 28.0):
                if type(bad) is int and bad == base[key]:
                    continue
                with self.subTest(key=key, bad=bad), self.assertRaises(ValueError):
                    contract.validate_metadata(base | {key: bad},
                                               profile_fixture("dhir-5b-q4"))
            if not key.endswith(("key_length", "value_length")):
                changed = dict(base)
                del changed[key]
                with self.subTest(missing=key), self.assertRaises(ValueError):
                    contract.validate_metadata(changed,
                                               profile_fixture("dhir-5b-q4"))

    def test_absent_head_width_is_derived_but_wrong_present_width_is_not(self):
        """Match the pinned loader default without fabricating observed keys."""
        metadata = metadata_fixture(True)
        del metadata["dhirmoe.attention.key_length"]
        result = contract.validate_metadata(metadata, profile_fixture("dhir-5b-q4"))
        self.assertNotIn("dhirmoe.attention.key_length", result["checked_scalars"])
        self.assertEqual(result["derived_head_dimensions"][
            "dhirmoe.attention.key_length"]["value"], 128)
        with self.assertRaises(ValueError):
            contract.validate_metadata(metadata | {
                "dhirmoe.attention.key_length": 64}, profile_fixture("dhir-5b-q4"))

    def test_dense_expert_declarations_cannot_impersonate_the_dense_graph(self):
        """Optional zero counts are allowed; nonzero/bool counts are not."""
        metadata = metadata_fixture() | {"dhir.expert_count": 0}
        contract.validate_metadata(metadata, profile_fixture())
        for value in (False, 12, "0"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                contract.validate_metadata(metadata | {
                    "dhir.expert_count": value}, profile_fixture())

    def test_ambiguous_or_scaled_profile_cannot_pass_native_validation(self):
        """Duplicate contexts and unsupported model/context IDs fail closed."""
        for flags in (
            ["--ctx-size", "32768", "--no-context-shift"],
            ["--ctx-size", "4096", "--ctx-size", "16384", "--no-context-shift"],
            ["--ctx-size", "4096"],
            ["--ctx-size", "4096", "--no-context-shift", "--rope-scale", "2"],
            ["--no-context-shift", "--ctx-size"],
        ):
            with self.subTest(flags=flags), self.assertRaises(ValueError):
                contract.profile_context(profile_fixture() | {"args": flags})

    def test_native_option_order_cannot_override_the_declared_context(self):
        """Native aliases/equal forms must fail before any allocation occurs."""
        base = profile_fixture()
        for extra in (["-c", "131072"], ["-c=131072"],
                      ["--ctx-size=131072"], ["--context-shift"],
                      ["--context-shift=true"],
                      ["--no-context-shift=false"],
                      ["--kv-unified-per-slot", "131072"],
                      ["--yarn-orig-ctx", "131072"], ["-gan", "4"]):
            for flags in (base["args"] + extra, extra + base["args"]):
                with self.subTest(flags=flags), self.assertRaises(ValueError):
                    contract.profile_context(base | {"args": flags})

    def test_platform_environment_overrides_are_rejected_without_mutation(self):
        """Case-insensitive inherited overrides never leak their values."""
        for name in ("LLAMA_ARG_CTX_SIZE", "llama_arg_context_shift",
                     "LLAMA_ARG_KV_UNIFIED_PER_SLOT", "LLAMA_ARG_ROPE_SCALE",
                     "LLAMA_ARG_YARN_ORIG_CTX"):
            environment = {name: "do-not-log-value", "PATH": "fixture"}
            with self.subTest(name=name), self.assertRaises(ValueError) as error:
                contract.validate_environment(environment)
            self.assertNotIn("do-not-log-value", str(error.exception))
            self.assertEqual(environment[name], "do-not-log-value")
        result = contract.validate_environment({"PATH": "fixture"})
        self.assertFalse(result["environment_values_recorded"])

    def test_template_observation_and_snapshot_change_are_preserved(self):
        """Native markers are required and new evidence gets a new digest."""
        metadata = metadata_fixture()
        original = contract.validate_metadata(metadata, profile_fixture())
        changed = contract.validate_metadata(metadata | {
            "tokenizer.chat_template": metadata["tokenizer.chat_template"] + " "},
            profile_fixture())
        self.assertNotEqual(original["chat_template_sha256"],
                            changed["chat_template_sha256"])
        self.assertNotEqual(original["metadata_snapshot_sha256"],
                            changed["metadata_snapshot_sha256"])
        with self.assertRaises(ValueError):
            contract.validate_metadata(metadata | {"tokenizer.chat_template": ""},
                                       profile_fixture())

    def test_header_inspection_binds_pins_size_and_new_scalar_reader_mode(self):
        """No multi-gigabyte fake file or full-hash claim is needed in tests."""
        profile = profile_fixture("dhir-5b-q4")
        spec = contract.model_contract(profile["model"])
        spec["required_runtime"] = "zenteiq-research/llama.cpp " + contract.SOURCE_COMMIT
        path = Mock(spec=Path)
        path.stat.return_value = SimpleNamespace(st_size=spec["bytes"])
        metadata = metadata_fixture(True) | {
            "tokenizer.ggml.add_bos_token": True,
            "tokenizer.ggml.bos_token_id": 1}
        with patch.object(contract.gguf_metadata, "inspect",
                          return_value=metadata) as inspect, \
                patch.dict(contract.os.environ, {}, clear=True):
            result = contract.inspect_profile_model(path, profile, spec)
        inspect.assert_called_once_with(
            path, total_bytes=spec["bytes"], include_tokenizer_scalars=True)
        self.assertFalse(result["full_model_sha256_checked_here"])
        self.assertEqual(result["expected_artifact"]["sha256"], spec["sha256"])
        self.assertTrue(result["tokenizer_scalar_observations"][
            "tokenizer.ggml.add_bos_token"])

    def test_wrong_catalog_or_actual_size_stops_before_header_inspection(self):
        """A catalog edit cannot silently retarget a reviewed candidate ID."""
        profile = profile_fixture("dhir-5b-q4")
        spec = contract.model_contract(profile["model"])
        spec["required_runtime"] = "zenteiq-research/llama.cpp " + contract.SOURCE_COMMIT
        path = Mock(spec=Path)
        path.stat.return_value = SimpleNamespace(st_size=spec["bytes"])
        changes = ({"sha256": "0" * 64}, {"revision": "0" * 40},
                   {"architecture": "dhir"}, {"bytes": True},
                   {"required_runtime": "unrelated build"})
        with patch.object(contract.gguf_metadata, "inspect") as inspect, \
                patch.dict(contract.os.environ, {}, clear=True):
            for changed in changes:
                with self.subTest(changed=changed), self.assertRaises(ValueError):
                    contract.inspect_profile_model(path, profile, spec | changed)
            path.stat.return_value = SimpleNamespace(st_size=spec["bytes"] - 1)
            with self.assertRaises(ValueError):
                contract.inspect_profile_model(path, profile, spec)
        inspect.assert_not_called()


if __name__ == "__main__":
    unittest.main()
