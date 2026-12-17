"""Rebuild the fixtures. Ensure a previous line cannot earn exact citation credit."""
import json
import unittest
from unittest.mock import patch
from contextlib import redirect_stdout
from io import StringIO

from scripts import check_continue_span as check
from scripts import verify_continue_line_ranges as study


class SpanChecks(unittest.TestCase):
    def test_all_observed_spans(self):
        outcomes = {}
        for case, bounds in study.RANGES.items():
            if bounds:
                _, source = study.sources(case)
                _, received = study.comparison(case, source)
                result = check.assess(source, received, *bounds)
                outcomes[case] = result["status"]
                self.assertEqual(result["verified"], case in {"dirty", "early", "cut", "sparse"})
        self.assertEqual(outcomes["beyond"], "outside-source")
        self.assertEqual(sum(x == "extra-leading-lf" for x in outcomes.values()), 4)

    def test_outside_source_has_priority_over_last_line_match(self):
        for response in (b"secret", b"\nsecret", b"", b" "):
            self.assertEqual(check.assess(b"one\nsecret", response, 3, 3)["status"], "outside-source")
            self.assertFalse(check.assess(b"one\nsecret", response, 2, 3)["verified"])

    def test_no_trimming_or_hidden_repair(self):
        s = "first\nआज  \nend".encode("utf-8")
        self.assertTrue(check.assess(s, "आज  ".encode("utf-8"), 2, 2)["verified"])
        self.assertFalse(check.assess(s, "आज".encode("utf-8"), 2, 2)["verified"])
        self.assertFalse(check.assess(b"x\r\ny", b"x\ny", 1, 2)["verified"])
        self.assertFalse(check.assess(b"x\n", b"", 2, 2)["verified"])
        self.assertFalse(check.assess(b" ", b" ", 1, 1)["verified"])

    def test_version_matters(self):
        disk, view = study.sources("dirty")
        _, received = study.comparison("dirty", view)
        self.assertTrue(check.assess(view, received, 1, 2)["verified"])
        self.assertEqual(check.assess(disk, received, 1, 2)["status"], "mismatch")

    def test_invalid_input(self):
        for start, end in ((0, 1), (4, 2), (True, 2), (1, 1.0)):
            with self.assertRaises(ValueError):
                check.assess(b"line", b"line", start, end)
        with self.assertRaises(UnicodeDecodeError):
            check.assess(b"line", b"\xff", 1, 1)

    def test_output_contains_metadata_only(self):
        with (patch("sys.argv", ["check", "source", "answer", "1", "1"]),
              patch.object(check, "read_regular", side_effect=[b"private", b"private"]),
              redirect_stdout(StringIO()) as stream):
            self.assertEqual(check.main(), 0)
        self.assertNotIn("private", stream.getvalue())
        self.assertTrue(json.loads(stream.getvalue())["verified"])


class EvidenceChecks(unittest.TestCase):
    def test_paired_sources_and_results(self):
        data = json.loads(study.REPORT.read_bytes())
        self.assertEqual(study.verify(data), dict(sessions=12, in_bounds=8, byte_exact=4,
                                                  extra_leading_lf=4, past_end_repeated_final_line=True,
                                                  native_attempts=0))
        rows = {row["case"]: row for row in data["observations"]}
        for first, second in (("million", "million-whole"), ("closed", "whole"),
                              ("early", "cut"), ("sparse", "sparse-whole")):
            self.assertEqual(rows[first]["disk_sha256"], rows[second]["disk_sha256"])
        self.assertEqual(rows["short"]["tool_sha256"], rows["beyond"]["tool_sha256"])

    def test_modified_range_and_replacement_text_fail(self):
        data = json.loads(study.REPORT.read_bytes())
        row = next(x for x in data["observations"] if x["case"] == "beyond")
        row["lines"] = [3, 3]
        with self.assertRaisesRegex(ValueError, "operation"):
            study.verify(data)
        row["lines"] = [4, 4]
        row["tool_sha256"] = study.sha(b"")
        with self.assertRaisesRegex(ValueError, "observed content"):
            study.verify(data)


if __name__ == "__main__":
    unittest.main()
