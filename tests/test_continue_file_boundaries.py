"""Check the recorded Continue transport independently of model behavior."""
import json
import unittest

from scripts.verify_continue_file_boundaries import OBSERVED, fixture, verify


class FileBoundaryTest(unittest.TestCase):
    def setUp(self):
        self.report = json.loads(OBSERVED.read_bytes())

    def row(self, group, case):
        return next(r for r in self.report["observations"] if r["group"] == group and r["fixture"] == case)

    def test_all_conditions(self):
        self.assertEqual(verify(self.report), {
            "sessions": 15, "tool_messages": 15, "explicit_length_errors": 3, "one_space_messages": 5,
            "replacement_characters_at_end": 2, "whole_open_documents": 2, "native_attempts": 0,
        })

    def test_same_file_in_both_views(self):
        for case in ("100001", "utf8"):
            with self.subTest(case=case):
                self.assertEqual(fixture("sparse", case), fixture("sparse-open", case))
                self.assertNotEqual(self.row("sparse", case)["tool_content_sha256"],
                                    self.row("sparse-open", case)["tool_content_sha256"])

    def test_cut_inside_codepoint(self):
        data = fixture("sparse", "utf8")
        self.assertEqual(data[99999:100002], "ज".encode())
        self.assertEqual(len(data[:100000].decode(errors="replace").encode()), 100002)
        self.assertFalse(data[:100000].endswith(b"tail-712!"))

    def test_no_guessing_from_whitespace(self):
        rows = [self.row("file-state", name) for name in ("empty", "space", "access")]
        self.assertEqual(len({r["tool_content_sha256"] for r in rows}), 1)
        self.assertEqual(len({r["file_sha256"] for r in rows}), 3)

    def test_reject_unverified_permissions(self):
        self.row("file-state", "access")["original_permissions_restored"] = False
        with self.assertRaisesRegex(ValueError, "permissions"):
            verify(self.report)

    def test_reject_prefix_as_whole(self):
        self.row("sparse", "100001")["returned_whole_file"] = True
        with self.assertRaisesRegex(ValueError, "full read"):
            verify(self.report)

    def test_reject_limit_as_returned_file(self):
        self.row("dense", "100000")["explicit_token_limit"] = None
        with self.assertRaisesRegex(ValueError, "token ceiling"):
            verify(self.report)

    def test_reject_inference_credit(self):
        self.report["native_attempts"] = 1
        with self.assertRaisesRegex(ValueError, "model credit"):
            verify(self.report)
