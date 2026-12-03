"""UNRUN pure/mocked metadata controls; never model/compiler/checker execution."""
from copy import deepcopy
import hashlib
import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from experiments.coding import grade_full12_reviewed as D


class Cap512Contracts(unittest.TestCase):
    """Bind one finite ON cap without changing uncapped extraction/grading."""

    def fixture(self, run, cap=True):
        """Create only stopped metadata and placeholder files for read mocks."""
        profile = {"model": "qwen3-1.7b-q6", "alias": "qwen3-1.7b-q6-gpu16k-thinking-lab",
                   "qwen3_dense_control": "gpu16k-f16-on", "template_kwargs": {"enable_thinking": True},
                   "args": ["--gpu-layers", "29", "--ctx-size", "16384", "--reasoning", "on",
                            "--predict", "2048", "--cache-type-k", "f16", "--cache-type-v", "f16"]}
        questions = [{"id": task, "language": lang, "prompt": "synthetic " + task}
                     for task, lang in zip(D.TASKS, D.LANGUAGES)]
        stop = run / "server/runs/owned/stop.json"
        stop.parent.mkdir(parents=True)
        stop.touch()
        state = {"status": "collected", "finished_utc": "synthetic", "new_hardware_event": False,
                 "owned_stop": {"receipt": {"status": "requested_stop"}, "launcher_returncode": 0,
                                "receipt_sha256": "a" * 64}, "requested_tasks": list(D.TASKS),
                 "collection": {"receipt_sha256": "a" * 64}, "suite_sha256": D.PINS["suite"],
                 "profile_name": "qwen3-1.7b-q6-gpuall16k-f16-on-no-repack", "profile": profile,
                 "profile_sha256": "a" * 64, "max_tokens": 2048, "deadline_seconds_per_case": 1200,
                 "effective_context_tokens": 16384, "native_context_tokens": 40960,
                 "greeting_max_tokens": 1024, "input_tokens": {"intervals": 50},
                 "cohort": "diagnostic-frozen-coding-questions", "reasoning_budget_request_override": None,
                 "request_sampling": {"temperature": 0.0, "top_p": 0.95, "top_k": 20, "min_p": 0, "seed": 73},
                 "expected_model_spec": {"repo": "unsloth/Qwen3-1.7B-GGUF", "revision": "d7f544eead698dbd1f15126ef60b45a1e1933222",
                    "filename": "Qwen3-1.7B-Q6_K.gguf", "bytes": 1417755200,
                    "sha256": "6a9cadec4883df6f3efcf337103479dcc6a3efa9f5f8cc64a904dba57808207a"},
                 "native_template_probe": {"status": "exact-native-render-matched", "model_catalog_id": "qwen3-1.7b-q6",
                     "enable_thinking": True, "reasoning_effort": None,
                     "rendered_prompt_sha256": hashlib.sha256(b"<|im_start|>user\nhi<|im_end|>\n<|im_start|>assistant\n").hexdigest()}}
        collected = {"suite_sha256": D.PINS["suite"], "questions": questions,
                     "model": profile["alias"], "max_tokens": 2048, "temperature": 0.0,
                     "seed": 73, "deadline": 1200, "cohort": "frozen-1200s",
                     "tasks": [{"task": "intervals", "wall_seconds": 10, "finish_reason": "stop", "error": None}]}
        if cap:
            state.update(reasoning_budget_request_override=512, cohort="diagnostic-frozen-coding-questions-reasoning-budget512")
            collected.update(reasoning_budget_tokens=512, cohort="diagnostic-reasoning-budget512")
            state["collection"].update(raw_child_cohort=collected["cohort"], parent_cohort=state["cohort"])
        controls = {key: state[key] for key in ("profile_name", "cohort", "max_tokens", "deadline_seconds_per_case",
                                              "request_sampling", "effective_context_tokens", "native_context_tokens")}
        if cap:
            controls["reasoning_budget_request_override"] = 512
        review = {"fixture_id": D.FIXTURE, "approved_for_isolated_grading": True, "reviewer": "mock whole source review",
                  "controller_sha256": "a" * 64, "collector_sha256": "a" * 64, "profile_sha256": "a" * 64,
                  "recorded_controls": controls, "tasks": {"intervals": {
                      "approved_for_isolated_grading": True, "whole_final_source_reviewed": True,
                      "request_sha256": "a" * 64, "response_sha256": "a" * 64,
                      "selection": {"kind": "whole-answer"}, "source_sha256": hashlib.sha256(b"source").hexdigest()}}}
        request = {"endpoint": "http://127.0.0.1:8081/v1", "deadline": 1200,
                   "payload": {"model": profile["alias"], "stream": True, "stream_options": {"include_usage": True},
                       "max_tokens": 2048, "temperature": 0.0, "top_p": 0.95, "top_k": 20, "min_p": 0,
                       "seed": 73, "cache_prompt": False,
                       "messages": [{"role": "user", "content": questions[0]["prompt"]}]}}
        if cap:
            request["payload"]["reasoning_budget_tokens"] = 512
        response_path = run / "coding/responses/intervals.json"
        response_path.parent.mkdir(parents=True)
        response_path.touch()
        response = {"choices": [{"finish_reason": "stop", "message": {"content": "source"}}],
                    "benchmark": {"error": None}, "usage": {"prompt_tokens": 50}}
        sources = {run / "owned-coding.json": state, run / "coding/collect.json": collected,
                   stop: state["owned_stop"]["receipt"], D.ROOT / "profiles" / (state["profile_name"] + ".json"): profile,
                   run / "coding/requests/intervals.json": request, response_path: response}
        return state, collected, review, questions, request, sources

    def plan(self, run, fixture):
        """Read only controlled mock dictionaries; preserve real source-selection math."""
        state, collected, review, questions, request, sources = fixture
        with patch.object(D, "read", side_effect=lambda path: sources[path]), \
                patch.object(D, "digest", return_value="a" * 64), \
                patch.object(D, "frozen_questions", return_value=questions):
            return D.review_plan(run, review)

    def test_positive_exact512_reaches_unchanged_source_review(self):
        with tempfile.TemporaryDirectory() as temp:
            run = Path(temp)
            fixture = self.fixture(run)
            _, rows = self.plan(run, fixture)
        self.assertEqual(rows[0]["status"], "reviewed-ready")
        self.assertEqual(rows[0]["source"], "source")
        self.assertEqual(len(rows), 12)
        self.assertIsNone(rows[1]["task_pass"])

    def test_uncapped_shape_and_selection_remain_unchanged(self):
        with tempfile.TemporaryDirectory() as temp:
            run = Path(temp)
            fixture = self.fixture(run, cap=False)
            before = deepcopy(fixture[4]["payload"])
            _, rows = self.plan(run, fixture)
            self.assertEqual(fixture[4]["payload"], before)
            self.assertNotIn("reasoning_budget_request_override", fixture[2]["recorded_controls"])
            self.assertEqual(rows[0]["source"], "source")

    def test_wrong_types_and_caps_are_rejected(self):
        for value in (True, False, 512.0, "512", 0, -1, 1024):
            with self.subTest(value=value), tempfile.TemporaryDirectory() as temp:
                run = Path(temp)
                fixture = self.fixture(run)
                fixture[0]["reasoning_budget_request_override"] = value
                with self.assertRaises(ValueError):
                    self.plan(run, fixture)

    def test_mixed_state_collector_nested_and_review_cohorts_reject(self):
        for location in ("state", "collector", "raw-child", "nested-parent", "review", "missing-cap"):
            with self.subTest(location=location), tempfile.TemporaryDirectory() as temp:
                run = Path(temp)
                fixture = self.fixture(run)
                state, collected, review = fixture[:3]
                if location == "state": state["cohort"] = "diagnostic-frozen-coding-questions"
                elif location == "collector": collected["cohort"] = "frozen-1200s"
                elif location == "raw-child": state["collection"]["raw_child_cohort"] = "frozen-1200s"
                elif location == "nested-parent": state["collection"]["parent_cohort"] = "diagnostic-frozen-coding-questions"
                elif location == "review": review["recorded_controls"].pop("reasoning_budget_request_override")
                else: state["reasoning_budget_request_override"] = None
                with self.assertRaises(ValueError):
                    self.plan(run, fixture)

    def test_off_wrong_model_template_cli_or_native_context_reject(self):
        for field in ("off-marker", "wrong-model", "artifact", "template", "cli", "context", "probe"):
            with self.subTest(field=field), tempfile.TemporaryDirectory() as temp:
                run = Path(temp)
                fixture = self.fixture(run)
                state = fixture[0]
                profile = state["profile"]
                if field == "off-marker": profile["qwen3_dense_control"] = "gpu16k-f16-off"
                elif field == "wrong-model": profile["model"] = "qwen35-4b-q6"
                elif field == "artifact": state["expected_model_spec"]["bytes"] += 1
                elif field == "template": profile["template_kwargs"]["enable_thinking"] = False
                elif field == "cli": profile["args"][profile["args"].index("--reasoning") + 1] = "off"
                elif field == "context": state["native_context_tokens"] = 262144
                else: state["native_template_probe"]["enable_thinking"] = False
                with self.assertRaises(ValueError):
                    self.plan(run, fixture)

    def test_wire_field_types_extras_and_missing_cap_reject(self):
        for field, value in (("reasoning_budget_tokens", None), ("reasoning_budget_tokens", 512.0),
                             ("reasoning_budget_tokens", "512"), ("reasoning_effort", "high"),
                             ("chat_template_kwargs", {"enable_thinking": False})):
            with self.subTest(field=field, value=value), tempfile.TemporaryDirectory() as temp:
                run = Path(temp)
                fixture = self.fixture(run)
                payload = fixture[4]["payload"]
                if value is None: payload.pop(field)
                else: payload[field] = value
                with self.assertRaisesRegex(ValueError, "Exact frozen request differs"):
                    self.plan(run, fixture)

    def test_changed_budget_sampling_and_hi_controls_reject(self):
        for field, value in (("max_tokens", 4096), ("deadline_seconds_per_case", 21600),
                             ("greeting_max_tokens", 64), ("effective_context_tokens", 4096)):
            with self.subTest(field=field), tempfile.TemporaryDirectory() as temp:
                run = Path(temp)
                fixture = self.fixture(run)
                fixture[0][field] = value
                with self.assertRaises(ValueError):
                    self.plan(run, fixture)

    def test_length_without_final_stays_unscored_under512(self):
        with tempfile.TemporaryDirectory() as temp:
            run = Path(temp)
            fixture = self.fixture(run)
            fixture[1]["tasks"][0]["finish_reason"] = "length"
            fixture[5][run / "coding/responses/intervals.json"]["choices"][0].update(
                finish_reason="length", message={"content": "", "reasoning_content": "unexecuted thought"})
            _, rows = self.plan(run, fixture)
        self.assertEqual(rows[0]["reason"], "incomplete-or-failed-transport")
        self.assertIsNone(rows[0]["task_pass"])
        self.assertNotIn("source", rows[0])


if __name__ == "__main__":
    unittest.main()
