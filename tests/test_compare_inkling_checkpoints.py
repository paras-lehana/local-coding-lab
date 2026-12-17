"""A speed comparison needs matching work and evidence of actual reuse."""
from copy import deepcopy
from pathlib import Path
import json
import unittest

from scripts import compare_inkling_checkpoints as trial


class InklingCheckpoints(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = json.loads(trial.BASE.read_bytes())
        cls.current = json.loads(trial.TRIAL.read_bytes())

    def test_cold_and_warm_are_separate(self):
        rows = trial.load()
        self.assertEqual(len(rows), 4)
        self.assertEqual([row["after"]["cached"] for row in rows], [0, 1123, 1273, 1376])
        self.assertEqual([row["after"]["reevaluated"] for row in rows], [1127, 154, 107, 137])
        self.assertAlmostEqual(sum(row["after"]["wall"] for row in rows[1:]), 179.078)
        report = Path(trial.REPORTS) / "2026-12-17-inkling32-lantern-live-cache.md"
        self.assertIn(trial.markdown(rows), report.read_text(encoding="utf-8"))

    def test_unmatched_calls_end_the_comparison(self):
        data = deepcopy(self.current)
        data["all_wire_attempts"][2]["tools"][0]["file"] = "unexpected"
        self.assertEqual(len(trial.paired_rows(self.base, data)), 2)
        data["baseline_comparison"][1]["same_except_generated_ids"] = False
        with self.assertRaisesRegex(ValueError, "No matched"):
            trial.paired_rows(self.base, data)

    def test_native_restore_must_match_usage(self):
        data = deepcopy(self.current)
        data["cache_history"][1]["restored_token_positions"] = []
        with self.assertRaisesRegex(ValueError, "restore"):
            trial.paired_rows(self.base, data)
        data = deepcopy(self.current)
        data["completed_prefills"][1]["tokens"] += 1
        with self.assertRaisesRegex(ValueError, "token counts"):
            trial.paired_rows(self.base, data)

    def test_first_wire_and_profile_must_match(self):
        data = deepcopy(self.current)
        data["requests"][0]["request_sha256"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "opening request"):
            trial.paired_rows(self.base, data)
        with self.assertRaisesRegex(ValueError, "native_ctx"):
            trial.paired_rows(self.base, self.current | {"native_ctx": 4096})

    def test_larger_slot_retains_the_question(self):
        table = trial.context_markdown()
        self.assertIn("| 3,072 | 296 MiB | No | 0 / 1,577 |", table)
        self.assertIn("| 4,096 | 328 MiB | Yes | 1,595 / 1,781 |", table)
        report = Path(trial.REPORTS) / "2026-12-17-inkling32-lantern-live-cache.md"
        self.assertIn(table, report.read_text(encoding="utf-8"))

    def test_reject_unmatched_file_and_unbound_user(self):
        larger = json.loads(trial.LARGER.read_bytes())
        altered = deepcopy(larger)
        altered["exact_tool_returns_by_request"]["src/retry.py"]["file_sha256"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "file returns"):
            trial.context_pair(self.current, altered)
        larger["all_wire_attempts"][5]["original"] = False
        with self.assertRaisesRegex(ValueError, "user turn"):
            trial.context_pair(self.current, larger)
