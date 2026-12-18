"""Regression checks for SQLite reply selection, workload and scoring."""
import unittest

from benchmarks.checks import sql_scale as fixture
from scripts import compare_seven_tasks as seven
from scripts import verify_sql_scale as audit


class SQLScaleTest(unittest.TestCase):
    """Exercise the public evidence without executing candidate SQL."""

    def setUp(self):
        self.study = audit.read(audit.REPORT)
        self.proof = audit.read(audit.PROOF)
        self.original = self.study["profiles"][0]
        self.gemma = self.study["profiles"][10]
        self.query = self.study["results"][self.original["source"]]

    def test_ledger(self):
        self.assertEqual(audit.sha(audit.REPORT.read_bytes()), audit.SEAL)
        cells = audit.check(self.study, self.proof)
        self.assertEqual(len(cells), 55)
        self.assertEqual(sum(map(len, cells.values())), 403)

    def test_shared_query_preserves_both_origins(self):
        rows = self.study["profiles"][12:]
        self.assertEqual(len({p["source"] for p in rows}), 48)
        self.assertEqual(len({p["request"] for p in rows}), 49)

    def test_verified_queries(self):
        self.assertEqual(seven.derive(), audit.read(seven.REPORT))

    def test_host_cannot_execute_candidate(self):
        with self.assertRaisesRegex(RuntimeError, "isolated guest"):
            fixture.measure(fixture.REPORT, "SELECT 1", {}, False)

    def test_workload_boundaries(self):
        for size in fixture.SIZES:
            report = fixture.customers(size)
            self.assertEqual(len(report["expected"]), size)
            self.assertEqual(report["expected"][:4],
                             [[1, 2, -9, 13], [2, 2, -5, 21],
                              [3, 2, -1, 33], [4, 0, 0, None]])
            cases = fixture.bookings(size)
            self.assertEqual(len(cases["tables"]["bookings"]), size * 8)
            self.assertEqual(len(cases["expected"]), size * 2)
            self.assertEqual(cases["expected"][0], ["room-000", -100, -75])
            self.assertEqual(cases["expected"][1], ["room-000", -74, -69])
        with self.assertRaises(ValueError):
            fixture.workload(fixture.ISLANDS, 12)

    def test_names_can_fail_independently(self):
        item = self.study["profiles"][7]
        result = self.study["results"][item["source"]]
        self.assertTrue(all(result["frozen"]))
        self.assertTrue(all(r["values"] and not r["names"]
                            for r in result["scale"].values()))
        self.assertFalse(audit.passed(result))

    def test_three_drafts(self):
        a, b, c = [self.study["results"][k] for k in self.gemma["variants"]]
        case = "duplicate_item_and_refund_values"
        self.assertFalse(a["holdout"][case]["executed"])
        for draft in (b, c):
            self.assertEqual(
                draft["holdout"][case]["first_actual_rows"][0][2], 1370)
            self.assertFalse(audit.passed(draft))
        tie = "greatest_id_tie"
        self.assertEqual([v["holdout"][tie]["first_actual_rows"][0][3]
                          for v in (b, c)], [8, 9])

    def test_first_selection(self):
        self.gemma["source"] = self.gemma["variants"][-1]
        with self.assertRaisesRegex(ValueError, "selected block"):
            audit.scores(self.study)

    def test_packet_mismatch(self):
        self.query["frozen"][0] = False
        with self.assertRaisesRegex(ValueError, "guest output"):
            audit.scores(self.study)

    def test_missing_index_arm(self):
        self.query["scale"].pop("32-indexed")
        with self.assertRaisesRegex(ValueError, "paired coverage"):
            audit.validate_output(self.query, fixture.REPORT,
                                  audit.read(audit.EXTRA)["fixture"])

    def test_invalid_work(self):
        self.query["scale"]["8-plain"]["ticks"] += 1
        with self.assertRaisesRegex(ValueError, "work counter"):
            audit.validate_output(self.query, fixture.REPORT,
                                  audit.read(audit.EXTRA)["fixture"])

    def test_no_work_for_rejected_sql(self):
        result = self.study["results"][self.gemma["source"]]
        cells = audit.metrics(self.gemma, result, True)
        self.assertFalse(any("_work_" in name for name in cells))
        self.assertEqual(cells["sql_report_scale_executed_v1"], 0)

    def test_separate_deadlines(self):
        row = audit.read(seven.REPORT)["configurations"][audit.CONFIGS[4]]
        self.assertEqual(row["deadline"], 21600)
        self.assertEqual(row["behavior"], 7)
        self.assertEqual(row["raw_behavior_within_1200"], 3)
        row["tasks"]["sql_islands"]["deadline"] = 1200
        with self.assertRaisesRegex(ValueError, "mixed cohort"):
            seven.summarize(row["tasks"])

    def test_distinct_reviewer_improvement(self):
        review = audit.read(audit.REVIEW)
        self.assertEqual(audit.sha(audit.REVIEW.read_bytes()), audit.REVIEW_SEAL)
        ticks = audit.revisions(self.study, review)
        self.assertEqual(ticks["original"]["32-plain"], 97700)
        self.assertEqual(ticks["one_pass"]["32-plain"], 10200)
        self.assertEqual(ticks["one_pass"]["32-indexed"], 9700)
        review["variants"]["original"] = review["variants"]["one_pass"]
        with self.assertRaisesRegex(ValueError, "authored variants"):
            audit.revisions(self.study, review)

    def test_preserve_outcome(self):
        self.proof["selected"][self.original["request"]]["prior_outcome"] = ""
        with self.assertRaisesRegex(ValueError, "ledger mapping"):
            audit.check(self.study, self.proof)
