"""Unrun offline contract tests; no evaluator, Node, model or namespace launches."""
import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

SOURCE = Path(__file__).resolve().parents[1] / "experiments/coding/grade_full12_reviewed.py"
SPEC = importlib.util.spec_from_file_location("prepared_full12_adapter", SOURCE)
D = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(D)


def outcome(total=1, passed=1, error=None):
    entries = [{"label": str(i), "passed": i < passed} for i in range(total)]
    if total == 26:
        entries[0]["label"] = "TypeScript strict compilation"
    if error:
        entries[-1]["error"] = error
    return {"status": "exited", "returncode": 0,
            "stdout": json.dumps({"passed": passed, "total": total, "checks": entries}), "stderr": ""}


class ClassificationContracts(unittest.TestCase):
    def test_all_twelve_routes_have_the_established_success_counts(self):
        self.assertEqual(len(D.TASKS), 12)
        for task, count in D.EXPECTED.items():
            with self.subTest(task=task):
                self.assertEqual(D.classify(outcome(count, count), task)["task_pass"], True)

    def test_syntax_load_failure_is_one_observed_failed_task(self):
        result = D.classify(outcome(1, 0, "SyntaxError: invalid syntax"), "dag")
        self.assertFalse(result["task_pass"])
        self.assertEqual(result["checks_run"], 1)
        self.assertFalse(result["all_frozen_checks_reached"])

    def test_empty_successful_process_is_unscored(self):
        result = D.classify({"status": "exited", "returncode": 0, "stdout": "", "stderr": ""}, "js_pool")
        self.assertIsNone(result["task_pass"])
        self.assertEqual(result["status"], "unscored-grader-output")

    def test_limit_and_infrastructure_are_distinct_nulls(self):
        for value, expected in (({"status": "timeout", "returncode": -9}, "unscored-isolated-execution-limit"),
                                ({"status": "exited", "returncode": 1}, "unscored-infrastructure")):
            result = D.classify(value, "intervals")
            self.assertIsNone(result["task_pass"])
            self.assertEqual(result["status"], expected)

    def test_capability_screen_is_not_behavior_failure(self):
        result = D.classify(outcome(1, 0, "Pure code task attempted an external or dynamic capability"), "js_pool")
        self.assertIsNone(result["task_pass"])
        self.assertEqual(result["status"], "screening-review-required")

    def test_truncated_all_pass_list_cannot_be_a_task_pass(self):
        result = D.classify(outcome(1, 1), "sql_report")
        self.assertIsNone(result["task_pass"])
        self.assertEqual(result["status"], "unscored-unexpected-check-count")

    def test_internal_total_disagreement_is_unscored(self):
        value = outcome(1, 1)
        value["stdout"] = '{"passed":1,"total":20,"checks":[{"passed":true}]}'
        self.assertIsNone(D.classify(value, "sql_report")["task_pass"])

    def test_partial_or_duplicate_run_cannot_obtain_full12_score(self):
        rows = [{"task": task, "status": "graded", "task_pass": True} for task in D.TASKS]
        self.assertEqual(D.full_score(rows), 12)
        self.assertIsNone(D.full_score(rows[:-1]))
        rows[-1]["task"] = rows[0]["task"]
        self.assertIsNone(D.full_score(rows))

    def test_valid_zero_total_is_preserved_only_when_all_tasks_graded(self):
        rows = [{"task": task, "status": "graded", "task_pass": False} for task in D.TASKS]
        self.assertEqual(D.full_score(rows), 0)
        rows[0].update(status="unscored", task_pass=None)
        self.assertIsNone(D.full_score(rows))

    def test_missing_or_resource_compiler_diagnostic_is_not_a_model_failure(self):
        for error in (None, "", "spawn /node EAGAIN", "FATAL ERROR: heap out of memory", "Error: Cannot find module './_tsc.js'"):
            checks = [{"label": "TypeScript strict compilation", "passed": False}]
            if error is not None:
                checks[0]["error"] = error
            value = {"status": "exited", "returncode": 0,
                "stdout": json.dumps({"passed": 0, "total": 1, "checks": checks})}
            result = D.classify(value, "ts_validation")
            self.assertIsNone(result["task_pass"])
            self.assertEqual(result["status"], "unscored-compiler-launch-or-resource")

    def test_concrete_typescript_diagnostic_is_a_compile_failure(self):
        value = {"status": "exited", "returncode": 0, "stdout": json.dumps({"passed": 0, "total": 1,
            "checks": [{"label": "TypeScript strict compilation", "passed": False,
                        "error": "candidate.ts(2,1): error TS1005: ';' expected."}]})}
        result = D.classify(value, "ts_validation")
        self.assertFalse(result["task_pass"])
        self.assertEqual(result["checks_run"], 1)

    def test_missing_compilation_receipt_cannot_claim_typescript_pass(self):
        value = outcome(26, 26)
        parsed = json.loads(value["stdout"])
        parsed["checks"][0]["label"] = "missing compiler receipt"
        value["stdout"] = json.dumps(parsed)
        self.assertIsNone(D.classify(value, "ts_validation")["task_pass"])

    def test_unknown_compiler_error_remains_review_required(self):
        value = {"status": "exited", "returncode": 0, "stdout": json.dumps({"passed": 0, "total": 1,
            "checks": [{"label": "TypeScript strict compilation", "passed": False,
                        "error": "Internal compiler failure without a TS diagnostic code"}]})}
        result = D.classify(value, "ts_validation")
        self.assertIsNone(result["task_pass"])
        self.assertEqual(result["status"], "unscored-compiler-unclassified-diagnostic")


