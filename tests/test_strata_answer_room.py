"""Regression checks for thresholds and history controls without private captures."""
import json
import unittest
from types import SimpleNamespace

from scripts import verify_strata_answer_room as verify
from scripts.strata_answer_room import history_copy, planned_budget


class MockEngine:
    pass


class Probe:
    engine = MockEngine()

    def _run(self, ids, thinking, tools, max_new, sampling, cancel):
        budget = sampling["limit"]
        parser = self.parser_cls(thinking=thinking, tools=tools)
        yield parser, budget

    def parser_cls(self, **kwargs):
        raise AssertionError("worker advanced beyond the stop")


class TestRoom(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(verify.REPORT.read_bytes())

    def test_public_receipt(self):
        self.assertEqual(verify.sha(verify.REPORT.read_bytes()), verify.RECEIPT)
        self.assertEqual(verify.check(self.data), 32)

    def test_refuse_live(self):
        with self.assertRaisesRegex(ValueError, "MockEngine"):
            planned_budget(SimpleNamespace(engine=object()), {}, [], True, 8192)

    def test_stop_point(self):
        import sys
        if sys.gettrace() is not None:
            self.skipTest("worker refuses a debugger")
        self.assertEqual(planned_budget(Probe(), {"limit": 128}, [], True, 8192), 128)
        self.assertIsNone(sys.gettrace())

    def test_history_copy(self):
        messages = [{"role": role} for role in ("user", "assistant", "user", "assistant", "tool")]
        result, older, active = history_copy(messages)
        self.assertEqual([len(older), len(active)], [1, 1])
        self.assertNotEqual(older, active)
        self.assertEqual(result[1]["reasoning_content"], older[0])
        self.assertNotIn("reasoning_content", messages[1])

    def test_threshold(self):
        self.assertIsNone(verify.expected("high", 1023, 0))
        self.assertEqual(verify.expected("xhigh", 1024, None), 512)
        self.assertEqual(verify.expected("high", 8192, 8192), 6144)
        self.assertIsNone(verify.expected("off", 8192, 512))

    def test_input_swap(self):
        self.data["rows"]["P16"]["request"] = self.data["rows"]["C16"]["request"]
        with self.assertRaisesRegex(ValueError, "input"):
            verify.check(self.data)

    def test_history_tamper(self):
        row = self.data["rows"]["C16"]
        row["api_false"] = row["direct_false"]
        with self.assertRaisesRegex(ValueError, "markers"):
            verify.check(self.data)

    def test_failed_control(self):
        self.data["streams"]["P16"][-1][-1] = True
        with self.assertRaisesRegex(ValueError, "replay"):
            verify.check(self.data)

    def test_matrix_missing(self):
        self.data["matrix"]["C16"].pop()
        with self.assertRaisesRegex(ValueError, "matrix"):
            verify.check(self.data)

    def test_alias(self):
        self.data["aliases"]["C16"]["nested"] = 512
        with self.assertRaisesRegex(ValueError, "field mapping"):
            verify.check(self.data)

    def test_closure(self):
        self.data["jobs"][1]["closed"] = False
        with self.assertRaisesRegex(ValueError, "job"):
            verify.check(self.data)
