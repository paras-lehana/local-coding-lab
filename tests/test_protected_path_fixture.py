"""Check exact path binding and missing-source handling in the read probe."""

from hashlib import sha256
import json
from pathlib import Path
import tempfile
import unittest

from scripts.protected_path_fixture import (
    ARMS, ENGLISH, HINDI, TRANSLITERATED, fixture, message_result,
    prompt, routing_replay,
)


def turn(arm: str) -> tuple[list[dict], str]:
    """Construct a synthetic tool trip with exact current source text."""
    path, files = fixture(arm)
    body = files.get(path, "FILE_NOT_FOUND")
    marker = body.split("=")[1].strip() if path in files else None
    function = {"name": "read_file", "arguments": json.dumps({"path": path})}
    call = {"id": "probe", "type": "function", "function": function}
    return [
        {"role": "user", "content": prompt(arm)},
        {"role": "assistant", "tool_calls": [call]},
        {"role": "tool", "tool_call_id": "probe", "content": body},
    ], json.dumps({"path": path, "marker": marker})


class TestProtectedPath(unittest.TestCase):
    """No answer alone can establish a successful current read."""

    def test_exact_utf8_and_escaped_json(self) -> None:
        for arm in ARMS:
            messages, result = turn(arm)
            self.assertEqual(message_result(arm, messages, result, "stop"),
                             "pass")

    def test_decoy_or_old_result_cannot_pass(self) -> None:
        messages, result = turn("hindi")
        messages[1:] = turn("english")[0][1:]
        self.assertEqual(message_result("hindi", messages, result, "stop"),
                         "wrong-file")
        messages, _ = turn("hindi")
        self.assertEqual(message_result("changed", messages, result, "stop"),
                         "stale-or-altered-return")
        self.assertEqual(message_result("missing", messages, result, "stop"),
                         "stale-or-altered-return")

    def test_wrong_id_extra_call_and_malformed_path(self) -> None:
        messages, result = turn("hindi")
        messages[2]["tool_call_id"] = "missing"
        self.assertEqual(message_result("hindi", messages, result, "stop"),
                         "unverified-read")
        messages, result = turn("hindi")
        calls = messages[1]["tool_calls"]
        calls[0]["function"]["arguments"] = '{"path":"../other.txt"}'
        self.assertEqual(message_result("hindi", messages, result, "stop"),
                         "unverified-read")
        calls.append(calls[0])
        self.assertEqual(message_result("hindi", messages, result, "stop"),
                         "call-mismatch")

    def test_unfinished_or_ambiguous_final(self) -> None:
        messages, result = turn("missing")
        self.assertEqual(message_result("missing", messages, result, "length"),
                         "incomplete")
        self.assertEqual(message_result("missing", messages,
                         '{"path":"a","path":"b"}', "stop"), "invalid-json")
        self.assertEqual(message_result("missing", messages, "{}", "stop"),
                         "wrong-result")
        self.assertEqual(message_result("missing", [], result, "stop"),
                         "turn-mismatch")

    def test_archive_only_opens_fixture_names(self) -> None:
        cases = [HINDI, ENGLISH, TRANSLITERATED, "../secret", HINDI + "\n"]
        rows = [{"request_sha256": str(i), "job_sha256": "a",
                 "outcome": "exact" if i == 0 else "changed",
                 "visible_sha256": sha256(text.encode()).hexdigest()}
                for i, text in enumerate(cases)]
        rows.append({"outcome": "limited"})
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "fresh"
            result = routing_replay(root, rows)
            self.assertEqual([x["route"] for x in result["cases"]],
                             ["target", "decoy", "decoy", "unmatched",
                              "unmatched"])
            with self.assertRaises(FileExistsError):
                routing_replay(root, rows)
            with self.assertRaisesRegex(ValueError, "Duplicate"):
                routing_replay(Path(temp) / "repeat", [rows[0], rows[0]])
