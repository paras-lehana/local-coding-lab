"""Risk checks report file sizes without inspecting or printing content."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts.check_continue_read_risk import inspect_path


class ContinueSizeTest(unittest.TestCase):
    def test_measured_boundary_conditions(self):
        with tempfile.TemporaryDirectory() as scratch:
            file = Path(scratch) / "आज.md"
            for size, verdict in (
                (0, "empty-result-ambiguous"), (1, "within-byte-limit"),
                (100000, "within-byte-limit"), (100001, "prefix-only-risk"),
                (1000000, "prefix-only-risk"), (1000001, "one-space-risk"),
            ):
                with self.subTest(size=size):
                    with file.open("wb") as handle:
                        handle.truncate(size)
                    with patch.object(Path, "open", side_effect=AssertionError("file opened")):
                        self.assertEqual(inspect_path(file), {"file": str(file), "bytes": size, "closed_read": verdict})

    def test_unknown_paths(self):
        with tempfile.TemporaryDirectory() as scratch:
            for p in [Path(scratch), Path(scratch) / "missing"]:
                self.assertEqual(inspect_path(p)["closed_read"], "unverified")
                self.assertIsNone(inspect_path(p)["bytes"])
            with patch.object(Path, "lstat", side_effect=PermissionError):
                self.assertEqual(inspect_path(Path(scratch))["closed_read"], "unverified")
