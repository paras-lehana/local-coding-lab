"""Regression checks for the offline editor sizing experiment."""
from copy import deepcopy
from pathlib import Path
import struct
from tempfile import TemporaryDirectory
import unittest

from scripts import editor_slot_budget as budget, verify_editor_slot_budget as verify


def fixture():
    update = ("<context><customizationsUpdate><skills><skill>a</skill></skills>"
              "</customizationsUpdate></context>")
    return dict(
        messages=[dict(role="system", content="Never forget this."),
                  dict(role="user", content=update + "check"),
                  dict(role="user", content=update + "fix")],
        tools=[dict(type="function", function=dict(name=k, description=v)) for k, v in (
            ("read_file", "Read a single document from the project"),
            ("extra", "Describe the file system for the active workspace"),
            ("replace_string_in_file", "Replace one unique region of a file"))],
        max_completion_tokens=16384)


class BudgetTests(unittest.TestCase):
    def test_fit(self):
        self.assertEqual(budget.fit([2, 5, 6], 10, 5), dict(
            requests=3, **{"pass": 2}, first_miss=3, worst_margin=-1))
        self.assertEqual(budget.fit([5], 100, 10, 4)["pass"], 0)
        self.assertEqual(budget.fit([2], 2, 16)["worst_margin"], -16)
        for bad in ([], [None], [True], [-3]):
            with self.assertRaises(ValueError):
                budget.fit(bad, 10, 1)

    def test_controls_keep_real_frames(self):
        original = fixture()
        frozen = deepcopy(original)
        matrix, repeated = budget.arms(original)
        self.assertEqual(original, frozen)
        self.assertEqual(repeated, 1)
        self.assertEqual(matrix["both"]["messages"][2]["content"], "<context></context>fix")
        self.assertEqual(matrix["both"]["messages"][:2], original["messages"][:2])
        self.assertEqual(matrix["two_tools"]["messages"], original["messages"])
        self.assertEqual(matrix["first_update"]["tools"], original["tools"])
        self.assertEqual(matrix["both"]["tools"], original["tools"][::2])
        self.assertNotIn("max_completion_tokens", matrix["original"])

    def test_only_verifiable_schemas(self):
        packet = fixture()
        self.assertEqual(len(budget.schema_markers(packet)), 3)
        packet["messages"][0]["content"] = packet["tools"][1]["function"]["description"]
        with self.assertRaises(ValueError):
            budget.schema_markers(packet)
        packet["messages"].insert(2, dict(role="assistant", content=None,
                                          tool_calls=[dict(function=dict(name="extra"))]))
        with self.assertRaises(ValueError):
            budget.arms(packet)
        with self.assertRaises(ValueError):
            budget.project(dict(fixture(), chat_template_kwargs={}))

    def test_metadata_isolation(self):
        def string(s):
            return struct.pack("<Q", len(s)) + s

        def make(value):
            items = {b"general.architecture": b"test", b"tokenizer.ggml.tokens": value,
                     b"tokenizer.chat_template": b"hello", b"prism.hadamard.test": b"unused",
                     b"split.count": b"3"}
            data = b"GGUF" + struct.pack("<IQQ", 3, 3, len(items))
            return data + b"".join(string(k) + struct.pack("<I", 8) + string(v)
                                   for k, v in items.items()) + b"TENSOR_DATA"

        with TemporaryDirectory() as temp:
            raw = Path(temp) / "sample.gguf"
            raw.write_bytes(make(b"target"))
            doc, meta = budget.vocabulary(raw)
            self.assertNotIn(b"TENSOR_DATA", doc)
            self.assertNotIn(b"split.count", doc)
            self.assertEqual(struct.unpack_from("<Q", doc, 8)[0], 0)
            self.assertEqual(meta["vocab_file_sha256"], budget.digest(doc))
            raw.write_bytes(make(b"carrier"))
            alternate, _ = budget.vocabulary(raw)
            changed = budget.isolate_tokenizer(doc, alternate)
            self.assertNotIn(b"carrier", changed)
            self.assertIn(b"target", changed)
            self.assertNotIn(b"prism.hadamard", changed)
            with self.assertRaises(ValueError):
                budget.isolate_tokenizer(make(b"untrusted"))
            raw.write_bytes(b"GGUF")
            with self.assertRaises(ValueError):
                budget.vocabulary(raw)

    def test_coverage_requires_delivery(self):
        sample = {"status": "incomplete delivery", "reference": {"slot": 131072}}
        self.assertIsNone(verify.coverage(sample, "original", 1024))
        sample = {"counts": {"A1": [[1, 2, 3, 4], 3, 0, 12, 2]}, "profile": {}}
        self.assertEqual(verify.status(sample), "incomplete delivery")
        sample["counts"]["A1"][3] = 52
        self.assertEqual(verify.status(sample), "intact")
        sample["counts"]["A3"] = [None, 0, 0, 0, 0]
        self.assertEqual(verify.status(sample), "render rejection")

    def test_public_comparison(self):
        data = verify.read(verify.ARTIFACT)
        self.assertTrue(verify.check(data))
        eligible = [r for r in data["models"] if verify.coverage(r, "original", 16384) is not None]
        self.assertTrue(eligible)
        self.assertTrue(all(verify.coverage(r, "original", 16384) < 44 for r in eligible))
        qwen, = [r for r in eligible if r["checkpoint"] == "Qwen/Qwen4-35B-A3B"]
        self.assertEqual(qwen["counts"]["A11"][0], [73663, 50427, 57991, 34755])
        self.assertEqual(verify.coverage(qwen, "original", 1024), 0)
        self.assertEqual(verify.coverage(qwen, "both", 1024), 11)
        self.assertEqual(budget.fit(verify.sizes(qwen, "both"), 65536, 16384)["pass"], 44)
