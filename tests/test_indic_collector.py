"""Pure offline schema/classification checks; no network or worker is launched."""
import json
import tempfile
from pathlib import Path
import unittest

from scripts import collect_indic_v1 as collector
from scripts import grade_indic_v1 as grader


def response(content: str = "{}", finish: str | None = "stop",
             tools: list | None = None, error: str | None = None) -> dict:
    """Construct a saved streamed-worker response, never a network response."""
    return {"choices": [{"finish_reason": finish, "message": {
        "role": "assistant", "content": content,
        "reasoning_content": "private reasoning is not the answer",
        "tool_calls": tools or [],
    }}], "benchmark": {"error": error}}


class IndicCollectorTests(unittest.TestCase):
    """Protect prompt isolation, endpoint identity and incomplete boundaries."""

    def test_default_payload_is_question_only(self) -> None:
        """No expected answer, old history, tools or grading data is sent."""
        case = collector.load_cases()[0]
        payload = collector.make_payload(case["prompt"], "test-alias")
        self.assertEqual(payload, {
            "model": "test-alias", "stream": True,
            "stream_options": {"include_usage": True},
            "max_tokens": 1024, "temperature": 0,
            "top_p": 1.0, "top_k": 0, "min_p": 0,
            "seed": 73, "cache_prompt": False,
            "messages": [{"role": "user", "content": case["prompt"]}],
        })

    def test_question_fixture_refuses_answer_fields(self) -> None:
        """A future accidental expected-value field cannot leak into collection."""
        data = {"fixture_id": "indic-v1", "version": 1,
                "cases": collector.load_cases()}
        data["cases"][0]["expected"] = "must not deliver"
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "cases.json"
            path.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(ValueError):
                collector.load_cases(path)

    def test_endpoint_and_alias_are_explicit(self) -> None:
        """Reject nonlocal, wrong-port, credential-bearing and nonfinite inputs."""
        valid = "http://127.0.0.1:8081/v1"
        self.assertEqual(collector.validate_settings(
            valid, "model-id", 600, 0, 1024), valid)
        for endpoint in ("https://example.com/v1", "http://localhost:8080/v1",
                         "http://name:secret@localhost:8081/v1"):
            with self.subTest(endpoint=endpoint), self.assertRaises(ValueError):
                collector.validate_settings(endpoint, "model-id", 600, 0, 1024)
        for deadline in (float("nan"), float("inf"), 0, 1201):
            with self.subTest(deadline=deadline), self.assertRaises(ValueError):
                collector.validate_settings(valid, "model-id", deadline, 0, 1024)

    def test_health_is_not_model_identity(self) -> None:
        """A healthy endpoint advertising another alias is not eligible."""
        collector.validate_ready({"status": "ok"},
                                 {"data": [{"id": "wanted"}]}, "wanted")
        for health, models in (({"status": "loading"}, {"data": [{"id": "wanted"}]}),
                               ({"status": "ok"}, {"data": [{"id": "other"}]})):
            with self.subTest(health=health), self.assertRaises(ValueError):
                collector.validate_ready(health, models, "wanted")

    def test_stop_content_is_complete_but_not_graded(self) -> None:
        """Collection recognizes delivery, not whether the model is correct."""
        receipt = collector.classify_response(response("bad JSON"), None)
        self.assertEqual(receipt["status"], "complete")
        self.assertEqual(receipt["answer"], "bad JSON")
        self.assertNotIn("score", receipt)
        self.assertNotIn("reasoning_content", receipt)

    def test_length_empty_tool_and_missing_finish_are_incomplete(self) -> None:
        """Do not promote a valid-looking partial answer or tool-only response."""
        for body in (response("{}", "length"), response("", "stop"),
                     response("{}", None), response("{}", "stop", [{}])):
            with self.subTest(body=body):
                self.assertEqual(collector.classify_response(body, None)[
                    "status"], "incomplete")

    def test_deadline_wins_and_transport_is_distinct(self) -> None:
        """Late finished-looking output does not override the outer deadline."""
        receipt = collector.classify_response(response(), "whole_prompt_deadline")
        self.assertEqual(receipt["status"], "incomplete")
        self.assertEqual(collector.classify_response(None, "worker_exit_1")[
            "status"], "infrastructure_error")
        self.assertEqual(collector.classify_response(
            response(error="unexpected_finish_reason"), "worker_exit_2")[
                "status"], "incomplete")
        self.assertEqual(collector.classify_response(
            response("", error="empty_or_tool_only_answer"),
            "worker_exit_2")["status"], "incomplete")

    def test_answer_schema_matches_grader_and_missing_stays_unscored(self) -> None:
        """Collector receipts feed the offline grader without inventing coverage."""
        document = {"fixture_id": "indic-v1", "answers": {
            "INDIC-01-numerals": collector.classify_response(response(
                '{"ticket_id":"042","retries":0,"timeout_minutes":15}'), None),
            "INDIC-02-negation": collector.classify_response(
                response('{"delete_old_backup":false}', "length"), None),
        }}
        checks, _ = grader.read_json(grader.CHECKS)
        result = grader.grade_document(document, checks)
        self.assertEqual(result["summary"]["deterministic_passed"], 1)
        self.assertEqual(result["summary"]["deterministic_unscored"], 5)
        self.assertEqual(result["summary"]["completed"], 1)


if __name__ == "__main__":
    unittest.main()
