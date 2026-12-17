"""Guard paired-item identity, cap semantics and external-only attribution."""
import hashlib
import json
import unittest

from scripts import review_flash_loop_limits as audit


def make_arm():
    params = dict(arm="T1", T=1, omega=0)
    return [dict(params, i=1, passed=False, finish="stop", tokens=42, think_tokens=3),
            dict(params, i=0, passed=True, finish="length", tokens=65536, think_tokens=33),
            dict(params, summary=True, suite="test", n=2, passed=1, cap_hits=1, avg_tokens=32789)]


class FlashLoopReview(unittest.TestCase):
    def setUp(self):
        self.receipt = json.loads(audit.REPORT.read_bytes())

    def test_source_bytes_checked_before_parsing(self):
        pin = dict(bytes=3, sha256=hashlib.sha256(b"abc").hexdigest())
        self.assertEqual(audit.checked(b"abc", pin), b"abc")
        for body in (b"adc", b"abcd"):
            with self.assertRaises(ValueError):
                audit.checked(body, pin)

    def test_index_by_item_even_after_shuffle(self):
        result = audit.index(make_arm(), "test", 1, 2)
        self.assertTrue(result[0]["passed"])
        self.assertEqual(result[0]["finish"], "length")

    def test_reject_id_or_arm_change(self):
        for key, value in (("i", 0), ("arm", "T2"), ("T", 2), ("passed", 1),
                           ("finish", "length"), ("think_tokens", 43)):
            with self.subTest(key=key):
                values = make_arm()
                values[0][key] = value
                with self.assertRaises(ValueError):
                    audit.index(values, "test", 1, 2)

    def test_do_not_count_all_length_stops_as_failures(self):
        stock, loop = make_arm()[:2]
        bucket = audit.split([(stock, loop)])["stop_length"]
        self.assertEqual((bucket["wins"], bucket["losses"]), (1, 0))
        self.assertEqual((bucket["t1_cap_hits"], bucket["t2_cap_hits"]), (0, 1))

    def test_summary_independent_from_native_scores(self):
        audit.verify(self.receipt)
        self.assertEqual(self.receipt["native_attempts"], 0)
        d = self.receipt["results"]
        self.assertEqual((d["all"]["wins"], d["all"]["losses"]), (29, 22))
        self.assertEqual(d["by_finish"]["stop_stop"]["n"], 692)
        code = d["suites"]["livecodebench_v6"]["by_finish"]
        self.assertEqual(code["length_stop"]["wins"], 17)
        self.assertEqual(code["stop_stop"]["wins"], 1)
        self.assertEqual(code["stop_stop"]["losses"], 3)

    def test_changed_count_or_source_fails(self):
        doc = self.receipt
        doc["results"]["by_finish"]["length_length"]["n"] += 1
        with self.assertRaises(ValueError):
            audit.verify(doc)
        doc["results"]["by_finish"]["length_length"]["n"] -= 1
        with self.assertRaises(ValueError):
            audit.verify(doc, lambda name: b"")

    def test_changed_trial_scope_fails(self):
        self.receipt["native_attempts"] = 1
        with self.assertRaises(ValueError):
            audit.verify(self.receipt)
