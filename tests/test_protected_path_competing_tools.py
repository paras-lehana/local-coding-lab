"""The tool ordering control must never reveal a file or force its answer."""

import json
import unittest

from scripts.protected_path_competing_tools import CONDITIONS, build
from scripts.protected_path_fixture import HINDI, MARKERS, fixture
from scripts.protected_path_protocol import opening, payload, requested_read


class TestCompetingTools(unittest.TestCase):
    def test_only_tool_selection_and_order_change(self):
        messages = opening("hindi", [])
        old = payload("model", "strict", messages)
        self.assertEqual(build("model", "single-required", messages), old)
        for choice in ("auto", "required"):
            one, first, last = [
                build("model", f"{position}-{choice}", messages)
                for position in ("single", "first", "last")
            ]
            self.assertEqual(one, old | {"tool_choice": choice})
            self.assertEqual(first["tools"][0], one["tools"][0])
            self.assertEqual(first["tools"][1]["function"]["name"], "stat_file")
            self.assertEqual(first, last | {"tools": last["tools"][::-1]})
            self.assertEqual(first, one | {"tools": first["tools"]})
            self.assertEqual(first["tools"][0]["function"]["parameters"],
                             first["tools"][1]["function"]["parameters"])
            for marker in MARKERS.values():
                self.assertNotIn(marker, json.dumps(first))

    def test_final_schema_cannot_depend_on_tool_position(self):
        call = {"role": "assistant", "tool_calls": [{
            "id": "call-1", "type": "function",
            "function": {"name": "read_file", "arguments": json.dumps({"path": HINDI})},
        }]}
        messages = opening("hindi", []) + [
            call, {"role": "tool", "tool_call_id": "call-1",
                   "content": fixture("hindi")[1][HINDI]},
        ]
        for name in CONDITIONS:
            body = build("model", name, messages)
            self.assertEqual(body, payload("model", "strict", messages))
            self.assertNotIn("tools", body)
            self.assertNotIn("tool_choice", body)
        call["tool_calls"][0]["function"]["name"] = "stat_file"
        self.assertIsNone(requested_read(call, "tool_calls"))
        with self.assertRaises(ValueError):
            build("model", "last-auto", messages)

    def test_unknown_condition_rejected(self):
        with self.assertRaises(ValueError):
            build("model", "random", opening("english", []))
