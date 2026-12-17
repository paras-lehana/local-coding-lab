"""Exercise the archive evidence boundary without a model or network."""

from hashlib import sha256
import json
from pathlib import Path
import tempfile
import unittest

from scripts.literal_replay import audit_case, canonical_hash, literal_outcome


TARGET = "logs/आज.txt"
MESSAGES = [{"role": "user", "content": "Copy\n" + TARGET}]


def choice(text: str, finish: str = "stop") -> dict:
    """Return the visible output and a deliberately misleading hidden field."""
    return {"finish_reason": finish, "message": {
        "content": text, "reasoning_content": TARGET}}


def save(path: Path, obj: dict | list) -> str:
    """Write exact test bytes and return their digest."""
    data = json.dumps(obj).encode()
    path.write_bytes(data)
    return sha256(data).hexdigest()


class TestLiteralReplay(unittest.TestCase):
    """Only a sealed, normally completed raw reply earns exact credit."""

    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        (self.base / "native").mkdir()
        self.case = self.base / "hindi"
        self.case.mkdir()
        self.request = self.case / "request.json"
        self.reply = self.case / "response.json"
        self.job = self.base / "native/receipt.json"
        self.result = self.base / "result.json"
        command = ["fixture", "--alias", "local", "--ctx-size", "2048"]
        save(self.base / "command.json", command)
        for which in ("before", "after"):
            save(self.base / f"events-{which}.json", [])
        self.receipt = {
            "resumed": True, "owned_job_empty": True, "cleanup_errors": [],
            "owned_process_exited": True, "stop_reason": "observer",
            "argv_sha256": canonical_hash(command)}
        save(self.job, self.receipt)
        self.packet = {
            "payload": {"messages": MESSAGES, "model": "local"},
            "deadline": 90, "response_file": "ignored-untrusted-file"}
        self.body = {
            "choices": [choice(TARGET)],
            "usage": {"prompt_tokens": 10, "completion_tokens": 5},
            "benchmark": {"wall_seconds": 1}, "timings": {"cache_n": 0}}
        self.row = {"request_sha256": save(self.request, self.packet),
                    "response_sha256": save(self.reply, self.body),
                    "usage": self.body["usage"], "finish_reason": "stop"}
        save(self.result, {"cases": {"hindi": self.row}})

    def replay(self) -> dict:
        """Use the public entry point on the private-format fixture."""
        return audit_case(self.request, MESSAGES, TARGET)

    def test_exact_and_no_content_disclosure(self) -> None:
        result = self.replay()
        self.assertEqual(result["outcome"], "exact")
        self.assertEqual(result["ctx-size"], "2048")
        self.assertTrue(result["original_request_pinned"])
        self.assertNotIn(TARGET, str(result))

    def test_changed_and_unfinished_replies(self) -> None:
        for text, finish, expected in [
            ("logs/today.txt", "stop", "changed"),
            ("\n" + TARGET, "stop", "extra-whitespace"),
            ("Here " + TARGET, "stop", "extra-text"),
            ("", "stop", "empty"), (TARGET, "length", "limited"),
            (TARGET, "tool_calls", "unfinished")]:
            with self.subTest(expected=expected):
                result = literal_outcome(TARGET, choice(text, finish), {}, None)
                self.assertEqual(result, expected)

    def test_invalid_or_expired_deadline(self) -> None:
        for elapsed in [None, True, -1, float("nan")]:
            with self.assertRaises(ValueError):
                literal_outcome(TARGET, choice(TARGET),
                                {"wall_seconds": elapsed}, 4)
        self.assertEqual(literal_outcome(TARGET, choice(TARGET),
                         {"wall_seconds": 5}, 4), "late")

    def test_reject_changed_prompt_or_command(self) -> None:
        with self.assertRaisesRegex(ValueError, "Different messages"):
            audit_case(self.request, MESSAGES * 2, TARGET)
        save(self.base / "command.json", ["wrong"])
        with self.assertRaisesRegex(ValueError, "command"):
            self.replay()

    def test_reject_tampered_request_or_response(self) -> None:
        save(self.request, self.packet | {"deadline": 100})
        with self.assertRaisesRegex(ValueError, "Request digest"):
            self.replay()
        save(self.request, self.packet)
        save(self.reply, self.body | {"unexpected": True})
        with self.assertRaisesRegex(ValueError, "Response digest"):
            self.replay()

    def test_require_job_closure_and_unchanged_events(self) -> None:
        save(self.job, self.receipt | {"owned_job_empty": False})
        with self.assertRaisesRegex(ValueError, "Unclosed"):
            self.replay()
        save(self.job, self.receipt)
        save(self.base / "events-after.json", [1])
        with self.assertRaisesRegex(ValueError, "Event"):
            self.replay()

    def test_missing_response_needs_original_failure(self) -> None:
        self.reply.unlink()
        with self.assertRaisesRegex(ValueError, "Missing previously"):
            self.replay()
        save(self.result, {"cases": {"hindi": {
            "request_sha256": self.row["request_sha256"],
            "status": "deadline"}}})
        self.assertEqual(self.replay()["outcome"], "no-response")

    def test_field_bound_format_has_no_digest_credit(self) -> None:
        self.row.pop("response_sha256")
        self.row.update(visible=TARGET, wire=self.body["benchmark"],
                        timings=self.body["timings"])
        save(self.result, {"cases": {"hindi": self.row}})
        self.assertEqual(self.replay()["response_binding"], "original-fields")
        save(self.reply, self.body | {"choices": [choice("another")]})
        with self.assertRaisesRegex(ValueError, "fields differ"):
            self.replay()

    def test_legacy_requests_preserve_lower_confidence(self) -> None:
        self.row.pop("request_sha256")
        self.request = self.case / "hindi.request.json"
        save(self.request, self.packet)
        save(self.case / "hindi.response.json", self.body)
        save(self.result, {"cases": {"hindi": self.row}})
        self.assertFalse(self.replay()["original_request_pinned"])
