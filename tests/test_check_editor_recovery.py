"""Verify the private read checker with ordinary synthetic source files."""
import unittest

from scripts import check_editor_recovery as recovery


class EditorCheckTest(unittest.TestCase):
    """Verify the current tool return separately from the conversation."""

    def setUp(self) -> None:
        """Build a minimal request with a link and a different full rule."""
        self.call = dict(name="read_file", arguments='{"filepath":"a/r.md"}')
        self.msgs = [
            dict(role="user", content="Check a/r.md and follow RULE"),
            dict(role="assistant", tool_calls=[dict(id="1", function=self.call)]),
            dict(role="tool", tool_call_id="1", content="active"),
        ]

    def check(self) -> dict:
        """Use a saved file ending in CRLF, with no line break on return."""
        return recovery.audit({"messages": self.msgs}, "a/r.md",
                              "active\r\n", "withdrawn\n", ["RULE"])

    def test_read_and_hint(self) -> None:
        """Match source bytes and a saved rule without relying on a path."""
        self.assertTrue(self.check()["clean"])
        self.msgs[0]["content"] = "See rules.md"
        self.assertFalse(self.check()["clean"])

    def test_stale_history(self) -> None:
        """The latest read can match even with two stale attachments."""
        self.msgs[:0] = [dict(role=r, content="withdrawn")
                         for r in ("user", "tool")]
        result = self.check()
        self.assertTrue(result["latest_matches"])
        self.assertEqual(result["earlier_discarded"]["tool"], 1)
        self.assertEqual(result["earlier_discarded"]["user"], 1)
        self.assertFalse(result["clean"])

    def test_stale_result(self) -> None:
        """Fail closed on a truncated answer or an extra whitespace edit."""
        self.msgs[-1]["content"] = "active "
        self.assertFalse(self.check()["latest_matches"])

    def test_wrong_call(self) -> None:
        """Require the correct tool, call ID and target path."""
        self.call["arguments"] = '{"filePath":"other/a/r.md.tmp"}'
        with self.assertRaisesRegex(ValueError, "target"):
            self.check()
        self.call["arguments"] = '{"filePath":"root/a/r.md"}'
        self.assertTrue(self.check()["clean"])
        self.msgs[-1]["tool_call_id"] = "old"
        with self.assertRaisesRegex(ValueError, "match"):
            self.check()

    def test_overlapping_snapshots(self) -> None:
        """Refuse snapshots that would create a misleading substring hit."""
        with self.assertRaisesRegex(ValueError, "snapshot"):
            recovery.audit({"messages": self.msgs}, "a/r.md",
                           "active", "active version", [])

    def test_duplicate_key(self) -> None:
        """Reject a function argument object with two different paths."""
        self.call["arguments"] = '{"filepath":"other","filepath":"a/r.md"}'
        with self.assertRaises(ValueError):
            self.check()
