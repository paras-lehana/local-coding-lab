"""Tests for the initial prior-answer format pair, including the resource stop."""
from copy import deepcopy
import json
import unittest

from scripts import compare_protected_path_history as comparison


class HistoryComparison(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.trial = json.loads(comparison.INITIAL.read_bytes())
        cls.interrupted = comparison.STOP.read_bytes()
        cls.baseline = comparison.BASE.read_bytes()

    def test_documented_initial_table(self):
        table = comparison.initial_table()
        self.assertEqual(table.count("| Correct "), 2)
        self.assertEqual(table.count("| Old marker |"), 5)
        self.assertEqual(table.count("| No grade |"), 1)
        doc = comparison.INITIAL.with_name(comparison.INITIAL.name.replace("-native.json", ".md"))
        self.assertEqual(doc.read_text(encoding="utf8").count(table), 1)

    def test_unscored_stop_cannot_be_replaced(self):
        trial = deepcopy(self.trial)
        trial["profiles"]["original-auto-q6"]["cases"]["plain-missing"]["quality_grade"] = 0
        with self.assertRaisesRegex(ValueError, "interruption"):
            comparison.first_pair(trial, self.interrupted, self.baseline)
        with self.assertRaisesRegex(ValueError, "source receipt"):
            comparison.first_pair(self.trial, self.interrupted + b" ", self.baseline)

    def test_reject_different_render_or_substituted_bytes(self):
        row = "original-auto-q4"
        trial = deepcopy(self.trial)
        trial["profiles"][row]["cases"]["fenced-missing"]["calls"][0]["hashes"]["render"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "rendered prompts"):
            comparison.first_pair(trial, self.interrupted, self.baseline)
        trial = deepcopy(self.trial)
        trial["profiles"][row]["cases"]["plain-missing"]["return_digest"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "file bytes"):
            comparison.first_pair(trial, self.interrupted, self.baseline)

    def test_partial_pair_cannot_claim_complete_results(self):
        with self.assertRaisesRegex(ValueError, "Incomplete campaign"):
            comparison.summarize(self.trial, json.loads(self.baseline))
