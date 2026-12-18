"""Negative controls for the Remote SSH draft comparison."""
import json
import unittest

from scripts import verify_remote_drafts as study


class RemoteDraftTest(unittest.TestCase):
    def setUp(self):
        self.raw = study.REPORT.read_bytes()
        self.doc = json.loads(self.raw)
        self.first, self.selected, self.second, self.other = self.doc["windows"]

    def rejected(self, message):
        with self.assertRaisesRegex(ValueError, message):
            study.check(self.doc)

    def test_verified(self):
        self.assertEqual(study.sha(self.raw), study.SEAL)
        self.assertEqual(study.check(self.doc), (20, 8, 6))

    def test_tool_bytes_do_not_imply_a_save(self):
        draft = self.second["reads"][1]
        draft["file_at_result"] = draft["visible"]
        self.rejected("remote disk")

    def test_undo_must_keep_history(self):
        self.selected["reads"][-1]["revisions"].pop(-2)
        self.rejected("revision history")

    def test_fresh_tool_still_needs_fresh_bytes(self):
        self.first["reads"][-1]["tool_text"] = self.first["reads"][-2]["tool_text"]
        self.rejected("draft or tool text")

    def test_independent_routes(self):
        self.second["host"] = "A"
        self.rejected("pairing")

    def test_ssh_request_count(self):
        self.other["via_ssh"] -= 1
        self.rejected("SSH session")

    def test_selected_vs_open(self):
        self.other["reads"][1]["implicit_revision"] = False
        self.rejected("local and remote mismatch")

    def test_omitted_cleanup(self):
        self.doc["pilot_exclusions"][0]["temporary_removed"] = False
        self.rejected("cleanup")

    def test_reused_receipt(self):
        self.other["reads"][0]["question"] = self.first["reads"][0]["question"]
        self.rejected("request reuse")

    def test_no_inference_credit(self):
        self.doc["model_requests"] = 1
        self.rejected("collector")

    def test_timing(self):
        self.second["reads"][0]["check_to_request_ms"] = 0
        self.rejected("client timing")
