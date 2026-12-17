"""Exercise the isolated search-copy builder and verify recorded client evidence."""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import prepare_continue_search_comparison as prep
from scripts import verify_continue_search as view


class IsolatedCopy(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name)
        self.original = self.base / prep.NAME
        self.original.mkdir()
        self.destination = self.base / "separate"
        for filename in prep.PINS:
            path = self.original / filename
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(b"fixture-blob")
        self.bundle = self.original / prep.BUNDLE
        self.bundle.write_bytes(b'abc"--heading", abc')
        self.control = b"abc" + prep.ADDED + b'"--heading", abc'

    def test_copy_has_only_one_changed_file(self):
        initial = prep.inventory(self.original)
        with (patch.object(prep, "PINS", initial), patch.object(prep, "OFFSET", 3),
              patch.object(prep, "CONTROL_SHA256", view.sha(self.control.decode()))):
            result = prep.prepare(self.original, self.destination)
        self.assertEqual(result["files_changed_in_copy"], 1)
        self.assertEqual(prep.inventory(self.original), initial)
        self.assertEqual((self.destination / prep.NAME / prep.BUNDLE).read_bytes(), self.control)

    def test_unknown_build_is_rejected_before_any_copy(self):
        with self.assertRaisesRegex(ValueError, "build"):
            prep.prepare(self.original, self.destination)
        self.assertFalse(self.destination.exists())
        with self.assertRaisesRegex(ValueError, "bundle"):
            prep.control_bundle(self.bundle.read_bytes())

    def test_existing_or_nested_directory_refused(self):
        with self.assertRaises(FileExistsError):
            prep.prepare(self.original, self.original)
        with self.assertRaisesRegex(ValueError, "outside"):
            prep.prepare(self.original, self.original / "nested")

    def test_path_checks_before_modification(self):
        with (patch.object(prep, "PINS", prep.inventory(self.original)),
              patch.object(prep, "OFFSET", 5)):
            with self.assertRaisesRegex(ValueError, "position"):
                prep.prepare(self.original, self.destination)
        self.assertFalse(self.destination.exists())


class ContinueSearch(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(view.REPORT.read_bytes())

    def test_all_matched_visits(self):
        self.assertEqual(view.verify(self.data), {
            "known_positive_fixtures": 10, "search_hits": {"stock": 3, "control": 8},
            "exact_direct_reads": 22, "sessions": 22,
            "direct_program_checks": 24, "new_model_requests": 0})

    def test_search_cannot_substitute_for_direct_read(self):
        for variant in ("stock", "control"):
            row = self.data["observations"]["dirty"][variant]
            self.assertTrue(row["search_saved"])
            self.assertFalse(row["search_edited"])
            self.assertNotEqual(row["source_sha256"], row["view_sha256"])
            self.assertTrue(row["read_exact"])

    def test_late_matches_are_still_limited(self):
        for variant in ("stock", "control"):
            row = self.data["observations"]["large"]
            self.assertEqual(row["program"][variant]["raw_occurrences"], 50)
            self.assertEqual(row[variant]["returned_occurrences"], 19)
            self.assertTrue(row[variant]["warning"])

    def test_hidden_target_and_actual_absence_have_same_tool_text(self):
        cases = self.data["observations"]
        for k in view.HIDDEN:
            for v in ("stock", "control"):
                self.assertEqual(cases[k][v]["search_sha256"], cases["missing"][v]["search_sha256"])
                self.assertNotEqual(cases[k][v]["read_sha256"], cases["missing"][v]["read_sha256"])
            self.assertEqual(cases[k]["program"]["synthetic_only_hidden"]["raw_occurrences"], 1)

    def test_repeated_leaf_name_is_not_one_file(self):
        row = self.data["observations"]["names"]["control"]
        self.assertTrue(row["search_archive"] and row["search_saved"])
        self.assertEqual(row["target"], "active/rule.md")
        self.assertEqual(row["read_sha256"], self.data["observations"]["once"]["control"]["read_sha256"])

    def test_changed_evidence_fails(self):
        pair = self.data["observations"]["once"]
        pair["stock"]["search_sha256"] = pair["control"]["search_sha256"]
        with self.assertRaises(ValueError):
            view.verify(self.data)

    def test_hidden_controls_must_remain_separate(self):
        programs = self.data["observations"]["github"]["program"]
        programs["control"] = programs["synthetic_only_hidden"]
        with self.assertRaisesRegex(ValueError, "ripgrep"):
            view.verify(self.data)


if __name__ == "__main__":
    unittest.main()
