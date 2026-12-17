"""The current answer must be earned with a new read."""
from copy import deepcopy
import json
import unittest

from scripts import protected_path_history_format as probe
from scripts.protected_path_fixture import HINDI, fixture, message_result


class PriorAnswerFormat(unittest.TestCase):
    def test_fence_is_only_paired_change(self):
        for condition, marker in probe.PRIOR.items():
            plain = probe.opening(condition, "plain-changed")
            fenced = probe.opening(condition, "fenced-changed")
            expected = deepcopy(plain)
            expected[3]["content"] = "```json\n" + plain[3]["content"] + "\n```"
            self.assertEqual(expected, fenced)
            self.assertEqual(json.loads(plain[3]["content"]), {"path": HINDI, "marker": marker})
            self.assertEqual(plain[2]["content"], f"marker={marker}\n")

    def test_file_state_is_hidden(self):
        for condition in probe.PRIOR:
            for fmt in ("plain", "fenced"):
                a = probe.opening(condition, fmt + "-changed")
                b = probe.opening(condition, fmt + "-missing")
                self.assertEqual(a, b)
                first = probe.request("sample", a)
                self.assertEqual(first["tool_choice"], "auto")
                self.assertEqual(first | {"tool_choice": "required"}, probe.request("sample", b, "required"))
                self.assertNotIn("peach-562", json.dumps(first))
                self.assertFalse(first["cache_prompt"])

    def test_second_request_and_freshness(self):
        for condition in probe.PRIOR:
            for case in probe.CASES:
                state = case.split("-")[1]
                prior = probe.opening(condition, case)
                call = deepcopy(prior[1])
                call["tool_calls"][0]["id"] = "new_id"
                body = fixture(state)[1].get(HINDI, "FILE_NOT_FOUND")
                full = prior + [call, {"role": "tool", "tool_call_id": "new_id", "content": body}]
                answer = probe.request("sample", full)
                self.assertNotIn("tools", answer)
                self.assertEqual(answer, probe.request("sample", full, "required"))
                self.assertTrue(answer["response_format"]["json_schema"]["strict"])
                final = json.dumps(dict(path=HINDI, marker=None if state == "missing" else "peach-562"))
                self.assertEqual("pass", message_result(state, full[-3:], final, "stop"))
                self.assertNotEqual("pass", message_result(state, full[-3:], prior[3]["content"], "stop"))

    def test_no_reusing_original_call_or_altering_history(self):
        base = probe.opening("original", "plain-missing")
        for bad in (base + base[1:3], base[4:], base[:-1], base + [base[3], base[2]]):
            with self.assertRaises(ValueError):
                probe.request("sample", bad)
        base[2]["content"] += " "
        with self.assertRaises(ValueError):
            probe.request("sample", base)
        with self.assertRaises(ValueError):
            probe.opening("original", "other")
        with self.assertRaises(ValueError):
            probe.history("unknown", "plain")
