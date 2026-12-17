"""Check the public replay protocol, including unsupported combinations."""

import json
import unittest

from scripts.protected_path_fixture import ENGLISH, HINDI, MARKERS, fixture
from scripts.protected_path_protocol import MODES, opening, payload, requested_read


def sample():
    return {
        "role": "assistant", "content": "",
        "tool_calls": [{
            "id": "call-1", "type": "function",
            "function": {"name": "read_file",
                         "arguments": json.dumps({"path": HINDI})},
        }],
    }


class TestProtocol(unittest.TestCase):
    def setUp(self):
        self.first = opening("hindi", [])
        self.messages = self.first + [
            sample(), {"role": "tool", "tool_call_id": "call-1",
                       "content": fixture("hindi")[1][HINDI]}]

    def test_isolate_the_tool_switch(self):
        auto = payload("model", "auto", self.first)
        required = payload("model", "required", self.first)
        self.assertEqual(auto | {"tool_choice": "required"}, required)
        for mode in ("plain", "strict"):
            self.assertEqual(payload("model", mode, self.first), required)
        self.assertEqual(payload("model", "auto", self.messages),
                         payload("model", "required", self.messages))

    def test_schema_is_only_on_the_final_and_gives_no_values(self):
        plain = payload("model", "plain", self.messages)
        strict = payload("model", "strict", self.messages)
        schema = strict.pop("response_format")
        self.assertEqual(plain, strict)
        self.assertNotIn("tools", strict)
        self.assertNotIn("tool_choice", strict)
        for key, value in MARKERS.items():
            self.assertNotIn(key, json.dumps(schema, ensure_ascii=False))
            self.assertNotIn(value, json.dumps(schema))
        for mode in MODES:
            self.assertNotIn("response_format", payload("m", mode, self.first))

    def test_only_one_exact_call_allowed(self):
        self.assertEqual(requested_read(sample(), "tool_calls"), ("call-1", HINDI))
        self.assertIsNone(requested_read(sample(), "stop"))
        for args in ('{"path":"../other"}', '{"path":"logs/today.txt","path":"x"}'):
            message = sample()
            message["tool_calls"][0]["function"]["arguments"] = args
            self.assertIsNone(requested_read(message, "tool_calls"))
        message = sample()
        message["tool_calls"] *= 2
        self.assertIsNone(requested_read(message, "tool_calls"))

    def test_replay_only_the_bound_history(self):
        prior = self.messages + [{"role": "assistant", "content": "old answer"}]
        for arm in ("changed", "missing"):
            self.assertEqual(opening(arm, prior)[:-1], prior)
            self.assertEqual(len(opening(arm, [])), 1)
        with self.assertRaises(ValueError):
            opening("english", prior)
        prior[2]["tool_call_id"] = "another-call"
        with self.assertRaises(ValueError):
            opening("changed", prior)
        with self.assertRaises(ValueError):
            payload("model", "strict", prior[:-1])
        prior[2].update(tool_call_id="call-1", content="not the original")
        with self.assertRaises(ValueError):
            opening("missing", prior)

    def test_wrong_source_does_not_establish_hindi_history(self):
        prior = self.messages + [{"role": "assistant", "content": "old answer"}]
        prior[1]["tool_calls"][0]["function"]["arguments"] = json.dumps(
            {"path": ENGLISH})
        prior[2]["content"] = fixture("hindi")[1][ENGLISH]
        with self.assertRaises(ValueError):
            opening("missing", prior)
        with self.assertRaises(ValueError):
            opening("changed", [None] * 4)

    def test_reject_unknown_mode_and_unfinished_dialogue(self):
        with self.assertRaises(ValueError):
            payload("model", "unknown", self.first)
        with self.assertRaises(ValueError):
            payload("model", "strict", [sample()])
        with self.assertRaises(ValueError):
            opening("missing", self.messages)
