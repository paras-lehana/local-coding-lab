"""Exercise the new test against authored code only. Never import submitted answers."""
import importlib.util
import unittest
from collections import OrderedDict

from scripts import verify_ttl_translated_clock as audit

SPEC = importlib.util.spec_from_file_location(
    "clock_fixture", audit.ROOT / "benchmarks/checks/coding-v1/ttl_translated_clock.py")
fixture = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(fixture)


class Reference:
    def __init__(self, capacity, ttl, clock):
        self.items = OrderedDict()
        self.capacity, self.ttl, self.clock = capacity, ttl, clock

    def expire(self):
        for key, (end, _) in list(self.items.items()):
            if self.clock() >= end:
                del self.items[key]

    def put(self, key, value):
        self.expire()
        self.items[key] = self.clock() + self.ttl, value
        self.items.move_to_end(key)
        if len(self.items) > self.capacity:
            self.items.popitem(last=False)

    def get(self, key, default):
        self.expire()
        if key not in self.items:
            return default
        self.items.move_to_end(key)
        return self.items[key][1]


class RoundedTTL(Reference):
    def __init__(self, capacity, ttl, clock):
        super().__init__(capacity, float(ttl), clock)


class ClockCases(unittest.TestCase):
    def test_repeats_change_only_after_common_prefix(self):
        traces = [list(fixture.actions(seed)) for seed in fixture.SEEDS]
        self.assertEqual([len(x) for x in traces], [192] * 3)
        self.assertEqual(len({tuple(x[:12]) for x in traces}), 1)
        self.assertEqual(len({tuple(x[12:]) for x in traces}), 3)

    def test_integral_reference(self):
        results = fixture.evaluate(Reference)
        self.assertEqual(set(results), set(audit.SCALES))
        for outcomes in results.values():
            self.assertEqual(outcomes, [
                {"passed": True, "steps": 192, "observations": n} for n in (97, 94, 94)])

    def test_casting_lifetime_alone_reproduces_both_failures(self):
        results = fixture.evaluate(RoundedTTL)
        for scale in audit.SCALES[:2]:
            self.assertTrue(all(item["passed"] for item in results[scale]))
        for scale, step in zip(audit.SCALES[2:], (1, 6)):
            self.assertEqual([(r["step"], r["reason"]) for r in results[scale]],
                             [(step, "absent")] * 3)

    def test_reconcile_published_outcomes(self):
        self.assertEqual(audit.audit(), dict(requests=20, sources=15, checkpoints=10,
                                             complete_trace_sets=19, unique_passes=14,
                                             rejected_nan=1, retained_nan=18, rejected_boolean=4))

    def test_archived_and_direct_reply_substitution_rejected(self):
        for i in (0, 15, 19):
            data = audit.load(audit.REPORT)
            data["deployments"][i]["reply"] = "0" * 64
            with self.assertRaisesRegex(ValueError, "reply"):
                audit.verify(data, audit.load(audit.PROOF))

    def test_unfinished_trace_cannot_count(self):
        entry = audit.load(audit.REPORT)["controls"]["reference"]
        entry["trace"]["zero"][0]["steps"] -= 1
        with self.assertRaisesRegex(ValueError, "trace length"):
            audit.verify_guest(entry)

    def test_duplicate_link_and_changed_fixture_rejected(self):
        for where, reason in (("request", "deployment counts"), ("fixture", "digest")):
            data = audit.load(audit.REPORT)
            if where == "request":
                data["deployments"][-1]["request"] = data["deployments"][-2]["request"]
            else:
                data["registry"]["benchmarks/checks/coding-v1/ttl_translated_clock.py"] = "0" * 64
            with self.assertRaisesRegex(ValueError, reason):
                audit.verify(data, audit.load(audit.PROOF))


if __name__ == "__main__":
    unittest.main()
