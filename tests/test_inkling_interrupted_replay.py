"""The December 18 interruption is evidence of dispatch only."""
import hashlib
import json
import unittest
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
KEY = "inkling32-lantern-final-request-cap128-whea124"
BASE = ROOT / "reports" / ("2026-12-18-" + KEY)
PART = ROOT / "catalog" / ("experiment-ledger-" + KEY + "-20261218.parts")


def read(path):
    return json.loads(path.read_bytes())


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class InklingInterruptedReplay(unittest.TestCase):
    def setUp(self):
        self.path = BASE.with_suffix(".json")
        self.report = read(self.path)
        self.attempt, = read(PART / "attempts-0001.json")["records"]

    def test_identical_input_and_command_distinct_termination(self):
        report = self.report
        prior = BASE.parent / report["matched_prior"]
        self.assertEqual(digest(prior), report["matched_prior_sha256"])
        first = read(prior)
        self.assertTrue(first["job_empty"])
        self.assertEqual(first["public_command"], report["public_command"])
        self.assertEqual(first["case"]["request_sha256"], report["request_sha256"])
        self.assertEqual(first["command_sha256"], report["native_argv_sha256"])
        for field in ("native_job_closed_receipt", "postflight_present", "clean_shutdown_established"):
            self.assertIs(report[field], False)
        self.assertTrue(report["cpu_only_observed"])
        for field in ("requested", "effective"):
            settings = self.attempt[field]
            command = json.loads(settings["server_args_json"])
            self.assertEqual(command, report["public_command"])
            for key, flag in (("context_checkpoints", "--ctx-checkpoints"),
                              ("context_tokens", "--ctx-size"), ("gpu_layers", "--gpu-layers"),
                              ("reasoning_budget", "--reasoning-budget")):
                self.assertEqual(settings[key], int(command[command.index(flag) + 1]))
            self.assertEqual(settings["context_checkpoints"], 2)

    def test_no_keepalive_credit(self):
        report = self.report
        comments = b":\n\n" * 4
        self.assertEqual(report["transport_bytes"], len(comments))
        self.assertEqual(report["response_body_sha256"], hashlib.sha256(comments).hexdigest())
        self.assertEqual(report["keepalive_comments"], 4)
        self.assertEqual(report["recorded_model_data_events"], 0)
        self.assertIsNone(report["quality_score"])
        self.assertFalse(report["editor_credit"])
        self.assertEqual(report["proposed_actions_executed"], 0)
        self.assertEqual(self.attempt["outcome"], "hardware-stopped")
        self.assertEqual(self.attempt["cohort"], "diagnostic")
        self.assertEqual(set(self.attempt["metrics"]), {
            "min_available_ram_bytes", "min_available_commit_bytes", "process_working_set_bytes",
            "process_private_commit_bytes", "request_dispatched_v1", "new_model_inference_v1",
            "admission_ram_bytes_v1",
        })
        self.assertEqual(self.attempt["evidence"], [
            {"path": self.path.relative_to(ROOT).as_posix(), "sha256": digest(self.path)}])
        proof = read(BASE.with_name(BASE.name + "-adoption.json"))
        self.assertEqual(proof["evidence_sha256"], digest(self.path))
        self.assertEqual(proof["preserved_attempt_seals"] + 1, proof["attempts"])
        self.assertEqual(proof["same_payload_repeat_attempts"], 1)
        self.assertEqual(proof["live_inkling_editor_workflows"], 0)

    def test_last_sample_precedes_boot_and_events(self):
        report = self.report
        self.assertEqual((report["bugcheck"], report["bugcheck_parameter_1"]), ("0x124", "0x0"))
        self.assertEqual(report["samples"], 112)
        self.assertGreater(report["memory_gib"]["ram_free_gib"], 3)
        self.assertLess(report["last_logged_input_progress"], report["full_prompt_tokens"])
        boot = datetime.fromisoformat(report["recorded_boot_utc"].replace("Z", "+00:00"))
        self.assertLess(datetime.fromisoformat(report["last_sample_utc"]), boot)
        events = report["new_stopping_records"]
        self.assertEqual({e["id"] for e in events}, {41, 46, 6008})
        self.assertTrue(all(datetime.fromisoformat(e["time"].replace("Z", "+00:00")) > boot
                            for e in events))
        self.assertEqual(report["prior_stops"] + len(events), report["total_stops"])
        self.assertEqual((report["reviewed_records"], report["total_stops"]), (86, 28))
