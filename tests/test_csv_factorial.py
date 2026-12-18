"""Checks for the two diagnostic matrices without any generated code."""
from __future__ import annotations

import copy
import unittest

from benchmarks.checks import csv_boundaries as end
from benchmarks.checks import csv_factorial as fac
from benchmarks.checks.csv_retention import CASES
from scripts import verify_csv_factorial as audit


def joined(chunks):
    """A positive output control with a visible full string at return."""
    text = "".join(chunks)
    return fac.oracle(text)


def buffered(chunks):
    """Simulate a parser that retains every character before parsing."""
    characters = []
    for chunk in chunks:
        characters.extend(chunk)
    return fac.oracle("".join(characters))


class CsvMatrices(unittest.TestCase):
    """Separate matched comparisons, serialization and buffer semantics."""

    def test_unique_cases_and_original_witnesses(self):
        families = []
        for factory, n in ((fac.cases, 120), (end.boundaries, 150)):
            entries = list(factory())
            self.assertEqual((len(entries), len({k for k, _, _ in entries}),
                              len({v for _, v, _ in entries})), (n, n, n))
            for _, text, rows in entries:
                self.assertEqual(fac.oracle(text), rows)
            families.append({v for _, v, _ in entries})
        self.assertEqual(set.intersection(*families), {'""', '""\n'})
        prior = {k: v for k, v, _ in CASES}
        current = {k: v for k, v, _ in fac.cases()}
        self.assertEqual(current["mix-111111"], prior["embedded-crlf"])
        self.assertEqual(current["blank-111"], prior["blank-record"])

    def test_one_shot_inputs_and_oracle(self):
        for module, n in ((fac, 360), (end, 450)):
            def once(chunks):
                self.assertIs(chunks, iter(chunks))
                value = joined(chunks)
                self.assertEqual(list(chunks), [])
                return value
            result = module.grade(once)
            self.assertEqual(result["errors"], {})
            self.assertEqual(module.summarize(result["checks"])["checks"], n)

    def test_direction_of_matched_changes(self):
        marks = {key: "111" for key, _, _ in fac.cases()}
        for value in marks:
            if value.startswith("mix-") and value[-2] == "1":
                marks[value] = "101"
        result = fac.summarize(marks)
        self.assertEqual(result["checks"], 328)
        self.assertEqual(result["complete"], 88)
        for key, group in result["flips"].items():
            self.assertEqual(group["10"], 32 if key == "crlf" else 0)
            self.assertEqual(group["01"], 0)
            self.assertEqual(sum(group.values()), 32)

    def test_falsifying_exception_or_output_fails(self):
        def broken(_):
            raise TypeError("no parser")

        result = end.grade(broken)
        self.assertEqual(end.summarize(result["checks"])["exceptions"], 450)
        result["errors"].pop("0000/0")
        with self.assertRaises(ValueError):
            audit.check_cases(result, list(end.boundaries()))
        valid = fac.grade(joined)
        valid["examples"]["mix-111111"] = []
        with self.assertRaises(ValueError):
            audit.check_cases(valid, list(fac.cases()))

    def test_matrix_orientation(self):
        marks = {key: "111" for key, _, _ in end.boundaries()}
        marks["4012"] = "E11"
        score = end.summarize(marks)
        self.assertEqual(score["matrix"][-1], [10, 10, 9])
        self.assertEqual((score["complete"], score["checks"]), (149, 449))
        for module in (fac, end):
            checks = module.grade(joined)["checks"]
            key = next(iter(checks))
            checks[key] = "1011"
            with self.assertRaises(ValueError):
                module.summarize(checks)
            del checks[key]
            with self.assertRaises(ValueError):
                module.summarize(checks)

    def test_materialization_timing(self):
        for single in (False, True):
            data = fac.growth(joined, single)
            self.assertEqual(data["outcome"], "exact")
            self.assertEqual(data["points"], {
                "16": [], "128": [], "512": [], "return": ["string"]})
            copied = fac.growth(buffered, single)
            self.assertEqual(copied["outcome"], "exact")
            self.assertEqual(copied["points"], dict.fromkeys(
                ("16", "128", "512", "return"), ["characters"]))

    def test_missing_measurement_is_unknown(self):
        values = {k: {"consumed": 0, "points": {}, "outcome": "TypeError"}
                  for k in ("one", "many")}
        self.assertEqual(audit.check_growth(values), (0, None))
        values["one"] = fac.growth(joined, True)
        del values["one"]["points"]["16"]
        with self.assertRaises(ValueError):
            audit.check_growth(values)

    def test_output_seals_and_recalculated_counts(self):
        study = audit.read(audit.STUDY)
        self.assertEqual(audit.sha(audit.STUDY.read_bytes()), audit.SEAL)
        audit.check_controls(study)
        for row in study["profiles"]:
            self.assertEqual(len(audit.values(row, study["receipts"])), 10)
        row = copy.deepcopy(study["profiles"][0])
        row["score"]["checks"] += 1
        with self.assertRaises(ValueError):
            audit.values(row, study["receipts"])
        row["factor"]["checks"]["mix-111111"] = "E1E"
        with self.assertRaisesRegex(ValueError, "guest output"):
            audit.values(row, study["receipts"])


if __name__ == "__main__":
    unittest.main()
