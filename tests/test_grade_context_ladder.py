"""Keep raw formatting, typed facts, citations and omission scores separate."""

import json
import unittest

from scripts.grade_context_ladder import CHECKS, grade


class ContextLadderGradeTests(unittest.TestCase):
    def setUp(self):
        self.rubric = json.loads(CHECKS.read_bytes())
        self.expected = self.rubric["expected_original"]

    def test_correct_raw_and_fenced_answers(self):
        answer = json.dumps(self.expected)
        scored = grade(answer, "cold", self.rubric)
        self.assertTrue(scored["schema"])
        self.assertEqual(scored["facts_correct"], 7)
        self.assertEqual(scored["source_mappings_correct"], 6)
        fenced = grade(f"```json\n{answer}\n```", "cold", self.rubric)
        self.assertFalse(fenced["strict_json_object"])
        self.assertIsNone(fenced["facts_correct"])
        self.assertIsNone(fenced["source_mappings_correct"])

    def test_boolean_cannot_replace_numeric_zero(self):
        answer = json.dumps(self.expected | {"retryLimit": False})
        scored = grade(answer, "repeat", self.rubric)
        self.assertFalse(scored["schema"])
        self.assertEqual(scored["facts_correct"], 6)
        self.assertEqual(scored["source_mappings_correct"], 6)

    def test_edit_and_omission_use_separate_oracles(self):
        old = grade(json.dumps(self.expected), "middle-edit", self.rubric)
        self.assertFalse(old["middle_refresh"])
        replacement = self.rubric["expected_middle_edit"]["new"]
        current = grade(json.dumps(self.expected | {"region": replacement}), "middle-edit", self.rubric)
        self.assertTrue(current["middle_refresh"])
        self.assertEqual(current["other_fact_fields_correct"], 6)
        self.assertTrue(grade(" UNKNOWN\n", "omitted-history", self.rubric)["omission_exact"])
        self.assertFalse(grade('"UNKNOWN"', "omitted-history", self.rubric)["omission_exact"])

    def test_citation_list_cannot_replace_field_mappings(self):
        raw = json.dumps(self.expected | {"citations": list(self.expected["citations"].values())})
        result = grade(raw, "cold", self.rubric)
        self.assertFalse(result["schema"])
        self.assertEqual(result["facts_correct"], 7)
        self.assertEqual(result["source_mappings_correct"], 0)
