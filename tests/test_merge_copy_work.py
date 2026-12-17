"""Check the merge diagnostic with authored examples and historical receipts."""
import importlib.util
from pathlib import Path
import sys
import unittest

from scripts import verify_merge_copy_work as audit

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "merge_fixture", ROOT / "benchmarks/checks/merge_copy_work.py")
fixture = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(fixture)


def clone(value):
    """Recreate mutable JSON nodes without using the guest candidates."""
    if isinstance(value, list):
        return [clone(child) for child in value]
    if isinstance(value, dict):
        return {k: clone(v) for k, v in value.items()}
    return value


def reference(left, right):
    """Walk only the branches that contribute to the combined result."""
    output = {k: clone(v) for k, v in left.items() if k not in right}
    for k, value in right.items():
        if isinstance(left.get(k), dict) and isinstance(value, dict):
            output[k] = reference(left[k], value)
        else:
            output[k] = clone(value)
    return output


class MergeWorkloadTests(unittest.TestCase):
    def test_all_shapes(self):
        data = fixture.evaluate(reference)
        self.assertEqual([len(x) for x in data.values()], [6, 3, 3])
        self.assertEqual(len(set(data["discard"].values())), 1)
        self.assertLess(data["overlap"]["96"], 3 * data["overlap"]["48"])

    def test_false_is_not_zero(self):
        def wrong(left, right):
            return {**reference(left, right), "value": [False]}
        with self.assertRaisesRegex(ValueError, "incorrect value"):
            fixture.measure(wrong, "wide", 8)

    def test_missing_nested_copy(self):
        def alias(left, right):
            return {**reference(left, right), "keep": left["keep"]}
        with self.assertRaisesRegex(ValueError, "Mutable object"):
            fixture.measure(alias, "overlap", 8)

    def test_repeat_uses_same_object(self):
        cache = []
        def reuse(left, right):
            if not cache:
                cache.append(reference(left, right))
            return cache[0]
        with self.assertRaisesRegex(ValueError, "Mutable object"):
            fixture.measure(reuse, "wide", 8)

    def test_changes_input(self):
        def mutate(left, right):
            output = reference(left, right)
            right.clear()
            return output
        with self.assertRaisesRegex(ValueError, "changed an input"):
            fixture.measure(mutate, "discard", 8)

    def test_changes_previous_result(self):
        prior = []
        def alter(left, right):
            if prior:
                prior[0].clear()
            prior.append(reference(left, right))
            return prior[-1]
        with self.assertRaisesRegex(ValueError, "Repeated merge"):
            fixture.measure(alter, "overlap", 8)

    def test_unknown_workloads(self):
        for args in (("overlap", 0), ("other", 8), ("wide", 64)):
            with self.assertRaises(ValueError):
                fixture.make_inputs(*args)

    def test_restores_profiler_on_failure(self):
        def broken(left, right):
            raise RuntimeError()
        old = sys.getprofile()
        with self.assertRaises(RuntimeError):
            fixture.measure(broken, "discard", 8)
        self.assertIs(sys.getprofile(), old)


class EvidenceTests(unittest.TestCase):
    def test_seven_profiles_and_every_table_row(self):
        self.assertEqual(audit.verify(), {"profiles": 7, "programs": 5, "rows": 2419})

    def test_changed_calls_rejected(self):
        study = audit.load(audit.REPORT)
        entry = next(iter(study["results"].values()))
        entry["calls"]["overlap"]["96"] -= 1
        with self.assertRaisesRegex(ValueError, "guest output"):
            audit.verify_results(study, audit.load(audit.PROOF))

    def test_original_request_is_bound(self):
        for key in ("response_sha256", "request_sha256"):
            study = audit.load(audit.REPORT)
            study["profiles"][2][key] = "0" * 64
            with self.assertRaisesRegex(ValueError, "archive"):
                audit.verify_results(study, audit.load(audit.PROOF))

    def test_response_latency_tamper(self):
        study = audit.load(audit.REPORT)
        study["profiles"][3]["first_visible_s"] = 0
        with self.assertRaisesRegex(ValueError, "timing"):
            audit.verify_results(study, audit.load(audit.PROOF))

    def test_shared_code_cannot_transfer_an_attempt(self):
        proof = audit.load(audit.PROOF)
        first, second = list(proof["selected"].values())[:2]
        first["attempt_id"] = second["attempt_id"]
        with self.assertRaisesRegex(ValueError, "selection"):
            audit.verify_results(audit.load(audit.REPORT), proof)


if __name__ == "__main__":
    unittest.main()
