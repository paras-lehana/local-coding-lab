"""Guard the distinction between index delivery and actual disk state."""
import json
import unittest

from scripts import editor_index as index
from scripts import verify_editor_index as verify


class IndexChecks(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(verify.REPORT.read_bytes())

    def test_full_replay(self):
        self.assertEqual(verify.check(self.data), 4)

    def test_history(self):
        self.data["windows"][0]["results"][4]["prior_tools"] = 1
        with self.assertRaisesRegex(ValueError, "history"):
            verify.check(self.data)

    def test_missing_on_disk(self):
        self.data["windows"][1]["results"][3]["on_disk"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "removed"):
            verify.check(self.data)

    def test_unknown_result(self):
        with self.assertRaisesRegex(ValueError, "unverified"):
            index.classify("A matching policy may exist.")

    def test_revision_swap(self):
        self.data["windows"][0]["results"][3]["returned"] = "overwrite"
        with self.assertRaisesRegex(ValueError, "removed"):
            verify.check(self.data)
