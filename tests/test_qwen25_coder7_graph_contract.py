"""Own Coder7 graph/header, admission and dispatch checks; no inference."""
from contextlib import ExitStack
import copy
import importlib.util
import json
from pathlib import Path
import sys
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
HERE = Path(__file__).parent
HEADER_RELATIVE = (
    "catalog/qwen25-coder-headers/qwen25-coder7-q4.json")
SOURCE = ROOT / "scripts/qwen25_coder7_graph_contract.py"
SPEC = importlib.util.spec_from_file_location("coder7_v2_draft", SOURCE)
graph = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(graph)


class ActualHeaderTests(unittest.TestCase):
    def setUp(self):
        self.stack = ExitStack()
        self.addCleanup(self.stack.close)
        self.stack.enter_context(mock.patch.object(graph, "ROOT", ROOT))
        self.stack.enter_context(mock.patch.object(graph, "HEADER",
                                                  HEADER_RELATIVE))
        self.header = graph.reviewed_header()
        self.profile = json.loads((ROOT / "profiles" / (graph.PROFILE + ".json")).read_text(
            encoding="utf-8-sig"))
        self.stack.enter_context(mock.patch.object(graph, "PROFILE_SHA256",
            graph.fingerprint(self.profile)))

    def validate(self):
        return graph.validate_metadata(self.header, self.profile)

    def independently_mutated_header(self):
        """Probe structural checks even if the snapshot check were satisfied."""
        return mock.patch.object(graph, "reviewed_header",
                                 return_value=copy.deepcopy(self.header))

    def test_actual_header_and_literal_profile_positive(self):
        self.assertEqual(self.profile, graph.profile_skeleton())
        result = self.validate()
        self.assertEqual(result["requested_gpu_layers"], 5)
        self.assertEqual(result["source_gpu_tensor_count"], 50)
        self.assertFalse(result["tensor_review"]["tied_embedding_output"])
        self.assertFalse(result["placement_predictions_are_native_measurements"])
        self.assertIsNone(result["physical_kv_occupancy_bytes"])

    def test_unset_whole_profile_pin_rejects_live_admission(self):
        with mock.patch.object(graph, "PROFILE_SHA256", None):
            with self.assertRaisesRegex(ValueError, "profile pin"):
                graph.profile_context(self.profile)

    def test_actual_context_mismatch_is_preserved_not_scaled(self):
        result = self.validate()
        self.assertEqual(result["native_context_tokens"], 131072)
        self.assertEqual(result["publisher_config_context_tokens"], 32768)
        self.assertEqual(result["requested_context_tokens"], 16384)
        self.assertTrue(result["context_metadata_mismatch"])
        self.assertFalse(result["context_beyond_requested_profile_qualified"])
        changed = copy.deepcopy(self.profile)
        changed["args"][changed["args"].index("--ctx-size") + 1] = "131072"
        with self.assertRaises(ValueError):
            graph.profile_context(changed)

    def test_actual_mixed_types_and_separate_output(self):
        counts = {kind: sum(row["type"] == kind
            for row in self.header["tensors"]) for kind in (0, 12, 14)}
        self.assertEqual(counts, {0: 141, 12: 169, 14: 29})
        rows = {row["name"]: row for row in self.header["tensors"]}
        self.assertEqual(rows["token_embd.weight"]["type"], 12)
        self.assertEqual(rows["output.weight"]["type"], 14)
        self.assertEqual(rows["output.weight"]["storage_span_bytes"], 447068160)
        self.assertNotIn("blk.0.attn_q_norm.weight", rows)
        self.assertEqual(rows["blk.0.attn_q.bias"]["shape"], [3584])

    def test_actual_storage_and_working_set_budget(self):
        result = self.validate()
        self.assertEqual(result["source_total_tensor_storage_span_bytes"],
                         4677120000)
        self.assertEqual(result["source_gpu_tensor_storage_span_bytes"],
                         1043533824)
        self.assertLessEqual(1043533824, 1024**3)
        self.assertEqual(result["source_cpu_tensor_storage_span_bytes"],
                         3633586176)
        self.assertEqual(result["source_attention_kv_capacity_bytes"], 499122176)
        self.assertEqual(result["source_cpu_tensors_plus_kv_bytes"], 4132708352)
        self.assertEqual(
            result["source_ws5_remaining_after_stored_cpu_and_kv_bytes"],
            1236000768)

    def test_gpu6_exceeds_own_one_gib_budget(self):
        with mock.patch.object(graph, "GPU_LAYERS", 6):
            changed = graph.profile_skeleton()
            with mock.patch.object(graph, "PROFILE_SHA256",
                                   graph.fingerprint(changed)):
                with self.assertRaisesRegex(ValueError, "exceeds1GiB"):
                    graph.validate_metadata(self.header, changed)

    def test_missing_output_does_not_use_loader_tied_fallback(self):
        self.header["tensors"] = [row for row in self.header["tensors"]
            if row["name"] != "output.weight"]
        with self.independently_mutated_header(), self.assertRaises(ValueError):
            self.validate()

    def test_qwen3_norm_cannot_replace_own_qkv_bias(self):
        row = next(row for row in self.header["tensors"]
                   if row["name"] == "blk.0.attn_q.bias")
        row["name"] = "blk.0.attn_q_norm.weight"
        row["shape"] = [128]
        with self.independently_mutated_header(), self.assertRaises(ValueError):
            self.validate()

    def test_changed_actual_mixed_type_rejected_independently(self):
        self.header["tensors"][0]["type"] = 14
        with self.independently_mutated_header(), self.assertRaisesRegex(
                ValueError, "shape/type"):
            self.validate()

    def test_changed_span_and_duplicate_names_rejected(self):
        original = copy.deepcopy(self.header)
        self.header["tensors"][0]["storage_span_bytes"] += 32
        with self.independently_mutated_header(), self.assertRaises(ValueError):
            self.validate()
        self.header = original
        self.header["tensors"][1]["name"] = "token_embd.weight"
        with self.independently_mutated_header(), self.assertRaises(ValueError):
            self.validate()

    def test_decoded_template_has_real_newlines_and_preserved_escapes(self):
        template = self.header["tokenizer.chat_template"]
        self.assertEqual(len(template), 2509)
        self.assertEqual(template.count("\n"), 54)
        self.assertEqual(template.count("\r"), 0)
        self.assertEqual(template.count("\\n"), 32)
        result = self.validate()
        self.assertFalse(result["template_rendering_observed_here"])
        self.header["tokenizer.chat_template"] = template.replace("\\n", "\n")
        with self.assertRaisesRegex(ValueError, "full metadata"):
            self.validate()

    def test_own_complete_native_hi_must_include_default_system(self):
        result = graph.validate_native_probe(self.profile,
            {"prompt": graph.NATIVE_HI_PROMPT})
        self.assertIsNone(result["enable_thinking"])
        self.assertIsNone(result["reasoning_effort"])
        for prompt in (graph.HI_SUFFIX,
                       graph.NATIVE_HI_PROMPT.replace("\n", "\\n")):
            with self.assertRaises(ValueError):
                graph.validate_native_probe(self.profile, {"prompt": prompt})

    def test_wrong_header_pin_refuses_source(self):
        with mock.patch.object(graph, "HEADER_SHA256", "0" * 64):
            with self.assertRaisesRegex(ValueError, "header bytes"):
                graph.reviewed_header()

    def test_unrelated_quants_modes_flags_and_gates_rejected(self):
        changes = (("model", "qwen25-coder7b-q6"),
            ("load_min_commit_available_gib", 5.0),
            ("load_min_ram_free_gib", 8),
            ("working_set_limit_gib", 5.5),
            ("template_kwargs", {"enable_thinking": True}),
            ("args", self.profile["args"] + ["--rope-scaling", "yarn"]),
            ("runtime_variant", {"id": "b11838-noprefetch-cpu-v1"}))
        for name, value in changes:
            changed = copy.deepcopy(self.profile)
            changed[name] = value
            with self.subTest(name=name), self.assertRaises(ValueError):
                graph.profile_context(changed)

    def test_host_op_and_cpu_kv_flags_cannot_be_silently_removed(self):
        for flag in ("--no-op-offload", "--no-kv-offload", "--no-repack",
                     "--no-warmup", "--no-host"):
            changed = copy.deepcopy(self.profile)
            changed["args"].remove(flag)
            with self.subTest(flag=flag), self.assertRaises(ValueError):
                graph.profile_context(changed)

    def test_shared_guard_with_synthetic_boundary_and_rejections(self):
        import lab
        lab.check_stop_floors(self.profile)
        lab.check_reasoning_settings(self.profile)
        self.assertEqual(lab.working_set_cap(self.profile,
                         {"ram_free_gib": 8.5}), 5)
        snapshot = {"ram_free_gib": 8.5, "commit_available_gib": 5.5,
                    "vram_free_mib": 3072, "gpu_c": 30}
        lab.check_memory(snapshot, self.profile, loading=True)
        for name, value in (("ram_free_gib", 8.49),
                            ("commit_available_gib", 5.49),
                            ("vram_free_mib", 3071), ("gpu_c", 84)):
            changed = snapshot | {name: value}
            with self.subTest(name=name), self.assertRaises(ValueError):
                lab.check_memory(changed, self.profile, loading=True)
        self.assertEqual(self.profile["working_set_reserve_gib"], 3.5)
        self.assertEqual(self.profile["stop_min_commit_available_gib"], 1)
        self.assertEqual(self.profile["stop_min_vram_free_mib"], 400)

    def test_own_dispatch_and_preserved_other_model_routes(self):
        """New support cannot redirect the existing dense/hybrid profiles."""
        from scripts import run_context_ladder_candidate as context
        self.assertIs(context.graph_contract(self.profile), context.coder7_graph)
        self.assertEqual(context.coder7_graph.profile_context(self.profile), 16384)
        for filename, expected in (
            ("qwen3-4b-instruct2507-q6-gpuall16k-q8-off-no-repack.json",
             context.qwen3_dense_graph),
            ("qwen35-4b-q6-cpu0-cpukv4k-no-repack.json",
             context.qwen4_graph),
        ):
            profile = json.loads((ROOT / "profiles" / filename).read_text())
            self.assertIs(context.graph_contract(profile), expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
