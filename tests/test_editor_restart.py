"""Check restart and elapsed-time evidence without launching VS Code."""
from __future__ import annotations

import json
import unittest

from scripts import verify_editor_restart as audit


class RestartTests(unittest.TestCase):
    """A fresh chat, a process exit and a new profile are different."""

    def setUp(self):
        self.data = json.loads(audit.REPORT.read_bytes())
        self.series = self.data["series"]
        self.first, self.reused, self.fresh = self.series["windows"]

    def test_report_and_read_count(self):
        self.assertEqual(audit.sha(audit.REPORT.read_bytes()), audit.SEAL)
        self.assertEqual(audit.check(self.data), 17)

    def test_exit_is_required(self):
        self.series["closures_before_reopen"] = False
        with self.assertRaisesRegex(ValueError, "restart evidence"):
            audit.check(self.data)

    def test_reused_profile_is_required(self):
        self.reused["profile_evidence"] = self.fresh["profile_evidence"]
        with self.assertRaisesRegex(ValueError, "identity or closure"):
            audit.check(self.data)

    def test_delayed_control_must_be_longer(self):
        self.data["wait_seconds"][0] = min(self.series["elapsed_seconds"])
        with self.assertRaisesRegex(ValueError, "time control"):
            audit.check(self.data)

    def test_reused_history_is_not_a_new_chat(self):
        self.first["results"][-1]["prior_tools"] = 1
        with self.assertRaisesRegex(ValueError, "transition"):
            audit.check(self.data)

    def test_old_bytes_must_match_exactly(self):
        self.first["results"][1]["content"] = "a" * 64
        with self.assertRaisesRegex(ValueError, "unexpected tool bytes"):
            audit.check(self.data)

    def test_disk_must_still_be_empty(self):
        self.reused["results"][0]["on_disk"] = "a" * 64
        with self.assertRaisesRegex(ValueError, "disk state"):
            audit.check(self.data)


if __name__ == "__main__":
    unittest.main()
