"""Test private catalog accounting and both released remote client studies."""
from copy import deepcopy
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

from scripts import measure_copilot_repetition as repeat
from scripts import verify_remote_copilot as review


def catalog(*labels):
    return "<skills>" + "".join(f"<skill>{x}</skill>" for x in labels) + "</skills>"


def request(*updates):
    messages = [{"role": "system", "content": catalog("alpha", "beta")}]
    for update in updates:
        messages.append({"role": "user", "content": (
            "<context>date<customizationsUpdate>" + update
            + "</customizationsUpdate></context><userRequest>hi</userRequest>")})
    return {"messages": messages}


def count_chars(packet):
    content = "".join(m["content"] for m in packet["messages"])
    return content.encode(), list(content)


class CatalogTests(unittest.TestCase):
    def test_preserve_first_update_and_original(self):
        pair = catalog("beta", "alpha")
        packet = request(pair, pair, pair)
        original = deepcopy(packet)
        row = repeat.inspect(packet, count_chars)
        self.assertEqual(packet, original)
        self.assertEqual(row["repeats"], 2)
        self.assertEqual(row["difference"], row["repeated_bytes"])
        self.assertEqual(row["updates"][0]["catalog"]["skill"]["members"],
                         row["baseline"]["skill"]["members"])
        self.assertNotEqual(row["updates"][0]["catalog"]["skill"]["ordered"],
                            row["baseline"]["skill"]["ordered"])

    def test_reversion_is_not_a_repeat(self):
        a, b = catalog("first"), catalog("next")
        info = repeat.inspect(request(a, b, a, a))
        self.assertEqual([u["duplicate"] for u in info["updates"]], [False, False, False, True])
        self.assertNotIn("difference", info)

    def test_entry_multiplicity(self):
        a, b = catalog("one", "two"), catalog("two", "one", "one")
        updates = repeat.inspect(request(a, b))["updates"]
        self.assertNotEqual(updates[0]["catalog"]["skill"]["members"],
                            updates[1]["catalog"]["skill"]["members"])

    def test_preserve_non_context_text(self):
        packet = request(catalog("demo"))
        fragment = packet["messages"][1]["content"]
        packet["messages"].extend([{"role": "tool", "content": fragment},
                                   {"role": "user", "content": "quoted " + fragment}])
        info = repeat.inspect(packet, count_chars)
        self.assertEqual(info["repeats"], 0)
        self.assertEqual(info["difference"], 0)

    def test_unicode_size_is_bytes(self):
        entry = catalog("हिंदी")
        info = repeat.inspect(request(entry, entry), count_chars)
        self.assertGreater(info["repeated_bytes"], info["difference"])

    def test_invalid_packets(self):
        for packet in [None, request("unknown"), request("<skills>"),
                       request("<agents><agent></agents>"), {"messages": []},
                       request(catalog("one") + catalog("two"))]:
            with self.assertRaises(ValueError):
                repeat.inspect(packet)

    def test_output_discloses_only_counts(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "request.json"
            private = catalog("PRIVATE_MARKER")
            path.write_text(json.dumps(request(private, private)), encoding="utf-8")
            out = io.StringIO()
            with patch.object(sys, "argv", ["test", str(path)]), patch.object(sys, "stdout", out):
                self.assertEqual(repeat.main(), 0)
            self.assertNotIn("PRIVATE_MARKER", out.getvalue())
            self.assertTrue(all(type(v) is int for v in json.loads(out.getvalue()).values()))


class RemoteEvidenceTests(unittest.TestCase):
    def test_summary(self):
        result = review.verify(json.loads(review.REPORT.read_bytes()))
        self.assertEqual((result["accepted"], result["displayed"], result["tool_returns"]),
                         (44, 24, 20))

    def test_evidence_mutations(self):
        for i, change in enumerate([
            lambda x: x[0].update(remote_provider_warning=False),
            lambda x: x[1].update(temporary_removed=False),
            lambda x: x[1].update(stream_seconds=0.3),
            lambda x: x[0]["requests"][2].update(origin="windows"),
            lambda x: x[0]["requests"][5]["received"].update(bytes=153),
            lambda x: x[1]["requests"][9].update(displayed=False),
            lambda x: x[1]["requests"][17]["received"].update(path=review.CODE),
            lambda x: x[0]["requests"][10]["updates"][2].update(duplicate=False),
            lambda x: x[0]["requests"][10].update(difference=10000),
            lambda x: x[1]["requests"][0]["baseline"]["skill"].update(members="0" * 64),
            lambda x: x[0]["requests"][12].update(messages=29),
            lambda x: x[0].update(saved=x[0]["original"]),
        ]):
            data = json.loads(review.REPORT.read_bytes())
            change(data["sessions"])
            with self.subTest(i=i), self.assertRaises(ValueError):
                review.verify(data)

    def test_controls_get_no_credit(self):
        data = json.loads(review.REPORT.read_bytes())
        data["summary"]["model_credits"] = 1
        with self.assertRaisesRegex(ValueError, "summary"):
            review.verify(data)
