"""Check the cross-frontend comparison and common ways to overstate it."""
import unittest

from scripts import verify_flash_strata_editor as study


class FlashFrontendTest(unittest.TestCase):
    def setUp(self):
        self.data = study.read(study.REPORT)

    def test_coverage(self):
        groups = study.verify(self.data)
        self.assertIn("| picker | Strata | 53,640 | 40 | 0 | 43 | 44 | 44 |", study.coverage(groups))

    def test_changed_parameter(self):
        self.data["rows"]["picker"]["A11"]["params_equal"] = False
        with self.assertRaises(ValueError):
            study.verify(self.data)

    def test_stale_file(self):
        self.data["rows"]["picker"]["B29"]["checks"]["files"] -= 1
        with self.assertRaises(ValueError):
            study.verify(self.data)

    def test_unmatched_control(self):
        self.data["rows"]["first"]["A11"]["bare"] += 1
        with self.assertRaises(ValueError):
            study.verify(self.data)

    def test_no_answer_credit(self):
        self.data["answers"] = 1
        with self.assertRaises(ValueError):
            study.verify(self.data)
