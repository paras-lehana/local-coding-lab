"""Exercise the archived TypeScript receipt validator with synthetic records."""
import json
import unittest

from scripts.review_typescript_pagination_checks import LABELS, review


def outcome(failed: dict[str, str]) -> dict:
    """Build a synthetic, normally exited checker receipt."""
    rows = [{"label": label, "passed": label not in failed} for label in LABELS]
    for row in rows:
        if row["label"] in failed:
            row["error"] = failed[row["label"]]
    return {"status": "exited", "returncode": 0, "stdout": json.dumps({
        "passed": sum(row["passed"] for row in rows), "total": len(rows), "checks": rows,
    })}


class TypeScriptArchiveReviewTests(unittest.TestCase):
    def test_failed_compile_does_not_erase_runtime_passes(self):
        result = review(outcome({LABELS[0]: "error TS2322\nerror TS2322"}))
        self.assertEqual(result["compiler_diagnostic_codes"], ["TS2322"])
        self.assertFalse(result["strict_compilation_passed"])
        self.assertEqual(result["runtime_passed"], 25)

    def test_reject_cases_keep_their_original_meaning(self):
        result = review(outcome({"reject 0": "Error: incorrect result", "reject 9": "TypeError: bad call"}))
        self.assertEqual(result["checks_passed"], 24)
        self.assertFalse(result["invalid_inputs"]["null"])
        self.assertFalse(result["invalid_inputs"]["fractional-number"])
        self.assertTrue(result["invalid_inputs"]["unsafe-integer-string"])
        self.assertEqual(result["runtime_type_errors"], 1)

    def test_misordered_receipt_is_rejected_with_the_same_totals(self):
        raw = outcome({})
        checks = json.loads(raw["stdout"])
        checks["checks"][1], checks["checks"][2] = checks["checks"][2], checks["checks"][1]
        raw["stdout"] = json.dumps(checks)
        with self.assertRaisesRegex(ValueError, "Malformed or incomplete"):
            review(raw)

    def test_nonterminal_receipt_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "did not exit normally"):
            review({**outcome({}), "status": "timed_out"})
