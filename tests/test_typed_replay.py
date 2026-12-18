"""Check original scores, stricter replays, reviewer examples and deadlines."""
import unittest

from scripts import compare_ten_tasks as ten
from scripts import verify_typed_replay as replay


class TypedReplayTest(unittest.TestCase):
    """Read only the sealed evidence. No response code runs during testing."""

    def setUp(self):
        self.study = replay.read(replay.REPORT)
        self.proof = replay.read(replay.PROOF)
        self.results = self.study["results"]
        self.rows = self.study["profiles"]
        self.groups = replay.read(ten.REPORT)["configurations"]

    def test_mapping(self):
        self.assertEqual(replay.sha(replay.REPORT.read_bytes()), replay.SEAL)
        cells = replay.check(self.study, self.proof)
        self.assertEqual(len(cells), 6)
        self.assertEqual(sum(map(len, cells.values())), 90)

    def test_ten_tasks(self):
        self.assertEqual(ten.derive(), replay.read(ten.REPORT))
        self.assertEqual([self.groups[k]["behavior"] for k in replay.CONFIGS],
                         [9, 5, 8, 7, 9, 4])

    def test_extra_start_changes_verdict(self):
        checks = self.results["added-case3-js_pool-barrier"]["checks"]
        self.assertEqual(checks[1]["started"], [0, 1, 2, 3])
        self.assertEqual(replay.trace(checks), 3)
        checks[1]["passed"] = True
        with self.assertRaisesRegex(ValueError, "trace result"):
            replay.trace(checks)

    def test_shape_before_release(self):
        checks = self.results["added-ctrl-pool-barrier"]["checks"]
        self.assertEqual(replay.trace(checks), 2)
        self.assertEqual(checks[2]["beforeRelease"], "pending")
        self.assertEqual(checks[2]["outcome"], "sentinel")

    def test_modified_receipt(self):
        self.study["receipts"]["ctrl-pool"]["active_job_processes"] = 1
        with self.assertRaisesRegex(ValueError, "isolated execution"):
            replay.scores(self.study)

    def test_compiler_and_runtime(self):
        m = replay.scores(self.study)[self.rows[5]["request"]]
        self.assertFalse(replay.passed("ts_validation", m))
        self.assertTrue(m["typed_ts_loaded_v1"])
        self.assertFalse(m["typed_ts_strict_v1"])
        self.assertEqual(m["typed_ts_more_v1"] + m["typed_ts_base_v1"], 37)

    def test_no_runtime_credit_for_load_failure(self):
        m = replay.scores(self.study)[self.rows[11]["request"]]
        self.assertFalse(m["typed_ts_loaded_v1"])
        self.assertNotIn("typed_ts_more_v1", m)
        self.assertNotIn("typed_ts_base_v1", m)

    def test_deadlines(self):
        row = self.groups[replay.CONFIGS[4]]
        self.assertEqual((row["raw_behavior"], row["raw_behavior_within_1200"]), (7, 4))
        self.assertEqual(row["deadline"], 21600)

    def test_relabel_resume(self):
        self.rows[6]["resumed"] = False
        with self.assertRaisesRegex(ValueError, "lineage"):
            replay.bind_profiles(self.study)

    def test_resumed_working_set(self):
        self.rows[6]["resident_max_bytes"] = self.rows[8]["resident_max_bytes"]
        with self.assertRaisesRegex(ValueError, "working set"):
            replay.bind_profiles(self.study)

    def test_revised_answer_not_substituted(self):
        self.study["edits"]["size"]["original"] = self.study["edits"]["size"]["source"]
        with self.assertRaisesRegex(ValueError, "edit separation"):
            replay.extra_checks(self.study)

    def test_silent_retries(self):
        group = self.groups[replay.CONFIGS[2]]
        self.assertTrue(group["mixed_residency"])
        group["tasks"]["js_pool"]["resumed"] = False
        with self.assertRaises(ValueError):
            ten.summarize(group["tasks"])

    def test_joint_pool_success(self):
        row = replay.scores(self.study)[self.rows[1]["request"]]
        self.assertFalse(replay.passed("js_pool", row))
        row["typed_pool_order_v1"] = 4
        self.assertTrue(replay.passed("js_pool", row))
        row["typed_pool_clean_v1"] = False
        self.assertFalse(replay.passed("js_pool", row))

    def test_truncated_task_list(self):
        row = self.groups[replay.CONFIGS[1]]["tasks"]
        row.pop("dag")
        with self.assertRaisesRegex(ValueError, "task set"):
            ten.summarize(row)

    def test_repeated_request(self):
        row = self.groups[replay.CONFIGS[1]]["tasks"]
        row["js_merge"]["request"] = row["js_pool"]["request"]
        with self.assertRaisesRegex(ValueError, "mixed requests"):
            ten.summarize(row)
