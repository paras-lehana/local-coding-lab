"""Verify context reserve, frozen inputs and partial evidence without inference."""
from __future__ import annotations

import argparse
import copy
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch

from scripts import run_context_ladder_candidate as controller


class ContextLadderTests(unittest.TestCase):
    """Test observed-input contracts rather than mirroring implementation."""

    def profile(self, context: int = 16384) -> dict:
        """Read the actual planned telemetry control for capacity checks."""
        return controller.lab.read_json(controller.ROOT / "profiles" /
                                        f"dhir-2b-q4-cpu-{context}-telemetry.json")

    def props(self, context: int = 16384) -> dict:
        """Represent the fields genuinely returned by the inspected server."""
        return {"default_generation_settings": {"n_ctx": context},
                "total_slots": 1}

    def test_real_native_capacity_preserves_output_reserve(self) -> None:
        """A4096input target cannot fit a4096slot after output reservation."""
        self.assertEqual(controller.validate_capacity(
            self.profile(), self.props(), list(controller.TARGETS)), 16384)
        self.assertEqual(controller.validate_capacity(
            self.profile(4096), self.props(4096), [1024]), 4096)
        for targets in ([4096], [1024, 4096]):
            with self.subTest(targets=targets), self.assertRaises(ValueError):
                controller.validate_capacity(self.profile(4096),
                                             self.props(4096), targets)

    def test_effective_capacity_and_native_identity_cannot_be_spoofed(self):
        """Wrong effective context, extra slots or another family fail closed."""
        for props in (self.props(8192), self.props() | {"total_slots": 2},
                      self.props() | {"total_slots": True}):
            with self.subTest(props=props), self.assertRaises(ValueError):
                controller.validate_capacity(self.profile(), props, [1024])
        profile = self.profile() | {"model": "unreviewed-family"}
        with self.assertRaises(ValueError):
            controller.validate_capacity(profile, self.props(), [1024])
        profile = self.profile()
        profile["args"].remove("--no-context-shift")
        with self.assertRaises(ValueError):
            controller.validate_capacity(profile, self.props(), [1024])

    def test_moe_profile_keeps_actual_slot_and_output_reserve_contract(self):
        """The5B ID is allowed, but4K still cannot fit a4K input target."""
        profile = controller.lab.read_json(controller.ROOT / "profiles" /
            "dhir-5b-q4-cpu-4096-telemetry.json")
        self.assertEqual(controller.validate_capacity(
            profile, self.props(4096), [1024]), 4096)
        with self.assertRaises(ValueError):
            controller.validate_capacity(profile, self.props(4096), [4096])
        with self.assertRaises(ValueError):
            controller.validate_capacity(profile, self.props(16384), [1024])

    def test_tokenizer_search_counts_rendered_overhead(self) -> None:
        """The chosen input includes template overhead, not raw word length."""
        calls = []

        def measure(text: str) -> dict:
            calls.append(text)
            return {"count": len(text.split()) + 89}

        text, result, count = controller.fit_input(
            1024, lambda n: (" ".join(["padding"] * n), {}), measure)
        self.assertLessEqual(abs(result["count"] - 1024), 32)
        self.assertEqual(len(text.split()) + 89, result["count"])
        self.assertLess(count, 1024)
        self.assertLessEqual(len(calls), 17)

    def test_full_render_uses_native_special_token_policy_without_offset(self):
        """Count returned IDs exactly, whether the model inserts tokens or not."""
        rendered = "<|user|>hi<|assistant|><|nothink|>"
        for ids in ([2, 9, 3785, 12, 10, 27], [9, 3785, 12, 10, 27],
                    [2, 9, 3785, 12, 10, 27, 1]):
            with self.subTest(ids=ids):
                session = controller.LiveSession(
                    Path("."), Mock(), "baseline", float("inf"))
                with patch.object(session, "api", side_effect=[
                        {"prompt": rendered}, {"tokens": ids}]) as request:
                    measured = session.measure("hi")
                self.assertEqual(measured["token_ids"], ids)
                self.assertEqual(measured["count"], len(ids))
                self.assertEqual(request.call_args_list[1].args, (
                    "/tokenize", {"content": rendered, "add_special": True,
                                  "parse_special": True}))
                self.assertEqual(measured["tokenizer_policy"],
                    "rendered; add_special=true; parse_special=true")

    def test_source_prefix_tokens_exclude_automatic_special_tokens(self):
        """A substring remains a text position, not a complete model request."""
        session = controller.LiveSession(
            Path("."), Mock(), "baseline", float("inf"))
        with patch.object(session, "api", return_value={
                "tokens": [913, 41]}) as request:
            ids = session.tokens("archive prefix", add_special=False)
        self.assertEqual(ids, [913, 41])
        request.assert_called_once_with(
            "/tokenize", {"content": "archive prefix", "add_special": False,
                          "parse_special": True})

    def test_impossible_token_target_stops_in_bounded_calls(self) -> None:
        """An oversized template cannot cause endless fitting or truncation."""
        measure = Mock(return_value={"count": 5000})
        with self.assertRaises(ValueError):
            controller.fit_input(1024, lambda n: ("fixed", {}), measure)
        self.assertLessEqual(measure.call_count, 17)

    def test_middle_edit_changes_one_fact_with_identical_filler(self) -> None:
        """The repeated document is identical; the edit removes the old value."""
        facts = {"blocks": {
            "beginning": {"path": "docs/a.md", "text": "region = stone"},
            "middle": {"path": "docs/b.md", "text": "owner = Sable-732"},
            "end": {"path": "docs/c.md", "text": "retry = 0; flag = false"},
        }, "middle_edit": {"old": "Sable-732", "new": "Heron-845"}}
        text, offsets = controller.document(facts, "answer the question", 200)
        repeated, _ = controller.document(facts, "answer the question", 200)
        edited, changed_offsets = controller.document(
            facts, "answer the question", 200, edited=True)
        self.assertEqual(text, repeated)
        self.assertEqual(edited, text.replace("Sable-732", "Heron-845"))
        self.assertNotIn("Sable-732", edited)
        self.assertEqual(offsets, changed_offsets)
        self.assertLess(offsets["beginning"], offsets["middle"])
        self.assertLess(offsets["middle"], offsets["end"])

    def test_fixture_only_loads_declared_inputs_not_grader(self) -> None:
        """Pinned prompt/facts load locally; expected answers stay separate."""
        facts, prompt, pins = controller.load_fixture()
        self.assertEqual(facts["fixture_id"], "context-ladder-v1")
        self.assertEqual(set(pins["files"]), {"facts.json", "prompt.txt"})
        self.assertNotIn("grader_only_sha256", prompt)
        self.assertNotIn("expected", facts)
        self.assertEqual(pins["grader_only_sha256"],
                         controller.lab.digest(controller.CHECKS))

    def collect(self, directory: str, body: dict, code: int = 0,
                deadline: float = 600, cohort: str = "diagnostic") -> dict:
        """Simulate a saved streamed response while preserving receipt checks."""
        output = Path(directory)
        session = Mock(output=output, launcher=Mock())
        session.live.side_effect = lambda cap=15: cap

        def collect_child(*args: object) -> int:
            controller.owner.save_json(output / "cases/1024-cold/response.json",
                                       body)
            return code

        def snapshot(_session: object, _pid: int, path: Path) -> dict:
            controller.owner.save_json(path, {"observed": True})
            return {"observed": True}

        with patch.object(controller.owner, "collect_child", collect_child), \
                patch.object(controller, "snapshot", snapshot):
            return controller.collect_case(
                session, 123, "1024-cold", "source", {"count": 1024},
                "fixture", 4096, deadline, False, cohort=cohort)

    def response(self) -> dict:
        """Construct one complete response with explicit uncached input usage."""
        return {
            "choices": [{"finish_reason": "stop", "message": {
                "content": "an answer", "tool_calls": []}}],
            "usage": {"prompt_tokens": 1024,
                      "prompt_tokens_details": {"cached_tokens": 0}},
            "benchmark": {"error": None},
        }

    def test_reported_token_mismatch_stops_without_relabelling(self) -> None:
        """A completed answer cannot validate a falsely labelled input size."""
        body = self.response()
        body["usage"]["prompt_tokens"] = 1025
        with tempfile.TemporaryDirectory() as directory:
            result = self.collect(directory, body)
            self.assertEqual(result["status"], "collection-stopped")
            self.assertFalse(result["token_count_calibrated"])
            self.assertEqual(result["input_tokens_measured"], 1024)
            self.assertEqual(result["reported_prompt_tokens"], 1025)
            self.assertFalse(result["scored"])
            self.assertEqual(result["classification"]["status"], "complete")
            with self.assertRaisesRegex(
                    RuntimeError, "token-count calibration failed"):
                controller.require_collected_greeting(result)

    def test_greeting_completion_and_cache_failure_have_distinct_messages(self):
        """A valid answer rejected by a cache control is not called incomplete."""
        controller.require_collected_greeting({"status": "collected"})
        with self.assertRaisesRegex(RuntimeError, "cache-control check failed"):
            controller.require_collected_greeting({
                "status": "collection-stopped",
                "classification": {"status": "complete"},
                "cache_control_error": "uncached input reused tokens"})
        with self.assertRaisesRegex(RuntimeError, "did not produce a complete"):
            controller.require_collected_greeting({
                "status": "collection-stopped",
                "classification": {"status": "incomplete"}})

    def test_length_or_cached_cold_does_not_become_valid_collection(self):
        """Truncated output and a violated cold control remain separate issues."""
        truncated = self.response()
        truncated["choices"][0]["finish_reason"] = "length"
        cached = self.response()
        cached["usage"]["prompt_tokens_details"]["cached_tokens"] = 10
        for body in (truncated, cached):
            with self.subTest(body=body), \
                    tempfile.TemporaryDirectory() as directory:
                result = self.collect(directory, copy.deepcopy(body))
                self.assertEqual(result["status"], "collection-stopped")
                self.assertFalse(result["scored"])
        with tempfile.TemporaryDirectory() as directory:
            result = self.collect(directory, self.response())
            self.assertEqual(result["status"], "collected")
            self.assertFalse(result["scored"])

    def test_deadline_preserves_partial_receipt_and_never_retries(self):
        """The parent owns one600second generation cap and immutable raw data."""
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            session = Mock(output=output, launcher=Mock())
            session.live.side_effect = lambda cap=15: cap

            def snapshot(_session: object, _pid: int, path: Path) -> dict:
                controller.owner.save_json(path, {})
                return {}

            with patch.object(controller, "snapshot", snapshot), \
                    patch.object(controller.owner, "collect_child",
                                 side_effect=TimeoutError("cap")) as worker:
                with self.assertRaises(TimeoutError):
                    controller.collect_case(
                        session, 123, "1024-cold", "source", {"count": 1024},
                        "fixture", 4096, 600, False)
            self.assertEqual(worker.call_count, 1)
            self.assertEqual(worker.call_args.args[-1], 600)
            receipt = controller.lab.read_json(
                output / "cases/1024-cold/collection.json")
            self.assertEqual(receipt["status"], "deadline")
            self.assertFalse(receipt["scored"])

    def test_guard_loss_prevents_tokenizer_call(self) -> None:
        """A saved endpoint cannot outlive the current owned native process."""
        with tempfile.TemporaryDirectory() as directory:
            launcher = Mock()
            launcher.poll.return_value = 0
            session = controller.LiveSession(
                Path(directory), launcher, "baseline", float("inf"))
            with patch.object(controller.trial, "request_json") as request:
                with self.assertRaises(RuntimeError):
                    session.measure("source")
            request.assert_not_called()

    def test_shortened_global_allowance_is_not_a_full_case_timeout(self):
        """An exhausted job retains the actual smaller enforced worker cap."""
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            session = Mock(output=output, launcher=Mock())
            session.live.side_effect = lambda cap=15: min(cap, 30)

            def snapshot(_session: object, _pid: int, path: Path) -> dict:
                controller.owner.save_json(path, {})
                return {}

            with patch.object(controller, "snapshot", snapshot), \
                    patch.object(controller.owner, "collect_child",
                                 side_effect=TimeoutError("cap")) as worker:
                with self.assertRaises(TimeoutError):
                    controller.collect_case(
                        session, 123, "1024-cold", "source", {"count": 1024},
                        "fixture", 4096, 600, False)
            receipt = controller.lab.read_json(
                output / "cases/1024-cold/collection.json")
            self.assertEqual(worker.call_args.args[-1], 30)
            self.assertEqual(receipt["enforced_outer_cap_seconds"], 30)
            self.assertEqual(receipt["declared_case_deadline_seconds"], 600)
            self.assertEqual(receipt["status"], "job-budget-exhausted")
            self.assertFalse(receipt["scored"])

    def test_long_case_requires_explicit_extended_diagnostic(self):
        """Longer budgets cannot silently relabel an ordinary diagnostic."""
        values = dict(profile="fixture", deadline=600, job_seconds=10800,
                      extended_diagnostic=False)
        controller.validate_options(argparse.Namespace(**values))
        for changed in ({"deadline": 601}, {"job_seconds": 10801},
                        {"deadline": float("nan")}, {"deadline": float("inf")},
                        {"job_seconds": float("inf")}, {"deadline": 0}):
            with self.subTest(changed=changed), self.assertRaises(ValueError):
                args = argparse.Namespace(**(values | changed))
                controller.validate_options(args)
        extended = values | {"extended_diagnostic": True, "deadline": 3600,
                             "job_seconds": 18000}
        controller.validate_options(argparse.Namespace(**extended))
        for changed in ({"deadline": 3600.01}, {"job_seconds": 21601},
                        {"job_seconds": 1199}, {"deadline": -1}):
            with self.subTest(changed=changed), self.assertRaises(ValueError):
                args = argparse.Namespace(**(extended | changed))
                controller.validate_options(args)

    def test_extended_case_records_its_cohort_and_cap(self):
        """Individual receipts retain the extended identity without grading."""
        with tempfile.TemporaryDirectory() as directory:
            result = self.collect(directory, self.response(), deadline=3600,
                                  cohort="extended-diagnostic")
            self.assertEqual(result["status"], "collected")
            self.assertEqual(result["cohort"], "extended-diagnostic")
            self.assertEqual(result["declared_case_deadline_seconds"], 3600)
            self.assertEqual(result["enforced_outer_cap_seconds"], 3600)
            self.assertFalse(result["scored"])
        with tempfile.TemporaryDirectory() as directory:
            result = self.collect(directory, self.response())
            self.assertEqual(result["cohort"], "diagnostic")
            self.assertEqual(result["declared_case_deadline_seconds"], 600)

    def test_cli_keeps_defaults_and_requires_explicit_extended_flag(self):
        """Parser defaults do not change when longer diagnostics are added."""
        base = ["--profile", "fixture", "--runtime", "runtime", "--model-path",
                "weights", "--output", "fresh", "--authorization", "recovery"]
        with patch.object(controller, "execute", return_value=0) as execute:
            self.assertEqual(controller.main(base), 0)
            args = execute.call_args.args[0]
            self.assertFalse(args.extended_diagnostic)
            self.assertEqual((args.deadline, args.job_seconds), (600, 10800))
            self.assertEqual(controller.main(base + ["--extended-diagnostic",
                "--deadline", "3600", "--job-seconds", "18000"]), 0)
            args = execute.call_args.args[0]
            self.assertTrue(args.extended_diagnostic)
            self.assertEqual((args.deadline, args.job_seconds), (3600, 18000))

    def test_thinking_publisher_recipe_preserves_real_output_reserve(self):
        """A larger answer allowance reduces input capacity; it creates no context."""
        for marker in (controller.qwen3_dense_graph.THINK_CONTROL,
                       controller.qwen3_dense_graph.THINK_PARTIAL_CONTROL):
            profile = controller.qwen3_dense_graph.profile_skeleton(marker)
            self.assertEqual(controller.validate_capacity(
                profile, self.props(), [1024, 4096], 8192), 16384)
            for target in (8192, 12288):
                with self.subTest(marker=marker, target=target), self.assertRaises(ValueError):
                    controller.validate_capacity(profile, self.props(), [target], 8192)
        with self.assertRaises(ValueError):
            controller.context_output_budget(8192, self.profile())

    def test_publisher_sampling_is_explicit_and_cannot_change_default_cohort(self):
        """Existing clients retain T0 and their original labels without opt-in."""
        self.assertIsNone(controller.context_sampling_recipe())
        self.assertEqual(controller.context_output_cohort(False), "diagnostic")
        self.assertEqual(controller.context_output_cohort(True), "extended-diagnostic")
        recipe = controller.context_sampling_recipe("publisher", 8192)
        self.assertEqual(recipe, {"temperature": 0.6, "top_p": 0.95,
                                  "top_k": 20, "min_p": 0, "seed": 73})
        self.assertEqual(controller.context_output_cohort(False, 8192, "publisher"),
                         "diagnostic-context-output8192-publisher-sampling")
        for output in (None, 1024, 3072, True, 8192.0):
            with self.subTest(output=output), self.assertRaises(ValueError):
                controller.context_sampling_recipe("publisher", output)
        self.assertFalse(controller.exact_sampling_recipe(
            recipe | {"top_k": 20.0}, recipe))

    def test_sampled_context_cannot_relabel_greeting_or_send_oversize_input(self):
        """Reject before allocating a case folder or worker for either misuse."""
        for name, count in (("greeting", 32), ("1024-cold", 10000)):
            with tempfile.TemporaryDirectory() as directory:
                session = Mock(output=Path(directory))
                with patch.object(controller, "snapshot") as snapshot, \
                        patch.object(controller.owner, "collect_child") as worker:
                    with self.assertRaises(ValueError):
                        controller.collect_case(session, 123, name, "source",
                            {"count": count}, "fixture", 16384, 600, False,
                            output_tokens=8192,
                            cohort="diagnostic-context-output8192-publisher-sampling",
                            sampling_override="publisher")
                snapshot.assert_not_called()
                worker.assert_not_called()
                self.assertFalse((Path(directory) / "cases").exists())

    def test_cpu_quantized_kv_pair_preserves_other_execution_flags(self):
        """The separately budgeted q8 cache arm does not alter the f16 control."""
        for quant, ram in (("q4", 6.25), ("q8", 7.25)):
            directory = controller.ROOT / "profiles"
            baseline = controller.lab.read_json(directory /
                f"dhir-2b-{quant}-cpu-16384-telemetry.json")
            candidate = controller.lab.read_json(directory /
                f"dhir-2b-{quant}-cpu-16384-q8_0.json")
            expected = list(baseline["args"])
            for flag in ("--cache-type-k", "--cache-type-v"):
                expected[expected.index(flag) + 1] = "q8_0"
            self.assertEqual(candidate["args"], expected)
            self.assertEqual(candidate["load_min_ram_free_gib"], ram)
            self.assertEqual(candidate["load_min_commit_available_gib"], 3.75)
            self.assertEqual(baseline["load_min_commit_available_gib"], 4.5)
            for key in baseline:
                if key.startswith("stop_"):
                    self.assertEqual(candidate[key], baseline[key])
            self.assertFalse(candidate["locally_tested"])


if __name__ == "__main__":
    unittest.main()
