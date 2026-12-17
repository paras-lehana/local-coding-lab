"""Regression tests for exact read evidence, retries and the expanded live comparison."""
import json
import unittest
from collections import Counter
from copy import deepcopy

from scripts import compare_lantern_live as live
from scripts import review_lantern_reads as review


def pair(content, path="rule.md", identifier="a"):
    return [{"role": "assistant", "tool_calls": [{"id": identifier, "function": {
        "name": "read_file", "arguments": json.dumps({"filepath": path})}}]},
        {"role": "tool", "tool_call_id": identifier, "content": content}]


def stream(parts):
    items = [{"choices": [{"delta": {"tool_calls": [part]}, "finish_reason": None}]}
             for part in parts]
    items.append({"choices": [{"delta": {}, "finish_reason": "tool_calls"}]})
    return b"".join(b"data: " + json.dumps(x).encode() + b"\n\n" for x in items) + b"data: [DONE]\n\n"


class Repetition(unittest.TestCase):
    def test_identical_content_with_new_ids_is_a_repeat(self):
        keys = [review.followup_key(pair("सीमा", identifier=i)) for i in "abcd"]
        self.assertEqual(review.repeated_runs(keys), [(1, 4)])

    def test_changed_contents_and_casing_are_new_evidence(self):
        old = review.followup_key(pair("old"))
        for change in (None, review.followup_key(pair("new")), review.followup_key(pair("old", "RULE.md"))):
            self.assertEqual(review.repeated_runs([old, old, change, old, old]), [])

    def test_an_edit_or_multiple_calls_breaks_the_series(self):
        messages = pair("file")
        messages[0]["tool_calls"][0]["function"]["name"] = "edit_existing_file"
        self.assertIsNone(review.followup_key(messages))
        messages = pair("file")
        messages[0]["tool_calls"] *= 2
        self.assertIsNone(review.followup_key(messages))

    def test_mismatched_call_is_never_credited(self):
        messages = pair("file")
        messages[1]["tool_call_id"] = "different"
        self.assertIsNone(review.followup_key(messages))

    def test_complete_sse_and_fragments(self):
        parts = [{"index": 0, "id": "call1", "function": {"name": "read_file", "arguments": '{"file'}},
                 {"index": 0, "function": {"arguments": 'path":"docs/title.md"}'}}]
        raw = stream(parts)
        self.assertEqual(review.response_call(raw), ("call1", "docs/title.md"))
        with self.assertRaisesRegex(ValueError, "delimiter"):
            review.response_call(raw.split(b"data: [DONE]")[0])
        parts[-1]["index"] = 1
        with self.assertRaisesRegex(ValueError, "additional"):
            review.response_call(stream(parts))


class ArchivedTrials(unittest.TestCase):
    def test_cohort_keeps_every_profile_and_separates_missing_data(self):
        stored = json.loads(review.COHORT.read_bytes())
        self.assertEqual(review.cohort(), stored)
        models = stored["by_roster_id"]
        self.assertEqual({k: v["sessions"] for k, v in models.items()},
                         {"M26": 3, "M27": 5, "M52": 3, "M56": 11})
        self.assertEqual(models["M56"]["counts"]["route"], 5)
        self.assertEqual(models["M26"]["counts"]["route"], 2)
        trials = [row for model in models.values() for row in model["trials"]]
        self.assertEqual(len({row["job"] for row in trials}), 22)
        self.assertEqual(sum(row["identical_read_run"] is None for row in trials), 17)
        self.assertEqual(sum(row["identical_read_run"] or 0 for row in trials), 66)

    def setUp(self):
        self.data = json.loads(review.RECEIPTS.read_bytes())

    def test_original_nineteen_kept_separately(self):
        rows = live.compare(review.MANIFEST)
        self.assertEqual(rows[:19], live.compare())
        self.assertEqual(len(rows), 22)
        self.assertEqual([sum(x[k] for x in rows) for k in ("linked", "route", "terminal", "changed", "passed")],
                         [8, 7, 4, 3, 0])
        self.assertEqual(Counter(x["model"] for x in rows[19:]), {"Inkling-2-Mini": 3})
        self.assertTrue(all(x["wall"] >= 1200 and not x["terminal"] for x in rows[19:]))

    def test_new_reads_have_distinct_count_from_retries(self):
        rows = review.audit(self.data)
        self.assertEqual(sorted(x["repeats"] for x in rows), [6, 8, 9, 10, 33])
        self.assertEqual([sum(x[k] for x in rows)
                          for k in ("total_reads", "later_calls", "userless_retries", "explicit_error")],
                         [83, 51, 15, 3])
        self.assertAlmostEqual(sum(x["later_wire_seconds"] for x in rows), 104.563)
        self.assertEqual(sum(x["total_reads"] - x["original_scored"] for x in rows), 4)

    def test_foreign_or_altered_followup_fails(self):
        for field in ("next_request_sha256", "returned_sha256"):
            x = deepcopy(self.data)
            next(iter(x["returns"].values()))[-1][field] = "0" * 64
            with self.assertRaises(ValueError):
                review.audit(x)

    def test_scored_table_reproduces(self):
        published = review.RECEIPTS.with_suffix(".md").read_text("utf8")
        self.assertEqual(published.count(live.markdown(live.compare(review.MANIFEST))), 1)


if __name__ == "__main__":
    unittest.main()
