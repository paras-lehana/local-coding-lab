"""Check frozen coding collection contracts without loading any model."""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch

from scripts import run_coding_candidate as controller


class CodingCandidateTests(unittest.TestCase):
    """Preserve identity, capacity and incomplete-answer distinctions."""

    def options(self, **changes) -> argparse.Namespace:
        """Construct the short declared control independently of argparse."""
        values = dict(profile="fixture", tasks=controller.DEFAULT_TASKS,
                      deadline=1200, temperature=0, seed=73,
                      max_tokens=2048, extended_diagnostic=False)
        return argparse.Namespace(**(values | changes))

    def profile(self) -> dict:
        """Describe the required one-slot native context contract."""
        return {"model": "dhir-2b-q4",
                "args": ["--ctx-size", "4096", "--no-context-shift"]}

    def task(self) -> dict:
        """Represent one frozen prompt without an executable implementation."""
        return {"id": "intervals", "language": "python", "prompt": "Task"}

    def write_collection(self, run: Path, *, finish: str = "stop",
                         content: str = "def subtract_intervals(): pass",
                         prompt_tokens: int = 42, error=None) -> None:
        """Write a synthetic response as data; never compile or execute it."""
        (run / "responses").mkdir()
        (run / "requests").mkdir()
        controller.owner.save_json(run / "collect.json", {
            "suite_sha256": controller.SUITE_SHA256, "max_tokens": 2048,
            "deadline": 1200, "temperature": 0, "seed": 73,
            "model": "fixture-alias", "endpoint": "http://127.0.0.1:8081",
            "questions": [self.task()], "cohort": "frozen-1200s",
            "tasks": [{"task": "intervals", "language": "python",
                       "finish_reason": finish, "error": error,
                       "wall_seconds": 0.25}]})
        controller.owner.save_json(run / "responses/intervals.json", {
            "choices": [{"finish_reason": finish,
                         "message": {"content": content, "tool_calls": []}}],
            "usage": {"prompt_tokens": prompt_tokens}})
        controller.owner.save_json(run / "requests/intervals.json", {
            "endpoint": controller.owner.ENDPOINT, "deadline": 1200,
            "response_file": str(run / "responses/intervals.json"),
            "payload": {"model": "fixture-alias", "stream": True,
                        "stream_options": {"include_usage": True},
                        "max_tokens": 2048, "temperature": 0, "top_p": 0.95,
                        "top_k": 20, "min_p": 0, "seed": 73,
                        "cache_prompt": False,
                        "messages": [{"role": "user", "content": "Task"}]}})

    def test_real_frozen_questions_remain_unchanged(self) -> None:
        """The four-case screen selects original prompts and fixture order."""
        self.assertEqual(controller.DEFAULT_SUITE,
                         controller.ROOT / "benchmarks/checks/coding-v1/suite.py")
        self.assertTrue(controller.DEFAULT_SUITE.is_file())
        tasks = controller.frozen_tasks(controller.DEFAULT_SUITE,
                                        controller.DEFAULT_TASKS)
        self.assertEqual([item["id"] for item in tasks],
                         ["intervals", "ttl_lru", "js_pool", "js_merge"])
        self.assertTrue(all(item["prompt"] for item in tasks))

    def test_task_reader_does_not_execute_module_side_effects(self) -> None:
        """Only static TASKS values are read, even for a pinned test fixture."""
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "suite.py"
            raw = ("raise RuntimeError('must not execute')\n"
                   "TASKS=[dict(id='one',language='python',prompt='literal')]\n")
            source.write_text(raw, encoding="utf-8")
            with patch.object(controller, "SUITE_SHA256",
                              hashlib.sha256(source.read_bytes()).hexdigest()):
                self.assertEqual(controller.frozen_tasks(source, "one")[0][
                    "prompt"], "literal")

    def test_changed_fixture_and_duplicate_selection_are_rejected(self):
        """An altered fixture or duplicate request cannot reuse a frozen ID."""
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "suite.py"
            source.write_text("TASKS=[]", encoding="utf-8")
            with self.assertRaises(ValueError):
                controller.frozen_tasks(source, "one")
            raw = "TASKS=[dict(id='one',language='python',prompt='literal')]"
            source.write_text(raw, encoding="utf-8")
            with patch.object(controller, "SUITE_SHA256",
                              hashlib.sha256(source.read_bytes()).hexdigest()):
                for selected in ("one,one", "missing", ""):
                    with self.subTest(selected=selected), self.assertRaises(ValueError):
                        controller.frozen_tasks(source, selected)

    def test_rendered_capacity_includes_output_and_template_margin(self):
        """Do not silently shorten input or enlarge the effective slot."""
        controller.require_reserve(1920, 2048, 4096)
        for count in (1921, 0, True):
            with self.subTest(count=count), self.assertRaises(ValueError):
                controller.require_reserve(count, 2048, 4096)

    def test_native_context_rejects_scaling_and_missing_metadata(self):
        """A command-line context is not evidence of native model capacity."""
        metadata = {"general.architecture": "dhir",
                    "general.file_type": 15,
                    "dhir.context_length": 16384, "dhir.block_count": 28,
                    "dhir.embedding_length": 2048,
                    "dhir.feed_forward_length": 8192,
                    "dhir.attention.head_count": 16,
                    "dhir.attention.head_count_kv": 8,
                    "dhir.attention.key_length": 128,
                    "dhir.attention.value_length": 128,
                    "tokenizer.chat_template":
                    "<|assistant|><|nothink|><|end_of_turn|>"}
        self.assertEqual(controller.native_context(metadata, self.profile()), 16384)
        for changed in ({}, metadata | {"dhir.context_length": 2048}):
            with self.assertRaises(ValueError):
                controller.native_context(changed, self.profile())
        with self.assertRaises(ValueError):
            controller.native_context(metadata, self.profile() | {
                "model": "unqualified-family"})
        for extra in (["--rope-scale", "2"], []):
            profile = self.profile()
            if extra:
                profile["args"] += extra
            else:
                profile["args"].remove("--no-context-shift")
            with self.assertRaises(ValueError):
                controller.native_context(metadata, profile)

    def test_moe_native_contract_requires_the_actual_distinct_graph(self):
        """Adding5B support cannot silently reinterpret dense metadata."""
        metadata = {"general.architecture": "dhirmoe",
                    "general.file_type": 15,
                    "dhirmoe.context_length": 16384,
                    "dhirmoe.block_count": 28,
                    "dhirmoe.embedding_length": 2560,
                    "dhirmoe.attention.head_count": 20,
                    "dhirmoe.attention.head_count_kv": 5,
                    "dhirmoe.expert_count": 12,
                    "dhirmoe.expert_used_count": 2,
                    "tokenizer.chat_template":
                    "<|assistant|><|nothink|><|end_of_turn|>"}
        profile = self.profile() | {"model": "dhir-5b-q4"}
        self.assertEqual(controller.native_context(metadata, profile), 16384)
        with self.assertRaises(ValueError):
            controller.native_context(metadata, self.profile())
        with self.assertRaises(ValueError):
            controller.native_context(metadata | {
                "dhirmoe.expert_used_count": True}, profile)

    def test_effective_slot_must_match_native_requested_context(self):
        """A misleading advertised context or parallel slot split fails closed."""
        props = {"default_generation_settings": {"n_ctx": 4096},
                 "total_slots": 1}
        self.assertEqual(controller.effective_context(self.profile(), props, 16384), 4096)
        for changed in (props | {"total_slots": 2},
                        props | {"total_slots": True},
                        props | {"default_generation_settings": {"n_ctx": 2048}}):
            with self.assertRaises(ValueError):
                controller.effective_context(self.profile(), changed, 16384)

    def test_long_deadlines_require_explicit_extended_cohort(self):
        """No NaN/infinite budget or silent extension enters collection."""
        controller.validate_options(self.options())
        controller.validate_options(self.options(deadline=21600,
                                                 extended_diagnostic=True))
        for options in (self.options(deadline=1201),
                        self.options(deadline=float("nan")),
                        self.options(deadline=float("inf")),
                        self.options(temperature=float("nan")),
                        self.options(profile="../escape")):
            with self.subTest(options=options), self.assertRaises(ValueError):
                controller.validate_options(options)

    def test_collector_invocation_is_explicit_and_never_grades(self):
        """Current worker args preserve the four-case subset and declared caps."""
        command = controller.collector_command(
            self.options(), Path("E:/fixture/run"), "fixture-alias",
            Path("E:/fixture/frozen-suite.py"), [self.task()])
        for flag, value in (("--model", "fixture-alias"), ("--seed", "73"),
                            ("--max-tokens", "2048"), ("--tasks", "intervals")):
            self.assertEqual(command[command.index(flag) + 1], value)
        self.assertNotIn("grade", command)
        self.assertNotIn("--extended-diagnostic", command)

    def test_length_and_blank_output_are_unscored_not_completed(self):
        """Having response bytes does not establish a delivered implementation."""
        for finish, content in (("length", "partial"), ("stop", "")):
            with tempfile.TemporaryDirectory() as directory:
                run = Path(directory)
                self.write_collection(run, finish=finish, content=content)
                status = controller.collection_status(
                    run, [self.task()], {"intervals": 42}, self.options(), 0,
                    "fixture-alias")
                self.assertEqual(status["status"], "collection-incomplete")
                self.assertEqual(status["completed"], 0)
                self.assertFalse(status["scored"])

    def test_completed_answer_remains_ungraded_and_input_usage_is_checked(self):
        """Completion is transport evidence; token mismatch is a harness error."""
        with tempfile.TemporaryDirectory() as directory:
            run = Path(directory)
            self.write_collection(run)
            status = controller.collection_status(
                run, [self.task()], {"intervals": 42}, self.options(), 0,
                "fixture-alias")
            self.assertEqual(status["status"], "collected")
            self.assertFalse(status["scored"])
            with self.assertRaises(ValueError):
                controller.collection_status(
                    run, [self.task()], {"intervals": 41}, self.options(), 0,
                    "fixture-alias")

    def test_missing_receipt_does_not_infer_completed_cases(self):
        """An interrupted collector cannot be promoted from a missing journal."""
        with tempfile.TemporaryDirectory() as directory:
            status = controller.collection_status(
                Path(directory), [self.task()], {}, self.options(), 2,
                "fixture-alias")
            self.assertEqual(status["completed"], 0)
            self.assertFalse(status["scored"])

    def test_complete_looking_overdeadline_answer_stays_incomplete(self):
        """A stop marker alone cannot pass the declared whole-case time gate."""
        with tempfile.TemporaryDirectory() as directory:
            run = Path(directory)
            self.write_collection(run)
            path = run / "collect.json"
            receipt = controller.lab.read_json(path)
            receipt["tasks"][0]["wall_seconds"] = 1200.1
            controller.owner.save_json(path, receipt)
            status = controller.collection_status(
                run, [self.task()], {"intervals": 42}, self.options(), 0,
                "fixture-alias")
            self.assertEqual(status["completed"], 0)
            self.assertFalse(status["scored"])

    def test_crosswired_endpoint_model_cache_or_template_is_rejected(self):
        """Saved request settings are validated, not merely logged as evidence."""
        for field, value in (("model", "other-model"),
                             ("cache_prompt", True), ("top_p", 1),
                             ("messages", [{"role": "user", "content": "changed"}])):
            with self.subTest(field=field), tempfile.TemporaryDirectory() as directory:
                run = Path(directory)
                self.write_collection(run)
                path = run / "requests/intervals.json"
                request = controller.lab.read_json(path)
                request["payload"][field] = value
                controller.owner.save_json(path, request)
                with self.assertRaises(ValueError):
                    controller.collection_status(
                        run, [self.task()], {"intervals": 42}, self.options(), 0,
                        "fixture-alias")
        with tempfile.TemporaryDirectory() as directory:
            run = Path(directory)
            self.write_collection(run)
            path = run / "collect.json"
            receipt = controller.lab.read_json(path)
            receipt["endpoint"] = "http://127.0.0.1:8080"
            controller.owner.save_json(path, receipt)
            with self.assertRaises(ValueError):
                controller.collection_status(
                    run, [self.task()], {"intervals": 42}, self.options(), 0,
                    "fixture-alias")

    def test_owned_guard_failure_preserves_partial_receipt_without_retry(self):
        """Launcher loss/deadline delegates owned child cleanup and stops once."""
        for error in (TimeoutError("deadline"), RuntimeError("guard exited")):
            with tempfile.TemporaryDirectory() as directory, patch.object(
                    controller.owner, "collect_child", side_effect=error) as run:
                output = Path(directory)
                with self.assertRaises(type(error)):
                    controller.collect_owned(["fixture-worker"], output, Mock(), 1200)
                self.assertEqual(run.call_count, 1)
                self.assertEqual(run.call_args.args[-1], 1200)
                status = controller.lab.read_json(output / "collection-interruption.json")
                self.assertFalse(status["scored"])
                self.assertIn(status["status"], {"deadline", "infrastructure-stopped"})


if __name__ == "__main__":
    unittest.main()
