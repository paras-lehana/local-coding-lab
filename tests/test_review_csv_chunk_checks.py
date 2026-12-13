"""Regression controls for the archive-only CSV review."""
import json
import unittest

from scripts import review_csv_chunk_checks as subject


def outcome(failures=()):
    indices = set(failures)
    rows = []
    for index, text in enumerate(subject.cases()):
        for j, _ in enumerate(subject.partitions(text)):
            label = f"CSV {index} split {j}"
            ok = label not in indices
            rows.append({"label": label, "passed": ok} if ok else {"label": label, "passed": ok,
                        "error": "TypeError: object of type 'list_iterator' has no len()"})
    return {"status": "exited", "returncode": 0,
            "stdout": json.dumps({"total": len(rows), "checks": rows,
                                  "passed": sum(row["passed"] for row in rows)})}


class CsvArchiveReview(unittest.TestCase):
    def test_all_frozen_partitions_accounted_for(self):
        report = subject.review(outcome())
        self.assertEqual(report["checks_total"], 120)
        self.assertEqual(report["all_partitions_pass_input_count"], 12)
        self.assertEqual(report["scenarios"]["basic final record"]["interior_splits_total"], 2)
        self.assertEqual(report["scenarios"]["empty input"]["interior_splits_total"], 0)

    def test_whole_and_chunk_failures_are_separate(self):
        report = subject.review(outcome({"CSV 1 split 4", "CSV 2 split 0", "CSV 0 split 2"}))
        self.assertEqual(report["passing_whole_but_failed_split_input_count"], 2)
        self.assertEqual(report["failing_whole_but_passing_split_input_count"], 1)
        self.assertTrue(report["scenarios"]["basic final record"]["whole_chunk_passed"])
        self.assertEqual(report["scenarios"]["basic final record"]["interior_splits_passed"], 1)
        self.assertEqual(report["scenarios"]["empty input"]["repeat_partition_disagreements"], 1)
        self.assertEqual(report["len_on_iterator_failures"], 3)

    def test_receipt_cannot_drop_or_reorder_frozen_cases(self):
        original = outcome()
        for change in ("swap", "drop"):
            raw = json.loads(original["stdout"])
            checks = raw["checks"]
            if change == "swap":
                checks[1], checks[0] = checks[0], checks[1]
            else:
                checks.pop()
                raw["passed"] = raw["total"] = len(checks)
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, "frozen CSV"):
                subject.review(original | {"stdout": json.dumps(raw)})

    def test_isolated_failure_is_ungraded(self):
        with self.assertRaisesRegex(ValueError, "did not exit normally"):
            subject.review({"status": "timeout", "returncode": -9})
