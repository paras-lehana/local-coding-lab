"""The editor measurements must stay separate from inference and scoring."""
import json
import unittest

from scripts.verify_continue_recorded_reads import OBSERVED, verify


class RecordedReadTest(unittest.TestCase):
    def setUp(self):
        self.report = json.loads(OBSERVED.read_bytes())
        self.missing = next(row for row in self.report["observations"] if row["state"] == "missing")

    def test_paired_editor_observations(self):
        rows = verify(self.report)
        self.assertEqual(len(rows), 4)
        self.assertEqual(sum(row["old_in_follow_up"] for row in rows), 2)
        self.assertEqual(sum(row["source_exact"] for row in rows), 2)

    def test_reject_model_credit(self):
        self.report["model_scores_added"] = 1
        with self.assertRaisesRegex(ValueError, "model credit"):
            verify(self.report)

    def test_reject_dom_only(self):
        self.missing["views"][-1]["in_view"]["absent"] = 1
        with self.assertRaisesRegex(ValueError, "visible marker counts"):
            verify(self.report)

    def test_reject_wrong_call(self):
        self.missing["recorded_requests"][1]["tool_id_matched"] = False
        with self.assertRaisesRegex(ValueError, "tool identity"):
            verify(self.report)

    def test_reject_substituted_file_not_found(self):
        self.missing["recorded_requests"][1]["exact_tool_bytes"] = True
        with self.assertRaisesRegex(ValueError, "wire result"):
            verify(self.report)

    def test_reject_stale_history_with_clean_screen(self):
        row = next(r for r in self.report["observations"] if r["arm"] == "suppress")
        row["recorded_requests"][1]["assistant_kept_old"] = True
        with self.assertRaisesRegex(ValueError, "follow-up history"):
            verify(self.report)
