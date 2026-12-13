"""Exercise merge receipt validation without executing generated code."""
import json
import unittest

from scripts.review_js_merge_checks import CHECKS, review


def receipt(checks: list[dict]) -> dict:
    return {"status": "exited", "returncode": 0, "stdout": json.dumps({
        "passed": sum(x["passed"] for x in checks), "total": len(checks), "checks": checks,
    })}


class JavaScriptMergeArchiveTests(unittest.TestCase):
    def test_distinguishes_call_time_immutability_and_deep_copy(self):
        observations = [{"label": title, "passed": key != "deep_clone_left_only"}
                        for key, title in CHECKS.items()]
        result = review(receipt(observations))
        self.assertEqual(result["passed"], 7)
        self.assertTrue(result["checks"]["inputs_unchanged"])
        self.assertFalse(result["checks"]["deep_clone_left_only"])

    def test_equal_score_does_not_accept_reordered_checks(self):
        observations = [{"label": title, "passed": True} for title in CHECKS.values()]
        observations[1], observations[2] = observations[2], observations[1]
        with self.assertRaisesRegex(ValueError, "Malformed or incomplete"):
            review(receipt(observations))

    def test_incomplete_receipt_cannot_be_a_perfect_score(self):
        observations = [{"label": title, "passed": True} for title in list(CHECKS.values())[:-1]]
        with self.assertRaisesRegex(ValueError, "Malformed or incomplete"):
            review(receipt(observations))
