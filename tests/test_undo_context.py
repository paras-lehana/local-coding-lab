"""Negative controls for token counts and delivery across templates."""
import json
import unittest

from scripts import verify_undo_context as report


class CostTest(unittest.TestCase):
    """Treat sizing as conditional on intact delivery of instructions."""

    def setUp(self) -> None:
        """Load the sealed observations before each mutation."""
        self.raw = report.REPORT.read_bytes()
        self.doc = json.loads(self.raw)
        self.counts = self.doc["profiles"]["qwen4"]["counts"]

    def test_all_profiles(self) -> None:
        """Reproduce the table and the primary model count."""
        self.assertEqual(report.sha(self.raw), report.SEAL)
        rows = report.analyze(self.doc)
        self.assertEqual(len(rows), 58)
        self.assertIn(report.table(rows),
                      report.REPORT.with_suffix(".md").read_text("utf8"))
        self.assertEqual(len(report.summarize(rows)), 4)

    def test_missing_description(self) -> None:
        """Treat a cheaper render that lost a tool description as partial."""
        self.counts[0][3] -= 1
        rows = report.analyze(self.doc)
        qwen = next(r for r in rows if r["label"] == "qwen4")
        self.assertEqual(qwen["peaks"]["copilot-same"], "partial")

    def test_no_stale_file_allowed(self) -> None:
        """Fresh requests have no old bodies, including in the template."""
        self.counts[4][2] = 1
        with self.assertRaisesRegex(ValueError, "invalid render"):
            report.analyze(self.doc)

    def test_omitted_input(self) -> None:
        """Account for every first question and tool result."""
        self.counts.pop()
        with self.assertRaisesRegex(ValueError, "missing render"):
            report.analyze(self.doc)

    def test_rejected_profile(self) -> None:
        """A rejected request never becomes a zero-token pass."""
        self.counts[1] = None
        rows = report.analyze(self.doc)
        qwen = next(r for r in rows if r["label"] == "qwen4")
        self.assertEqual(qwen["peaks"]["copilot-same"], "reject")

    def test_wire_order(self) -> None:
        """Prevent reassigning counts to a different chat or client."""
        self.doc["wires"] = dict(reversed(self.doc["wires"].items()))
        with self.assertRaisesRegex(ValueError, "input order"):
            report.analyze(self.doc)

    def test_reply_reserve(self) -> None:
        """An exact fit passes while one extra token exhausts the slot."""
        peaks = {key + suffix: size for key in report.study.PROFILES
                 for suffix, size in (("-same", 8193), ("-new", 8192))}
        rows = [dict(slot=16384, isolated=False, peaks=peaks)]
        counts = report.summarize(rows)
        self.assertEqual(counts["continue"]["retained"], 0)
        self.assertEqual(counts["continue"]["fresh"], 1)
        self.assertEqual(counts["ssh-a"]["fresh"], 0)

    def test_headline_peaks(self) -> None:
        """Check headline figures and reply arithmetic in report order."""
        rows = report.analyze(self.doc)
        by_id = {r["label"]: r["peaks"] for r in rows}
        names = ("continue", "copilot", "ssh-a", "ssh-b")
        for label, peaks in [("qwen4", [1073, 14799, 37395, 29572]),
                             ("m13", [1220, 14947, 37543, 29720])]:
            self.assertEqual([by_id[label][n + "-new"] for n in names],
                             peaks)
        self.assertEqual([by_id["qwen4"][n + "-same"] for n in names],
                         [1449, 16604, 38898, 31092])
        self.assertEqual([by_id["qwen4"][n + "-new"]
                          + report.study.PROFILES[n][1] for n in names],
                         [9265, 22991, 53779, 45956])
