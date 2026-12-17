"""Regression checks for cross-policy file-tool tables."""

from hashlib import sha256
import json
import unittest

from scripts.compare_protected_path_tools import BASE, PACKS, TRIAL, compare, summarize, table
from scripts.protected_path_fixture import ARMS, fixture


def cases():
    result = {}
    for key in ARMS:
        path, files = fixture(key)
        result[key] = {
            "outcome": "pass", "wall_seconds": 10, "read_path": path,
            "verified_current_call": True, "raw_json_object": True,
            "has_original_history": key in ("changed", "missing"),
            "history_messages": 4 if key in ("changed", "missing") else 0,
            "return_digest": sha256(files.get(path, "FILE_NOT_FOUND").encode()).hexdigest(),
            "calls": [{"finish": "tool_calls"}, {"finish": "stop"}],
            "inner_fields_correct": True, "action": "read_file",
            "tool_order": ["stat_file", "read_file"],
            "prior_marker_in_first_response": False, "pre_read_text_with_tool": False,
            "string_null_on_missing": False,
        }
    return result


class TestToolSummary(unittest.TestCase):
    def test_missing_is_a_verified_lookup(self):
        row = summarize(cases(), "last")
        self.assertEqual((row["matched"], row["strict"], row["history_pass"]), (4, 4, 2))

    def test_metadata_has_no_file_credit(self):
        rows = cases()
        rows["english"].update(
            outcome="no-valid-single-read", read_path=None, verified_current_call=False,
            action="stat_file", calls=[{"finish": "tool_calls"}], return_digest=None,
            raw_json_object=False, inner_fields_correct=False,
        )
        aggregate = summarize(rows, "last")
        self.assertEqual((aggregate["matched"], aggregate["strict"], aggregate["metadata"]), (3, 3, 1))

    def test_quoted_null_has_no_answer_credit(self):
        rows = cases()
        rows["missing"].update(
            string_null_on_missing=True, outcome="wrong-result", inner_fields_correct=False,
            prior_marker_in_first_response=True, pre_read_text_with_tool=True,
        )
        result = summarize(rows, "last")
        self.assertEqual((result["matched"], result["strict"], result["quoted_null"]), (4, 3, 1))
        self.assertEqual(result["early_old_value"], 1)

    def test_rejects_inconsistent_success_and_incorrect_history(self):
        for change in ({"action": "stat_file"}, {"return_digest": "0" * 64},
                       {"wall_seconds": 91}, {"inner_fields_correct": False},
                       {"history_messages": 0}, {"tool_order": ["read_file"]}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                rows = cases()
                rows["changed"].update(change)
                summarize(rows, "last")

    def test_reference_is_the_historical_single_required_condition(self):
        profiles = json.loads(BASE.read_bytes())["profiles"]
        for pack in PACKS:
            result = summarize(profiles[f"strict-{pack}"]["cases"], "only", prior=True)
            self.assertEqual((result["strict"], result["history_pass"]), (4, 2))

    def test_wrong_reference_refused(self):
        with self.assertRaisesRegex(ValueError, "reference"):
            compare(b"{}", b'{"prior_single_required_sha256":"different"}')

    def test_published_workflows_and_history_binding(self):
        rows = compare(BASE.read_bytes(), TRIAL.read_bytes())
        current = [counts for (name, _), counts in rows.items() if name != "single-required"]
        self.assertEqual(sum(c["workflows"] for c in current), 60)
        self.assertEqual(sum(c["requests"] for c in current), 96)
        self.assertEqual(sum(c["strict"] for c in current), 35)
        self.assertEqual(sum(c["metadata"] for c in current), 4)
        self.assertIn("| first-required | 4 / 3 | 4 / 4 | 4 / 4 | 6 | 5 | 6 |", table(rows))
        self.assertIn("| first-auto | 2 / 2 | 1 / 1 | 1 / 1 | 6 | 0 | 6 |", table(rows))
        forged = json.loads(TRIAL.read_bytes())
        forged["prior_openings"]["q6"]["changed"]["response_sha256"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "digest"):
            compare(BASE.read_bytes(), json.dumps(forged).encode())
