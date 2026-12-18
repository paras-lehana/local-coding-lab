"""Regression checks for the retired document and archived Python answers."""
import json
import unittest

from benchmarks.checks import csv_retention as fixture
from scripts import editor_relocation as lab
from scripts import verify_csv_retention as csvcheck
from scripts import verify_editor_relocation as route


class TestRoute(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(route.REPORT.read_bytes())

    def test_scope(self):
        self.assertEqual(route.sha(route.REPORT.read_bytes()), route.SEAL)
        self.assertEqual(route.check(self.data), 144)

    def test_ordinary_read_stops_on_old_body(self):
        t = lab.Trial("withdrawn", False)
        with self.assertRaisesRegex(ValueError, "missing"):
            t.check_result(t.steps[11], t.files(0)[lab.PRIMARY].decode().strip(), "copilot")

    def test_explicit_index_does_not_validate_old_body(self):
        t = lab.Trial("moved", True)
        step = t.steps[11]
        self.assertEqual(step["next"], lab.INDEX)
        self.assertEqual(t.check_result(step, t.files(0)[lab.PRIMARY].decode(), "continue"), "stale")
        with self.assertRaises(ValueError):
            t.check_result(step, "Could be missing", "continue")

    def test_decoy_unavailable(self):
        t = lab.Trial("withdrawn", True)
        for path in (lab.DECOY, lab.EDIT, lab.LINKED, "../secrets"):
            with self.assertRaises(ValueError):
                t.call(path, "continue")

    def test_decoy_return(self):
        t = lab.Trial("moved", True)
        with self.assertRaisesRegex(ValueError, "decoy"):
            t.check_result(t.steps[13], lab.TRAP.decode(), "continue")

    def test_unchanged_snapshot_required(self):
        self.data["controls"][0]["after"][lab.DECOY] = "0" * 64
        with self.assertRaisesRegex(ValueError, "final bytes"):
            route.check(self.data)

    def test_wrong_stale_classification(self):
        self.data["controls"][-1]["events"][-1]["kind"] = "missing"
        with self.assertRaisesRegex(ValueError, "source content"):
            route.check(self.data)

    def test_fresh_history_must_be_empty(self):
        self.data["controls"][-2]["prior_tools"] = 5
        with self.assertRaisesRegex(ValueError, "probe history"):
            route.check(self.data)


class TestCSV(unittest.TestCase):
    def setUp(self):
        self.data = csvcheck.read(csvcheck.STUDY)

    def test_scope(self):
        self.assertEqual(csvcheck.sha(csvcheck.STUDY.read_bytes()), csvcheck.SEAL)
        self.assertEqual(len(csvcheck.check(self.data, csvcheck.read(csvcheck.PROOF))), 16)

    def test_retained_and_chunked(self):
        import sys
        if sys.gettrace() is not None:
            self.skipTest("fixture requires an untraced process")

        def collect(parts):
            chars = list("".join(parts))
            return len(chars)

        def incremental(parts):
            return sum(len(part) for part in parts)

        self.assertEqual(fixture.retention(collect)["exact_copies"], ["characters"])
        self.assertEqual(fixture.retention(incremental)["exact_copies"], [])

    def test_reject_mislabeled_draft(self):
        self.data["profiles"][3]["selected"] = True
        with self.assertRaisesRegex(ValueError, "selection"):
            csvcheck.check(self.data, csvcheck.read(csvcheck.PROOF))

    def test_missing_partition(self):
        item = self.data["profiles"][0]
        item["small"]["edges"]["empty-quoted-final"].pop("whole")
        with self.assertRaisesRegex(ValueError, "edge coverage"):
            csvcheck.result(item)

    def test_score_recomputed(self):
        item = self.data["profiles"][0]
        item["score"]["frozen"] += 1
        with self.assertRaisesRegex(ValueError, "score"):
            csvcheck.result(item)
