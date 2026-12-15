"""Protect the distinction between missing, partial and terminal counts."""
from typing import Any, Dict
import unittest

from scripts.review_draft_stream import review_stream


def event(second: float, **fields: Any) -> Dict[str, Any]:
    """Return one captured event in the Prism chat stream shape."""
    return {"seconds": second, "event": {
        "id": "single-capture", "model": "owned-test-model",
        "system_fingerprint": "pinned-build",
        "choices": [{"index": 0, "finish_reason": None}],
    } | fields}


class DraftStreamTests(unittest.TestCase):
    def test_missing_timing_is_unknown(self) -> None:
        """A legacy interrupted stream has unknown counts."""
        result = review_stream([event(0.1), event(0.2)])
        self.assertEqual(result["counter_snapshots"], 0)
        self.assertIsNone(result["last_snapshot"])
        self.assertIsNone(result["finish_reason"])

    def test_zero_counters_are_observed(self) -> None:
        """A blocked draft head can report zero proposals explicitly."""
        timings = {"predicted_n": 1, "draft_n": 0, "draft_n_accepted": 0}
        result = review_stream([event(0.1, timings=timings)])
        self.assertEqual(result["last_snapshot"],
                         {"generated": 1, "drafted": 0, "accepted": 0})
        self.assertIsNone(result["terminal_snapshot"])

    def test_partial_snapshots_are_cumulative(self) -> None:
        """Repeated telemetry reports do not get added together."""
        progress = {"predicted_n": 3, "draft_n": 6, "draft_n_accepted": 2}
        result = review_stream([event(0.1, timings=progress),
                                event(0.2, timings=progress)])
        self.assertEqual(result["counter_snapshots"], 2)
        self.assertEqual(result["last_snapshot"]["drafted"], 6)
        self.assertEqual(
            result["timeline"],
            [{"seconds": second, "generated": 3, "drafted": 6, "accepted": 2}
             for second in (0.1, 0.2)],
        )
        self.assertIsNone(result["terminal_snapshot"])
        self.assertFalse(result["done_marker_seen"])

    def test_usage_chunk_can_carry_terminal_counts(self) -> None:
        """An empty-choice usage chunk can contain the final counters."""
        usage = {"predicted_n": 5, "draft_n": 8, "draft_n_accepted": 4}
        result = review_stream([
            event(0.1),
            event(0.2, choices=[{"index": 0, "finish_reason": "length"}]),
            event(0.2, choices=[], timings=usage),
            {"terminal": "[DONE]"},
        ])
        self.assertEqual(result["finish_reason"], "length")
        self.assertTrue(result["done_marker_seen"])
        self.assertEqual(result["terminal_snapshot"]["accepted"], 4)

    def test_rejects_inconsistent_telemetry(self) -> None:
        """Invalid counters and streams cannot yield a speed claim."""
        valid = {"predicted_n": 3, "draft_n": 6, "draft_n_accepted": 2}
        first = event(0.1, timings=valid)
        invalid = [
            event(0.2, id="different-capture"),
            event(0.2, timings=valid | {"draft_n_accepted": 7}),
            event(0.2, timings=valid | {"draft_n_accepted": True}),
            event(0.2, timings=valid | {"draft_n": 5}),
            event(0.2, timings={"predicted_n": 3, "draft_n": 6}),
        ]
        for bad in invalid:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                review_stream([first, bad])


if __name__ == "__main__":
    unittest.main()
