"""Controls for the matched Windows editor comparison."""
import copy
import unittest

from scripts import editor_pair as pair, verify_editor_pair as verify
from scripts.check_editor_question import delivered
from scripts.verify_editor_slot_budget import read


class PromptChecks(unittest.TestCase):
    def test_previous_question_cannot_pass(self):
        packet = {"messages": [{"role": "user", "content": "wanted"},
                               {"role": "assistant", "content": "rule X"},
                               {"role": "user", "content": "environment"}]}
        self.assertEqual(delivered(packet, "wanted", ["rule X"]),
                         dict(question=False, in_system=[False]))

    def test_empty_is_not_a_match(self):
        with self.assertRaises(ValueError):
            delivered({"messages": [{"role": "user", "content": ""}]}, " ", [])

    def test_copilot_request_boundary(self):
        text = "old question\n<userRequest>\nnew question\n</userRequest>"
        pkt = {"messages": [{"role": "system", "content": "rule X\n"},
                            {"role": "user", "content": text}]}
        self.assertFalse(delivered(pkt, "old question", [])["question"])
        self.assertEqual(delivered(pkt, "new question", ["rule X"]),
                         dict(question=True, in_system=[True]))
        pkt["messages"][-1]["content"] *= 2
        with self.assertRaises(ValueError):
            delivered(pkt, "new question", [])

    def test_question_must_be_in_user_packet(self):
        with self.assertRaises(ValueError):
            delivered({"messages": [{"role": "tool", "content": "hello"}]}, "hello", [])

    def test_operations_allowlist(self):
        for name in ("continue", "copilot"):
            with self.assertRaises(ValueError):
                pair.call("../file", name)
        self.assertEqual([n["n"] for n in pair.schedule() if n["next"] == pair.EDIT], [11])
        self.assertEqual(pair.files(0)[pair.CODE], pair.files(1)[pair.CODE])
        self.assertEqual(pair.files(1)[pair.PRIMARY], pair.files(2)[pair.PRIMARY])


class EditorEvidence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.original = read(verify.REPORT)
        cls.effort = read(verify.EFFORT)

    def setUp(self):
        self.data = copy.deepcopy(self.original)

    def test_paired_totals(self):
        self.assertEqual(verify.verify_sessions(self.data)["reads"], 80)
        table = verify.table(self.data, read(verify.slots.ARTIFACT))
        self.assertEqual(len(table.splitlines()), 60)
        self.assertEqual(verify.verify_effort(self.data, self.effort), 512)

    def test_stale_source(self):
        rows = self.data["sessions"][0]["requests"]
        rows[8]["content"] = rows[5]["content"]
        with self.assertRaises(ValueError):
            verify.verify_sessions(self.data)

    def test_wrong_disk_result_after_repeat(self):
        session = self.data["sessions"][1]
        session["after"] = session["initial"]
        with self.assertRaises(ValueError):
            verify.verify_sessions(self.data)

    def test_bogus_success(self):
        self.data["sessions"][-1]["requests"][2]["question_received"] = True
        with self.assertRaises(ValueError):
            verify.verify_sessions(self.data)

    def test_generated_answers_not_allowed(self):
        self.data["native"] += 1
        with self.assertRaises(ValueError):
            verify.verify_sessions(self.data)

    def test_missing_history(self):
        self.data["sessions"][3]["requests"][-1]["messages"] -= 2
        with self.assertRaises(ValueError):
            verify.verify_sessions(self.data)

    def test_effort_alias_change(self):
        doc = copy.deepcopy(self.effort)
        doc["qwen4"]["P16"]["controls"]["max"]["effective"] = "high"
        with self.assertRaises(ValueError):
            verify.verify_effort(self.data, doc)

    def test_ignored_effort(self):
        doc = copy.deepcopy(self.effort)
        modes = doc["qwen4"]["C32"]["controls"]
        modes["xhigh"]["sha256"] = modes["high"]["sha256"]
        with self.assertRaises(ValueError):
            verify.verify_effort(self.data, doc)

    def test_corrupt_flash_schema(self):
        doc = copy.deepcopy(self.effort)
        doc["flash"]["P16"]["params_equal"] = False
        with self.assertRaises(ValueError):
            verify.verify_effort(self.data, doc)
