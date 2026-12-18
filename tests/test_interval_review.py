"""Exercise the interval fixture and its sealed evidence without native models."""
import unittest

from benchmarks.checks import interval_cells as fixture
from scripts import verify_interval_review as audit


def unit_oracle(base, cuts):
    """Return all occupied units, intentionally leaving touching cells split."""
    values = {x for a, b in base for x in range(a, b)}
    return [[x, x+1] for x in sorted(values) if not any(a <= x < b for a, b in cuts)]


class IntervalReview(unittest.TestCase):
    """Differentiate coverage, merging, mutation and coordinate scale."""

    def setUp(self):
        self.doc = audit.read(audit.REPORT)
        self.proof = audit.read(audit.PROOF)
        self.row = self.doc["profiles"][1]
        self.result = self.doc["results"][self.row["request"]]

    def test_history(self):
        self.assertEqual(audit.sha(audit.REPORT.read_bytes()), audit.SEAL)
        self.assertEqual(self.proof["source_sha256"], audit.SEAL)
        metrics = audit.check(self.doc, self.proof)
        self.assertEqual(sum(map(len, metrics.values())), 126)

    def test_all_four_bit_sets(self):
        for mask in range(16):
            for layout in fixture.LAYOUTS:
                self.assertEqual(fixture.coverage(fixture.encode(mask, layout)), mask)
        with self.assertRaises(ValueError):
            fixture.encode(16, "unit")
        self.assertEqual(fixture.coverage([[-3, 0]]), -1)

    def test_adjacent_cells(self):
        result = audit.grid(fixture.run(unit_oracle))
        self.assertEqual(result["interval_cells_coverage_v1"], 768)
        self.assertEqual(result["interval_cells_exact_v1"], 648)
        self.assertEqual(result["interval_cells_unchanged_v1"], 768)

    def test_shape_independent_input_checks(self):
        def changes_input(base, cuts):
            value = unit_oracle(base, cuts)
            base.clear()
            return value

        result = audit.grid(fixture.run(changes_input))
        self.assertEqual(result["interval_cells_coverage_v1"], 768)
        self.assertEqual(result["interval_cells_unchanged_v1"], 48)
        self.assertEqual(result["interval_cells_merged_v1"], 16)

    def test_historical_reproduction(self):
        self.row["original_grade"]["passed"] -= 1
        with self.assertRaisesRegex(ValueError, "historical grade changed"):
            audit.scores(self.doc)

    def test_bad_bits(self):
        self.result["grid"]["unit"] = "2" * 256
        with self.assertRaisesRegex(ValueError, "impossible"):
            audit.grid(self.result["grid"])

    def test_altered_guest_result(self):
        self.result["grid"]["unit"] = "f" * 256
        with self.assertRaisesRegex(ValueError, "guest output"):
            audit.scores(self.doc)

    def test_known_failure_modes(self):
        rows = audit.scores(self.doc)
        iq, q4 = [rows[r["request"]] for r in self.doc["profiles"][1:3]]
        self.assertEqual(iq["interval_cells_coverage_v1"], 768)
        self.assertEqual(iq["interval_cells_exact_v1"], 688)
        self.assertEqual(q4["python_interval_failed_with_input_mutation_v1"], 23)
        self.assertEqual(q4["interval_cells_unchanged_v1"], 418)


if __name__ == "__main__":
    unittest.main()
