"""Checks for client evidence and offline request measurement."""
import json
import unittest
from copy import deepcopy

from scripts import measure_copilot_request as sizing
from scripts import verify_copilot_delivery as review


def fake_counter(packet):
    """A predictable size for arithmetic checks, independent of model files."""
    tokens = 100 + 10 * len(packet.get("tools", []))
    return b"dummy", list(range(tokens))


class RequestSizingTests(unittest.TestCase):
    def test_both_limits(self):
        for key in ("max_tokens", "max_completion_tokens"):
            packet = {key: 50, "tools": [{"type": "function", "function": {"name": "view"}}]}
            saved = deepcopy(packet)
            data = sizing.measure(fake_counter, packet, 180, 105)
            self.assertEqual(packet, saved)
            self.assertEqual(data["input_tokens"], 110)
            self.assertEqual(data["schema_delta"], 10)
            self.assertEqual(data["remaining"], 20)
            self.assertEqual(data["input_margin"], -5)
            self.assertEqual(data["output_field"], key)

    def test_invalid_output(self):
        for packet in ({}, {"max_tokens": True}, {"max_completion_tokens": -1},
                       {"max_tokens": 50, "max_completion_tokens": 50}):
            with self.subTest(packet=packet), self.assertRaises(ValueError):
                sizing.measure(fake_counter, packet, 180, 120)

    def test_invalid_context(self):
        for slot, limit in [(100, 90), (False, 10), (180, -1), (100, 101), (100, 0)]:
            with self.subTest(slot=slot, limit=limit), self.assertRaises(ValueError):
                sizing.measure(fake_counter, {"max_tokens": 50}, slot, limit)

    def test_unrecognized_tools(self):
        for tools in (["read"], None, {}, [{"type": "function", "function": {}}]):
            with self.subTest(tools=tools), self.assertRaises(ValueError):
                sizing.measure(fake_counter, {"max_tokens": 50, "tools": tools}, 200, 120)


class ReceiptTests(unittest.TestCase):
    def test_transport(self):
        evidence = json.loads(review.ROUTES.read_bytes())
        self.assertEqual(review.verify_routes(evidence)["streams"], 5)
        for change in (
            lambda e: e.update(inference=True),
            lambda e: e["temporary"]["results"][0].update(original="200"),
            lambda e: e["existing"]["results"][1].update(terminal=False),
            lambda e: e["existing"].update(original_tunnels_preserved=False),
            lambda e: e["existing"]["results"].pop(),
        ):
            sample = deepcopy(evidence)
            change(sample)
            with self.assertRaises(ValueError):
                review.verify_routes(sample)

    def test_rollup(self):
        counts = review.verify(json.loads(review.REPORT.read_bytes()))
        self.assertEqual((counts["profiles"], counts["requests"], counts["tools"]), (11, 62, 26))
        self.assertEqual((counts["displayed"], counts["greeting_present"], counts["complete"]),
                         (23, 17, 16))

    def test_mutations(self):
        edits = [
            lambda s: s[0].update(initial_denials=1),
            lambda s: s[1].update(kept=False),
            lambda s: s[1]["requests"][1].update(revisions=review.RULES),
            lambda s: s[1]["requests"][10]["received"].update(bytes=0),
            lambda s: s[1]["requests"][14]["received"].update(sha256="0" * 64),
            lambda s: s[2]["requests"][0].update(files=s[3]["requests"][0]["files"]),
            lambda s: s[3]["requests"][2]["received"].update(path="north/AGENTS.md"),
            lambda s: s[4]["trials"][2].update(user_delivered=True),
            lambda s: s[5]["trials"][0].update(result="displayed"),
            lambda s: s[6].update(history_stable=False),
            lambda s: s[7]["requests"][1].update(files=sorted(review.RULES)),
            lambda s: s[8].update(input_limit=24576),
            lambda s: s[9]["requests"][1].update(schema_delta=0),
            lambda s: s[10]["requests"][0].update(remaining=-1),
        ]
        for i, change in enumerate(edits):
            data = json.loads(review.REPORT.read_bytes())
            change(data["sessions"])
            with self.subTest(i=i), self.assertRaises(ValueError):
                review.verify(data)

    def test_no_grade(self):
        data = json.loads(review.REPORT.read_bytes())
        data["summary"]["scored"] = 1
        with self.assertRaisesRegex(ValueError, "summary"):
            review.verify(data)

    def test_known_edit(self):
        # Run only the synthetic implementation reconstructed by the verifier.
        # No code is loaded from client responses or mutable workspace copies.
        text = review.sources("single02", True)[review.CODE]
        env = {}
        exec(compile(text, "<controlled retry fixture>", "exec"), env)
        delay = env["retry_delay_ms"]
        for n, expected in [(0, 150), (1, 600), (2, 1350), (3, 1800), (4, 1800),
                            (5, 1800), (10**20, 1800)]:
            self.assertEqual(delay(n), expected)
            self.assertIs(type(delay(n)), int)
        for value in (True, False, 1.0, "1", None):
            with self.assertRaises(TypeError):
                delay(value)
        with self.assertRaises(ValueError):
            delay(-1)
