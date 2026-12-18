"""Regression checks for the live editor evidence and private comparison helper."""
import copy
import json
import unittest

from scripts import verify_copilot_picker as vp
from scripts.compare_copilot_picker import compare


def bodies():
    def packet(names, skills):
        catalog = "<skills>" + "".join(f"<skill>{x}</skill>" for x in skills) + "</skills>"
        return dict(model="local", max_completion_tokens=16,
                    messages=[dict(role="system", content=catalog),
                              dict(role="user", content="context"),
                              dict(role="user", content="hi")],
                    tools=[dict(type="function", function=dict(name=name)) for name in names])
    read = ["read_file"]
    edit = [*read, "insert_edit_into_file", "replace_string_in_file"]
    return [packet(edit, "aab"), packet(edit + ["extra"], "abb"),
            packet(edit, "aab"), packet(read, "aab")]


class PickerTest(unittest.TestCase):
    def test_capture_privacy_and_multiplicity(self):
        p = bodies()
        saved = copy.deepcopy(p)
        counts = compare(p)
        self.assertEqual(saved, p)
        self.assertEqual(counts["skill"]["shared_with_first"], [3, 2, 3, 3])
        self.assertNotIn("aab", json.dumps(counts))
        self.assertNotIn("read_file", json.dumps(counts))

    def test_changed_tool_description(self):
        p = bodies()
        p[2]["tools"][0]["function"]["description"] = "different"
        with self.assertRaises(ValueError):
            compare(p)

    def test_undeclared_edit(self):
        p = bodies()
        p[3]["tools"].append(p[0]["tools"][-1])
        with self.assertRaises(ValueError):
            compare(p)

    def test_stale_history(self):
        p = bodies()
        p[1]["messages"].append(dict(role="assistant", content="hi"))
        with self.assertRaises(ValueError):
            compare(p)

    def setUp(self):
        self.trace = vp.budget.read(vp.TRACE)
        self.result = vp.budget.read(vp.COUNTS)
        self.prior = vp.budget.read(vp.budget.ARTIFACT)

    def verify(self):
        return vp.verify(self.trace, self.result, self.prior)

    def test_published_coverage(self):
        rows = self.verify()
        self.assertEqual(len(rows), 58)
        self.assertEqual(sum(row[3] != "—" for row in rows), 44)

    def test_changed_source(self):
        self.trace["sessions"][0]["requests"][28]["received"]["sha256"] = "0" * 64
        with self.assertRaises(ValueError):
            self.verify()

    def test_no_native_credit(self):
        self.trace["summary"]["model_credits"] = 1
        with self.assertRaises(ValueError):
            self.verify()

    def test_lost_tool_text(self):
        target = next(x for x in self.result["models"] if x["checkpoint"] == "Qwen/Qwen4-35B-A3B")
        target["counts"]["A11"][4] -= 1
        rows = self.verify()
        row = next(r for r in rows if r[0].startswith("[Qwen4-35B-A3B]"))
        self.assertEqual(row[1], "incomplete delivery")
        self.assertEqual(row[3:], ["—"] * 6)

    def test_repeated_update_guard(self):
        self.trace["sessions"][0]["requests"][10]["updates"][1]["duplicate"] = False
        with self.assertRaises(ValueError):
            self.verify()

    def test_changed_controller_membership(self):
        self.result["controls"][1]["skill"]["counts"][1] = 56
        with self.assertRaises(ValueError):
            self.verify()
