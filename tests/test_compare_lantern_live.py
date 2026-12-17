"""Regression coverage for separating actual file use from apparent success."""
import json
from pathlib import Path
import tempfile
import unittest

from scripts import compare_lantern_live as live


class LiveComparison(unittest.TestCase):
    def setUp(self):
        self.manifest = json.loads(live.MANIFEST.read_bytes())
        self.frozen = live.pinned(live.MANIFEST.parent, self.manifest["freeze"])
        self.trial = next(row for row in self.manifest["trials"]
                          if row["evidence"]["file"].endswith("lantern-apply-role-8k.json"))
        self.record = live.pinned(live.REPORTS, self.trial["evidence"])
        self.grade = live.pinned(live.REPORTS, self.trial["grade"])

    def score(self):
        return live.classify(self.record, self.grade, self.frozen)

    def test_separate_assistance_and_terminal_answer(self):
        rows = live.compare()
        self.assertEqual(len(rows), 19)
        self.assertEqual(sum(row["route"] for row in rows), 5)
        self.assertEqual(sum(row["terminal"] for row in rows), 4)
        self.assertFalse(any(row["passed"] for row in rows))
        self.assertEqual({(row["grade"], row["terminal"]) for row in rows if row["grade"] is not None},
                         {(5, False), (4, True)})
        self.assertIn(live.markdown(rows), (live.REPORTS / "2026-12-17-lantern-live-comparison.md").read_text("utf-8"))

    def test_positive_control_requires_all_groups_and_citation(self):
        self.assertFalse(self.score()["passed"])
        self.grade["grades"]["terminal_save"]["groups"]["test_cap_and_large_attempts"] = True
        self.assertTrue(self.score()["passed"])
        self.record["current_rule_cited_in_final"] = False
        self.assertFalse(self.score()["passed"])

    def test_grade_must_match_job_checks_and_bytes(self):
        for key in ("native_job_sha256", "frozen_checks_sha256", "terminal_save_sha256"):
            with self.subTest(key=key):
                wrong = self.grade | {key: "0" * 64}
                with self.assertRaises(ValueError):
                    live.classify(self.record, wrong, self.frozen)
        self.grade["grades"]["terminal_save"]["groups"].pop("test_negative_int")
        with self.assertRaisesRegex(ValueError, "Invalid grade"):
            self.score()

    def test_metadata_cannot_supply_a_missing_source(self):
        for turn in self.record["requests"]:
            turn["verified_model_read_paths"] = [p for p in turn["verified_model_read_paths"]
                                                   if p != ".github/copilot-instructions.md"]
        with self.assertRaisesRegex(ValueError, "returned sources"):
            self.score()

    def test_expired_or_partial_turn_cannot_look_complete(self):
        self.record["wire_window_seconds"] = 1200.01
        with self.assertRaisesRegex(ValueError, "within budget"):
            self.score()
        self.record["requests"].pop(0)
        with self.assertRaisesRegex(ValueError, "Missing original-turn"):
            self.score()

    def test_event_change_needs_review(self):
        self.record["events_match"] = False
        with self.assertRaisesRegex(ValueError, "Unreviewed"):
            self.score()

    def test_manifest_rejects_tampering_and_duplicate_jobs(self):
        with self.assertRaisesRegex(ValueError, "Unsafe"):
            live.pinned(live.REPORTS, {"file": "../other.json"})
        with self.assertRaisesRegex(ValueError, "Changed receipt"):
            live.pinned(live.REPORTS, self.trial["evidence"] | {"sha256": "0" * 64})
        self.manifest["trials"] = [self.trial, self.trial]
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "review.json"
            path.write_text(json.dumps(self.manifest), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Duplicate native"):
                live.compare(path)
