"""Verify exact tool receipts separately from pre-send editor contents."""
import json
import unittest

from scripts import verify_editor_drafts as audit


class DraftTest(unittest.TestCase):
    """Keep automatically saved files, visible text and disk evidence separate."""

    def setUp(self):
        self.doc = json.loads(audit.REPORT.read_bytes())
        self.default, self.off, self.copilot, self.cont, self.selected, self.other = self.doc["windows"]

    def test_sealed(self):
        self.assertEqual(audit.sha(audit.REPORT.read_bytes()), audit.SEAL)
        self.assertEqual(audit.check(self.doc), 22)

    def test_unrelated_save(self):
        self.default["unrelated_at_request"] = self.default["unrelated_before"]
        with self.assertRaisesRegex(ValueError, "wrong boundary"):
            audit.check(self.doc)

    def test_false_is_distinct_from_default(self):
        self.off["save_before_send"] = "default"
        with self.assertRaisesRegex(ValueError, "save setting"):
            audit.check(self.doc)

    def test_unsaved_read_does_not_require_disk_update(self):
        self.cont["reads"][1]["file_at_result"] = self.cont["reads"][1]["visible"]
        with self.assertRaisesRegex(ValueError, "disk state"):
            audit.check(self.doc)

    def test_editor_newline(self):
        self.copilot["reads"][1]["tool_text"] = self.cont["reads"][1]["tool_text"]
        with self.assertRaisesRegex(ValueError, "returned bytes"):
            audit.check(self.doc)

    def test_active_selection_is_a_separate_source(self):
        self.selected["reads"][3]["implicit_revision"] = False
        with self.assertRaisesRegex(ValueError, "selection attachment"):
            audit.check(self.doc)

    def test_history(self):
        self.copilot["reads"][4]["prior"].pop()
        with self.assertRaisesRegex(ValueError, "history"):
            audit.check(self.doc)

    def test_visible_selection(self):
        self.other["selection_regions"][1] = 0
        with self.assertRaisesRegex(ValueError, "selection control"):
            audit.check(self.doc)

    def test_failed_pilots_remain_excluded(self):
        self.doc["pilot_exclusions"].pop()
        with self.assertRaisesRegex(ValueError, "excluded pilots"):
            audit.check(self.doc)

    def test_fixture(self):
        for stage in audit.buf.STAGES:
            self.assertEqual(audit.buf.identify(stage.visible()), stage.editor)
        with self.assertRaises(ValueError):
            audit.buf.identify("Revision LANTERN_OVERWRITE")


if __name__ == "__main__":
    unittest.main()
