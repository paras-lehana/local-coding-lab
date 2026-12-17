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

    def test_full_set_distinguishes_premature_text_and_final_answers(self):
        groups = comparison.load()
        for policy, score in (("auto", 4), ("required", 24)):
            subset = [row for key, row in groups.items() if key[0] == policy]
            self.assertEqual(sum(x["cases"] for x in subset), 24)
            self.assertEqual(sum(x["correct"] for x in subset), score)
        self.assertEqual(sum(x["same_stale_text"] for x in groups.values()), 20)
        self.assertEqual(sum(x["requests"] for x in groups.values()), 76)
        doc = comparison.REPORT.with_name(comparison.REPORT.name.replace("-native.json", ".md"))
        self.assertEqual(doc.read_text(encoding="utf8").count(comparison.markdown(groups)), 1)

    def test_claiming_an_identical_answer_requires_equal_digests(self):
        full = json.loads(comparison.REPORT.read_bytes())
        pair = full["policy_pairs"]["original-q6-plain-changed"]
        pair["required_text_sha256"] = "2" * 64
        with self.assertRaisesRegex(ValueError, "Early text"):
            comparison.summarize(full, json.loads(self.baseline))

    def test_render_and_hidden_file_state_must_match(self):
        full = json.loads(comparison.REPORT.read_bytes())
        profile = full["profiles"]["alternate-required-q8"]
        profile["cases"]["fenced-changed"]["calls"][0]["hashes"]["request"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "leaked"):
            comparison.summarize(full, json.loads(self.baseline))
        profile["hidden_state_equal"] = False
        with self.assertRaisesRegex(ValueError, "Unmatched input"):
            comparison.summarize(full, json.loads(self.baseline))
