"""Bounded section lookup and exact-byte return tests on synthetic files."""
from __future__ import annotations

import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import lantern_section_cases as task
from scripts import locate_continue_section as locator


class SectionTests(unittest.TestCase):
    def test_beyond_cutoff(self):
        for case in ("late", "examples", "alternate"):
            source = task.workspace(case)[task.route.PRIMARY]
            rule = task.route.materials()["variants/changed-rule.md"].rstrip(b"\n")
            self.assertGreater(source.index(rule), 100_000)
            plan = locator.locate(source, task.TITLE)
            self.assertEqual(plan["status"], "ready")
            self.assertEqual(plan["size"], len(rule))
            self.assertEqual(locator.verify(source, task.TITLE, plan, rule), "exact")

    def test_missing_and_duplicate(self):
        for case, reason in (("conflict", "ambiguous"), ("absent", "missing")):
            source = task.workspace(case)[task.route.PRIMARY]
            result = locator.locate(source, task.TITLE)
            self.assertEqual(result["status"], reason)
            self.assertNotIn("start", result)

    def test_same_size_replacement(self):
        first, second = [task.workspace("race", v)[task.route.PRIMARY] for v in (False, True)]
        self.assertEqual(len(first), len(second))
        plan = locator.locate(first, task.TITLE)
        self.assertEqual(locator.verify(second, task.TITLE, plan, b""), "changed")

    def test_whole_file_digest(self):
        body = b"# Rule\nCorrect\n# Other\nA"
        plan = locator.locate(body, "Rule")
        self.assertEqual(locator.verify(body[:-1] + b"B", "Rule", plan,
                                        b"# Rule\nCorrect"), "changed")

    def test_subheading(self):
        source = b"## Timing\nnew\n### Exception\nkeep\n\n## More\nexclude"
        plan = locator.locate(source, "Timing")
        self.assertEqual((plan["start"], plan["end"]), (1, 4))
        self.assertEqual(locator.verify(source, "Timing", plan,
                                        b"## Timing\nnew\n### Exception\nkeep"), "exact")

    def test_fenced_headings(self):
        for fence in ("~~~~", "````"):
            source = f"{fence}md\n# Rule\n{fence[:3]}\n# Rule\n{fence}\n# Rule ###\nnew".encode()
            self.assertEqual(locator.locate(source, "Rule")["start"], 6)

    def test_unclosed_fence(self):
        with self.assertRaises(ValueError):
            locator.locate(b"# Heading\nvalue\n~~~\n# Heading", "Heading")

    def test_line_bounds(self):
        self.assertEqual(locator.locate(b"# One\n\n# Two", "One")["status"], "empty")
        for body in (b"x" * 8200, b"a\n" * 80):
            self.assertEqual(locator.locate(b"# One\n" + body, "One")["status"], "oversize")

    def test_utf8_and_crlf(self):
        body = "\ufeff## नियम\r\nसीमा ५\r\n# Other\r\n".encode()
        plan = locator.locate(body, "नियम")
        self.assertEqual(plan["status"], "ready")
        expected = body.split(b"\n#")[0]
        self.assertEqual(locator.verify(body, "नियम", plan, expected), "exact")
        self.assertNotEqual(locator.verify(body, "नियम", plan,
                                            expected.replace(b"\r", b"")), "exact")

    def test_damaged_input(self):
        for source in (b"\x00", b"\xff", b"\r# Rule", b"x" * (locator.MAX_FILE + 1)):
            with self.assertRaises(ValueError):
                locator.locate(source, "Rule")

    def test_mismatched_plan(self):
        text = b"# Key\nvalue"
        plan = locator.locate(text, "Key")
        for edited in (dict(plan, end=20), dict(plan, span_sha256="0" * 64)):
            self.assertEqual(locator.verify(text, "Key", edited, text), "invalid-plan")
        self.assertEqual(locator.verify(text, "Other", plan, text), "invalid-plan")
        self.assertNotEqual(locator.verify(text, "Key", plan, text + b" "), "exact")

    def test_allow_only_named_markdown(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / ".claude").mkdir()
            (root / ".claude/CLAUDE.md").write_bytes(b"# Key\nvalue")
            self.assertEqual(locator.read_approved(root, ".claude/CLAUDE.md"), b"# Key\nvalue")
            for name in ("../secret.md", "/tmp/input.md", "C:/test.md", "a\\b.md",
                         "bad.md:stream", "./input.md", "a//b.md", "sample.env", ""):
                with self.assertRaises(ValueError):
                    locator.read_approved(root, name)

    def test_hardlink_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "a.md").write_bytes(b"# One\nvalue")
            os.link(root / "a.md", root / "b.md")
            with self.assertRaises(ValueError):
                locator.read_approved(root, "b.md")

    def test_no_file_body_in_cli_output(self):
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / "README.md").write_bytes(b"# Project\nprivate-marker")
            with patch("sys.argv", ["locate", folder, "README.md", "Project"]), \
                    patch("builtins.print") as output:
                self.assertEqual(locator.main(), 0)
            text = output.call_args.args[0]
            self.assertNotIn("private-marker", text)
            self.assertEqual(json.loads(text)["start"], 1)


if __name__ == "__main__":
    unittest.main()
