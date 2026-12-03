"""Offline receipt/parser contracts; never execute candidate source."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import types
import unittest
from unittest.mock import Mock, patch

BASE = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "common_reviewed", BASE / "experiments/coding/grade_reviewed.py")
grader = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(grader)


class ReviewTests(unittest.TestCase):
    def outcome(self, entries, *, returncode=0, status="exited"):
        return {"status": status, "returncode": returncode, "stderr": "",
                "stdout": json.dumps({"passed": sum(r["passed"] for r in entries),
                                      "total": len(entries), "checks": entries})}

    def review_fixture(self, root: Path) -> tuple[Path, dict]:
        """Create synthetic completed evidence; candidate text is never run."""
        run = root / "run"
        (run / "coding/requests").mkdir(parents=True)
        (run / "coding/responses").mkdir()
        source = "def subtract_intervals(base, cuts):\n    return []"
        request = run / "coding/requests/intervals.json"
        response = run / "coding/responses/intervals.json"
        grader.save(request, {"fixture": "unexecuted synthetic request"})
        grader.save(response, {"choices": [{"finish_reason": "stop",
                    "message": {"content": source, "tool_calls": []}}],
                    "benchmark": {"error": None}})
        collection = run / "coding/collect.json"
        grader.save(collection, {"suite_sha256": grader.PINS["suite"],
                    "deadline": 1200, "tasks": [{"task": "intervals",
                    "finish_reason": "stop", "error": None,
                    "wall_seconds": 1.25}]})
        state_path = run / "owned-coding.json"
        grader.save(state_path, {
            "cohort": "diagnostic-frozen-coding-questions",
            "finished_utc": "2026-12-03T00:00:00+00:00",
            "owned_stop": {"receipt": {"status": "requested_stop"},
                           "launcher_returncode": 0},
            "new_hardware_event": False, "requested_tasks": list(grader.TASKS),
            "suite_sha256": grader.PINS["suite"],
            "collection": {"receipt_sha256": grader.digest(collection)}})
        review = {
            "fixture_id": "frozen-coding-v1-four", "reviewer": "Test fixture",
            "controller_sha256": grader.digest(state_path),
            "collector_sha256": grader.digest(collection),
            "tasks": {"intervals": {
                "approved_for_isolated_grading": True,
                "response_sha256": grader.digest(response),
                "request_sha256": grader.digest(request),
                "source_sha256": hashlib.sha256(source.encode()).hexdigest(),
                "selection": {"kind": "whole-answer"}}}}
        return run, review

    def test_completed_review_keeps_missing_tasks_unscored(self) -> None:
        """One approved completed task never becomes a complete four-task run."""
        with tempfile.TemporaryDirectory(dir=BASE) as temp:
            run, review = self.review_fixture(Path(temp))
            _, rows = grader.review_plan(run, review)
            self.assertEqual(len(rows), 4)
            self.assertEqual(rows[0]["status"], "reviewed-ready")
            self.assertTrue(all(row["reason"] == "not-run" for row in rows[1:]))
            self.assertTrue(all(row["task_pass"] is None for row in rows))

    def test_changed_reviewed_artifacts_cannot_reuse_approval(self) -> None:
        """Request, response, selection and final-receipt pins are independent."""
        for field in ("request_sha256", "response_sha256", "source_sha256",
                      "controller_sha256", "collector_sha256"):
            with self.subTest(field=field), \
                    tempfile.TemporaryDirectory(dir=BASE) as temp:
                run, review = self.review_fixture(Path(temp))
                target = review if field in {"controller_sha256",
                                            "collector_sha256"} else review[
                                                "tasks"]["intervals"]
                target[field] = "0" * 64
                with self.assertRaises(ValueError):
                    grader.review_plan(run, review)

    def test_approval_does_not_authorize_incomplete_output(self) -> None:
        """An explicit approval cannot turn a length-limited reply into code."""
        with tempfile.TemporaryDirectory(dir=BASE) as temp:
            run, review = self.review_fixture(Path(temp))
            response = run / "coding/responses/intervals.json"
            body = grader.read(response)
            body["choices"][0]["finish_reason"] = "length"
            response.write_text(json.dumps(body), encoding="utf-8")
            review["tasks"]["intervals"]["response_sha256"] = grader.digest(
                response)
            _, rows = grader.review_plan(run, review)
            self.assertEqual(rows[0]["status"], "unscored")
            self.assertEqual(rows[0]["reason"], "incomplete-or-failed-transport")
            self.assertNotIn("source", rows[0])

    def test_matching_hash_cannot_bypass_required_normal_stop(self) -> None:
        """A newly hashed failed stop still cannot authorize model-code grading."""
        with tempfile.TemporaryDirectory(dir=BASE) as temp:
            run, review = self.review_fixture(Path(temp))
            state_path = run / "owned-coding.json"
            state = grader.read(state_path)
            state["owned_stop"]["launcher_returncode"] = 1
            state_path.write_text(json.dumps(state), encoding="utf-8")
            review["controller_sha256"] = grader.digest(state_path)
            with self.assertRaises(ValueError):
                grader.review_plan(run, review)

    def test_whole_answer_is_not_implicitly_reselected(self):
        self.assertEqual(grader.selected_source(
            "  source\n", {"kind": "whole-answer"}), "source")
        with self.assertRaises(ValueError):
            grader.selected_source(chr(96) * 3 + "\ncode\n" + chr(96) * 3,
                                   {"kind": "whole-answer"})

    def test_explicit_fence_selects_intended_replacement(self):
        fence = chr(96) * 3
        content = fence + "python\nold\n" + fence + "\n" + fence + "python\nnew\n" + fence
        self.assertEqual(grader.selected_source(
            content, {"kind": "fence", "index": 1}), "new")
        for index in (-1, 2, True):
            with self.assertRaises(ValueError):
                grader.selected_source(content, {"kind": "fence", "index": index})

    def test_infrastructure_is_unscored(self):
        for result in ({"status": "timeout", "returncode": -9},
                       {"status": "exited", "returncode": 1},
                       {"status": "exited", "returncode": 0, "stdout": ""}):
            grade = grader.classify(result, "intervals")
            self.assertIsNone(grade["task_pass"])
            self.assertIsNone(grade["checks_passed"])

    def test_frozen_pass_needs_exact_expected_count(self):
        entries = [{"passed": True} for _ in range(105)]
        grade = grader.classify(self.outcome(entries), "intervals")
        self.assertTrue(grade["task_pass"])
        self.assertEqual(grade["checks_run"], 105)
        grade = grader.classify(self.outcome(entries[:-1]), "intervals")
        self.assertIsNone(grade["task_pass"])

    def test_compile_load_is_one_observed_failure(self):
        grade = grader.classify(self.outcome([
            {"label": "compile/load", "passed": False, "error": "SyntaxError: invalid"}
        ]), "intervals")
        self.assertFalse(grade["task_pass"])
        self.assertEqual(grade["checks_run"], 1)
        self.assertFalse(grade["all_frozen_checks_reached"])

    def test_screening_remains_review_required(self):
        grade = grader.classify(self.outcome([
            {"label": "compile/load", "passed": False,
             "error": "Pure code task attempted an external or dynamic capability"}
        ]), "js_pool")
        self.assertEqual(grade["status"], "screening-review-required")
        self.assertIsNone(grade["checks_passed"])

    def test_malformed_checker_summary_never_passes(self):
        result = self.outcome([{"passed": True} for _ in range(8)])
        body = json.loads(result["stdout"])
        body["passed"] = 9
        result["stdout"] = json.dumps(body)
        self.assertIsNone(grader.classify(result, "js_merge")["task_pass"])

    def test_colliding_or_wrong_evaluator_basenames_rejected(self):
        sources = {"python": Path("evaluate.py"),
                   "javascript": Path("evaluate_js.cjs"),
                   "suite": Path("suite.py")}
        grader.validate_grader_names(sources)
        for kind in ("python", "javascript", "suite"):
            with self.assertRaises(ValueError):
                grader.validate_grader_names(
                    sources | {kind: Path("selected-response.json")})

    def test_process_creation_failure_preserves_prior_results(self):
        """Mock only process execution; no model code or WSL process runs."""
        with tempfile.TemporaryDirectory(dir=BASE) as temp:
            root = Path(temp)
            paths = {
                "suite": root / "benchmarks/checks/coding-v1/suite.py",
                "python": root / "fixtures/evaluate.py",
                "javascript": root / "fixtures/evaluate_js.cjs",
                "isolation": root / "scripts/run_isolated.py",
            }
            for path in paths.values():
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("fixture bytes", encoding="utf-8")
            node = root / "node"
            node.write_text("nonexecutable runtime fixture", encoding="utf-8")
            run = root / "run"
            run.mkdir()
            grader.save(run / "owned-coding.json", {})
            review = root / "review.json"
            grader.save(review, {"runtime_pins": {"node_sha256": grader.digest(node)}})
            rows = [{
                "task": name, "status": "reviewed-ready",
                "source": "unexecuted source fixture", "task_pass": None,
                "checks_passed": None, "checks_run": None,
            } for name in grader.TASKS]
            successful_probe = {"status": "exited", "returncode": 0,
                                "stdout": "{}", "stderr": ""}
            bounded = Mock(side_effect=[
                successful_probe,
                self.outcome([{"passed": True} for _ in range(105)]),
                OSError("synthetic process creation failure"),
            ])
            isolation = types.ModuleType("run_isolated")
            isolation.base_command = Mock(return_value=["unexecuted-bwrap"])
            isolation.bounded = bounded
            args = argparse.Namespace(
                run=run, review=review, output=run / "grading",
                python_evaluator=paths["python"],
                js_evaluator=paths["javascript"], node=node,
                node_sha256=grader.digest(node))
            with patch.object(grader, "ROOT", root), patch.object(
                    grader, "PINS", {name: grader.digest(path)
                                    for name, path in paths.items()}), patch.object(
                    grader.sys, "platform", "linux"), patch.object(
                    grader.shutil, "which", return_value="/bwrap"), patch.object(
                    grader.os, "readlink", return_value="namespace-fixture"), patch.object(
                    grader, "review_plan",
                    return_value=({"cohort": "diagnostic"}, rows)), patch.dict(
                    sys.modules, {"run_isolated": isolation}), patch.object(
                    sys, "path", list(sys.path)):
                with self.assertRaisesRegex(OSError, "synthetic"):
                    grader.execute(args)
            result = grader.read(args.output / "reviewed-grades.json")
            self.assertEqual(len(result["tasks"]), 4)
            self.assertTrue(result["tasks"][0]["task_pass"])
            self.assertEqual(result["tasks"][1]["status"],
                             "unscored-infrastructure-exception")
            self.assertEqual(result["tasks"][2]["status"],
                             "unscored-isolation-pending")
            self.assertEqual(bounded.call_count, 3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
