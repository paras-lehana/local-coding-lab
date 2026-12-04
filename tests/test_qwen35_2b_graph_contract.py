"""Prepared offline tests: actual own final metadata, no native/model read."""
from __future__ import annotations

from copy import deepcopy
import importlib.util
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts import qwen35_2b_graph_contract as contract
HEADER = ROOT / "catalog/qwen35-2b-headers/qwen35-2b-q6.json"


class OwnTwoBGraphTests(unittest.TestCase):
    """The positive is root's real320-tensor header, not a transformed sibling."""

    @classmethod
    def setUpClass(cls):
        cls.metadata = json.loads(HEADER.read_text(encoding="utf-8-sig"))

    def setUp(self):
        self.profile = json.loads((ROOT / "profiles" / (contract.PROFILE + ".json")).read_text())
        self.actual = deepcopy(self.metadata)

    def test_actual_own_header_profile_and_catalog_match(self):
        self.assertTrue(contract._same(self.profile, contract.expected_profile()))
        result = contract.validate_metadata(self.actual, self.profile)
        self.assertEqual(result["native_context_tokens"], 262144)
        self.assertEqual(result["requested_context_tokens"], 16384)
        self.assertEqual(result["tensor_review"]["count"], 320)
        catalog = json.loads((ROOT / "catalog/models.json").read_text())
        self.assertEqual(catalog["models"][contract.MODEL_ID]["architecture"], contract.CATALOG_ARCHITECTURE)
        self.assertEqual(contract.HEADER_JSON_SHA256, __import__("hashlib").sha256(HEADER.read_bytes()).hexdigest())

    def test_actual_all320_types_offsets_spans_and_no_extra_tensors(self):
        expected = contract.expected_tensor_inventory()
        self.assertEqual(len(expected), 320)
        counts = {kind: sum(row["type"] == kind for row in expected.values())
                  for kind in (0, 8, 14)}
        self.assertEqual(counts, {0: 133, 8: 54, 14: 133})
        result = contract.validate_tensors(self.actual)
        self.assertEqual(result["stored_tensor_span_bytes"], 1563999488)
        self.assertEqual(result["cpu_input_embedding_span_bytes"], 417177600)
        self.assertEqual(result["gpu_tied_output_duplicate_span_bytes"], 417177600)
        self.assertEqual(result["combined_cpu_embedding_and_gpu_tensor_spans_bytes"],
                         1563999488 + 417177600)
        self.assertFalse(result["runtime_allocations_or_unique_physical_bytes"])

    def test_native_template_suffix_is_only_closed_off(self):
        suffix = "<|im_start|>assistant\n<think>\n\n</think>\n\n"
        result = contract.validate_native_probe(self.profile, {"prompt": "prefix" + suffix})
        self.assertIs(result["enable_thinking"], False)
        self.assertIsNone(result["effort_level"])
        for value in ("<|im_start|>assistant\n<think>\n", suffix + "tail", None):
            with self.subTest(value=value), self.assertRaises(ValueError):
                contract.validate_native_probe(self.profile, {"prompt": value})

    def test_unfilled_or_invalid_root_review_pins_fail_closed(self):
        for field in ("HEADER_JSON_SHA256", "TEMPLATE_SHA256"):
            for value in (None, "", "x" * 64, True):
                with self.subTest(field=field, value=value), patch.object(contract, field, value):
                    with self.assertRaises(ValueError):
                        contract.validate_metadata(self.actual, self.profile)

    def test_graph_scalar_types_and_sibling_dimensions_rejected(self):
        changes = {"qwen35.block_count": True, "qwen35.embedding_length": 2560,
                   "qwen35.ssm.time_step_rank": 32,
                   "qwen35.ssm.inner_size": 4096,
                   "qwen35.attention.head_count": 8.0,
                   "qwen35.rope.dimension_sections": [11, 11, 10]}
        for key, value in changes.items():
            with self.subTest(key=key), self.assertRaises(ValueError):
                contract.validate_metadata(self.actual | {key: value}, self.profile)
        with self.assertRaises(ValueError):
            contract.validate_metadata(self.actual | {"qwen35.new_unreviewed": 1}, self.profile)

    def test_wrong_template_and_foreign_tokenizer_rejected(self):
        for key, value in (("tokenizer.chat_template", self.actual["tokenizer.chat_template"] + " "),
                           ("tokenizer.ggml.eos_token_id", 248044),
                           ("tokenizer.ggml.padding_token_id", True),
                           ("tokenizer.ggml.add_bos_token", False)):
            with self.subTest(key=key), self.assertRaises(ValueError):
                contract.validate_metadata(self.actual | {key: value}, self.profile)

    def test_recurrent_gatedq_quant_type_and_storage_mutations_rejected(self):
        changes = (("blk.0.attn_qkv.weight", "shape", [2048, 8192]),
                   ("blk.0.ssm_alpha.weight", "shape", [2048, 32]),
                   ("blk.3.attn_q.weight", "shape", [2048, 2048]),
                   ("blk.0.ssm_out.weight", "type", 14),
                   ("token_embd.weight", "storage_span_bytes", 521472000),
                   ("blk.23.ffn_up.weight", "offset", 0))
        for name, key, value in changes:
            metadata = deepcopy(self.actual)
            row = next(row for row in metadata["tensors"] if row["name"] == name)
            row[key] = value
            with self.subTest(name=name, key=key), self.assertRaises(ValueError):
                contract.validate_tensors(metadata)

    def test_missing_duplicate_reordered_and_surplus_mtp_rejected(self):
        for kind in ("missing", "duplicate", "reorder", "mtp"):
            metadata = deepcopy(self.actual)
            if kind == "missing":
                metadata["tensors"].pop()
            elif kind == "duplicate":
                metadata["tensors"][2] = deepcopy(metadata["tensors"][1])
            elif kind == "reorder":
                metadata["tensors"][2:4] = metadata["tensors"][2:4][::-1]
            else:
                metadata["tensors"].append({"name": "blk.24.nextn.eh_proj.weight"})
            with self.subTest(kind=kind), self.assertRaises(ValueError):
                contract.validate_tensors(metadata)

    def test_extra_profile_fields_wrong_types_modes_and_gates_rejected(self):
        changes = (("model", "qwen35-0.8b-q6"), ("model", "qwen35-2b-q8"),
                   (contract.CONTROL_KEY, None), ("load_min_commit_available_gib", 5.5),
                   ("working_set_limit_gib", 4.0), ("template_kwargs", {"enable_thinking": 0}),
                   ("qwen35_4b_control", "gpu33-16k-cpukv-off"))
        for key, value in changes:
            with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                contract.profile_context(self.profile | {key: value})

    def test_placement_cache_context_flags_and_duplicate_aliases_rejected(self):
        for flag, value in (("--gpu-layers", "24"), ("--ctx-size", "65536"),
                            ("--cache-type-k", "f16"), ("--cache-type-v", "q4_0"),
                            ("--reasoning", "on"), ("--ctx-checkpoints", "2")):
            profile = deepcopy(self.profile)
            profile["args"][profile["args"].index(flag) + 1] = value
            with self.subTest(flag=flag), self.assertRaises(ValueError):
                contract.profile_context(profile)
        for additions in (["--gpu-layers", "25"], ["-ngl", "25"],
                          ["--override-tensor", ".*=CUDA0"], ["--reasoning-effort", "high"]):
            with self.subTest(additions=additions), self.assertRaises(ValueError):
                contract.profile_context(self.profile | {"args": self.profile["args"] + additions})

    def test_inherited_control_values_not_logged_or_permitted(self):
        self.assertEqual(contract.validate_environment({"PATH": "ordinary"})["status"],
                         "no-inherited-cli-or-allocation-overrides")
        for name in ("LLAMA_ARG_CTX_SIZE", "llama_arg_any_future_flag",
                     "GGML_CUDA_REGISTER_HOST", "GGML_CUDA_ENABLE_UNIFIED_MEMORY",
                     "CUDA_VISIBLE_DEVICES"):
            with self.subTest(name=name), self.assertRaises(ValueError) as raised:
                contract.validate_environment({name: "secret-value"})
            self.assertNotIn("secret-value", str(raised.exception))

    def test_only_exact_model_identity_is_supported(self):
        self.assertEqual(contract.model_contract("qwen35-2b-q6")["bytes"], 1574961408)
        self.assertEqual(contract.model_contract("qwen35-2b-q8")["bytes"], 2012012800)
        self.assertEqual(contract.model_contract("qwen35-2b-q8")["reviewed_header_json_sha256"], contract.Q8_HEADER_JSON_SHA256)
        for name in (None, True, [], "qwen35-2b", "qwen35-2b-q8-on", "qwen35-4b-q6"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                contract.model_contract(name)

    def test_own_file_inspection_requires_catalog_size_and_environment(self):
        spec = deepcopy(contract.MODELS[contract.MODEL_ID])
        spec["architecture"] = contract.CATALOG_ARCHITECTURE
        fake_path = Mock()
        fake_path.stat.return_value.st_size = 1574961408
        with patch.object(contract.gguf_metadata, "inspect", return_value=self.actual), \
                patch.dict(contract.os.environ, {}, clear=True):
            result = contract.inspect_profile_model(fake_path, self.profile, spec)
            self.assertFalse(result["full_model_sha256_checked_here"])
            with self.assertRaises(ValueError):
                contract.inspect_profile_model(fake_path, self.profile, spec | {"sha256": "0" * 64})
            fake_path.stat.return_value.st_size = 1
            with self.assertRaises(ValueError):
                contract.inspect_profile_model(fake_path, self.profile, spec)

    def test_shared_working_set_and_admission_guards_compatible(self):
        import lab
        snapshot = {"platform": "win32", "ram_free_gib": 9.5,
                    "commit_available_gib": 8.5, "vram_free_mib": 6784,
                    "gpu_c": 40}
        lab.check_stop_floors(self.profile)
        lab.check_memory(snapshot, self.profile, loading=True)
        self.assertEqual(lab.working_set_cap(self.profile, snapshot), 4.0)
        for key, value in (("ram_free_gib", 7.49), ("commit_available_gib", 5.99),
                           ("vram_free_mib", 4095), ("gpu_c", 84)):
            with self.subTest(key=key), self.assertRaises(ValueError):
                lab.check_memory(snapshot | {key: value}, self.profile, loading=True)


if __name__ == "__main__":
    unittest.main()
