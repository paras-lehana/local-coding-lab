"""Regression tests for real instruction routes, repetition and token budgeting."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest

from scripts import check_continue_progress as monitor
from scripts import continue_linked_rules as flow
from scripts import measure_qwen4_request as measure
from scripts import verify_continue_routes as verify


def call(i, path="AGENTS.md", text="same"):
    """Return an assistant request paired to exactly one result."""
    return [
        {"role": "assistant", "tool_calls": [{"id": str(i), "function": {
            "name": "read_file", "arguments": json.dumps({"filepath": path}),
        }}]},
        {"role": "tool", "tool_call_id": str(i), "content": text},
    ]


class ProgressTests(unittest.TestCase):
    def test_three_and_four_warn_only_once(self):
        rows = sum((call(i) for i in range(4)), [])
        summary = monitor.inspect(rows)
        self.assertEqual(summary["matched_read_results"], 4)
        self.assertEqual(summary["repeated_reads"],
                         [{"at_message": 6, "read_error": False}])

    def test_intervening_messages_reset(self):
        for op in ({"role": "user", "content": "read again"},
                   {"role": "assistant", "content": "progress"},
                   {"role": "assistant", "tool_calls": [{
                       "function": {"name": "edit_existing_file"},
                       "id": "edit",
                   }]}):
            rows = call(1) + call(2) + [op] + call(3)
            self.assertFalse(monitor.inspect(rows)["repeated_reads"])

    def test_updated_or_different_files_reset(self):
        for third in (call(3, text="same\n"), call(3, path="archive/AGENTS.md")):
            rows = call(1) + call(2) + third
            self.assertFalse(monitor.inspect(rows)["repeated_reads"])
        self.assertEqual(monitor.inspect(call(1) + call(2, text="updated"))[
            "different_results_at"], [4])

    def test_duplicate_or_mismatched_ids_never_earn_credit(self):
        for rows in (call(1) * 3, call(1) + call(2) + call(3)):
            rows[-1]["tool_call_id"] = "wrong"
            self.assertFalse(monitor.inspect(rows)["repeated_reads"])

    def test_no_content_or_path_in_diagnostic(self):
        body = "read_file failed with the message: private phrase"
        report = monitor.inspect(sum((call(i, "sensitive/path", body)
                                      for i in range(3)), []))
        self.assertTrue(report["repeated_reads"][0]["read_error"])
        for text in ("private phrase", "sensitive/path"):
            self.assertNotIn(text, json.dumps(report))


class InstructionTests(unittest.TestCase):
    def test_resolve_all_frozen_cases(self):
        for case in flow.CASES:
            for turn in (0, 1):
                files = flow.snapshot(case, bool(turn))
                reads = []
                for name in verify.sequence(case, "linked", turn):
                    self.assertEqual(flow.route(reads, files), name)
                    text = (files[name].decode() if name in files else
                            'File "docs/rules/current.md" does not exist')
                    reads.append((name, text))
                self.assertIsNone(flow.route(reads, files))

    def test_no_unapproved_link_or_ambiguous_route(self):
        for path in ("../AGENTS.md", "/etc/passwd", "https://example.org/",
                     "docs/rules/current.md", "docs/rules/../../bad.md"):
            with self.assertRaises(ValueError):
                flow.links(flow.MAIN, f"[first]({path})")

    def test_error_required_before_following_fallback(self):
        files = flow.snapshot("moved", True)
        history = [(p, files[p].decode()) for p in (
            flow.MAIN, flow.COPILOT, flow.CLAUDE)]
        with self.assertRaisesRegex(ValueError, "absence"):
            flow.route(history + [(flow.PRIMARY, " ")], files)

    def test_unchanged_code_and_late_rule(self):
        original = flow.snapshot("buried", False)
        after = flow.snapshot("buried", True)
        self.assertEqual(original[flow.CODE], after[flow.CODE])
        self.assertGreater(after[flow.PRIMARY].index(b"1,800"), 100000)
        self.assertNotIn(b"2,000", after[flow.PRIMARY])


class BudgetTests(unittest.TestCase):
    def test_budgets_are_independent_of_length(self):
        counter = lambda _: (b"test", [1, 2, 3, 4])
        result = measure.estimate(counter, {"max_tokens": 7}, 10)
        self.assertEqual(result["remaining"], -1)
        for value in (True, 0, -2, 0.5):
            with self.assertRaises(ValueError):
                measure.estimate(counter, {"max_tokens": value}, 10)

    def test_arguments_are_decoded_without_changing_input(self):
        packet = {"messages": call(0)}
        before = deepcopy(packet)
        normalized = measure.normalize(packet)
        self.assertEqual(packet, before)
        fn = normalized[0]["tool_calls"][0]["function"]
        self.assertEqual(fn["arguments"], {"filepath": "AGENTS.md"})

    def test_unverified_settings_rejected(self):
        for key in ("chat_template_kwargs", "reasoning_effort", "tool_choice"):
            with self.assertRaises(ValueError):
                measure.normalize({"messages": call(3), key: "different"})
        with self.assertRaises(ValueError):
            measure.normalize({"messages": [{"role": "user", "content": []}]})

    def test_untrusted_template_not_executed(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "fake.jinja"
            path.write_bytes(b"{{ hello }}")
            with self.assertRaisesRegex(ValueError, "Unsupported"):
                measure.read_template(path)


class CapturedEvidenceTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(verify.REPORT.read_bytes())

    def test_all_sessions_and_turns(self):
        summary = verify.verify(self.data)
        self.assertEqual(summary["sessions"], 25)
        self.assertEqual(summary["requests"], 214)
        self.assertEqual(summary["tool_returns"], 164)
        self.assertEqual(summary["actual_inference_requests"], 0)

    def test_intentional_triplicate_starts_after_second_user(self):
        repeats = [s for s in self.data["sessions"] if s["series"] == "repeat"]
        self.assertEqual(len(repeats), 2)
        for row in repeats:
            alerts = [m["progress"]["repeated_reads"] for m in row["requests"]]
            self.assertFalse(any(alerts[:9]))
            self.assertTrue(all(alerts[9:]))

    def test_withdrawal_cannot_silently_reuse_old_rule(self):
        row = next(s for s in self.data["sessions"] if s["case"] == "withdrawn")
        row["requests"][-1]["path"] = flow.PRIMARY
        with self.assertRaises(ValueError):
            verify.verify_session(row)

    def test_late_span_must_match_content_and_line_range(self):
        row = next(s for s in self.data["sessions"] if s["series"] == "range")
        row["requests"][11]["span"] = [2201, 2204]
        with self.assertRaises(ValueError):
            verify.verify_session(row)

    def test_missing_revision_and_mixed_request_evidence_fail(self):
        changed = next(s for s in self.data["sessions"] if s["case"] == "changed")
        changed["after"] = changed["before"]
        with self.assertRaisesRegex(ValueError, "Source version"):
            verify.verify_session(changed)
        self.data["calibration"][0]["input_tokens"] += 1
        with self.assertRaisesRegex(ValueError, "Calibration"):
            verify.verify_calibration(self.data)

    def test_changed_rules_are_not_assumed_to_refresh(self):
        row = next(s for s in self.data["sessions"] if s["case"] == "agents")
        row["requests"][-1]["fresh"] = [flow.MAIN]
        with self.assertRaisesRegex(ValueError, "Auto-loaded"):
            verify.verify_session(row)

    def test_history_and_closure_are_required(self):
        row = self.data["sessions"][0]
        for key in ("closed", "unchanged_events"):
            with self.assertRaisesRegex(ValueError, "Session proof"):
                verify.verify_session(dict(row, **{key: False}))
        row["requests"][-1]["tool_results"] -= 1
        with self.assertRaisesRegex(ValueError, "Lost"):
            verify.verify_session(row)


class TitleTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(verify.TITLES.read_bytes())

    def test_one_title_after_greeting(self):
        self.assertEqual(verify.verify_titles(self.data),
                         {"sessions": 2, "foreground": 6, "title_calls": 1})

    def test_different_greeting_cannot_be_a_control(self):
        control = self.data["runs"]["disabled"]
        control["main"][0]["render_sha256"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "foreground"):
            verify.verify_titles(self.data)

    def test_title_does_not_count_as_first_answer(self):
        self.data["runs"]["default"]["titles"][0]["after_main_done"] = False
        with self.assertRaisesRegex(ValueError, "auxiliary"):
            verify.verify_titles(self.data)

    def test_stale_content_cannot_verify_new_policy(self):
        main = self.data["runs"]["default"]["main"]
        main[-1]["read_sha256"] = flow.sha(verify.origin_files("agents", False)[flow.MAIN])
        with self.assertRaisesRegex(ValueError, "New rule"):
            verify.verify_titles(self.data)
