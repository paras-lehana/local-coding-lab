"""Reject mixed sources, altered traces and incomplete guest records."""
from __future__ import annotations

import copy
import unittest

from scripts import verify_archived_invoices as review


class ArchiveChecks(unittest.TestCase):
    """Verify supplemental stock and invoice evidence without inference."""

    @classmethod
    def setUpClass(cls):
        cls.study = review.read(review.REPORT)
        cls.fixtures = [
            review.read(review.REPORT.parent / f"2026-12-14-{name}.json")
            for name in review.BASES
        ]

    def test_source_and_selected_cells(self):
        self.assertEqual(review.sha(review.REPORT.read_bytes()), review.SEAL)
        groups = review.check(self.study, review.read(review.PROOF))
        self.assertEqual(list(groups), list(review.CONFIGS))
        self.assertTrue(all(len(g) == 22 for g in groups.values()))

    def test_helper_bypass_is_detected(self):
        outputs = self.study["results"]["control-multi_file"]["supplement"]
        result = review.invoice(outputs["bypass"], self.fixtures[1]["fixtures"])
        self.assertEqual(result["correct_cents"], 5)
        self.assertEqual(result["all_requirements"], 0)

    def test_bad_subtotal_fails(self):
        outputs = self.study["results"]["control-multi_file"]["supplement"]
        sample = copy.deepcopy(outputs["reference"])
        sample["cases"]["subcent_rows"]["calls"][0]["value"] = "0.00"
        with self.assertRaisesRegex(ValueError, "changed amount"):
            review.invoice(sample, self.fixtures[1]["fixtures"])

    def test_stock_after_rejection_is_checked(self):
        raw = self.study["results"]["control-inventory_fix"]["supplement"]
        value = copy.deepcopy(raw["reference"])
        seq = value["scenarios"]["rollback_then_retry"]["sequential"]
        seq["mixed_sku_overbook"]["resulting_stock"]["a"] = 99
        with self.assertRaisesRegex(ValueError, "transaction"):
            review.inventory(value, self.fixtures[0]["scenarios"])

    def test_wrong_old_pin_fails(self):
        row = self.study["profiles"][0].copy()
        row["old_response_pin"] = False
        with self.assertRaisesRegex(ValueError, "native pin"):
            review.history(row)

    def test_wrong_guest_or_frozen_grade_fails(self):
        study = copy.deepcopy(self.study)
        row = study["profiles"][0]
        row["original_grade"]["passed"] -= 1
        with self.assertRaisesRegex(ValueError, "historical grade"):
            review.scores(study)
        study["results"][row["request"]]["frozen"][0] = False
        with self.assertRaisesRegex(ValueError, "guest output"):
            review.scores(study)


if __name__ == "__main__":
    unittest.main()