class SourceAndCompilerContracts(unittest.TestCase):
    def test_grading_helpers_match_current_isolation_source(self):
        """Catch isolation runner updates that leave grading pins stale."""
        self.assertEqual(D.trusted_helpers().PINS, D.PINS)
        isolation = D.ROOT / "scripts/run_isolated.py"
        self.assertEqual(D.digest(isolation), D.PINS["isolation"])

    def test_explicit_second_replacement_fence_is_used_unchanged(self):
        content = 'Old:\n```python\nold()\n```\nReplacement:\n```python\nnew()\n```'
        self.assertEqual(D.selected_source(content, {"kind": "fence", "index": 1}), "new()")
        with self.assertRaises(ValueError):
            D.selected_source(content, {"kind": "whole-answer"})

    def test_json_sql_and_typescript_fences_are_available(self):
        for language in ("json", "sql", "typescript"):
            self.assertEqual(D.selected_source('```' + language + '\nEXACT\n```',
                                              {"kind": "fence", "index": 0}), "EXACT")

    def test_missing_fence_and_boolean_index_are_rejected(self):
        for selection in ({"kind": "fence", "index": 2}, {"kind": "fence", "index": False}):
            with self.assertRaises(ValueError):
                D.selected_source('```python\nx\n```', selection)

    def test_bom_is_accepted_without_altering_file_hash(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "source.json"
            value = b'\xef\xbb\xbf{"value":0}'
            path.write_bytes(value)
            self.assertEqual(D.read(path), {"value": 0})
            self.assertEqual(D.digest(path), hashlib.sha256(value).hexdigest())

    def test_duplicate_and_nonfinite_json_are_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "source.json"
            for value in ('{"v":0,"v":1}', '{"v":NaN}'):
                path.write_text(value, encoding="utf-8")
                with self.assertRaises(ValueError):
                    D.read(path)

    def test_compiler_closure_rejects_extra_or_changed_source(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            source = directory / "tsc.js"
            source.write_bytes(b"reviewed compiler source")
            manifest = [{"path": "tsc.js", "bytes": source.stat().st_size, "sha256": D.digest(source)}]
            self.assertEqual(D.verify_typescript(directory, manifest)["files"], 1)
            (directory / "extra.js").write_bytes(b"extra")
            with self.assertRaises(ValueError):
                D.verify_typescript(directory, manifest)
            (directory / "extra.js").unlink()
            source.write_bytes(b"changed compiler source!")
            with self.assertRaises(ValueError):
                D.verify_typescript(directory, manifest)


class ReviewAdmissionContracts(unittest.TestCase):
    def fixture(self, run):
        """Synthetic stopped metadata only; no actual checker or engine imports."""
        stop = run / "server/runs/owned/stop.json"
        stop.parent.mkdir(parents=True)
        stop.write_text("{}", encoding="utf-8")
        questions = [{"id": task, "language": lang, "prompt": "synthetic " + task}
                     for task, lang in zip(D.TASKS, D.LANGUAGES)]
        profile = {"model": "synthetic"}
        state = {"finished_utc": "synthetic", "new_hardware_event": False, "status": "coding-collected",
                 "owned_stop": {"receipt": {"status": "requested_stop"}, "launcher_returncode": 0,
                                "receipt_sha256": "a" * 64}, "requested_tasks": list(D.TASKS),
                 "collection": {"receipt_sha256": "a" * 64}, "suite_sha256": D.PINS["suite"],
                 "profile_name": "synthetic-profile", "profile_sha256": "a" * 64, "profile": profile,
                 "cohort": "diagnostic-frozen-coding-questions", "max_tokens": 2048,
                 "deadline_seconds_per_case": 1200, "effective_context_tokens": 16384,
                 "native_context_tokens": 262144, "request_sampling": {
                    "temperature": 0.0, "top_p": 0.95, "top_k": 20, "min_p": 0, "seed": 73}}
        collected = {"suite_sha256": D.PINS["suite"], "questions": questions, "tasks": [],
                     "model": "synthetic", "max_tokens": 2048, "temperature": 0.0, "seed": 73, "deadline": 1200}
        review = {"fixture_id": D.FIXTURE, "approved_for_isolated_grading": True, "reviewer": "unit source review",
                  "controller_sha256": "a" * 64, "collector_sha256": "a" * 64, "profile_sha256": "a" * 64,
                  "recorded_controls": {key: state.get(key) for key in ("profile_name", "cohort", "max_tokens",
                    "deadline_seconds_per_case", "request_sampling", "effective_context_tokens", "native_context_tokens")},
                  "tasks": {}}
        sources = {run / "owned-coding.json": state, run / "coding/collect.json": collected,
                   stop: state["owned_stop"]["receipt"], D.ROOT / "profiles/synthetic-profile.json": profile}
        return state, collected, review, questions, sources

    def test_all_requested_but_unrun_rows_remain_null(self):
        with tempfile.TemporaryDirectory() as temp:
            run = Path(temp)
            state, collected, review, questions, sources = self.fixture(run)
            with patch.object(D, "read", side_effect=lambda path: sources[path]), \
                    patch.object(D, "digest", return_value="a" * 64), patch.object(D, "frozen_questions", return_value=questions):
                _, rows = D.review_plan(run, review)
            self.assertEqual(len(rows), 12)
            self.assertTrue(all(row["reason"] == "not-run" and row["task_pass"] is None for row in rows))

    def test_accepts_equal_numeric_launcher_and_collector_temperature(self):
        """Keep all other sampler fields exact when the default is an int."""
        with tempfile.TemporaryDirectory() as temp:
            run = Path(temp)
            state, collected, review, questions, sources = self.fixture(run)
            sampler = state["request_sampling"]
            sampler["temperature"] = 0
            with patch.object(D, "read", side_effect=lambda path: sources[path]), \
                    patch.object(D, "digest", return_value="a" * 64), \
                    patch.object(D, "frozen_questions", return_value=questions):
                _, rows = D.review_plan(run, review)
                self.assertEqual(len(rows), 12)
                self.assertIs(type(sampler["temperature"]), int)
                for invalid in (False, "0", 0.1):
                    with self.subTest(temperature=invalid):
                        sampler["temperature"] = invalid
                        with self.assertRaisesRegex(ValueError, "Recorded temperature differs"):
                            D.review_plan(run, review)
                sampler["temperature"] = 0
                sampler["top_k"] = 20.0
                with self.assertRaisesRegex(ValueError, "Recorded sampling/cap differs"):
                    D.review_plan(run, review)

    def test_decimal_model_profile_reaches_reviewed_run_plan(self):
        with tempfile.TemporaryDirectory() as temp:
            run = Path(temp)
            state, collected, review, questions, sources = self.fixture(run)
            profile = sources.pop(D.ROOT / "profiles/synthetic-profile.json")
            state["profile_name"] = "qwen3-1.7b-q6-gpuall16k-f16-off-no-repack"
            review["recorded_controls"]["profile_name"] = state["profile_name"]
            sources[D.ROOT / "profiles" / (state["profile_name"] + ".json")] = profile
            with patch.object(D, "read", side_effect=lambda path: sources[path]), \
                    patch.object(D, "digest", return_value="a" * 64), \
                    patch.object(D, "frozen_questions", return_value=questions):
                _, rows = D.review_plan(run, review)
            self.assertEqual(len(rows), 12)
            self.assertTrue(all(row["reason"] == "not-run" for row in rows))

    def test_decimal_profile_support_does_not_allow_path_traversal(self):
        for name in ("../qwen3-1.7b", "qwen3..1.7b", "qwen3/1.7b"):
            with self.subTest(profile=name), tempfile.TemporaryDirectory() as temp:
                run = Path(temp)
                state, collected, review, questions, sources = self.fixture(run)
                state["profile_name"] = name
                review["recorded_controls"]["profile_name"] = name
                with patch.object(D, "read", side_effect=lambda path: sources[path]), \
                        patch.object(D, "digest", return_value="a" * 64):
                    with self.assertRaisesRegex(ValueError, "Exact reviewed profile differs"):
                        D.review_plan(run, review)

    def test_no_global_approval_or_hardware_event_fails_before_grading(self):
        for field, value in (("approved_for_isolated_grading", False), ("new_hardware_event", True)):
            with tempfile.TemporaryDirectory() as temp:
                run = Path(temp)
                state, collected, review, questions, sources = self.fixture(run)
                (review if field == "approved_for_isolated_grading" else state)[field] = value
                with patch.object(D, "read", side_effect=lambda path: sources[path]), patch.object(D, "digest", return_value="a" * 64):
                    with self.assertRaises(ValueError):
                        D.review_plan(run, review)

    def test_complete_final_still_requires_explicit_per_task_source_review(self):
        with tempfile.TemporaryDirectory() as temp:
            run = Path(temp)
            state, collected, review, questions, sources = self.fixture(run)
            state["input_tokens"] = {"intervals": 50}
            collected["tasks"] = [{"task": "intervals", "wall_seconds": 10, "finish_reason": "stop", "error": None}]
            request = {"endpoint": "http://127.0.0.1:8081/v1", "deadline": 1200, "payload": {
                "model": "synthetic", "stream": True, "stream_options": {"include_usage": True}, "max_tokens": 2048,
                "temperature": 0.0, "top_p": 0.95, "top_k": 20, "min_p": 0, "seed": 73, "cache_prompt": False,
                "messages": [{"role": "user", "content": questions[0]["prompt"]}]}}
            response_path = run / "coding/responses/intervals.json"
            response_path.parent.mkdir(parents=True)
            response_path.write_text("{}", encoding="utf-8")
            sources[run / "coding/requests/intervals.json"] = request
            sources[response_path] = {"choices": [{"finish_reason": "stop", "message": {"content": "source"}}],
                                      "benchmark": {"error": None}, "usage": {"prompt_tokens": 50}}
            with patch.object(D, "read", side_effect=lambda path: sources[path]), patch.object(D, "digest", return_value="a" * 64), \
                    patch.object(D, "frozen_questions", return_value=questions):
                _, rows = D.review_plan(run, review)
                self.assertEqual(rows[0]["reason"], "source-review-pending")
                self.assertIsNone(rows[0]["task_pass"])
                review["tasks"]["intervals"] = {"approved_for_isolated_grading": True, "whole_final_source_reviewed": False}
                with self.assertRaises(ValueError):
                    D.review_plan(run, review)


if __name__ == "__main__":
    unittest.main()
