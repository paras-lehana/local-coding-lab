"""Tests for open document transport receipts, independent of editor automation."""
import json
import unittest

from scripts import verify_continue_unsaved_sources as audit


class BufferReview(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(audit.REPORT.read_bytes())
        self.cases = {row["case"]: row for row in self.data["observations"]}

    def test_published_sessions(self):
        self.assertEqual(audit.verify(self.data), dict(
            sessions=6, matches_editor=5, matches_disk=3, first_request_markers=0, model_requests=0))

    def test_equal_sizes_distinct_content(self):
        clean, draft, saved, undo = (self.cases[k] for k in ("clean", "dirty", "saved", "undo"))
        self.assertEqual(clean["tool_bytes"], draft["tool_bytes"])
        self.assertEqual(clean["tool_sha256"], undo["tool_sha256"])
        self.assertEqual(draft["tool_sha256"], saved["tool_sha256"])
        self.assertNotEqual(clean["tool_sha256"], draft["tool_sha256"])
        self.assertEqual(draft["disk_at_read_sha256"], clean["disk_at_read_sha256"])

    def test_saved_copy_cannot_substitute_for_editor_buffer(self):
        row = self.cases["dirty"]
        row["tool_sha256"] = row["disk_at_read_sha256"]
        with self.assertRaisesRegex(ValueError, "tool"):
            audit.verify(self.data)

    def test_long_prefix_is_insufficient(self):
        row = self.cases["long"]
        view = audit.texts("long")[-1]
        self.assertGreater(len(view), 100000)
        row["tool_sha256"] = audit.digest(view[:100000])
        row["tool_bytes"] = 100000
        with self.assertRaisesRegex(ValueError, "tool"):
            audit.verify(self.data)

    def test_claim_of_automatic_context_is_rejected(self):
        self.cases["undo"]["first_request_has_marker"] = True
        with self.assertRaisesRegex(ValueError, "session"):
            audit.verify(self.data)

    def test_cleared_draft_is_distinct_from_disk_and_from_space(self):
        row = self.cases["erased"]
        self.assertEqual(row["tool_sha256"], audit.digest(b" "))
        self.assertEqual(row["editor_expected_sha256"], audit.digest(b""))
        self.assertNotEqual(row["disk_at_read_sha256"], row["tool_sha256"])

    def test_read_receipts_are_unique(self):
        self.cases["long"]["request_sha256"] = self.cases["clean"]["request_sha256"]
        with self.assertRaisesRegex(ValueError, "receipts"):
            audit.verify(self.data)


if __name__ == "__main__":
    unittest.main()
