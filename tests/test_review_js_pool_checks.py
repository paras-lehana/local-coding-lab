"""Test archive scoring and preserve absent worker-pool verdicts."""
import json
import unittest

from scripts.review_js_pool_checks import LABELS, review


def receipt(labels: tuple[str, ...]) -> dict:
    checks = [{"label": name, "passed": name != "compile/load"} for name in labels]
    return {"status": "exited", "returncode": 0, "stdout": json.dumps({
        "passed": sum(check["passed"] for check in checks), "total": len(checks), "checks": checks,
    })}


class JavaScriptPoolReceiptTests(unittest.TestCase):
    def test_a_full_ordered_receipt_has_a_numeric_score(self):
        result = review(receipt(LABELS))
        self.assertEqual(result["disposition"], "full-verdict")
        self.assertEqual(result["passed"], 11)

    def test_clean_process_exit_with_empty_stdout_has_no_grade(self):
        result = review({"status": "exited", "returncode": 0, "stdout": ""})
        self.assertEqual(result["disposition"], "missing-verdict")
        self.assertIsNone(result["passed"])

    def test_single_load_failure_has_no_behavior_denominator(self):
        result = review(receipt(("compile/load",)))
        self.assertEqual(result["disposition"], "compile-or-load-failed")
        self.assertIsNone(result["total"])

    def test_partial_check_list_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Missing, extra or reordered"):
            review(receipt(LABELS[:-1]))
