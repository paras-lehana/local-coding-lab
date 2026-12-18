"""Regression checks for the final two assignments and the twelve-task view."""
import unittest

from benchmarks.checks.ttl_fixed_lifetime import TTLCache
from scripts import compare_twelve_tasks as twelve
from scripts import verify_cache_streaming as study


class CacheAndStreamingTests(unittest.TestCase):
    def setUp(self):
        self.case = study.read(study.REPORT)
        self.proof = study.read(study.PROOF)
        self.profiles = self.case["profiles"]
        self.groups = study.read(twelve.REPORT)["configurations"]

    def test_delivery_and_replay(self):
        self.assertEqual(study.sha(study.REPORT.read_bytes()), study.SEAL)
        cells = study.check(self.case, self.proof)
        self.assertEqual(len(cells), 6)
        self.assertEqual(sum(map(len, cells.values())), 94)

    def test_twelve(self):
        self.assertEqual(twelve.derive(), study.read(twelve.REPORT))
        self.assertEqual(sum(r["visible"] for r in self.groups.values()), 69)
        self.assertEqual([self.groups[c]["strict"] for c in study.CONFIGS], [9, 5, 8, 7, 9, 4])

    def test_expired_before_eviction(self):
        now = [0]
        cache = TTLCache(2, 4, lambda: now[0])
        cache.put("a", None)
        now[0] = 1
        cache.put("b", False)
        self.assertIsNone(cache.get("a", True))
        now[0] = 4
        cache.put("c", 0)
        self.assertIs(cache.get("b", True), False)
        self.assertIs(cache.get("a", True), True)

    def test_replacement_reorders_same_key(self):
        now = [2**60]
        cache = TTLCache(2, 3, lambda: now[0])
        cache.put("a", 4)
        cache.put("b", 7)
        now[0] += 2
        cache.put("a", 6)
        now[0] += 1
        cache.put("c", 5)
        self.assertEqual(cache.get("a"), 6)
        self.assertIsNone(cache.get("b"))
        now[0] += 2
        self.assertIsNone(cache.get("a"))

    def test_invalid_constructor(self):
        for args in ((1, float("nan")), (True, 1), (1, None), (1, True)):
            with self.assertRaises(ValueError):
                TTLCache(*args, lambda: 0)

    def test_empty_is_not_a_score(self):
        m = study.scores(self.case)
        for i in (1, 4, 9):
            row = m[self.profiles[i]["request"]]
            self.assertEqual(len(row), 3)
            self.assertFalse(any("frozen" in field for field in row))

    def test_wrong_limit(self):
        self.profiles[4]["limit"] = 20000
        with self.assertRaisesRegex(ValueError, "no visible code"):
            study.binding(self.profiles[4], 4)

    def test_no_reviewer_credit(self):
        self.profiles[10]["source"] = self.case["reviewer"]
        with self.assertRaisesRegex(ValueError, "reviewer substitution"):
            study.scores(self.case)

    def test_fourth_block_only(self):
        self.profiles[11]["selected"] = 1
        with self.assertRaisesRegex(ValueError, "CSV selected source"):
            study.scores(self.case)

    def test_key_error_has_no_work_credit(self):
        m = study.cache(self.case, self.profiles[10]["source"])
        self.assertEqual(m["twelve_ttl_sizes_v1"], 0)
        self.assertNotIn("twelve_ttl_lines_512_v1", m)
        self.assertNotIn("twelve_ttl_nan_live_v1", m)

    def test_output_cost_remains(self):
        row = self.groups[study.CONFIGS[4]]
        self.assertEqual(row["seconds_without_output"], 3002.546)
        self.assertEqual(row["raw_behavior"], 8)
        self.assertEqual(row["raw_strict"], 7)
        self.assertEqual(row["raw_strict_within_1200"], 4)

    def test_missing_answer_protected(self):
        tasks = self.groups[study.CONFIGS[0]]["tasks"]
        tasks["csv_stream"]["raw"] = False
        with self.assertRaisesRegex(ValueError, "absent code"):
            twelve.summarize(tasks)

    def test_separate_settings(self):
        tasks = self.groups[study.CONFIGS[0]]["tasks"]
        tasks["ttl_lru"]["report"] = "other"
        with self.assertRaisesRegex(ValueError, "condition"):
            twelve.summarize(tasks)

    def test_clock_integrity(self):
        tag = self.profiles[0]["source"] + "-scale"
        self.case["results"][tag]["512"]["full-live-insert"]["line_events"] = 5
        with self.assertRaisesRegex(ValueError, "guest output"):
            study.packets(self.case)
