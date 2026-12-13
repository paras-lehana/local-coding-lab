"""Keep tool-looking content and incomplete turns out of final-answer grades."""

import json
import unittest

from scripts.grade_file_probe_final import CHECKS, grade_final


class FileProbeFinalTests(unittest.TestCase):
    def setUp(self):
        checks = json.loads(CHECKS.read_bytes())
        self.paths = checks["required_reads"]
        self.answer = checks["expected_facts"] | {
            "sources": checks["expected_sources"],
            "read_files": self.paths,
        }

    def test_complete_object_scores_facts_citations_and_exact_inventory(self):
        result = grade_final(json.dumps(self.answer, ensure_ascii=False), "stop", 0, self.paths)
        self.assertEqual(result["status"], "graded_json_object")
        self.assertTrue(result["grade"]["strict_schema"])
        self.assertTrue(result["grade"]["exact_inventory"])
        self.assertEqual(result["grade"]["facts_ok"], 9)
        self.assertEqual(result["grade"]["verified_citations_ok"], 8)

    def test_structured_call_with_visible_text_is_not_graded(self):
        result = grade_final(json.dumps(self.answer), "tool_calls", 1, self.paths)
        self.assertEqual(result["status"], "structured_tool_call")
        self.assertIsNone(result["grade"])

    def test_malformed_tool_text_is_reported_for_both_render_families(self):
        for markup in ("<tool_call>\n<function=read_file>", "<|tool_call>call:read_file{"):
            with self.subTest(markup=markup):
                result = grade_final("Answer follows. " + markup, "stop", 0, self.paths)
                self.assertEqual(result["status"], "visible_tool_markup")
                self.assertIsNone(result["grade"])

    def test_tool_example_inside_a_single_valid_object_is_not_a_wire_event(self):
        answer = self.answer | {"service": "<tool_call>"}
        result = grade_final(json.dumps(answer), "stop", 0, self.paths)
        self.assertEqual(result["status"], "graded_json_object")
        self.assertEqual(result["grade"]["facts_ok"], 8)

    def test_stopped_turn_with_partial_calls_is_incomplete(self):
        result = grade_final(json.dumps(self.answer), "length", 1, self.paths)
        self.assertEqual(result["status"], "incomplete")
        self.assertEqual(result["structured_tool_calls"], 1)
        self.assertIsNone(result["grade"])

    def test_strict_json_rejects_duplicate_keys_and_markdown(self):
        raw = json.dumps(self.answer)
        for text in (raw[:-1] + ',"retries":0}', "```json\n" + raw + "\n```"):
            with self.subTest(text=text[-32:]):
                result = grade_final(text, "stop", 0, self.paths)
                self.assertEqual(result["status"], "invalid_final_json")
                self.assertIsNone(result["grade"])

    def test_correct_looking_citations_need_verified_file_returns(self):
        received = [p for p in self.paths if not p.endswith("local-overrides.md")]
        result = grade_final(json.dumps(self.answer), "stop", 0, received)
        self.assertEqual(result["grade"]["facts_ok"], 9)
        self.assertEqual(result["grade"]["verified_citations_ok"], 5)
        self.assertFalse(result["grade"]["exact_inventory"])

    def test_false_is_not_established_retry_count_zero(self):
        result = grade_final(json.dumps(self.answer | {"retries": False}), "stop", 0, self.paths)
        self.assertEqual(result["grade"]["facts_ok"], 8)
        self.assertFalse(result["grade"]["strict_schema"])
