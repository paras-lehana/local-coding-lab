"""Portable own0.8B header/graph/protocol controls; no weights or native I/O.

Mocked protocol functions come only from this repository's reviewed collectors,
not generated model code. No engine, memory/process query or file write runs.
"""
import ast
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys
from types import SimpleNamespace
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts import qwen35_0p8b_graph_contract as G


def source_function(name, source, namespace):
    tree = ast.parse(source.read_text(encoding="utf-8-sig"))
    functions = [node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == name]
    if len(functions) != 1:
        raise ValueError("Need exact one reviewed function")
    body = ast.Module(body=functions, type_ignores=[])
    exec(compile(ast.fix_missing_locations(body), str(source), "exec"), namespace)
    return namespace[name]


class Own0p8BControls(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.header_path = ROOT / "catalog/qwen35-0p8b-headers/qwen35-0p8b-q8.json"
        cls.header = json.loads(cls.header_path.read_text(encoding="utf-8-sig"))
        cls.profile = json.loads((ROOT / "profiles" / (G.PROFILE + ".json")).read_text(encoding="utf-8-sig"))

    def test_actual_own_header_all320_shapes_types_spans_order_and_eof(self):
        self.assertEqual(hashlib.sha256(self.header_path.read_bytes()).hexdigest(), G.HEADER_JSON_SHA256)
        review = G.validate_metadata(self.header, self.profile)
        self.assertEqual(review["tensor_review"]["stored_tensor_span_bytes"], 800881920)
        self.assertEqual(review["tensor_review"]["combined_cpu_embedding_and_gpu_tensor_spans_bytes"], 1071054080)
        self.assertEqual(sum(row["type"] == 0 for row in self.header["tensors"]), 133)
        self.assertEqual(sum(row["type"] == 8 for row in self.header["tensors"]), 187)
        self.assertEqual(self.header["tensor_data_start"] + self.header["tensors"][-1]["offset"]
            + self.header["tensors"][-1]["storage_span_bytes"], 811843840)
        self.assertFalse(review["tensor_review"]["runtime_allocations_or_unique_physical_bytes"])

    def test_own_geometry_uses_gated_q_and_distinct_ssm_projection_dimensions(self):
        rows = G.expected_tensor_inventory()
        self.assertEqual(rows["blk.3.attn_q.weight"]["shape"], [1024,4096])
        self.assertEqual(rows["blk.3.attn_output.weight"]["shape"], [2048,1024])
        self.assertEqual(rows["blk.0.ssm_out.weight"]["shape"], [2048,1024])
        self.assertEqual(rows["blk.0.attn_gate.weight"]["shape"], [1024,2048])
        for key,value in (("qwen35.embedding_length",2048), ("qwen35.feed_forward_length",6144),
                ("qwen35.block_count",True), ("qwen35.attention.head_count",8.0),
                ("general.file_type",18), ("gguf_version",2), ("qwen35.mtp.block_count",1)):
            with self.subTest(key=key), self.assertRaises(ValueError):
                G.validate_metadata(self.header | {key:value}, self.profile)

    def test_tensor_mutations_foreign_quant_reorder_duplicates_and_eof_reject(self):
        for name,key,value in (("token_embd.weight","type",14),
                ("blk.0.attn_qkv.weight","shape",[2048,6144]),
                ("blk.3.attn_output.weight","shape",[1024,2048]),
                ("blk.0.ssm_alpha.weight","type",0),
                ("blk.23.post_attention_norm.weight","storage_span_bytes",4097)):
            changed = deepcopy(self.header)
            next(row for row in changed["tensors"] if row["name"] == name)[key] = value
            with self.subTest(name=name,key=key), self.assertRaises(ValueError):
                G.validate_tensors(changed)
        for kind in ("missing","reorder","duplicate","mtp"):
            changed = deepcopy(self.header)
            if kind == "missing": changed["tensors"].pop()
            elif kind == "reorder": changed["tensors"][2:4] = changed["tensors"][2:4][::-1]
            elif kind == "duplicate": changed["tensors"][2] = changed["tensors"][3]
            else: changed["tensors"].append({"name":"mtp.unreviewed"})
            with self.subTest(kind=kind), self.assertRaises(ValueError): G.validate_tensors(changed)
        with self.assertRaises(ValueError): G.validate_tensors(self.header | {"metadata_end_bytes":10943081})

    def test_own_gguf_eos_not_publisher_override_and_no_inferred_bos_or_mtp(self):
        for key,value in (("tokenizer.ggml.eos_token_id",248044),
                ("tokenizer.ggml.add_bos_token",False), ("tokenizer.ggml.padding_token_id",True),
                ("tokenizer.chat_template",self.header["tokenizer.chat_template"]+" ")):
            with self.subTest(key=key), self.assertRaises(ValueError):
                G.validate_metadata(self.header | {key:value}, self.profile)
        result = G.validate_metadata(self.header,self.profile)
        self.assertEqual(result["tokenizer_scalar_observations"]["tokenizer.ggml.eos_token_id"],248046)
        self.assertEqual(result["tensor_review"]["mtp_tensors"],0)
        self.assertIsNone(result["physical_kv_occupied_bytes"])
        self.assertIsNone(result["physical_kv_growth_bytes"])

    def test_exact_new_gates_and_off_profile_no_other_identity_mode_or_cache(self):
        self.assertTrue(G._same(self.profile,G.expected_profile()))
        self.assertEqual(G.profile_context(self.profile),16384)
        self.assertIs(G.profile_mode(self.profile),False)
        for delta in ({"model":"qwen35-0p8b-q8-draft"},{"model":"qwen35-0p8b-q6"},
                {"template_kwargs":{"enable_thinking":True}}, {"template_kwargs":{"enable_thinking":0}},
                {"working_set_limit_gib":3.0},{"load_min_ram_free_gib":6},
                {"load_min_commit_available_gib":5.25},{"qwen35_2b_control":G.CONTROL}):
            with self.assertRaises(ValueError): G.profile_context(self.profile | delta)
        for flag,value in (("--reasoning","on"),("--ctx-checkpoints","2"),("--ctx-size","32768"),("--gpu-layers","26")):
            changed=deepcopy(self.profile); changed["args"][changed["args"].index(flag)+1]=value
            with self.assertRaises(ValueError): G.profile_context(changed)

    def test_shared_admission_ws3_and_all_original_stops_are_enforced(self):
        import lab
        snapshot={"platform":"win32","ram_free_gib":6.5,"commit_available_gib":5.5,"vram_free_mib":3072,"gpu_c":60}
        lab.check_stop_floors(self.profile); lab.check_reasoning_settings(self.profile)
        lab.check_memory(snapshot,self.profile,loading=True)
        self.assertEqual(lab.working_set_cap(self.profile,snapshot),3.0)
        for key,value in (("ram_free_gib",6.49),("commit_available_gib",5.49),("vram_free_mib",3071),("gpu_c",84)):
            with self.subTest(key=key), self.assertRaises(ValueError): lab.check_memory(snapshot | {key:value},self.profile,loading=True)

    def test_native_closed_suffix_and_pending_actual_qualification_not_open_thinking(self):
        suffix="<|im_start|>assistant\n<think>\n\n</think>\n\n"
        proof=G.validate_native_probe(self.profile,{"prompt":"own-native"+suffix})
        self.assertIs(proof["enable_thinking"],False); self.assertIsNone(proof["effort_level"])
        for value in (None,"<|im_start|>assistant\n<think>\n",suffix+"tail"):
            with self.assertRaises(ValueError): G.validate_native_probe(self.profile,{"prompt":value})
        for field in ("HEADER_JSON_SHA256","TEMPLATE_SHA256"):
            with mock.patch.object(G,field,None), self.assertRaises(ValueError):
                G.validate_metadata(self.header,self.profile)

    def test_context_dispatch_own_identity_preserves_old_graphs_and_draft_rejection(self):
        empty=SimpleNamespace(MODELS={}, accepts_profile=lambda _profile: False)
        old=SimpleNamespace(MODELS={"qwen35-2b-q6":{},"qwen35-2b-q8":{}})
        names={"Any":object,"qwen4_controls":SimpleNamespace(has_control_marker=lambda _p:False),
            "dhir_graph":empty,"qwen_graph":empty,"qwen4_graph":empty,
            "qwen3_dense_graph":empty,"coder7_graph":empty,"qwen2b_graph":old,"qwen0p8b_graph":G}
        dispatch=source_function("graph_contract",ROOT / "scripts/run_context_ladder_candidate.py",names)
        self.assertIs(dispatch(self.profile),G)
        for model in old.MODELS: self.assertIs(dispatch({"model":model}),old)
        for model in (None,True,[],"qwen35-0p8b-q8-draft","qwen35-0p8b-q6"):
            with self.assertRaises(ValueError): dispatch({"model":model})

    def test_owner_enforces_own_native_proof_and_keeps_other_models_in_old_branch(self):
        empty=SimpleNamespace(MODELS={}, accepts_profile=lambda _profile: False)
        saved=[]
        names={"Path":Path,"qwen_graph":empty,"qwen4_controls":SimpleNamespace(has_control_marker=lambda _p:False),
            "qwen3_dense_graph":empty,"coder7_graph":empty,"qwen2b_graph":empty,"qwen0p8b_graph":G,
            "save_json":lambda path,value:saved.append((path,value))}
        record=source_function("record_template_probe",ROOT / "scripts/run_indic_candidate.py",names)
        state={}; record(ROOT,self.profile,{"prompt":"own<|im_start|>assistant\n<think>\n\n</think>\n\n"},state)
        self.assertIs(state["native_template_probe"]["enable_thinking"],False)
        with self.assertRaises(ValueError): record(ROOT,self.profile,{"prompt":"own<|im_start|>assistant\n<think>\n"},{})
        foreign={}; record(ROOT,{"model":"legacy-unmatched"},{"prompt":"plain"},foreign)
        self.assertEqual(foreign["native_template_probe"]["status"],"profile-probe-matched")

    def test_own_catalog_artifact_is_distinct_from_legacy_draft_and_inspection_is_bounded(self):
        models=json.loads((ROOT / "catalog/models.json").read_text(encoding="utf-8"))["models"]
        self.assertIn(G.MODEL_ID,models)
        self.assertIn("qwen35-0p8b-q8-draft",models)
        self.assertNotIn("qwen35-0p8b-q8-draft",G.MODELS)
        with self.assertRaises(ValueError): G.model_contract("qwen35-0p8b-q8-draft")
        spec=models[G.MODEL_ID]; fake=mock.Mock(); fake.stat.return_value.st_size=811843840
        with mock.patch.object(G.gguf_metadata,"inspect",return_value=self.header), mock.patch.dict(G.os.environ,{},clear=True):
            self.assertEqual(G.inspect_profile_model(fake,self.profile,spec)["observed_file_bytes"],811843840)
            with self.assertRaises(ValueError): G.inspect_profile_model(fake,self.profile,spec | {"sha256":"0"*64})
            fake.stat.return_value.st_size=2012012800
            with self.assertRaises(ValueError): G.inspect_profile_model(fake,self.profile,spec)


if __name__ == "__main__": unittest.main()
