"""Contracts for the offline tuning plan and paired trial reader."""
import copy
import json
from pathlib import Path
import unittest

from scripts.tune_local import EFFORTS, memory_plan, plan, summarize


class TuningTests(unittest.TestCase):
    def test_each_comparison_has_one_changed_factor(self):
        for name in EFFORTS:
            for cards in range(3):
                seen = {}
                for row in plan(name, cards):
                    self.assertNotIn(row["id"], seen)
                    self.assertEqual(row["status"], "not-tried")
                    if row["reference"]:
                        start = seen[row["reference"]]
                        self.assertEqual(sum(v != start[k] for k, v in row["settings"].items()), 1)
                    seen[row["id"]] = row["settings"]
                self.assertEqual("tensor" in seen, cards >= 2)
                self.assertEqual("cache-512" in seen, cards >= 1 and
                                 name in ("qwen4", "mellum-instruct", "mellum-thinking"))

    def test_effort_is_model_specific(self):
        self.assertFalse(any(r["settings"]["effort"] == "high" for r in plan("bonsai2")))
        self.assertEqual({r["settings"]["effort"] for r in plan("mellum-instruct")}, {"native"})
        with self.assertRaises(ValueError):
            plan("muse", -1)

    def test_memory_plan_advances_to_fitting_scope(self):
        shared = dict(qualified=True, ram_floor_gib=5, resident_limit_gib=3,
                      startup_margin_gib=1, commit_floor_gib=8,
                      job_commit_limit_gib=1.5, commit_margin_gib=1,
                      vram_floor_mib=0, gpu_allocation_mib=0)
        document = {
            "snapshot": dict(ram_free_gib=9.8, commit_available_gib=10.8, vram_free_mib=5700),
            "scopes": [
                dict(shared, id="needs-more-ram", resident_limit_gib=5),
                dict(shared, id="unchecked-gpu", qualified=False),
                dict(shared, id="bounded-cpu"),
            ],
        }
        result = memory_plan(document)
        self.assertEqual(result["next_scope"], "bounded-cpu")
        self.assertEqual(result["scopes"][0]["shortfall"], {"ram_free_gib": 1.2})
        self.assertEqual(result["scopes"][1]["status"], "unqualified")
        document["snapshot"]["commit_available_gib"] = 10.49
        self.assertIsNone(memory_plan(document)["next_scope"])
        document["snapshot"]["commit_available_gib"] = float("nan")
        with self.assertRaises(ValueError):
            memory_plan(document)

    def setUp(self):
        report = Path(__file__).resolve().parents[1] / "reports/2026-12-28-qwen4-paired.json"
        self.data = json.loads(report.read_bytes())

    def test_does_not_turn_incomplete_stream_into_speed(self):
        rows = summarize(self.data)["paired_trials"]
        self.assertEqual(len(rows), 7)
        self.assertIsNone(rows[-1]["arms"]["port"]["seconds"])
        self.assertIn("markup", rows[-1]["arms"]["q4"]["review"])
        self.assertEqual(rows[1]["arms"]["port"]["cached"], 0)

    def test_fail_closed(self):
        for key, value in [("input_sha256", "mismatch"), ("wall_seconds", float("nan"))]:
            data = copy.deepcopy(self.data)
            data["arms"][0]["turns"][0][key] = value
            with self.assertRaises(ValueError):
                summarize(data)
        with self.assertRaises(ValueError):
            summarize({"arms": self.data["arms"][:-1]})
        with self.assertRaises(ValueError):
            summarize({"arms": self.data["arms"] * 2})
        self.data["arms"][0]["job_closed"] = False
        with self.assertRaises(ValueError):
            summarize(self.data)
