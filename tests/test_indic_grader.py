"""Protect incomplete/pending boundaries in the offline Indic diagnostic."""
import json
from pathlib import Path
import tempfile
import unittest

from scripts import grade_indic_v1 as grader


class IndicGraderTests(unittest.TestCase):
    """Exercise grading boundaries without any model or generated-code run."""

    def setUp(self) -> None:
        """Load public deterministic expectations for synthetic controls."""
        self.checks, _ = grader.read_json(grader.CHECKS)
        self.receipt = {"fixture_id": "indic-v1", "answers": {}}
        for check in self.checks["cases"]:
            if "expected_object" in check:
                self.receipt["answers"][check["id"]] = {
                    "status": "complete",
                    "answer": json.dumps(check["expected_object"]),
                }

    def _row(self, case_id: str) -> dict:
        """Return one scored row for the current synthetic receipt."""
        report = grader.grade_document(self.receipt, self.checks)
        return next(row for row in report["cases"] if row["id"] == case_id)

    def test_six_controls_pass_without_claiming_eight(self) -> None:
        """Six exact facts do not imply translation or code behavior passed."""
        result = grader.grade_document(self.receipt, self.checks)
        self.assertEqual(result["summary"]["deterministic_passed"], 6)
        self.assertEqual(result["summary"]["completed"], 6)
        self.assertIsNone(result["summary"]["all_eight_pass_fraction"])
        self.assertFalse(result["model_code_executed"])

    def test_false_does_not_pass_numeric_zero(self) -> None:
        """Python false/zero equality cannot defeat JSON type checks."""
        case_id = "INDIC-01-numerals"
        self.receipt["answers"][case_id]["answer"] = (
            '{"ticket_id":"042","retries":false,"timeout_minutes":15}'
        )
        row = self._row(case_id)
        self.assertFalse(row["case_pass"])
        self.assertIn("wrong_type:retries:number", row["errors"])

    def test_duplicate_nonfinite_and_wrapped_json_fail(self) -> None:
        """Reject ambiguous, nonstandard, prose-wrapped and trailing JSON."""
        case_id = "INDIC-02-negation"
        invalid = [
            '{"delete_old_backup":true,"delete_old_backup":false}',
            '{"delete_old_backup":NaN}',
            '{"delete_old_backup":Infinity}',
            '{"delete_old_backup":1e999}',
            '```json\n{"delete_old_backup":false}\n```',
            '{"delete_old_backup":false} extra',
            '[]',
        ]
        for answer in invalid:
            with self.subTest(answer=answer):
                self.receipt["answers"][case_id]["answer"] = answer
                row = self._row(case_id)
                self.assertFalse(row["json_format_pass"])
                self.assertFalse(row["case_pass"])
                self.assertEqual(row["semantic_status"], "ungraded")

    def test_types_keys_and_absence_are_not_coerced(self) -> None:
        """Wrong null types, missing keys and invented facts fail separately."""
        case_id = "INDIC-05-absent-fact"
        self.receipt["answers"][case_id]["answer"] = json.dumps({
            "service": "blue-kite", "deployment_port": "null",
            "region": "asia", "extra": "invented",
        })
        row = self._row(case_id)
        self.assertTrue(row["json_format_pass"])
        self.assertFalse(row["schema_pass"])
        self.assertIn("missing_key:health_path", row["errors"])
        self.assertIn("extra_key:extra", row["errors"])
        self.assertIn("wrong_value:region", row["errors"])

    def test_exact_identifier_rejects_case_changes(self) -> None:
        """Escaped Unicode is equivalent, but identifier capitalization is not."""
        case_id = "INDIC-03-exact-identifiers"
        self.assertTrue(self._row(case_id)["case_pass"])
        answer = json.loads(self.receipt["answers"][case_id]["answer"])
        answer["identifier"] = "getUserId_v2"
        self.receipt["answers"][case_id]["answer"] = json.dumps(answer)
        self.assertFalse(self._row(case_id)["case_pass"])

    def test_incomplete_and_missing_are_unscored(self) -> None:
        """Partial text and infrastructure errors never become quality grades."""
        self.receipt["answers"]["INDIC-01-numerals"]["status"] = "incomplete"
        self.receipt["answers"]["INDIC-02-negation"] = {
            "status": "infrastructure_error", "answer": "bad JSON",
        }
        del self.receipt["answers"]["INDIC-03-exact-identifiers"]
        report = grader.grade_document(self.receipt, self.checks)
        self.assertEqual(report["summary"]["deterministic_unscored"], 3)
        self.assertEqual(report["summary"]["deterministic_failed"], 0)

    def test_code_is_never_executed_and_translation_stays_pending(self) -> None:
        """Potential code side effects are inert strings; literals are not meaning."""
        with tempfile.TemporaryDirectory() as temporary:
            marker = Path(temporary) / "must-not-exist"
            code = f"open({str(marker)!r}, 'w').write('executed')"
            self.receipt["answers"]["INDIC-06-bilingual-codefix"] = {
                "status": "complete", "answer": json.dumps({"code": code}),
            }
            self.receipt["answers"]["INDIC-08-translation"] = {
                "status": "complete", "answer": json.dumps({
                    "translation": "Delete build_cache and logs/आज.txt now.",
                }),
            }
            code_row = self._row("INDIC-06-bilingual-codefix")
            translation = self._row("INDIC-08-translation")
            self.assertFalse(marker.exists())
            self.assertEqual(code_row["semantic_status"],
                             "pending_isolated_execution")
            self.assertIsNone(code_row["case_pass"])
            self.assertTrue(all(translation["literal_checks"].values()))
            self.assertEqual(translation["semantic_status"],
                             "pending_human_review")
            self.assertIsNone(translation["case_pass"])

    def test_bad_receipt_identity_status_and_unknown_ids_reject(self) -> None:
        """Reject transport mistakes rather than grading the wrong dataset."""
        mutations = [
            {"fixture_id": "different", "answers": {}},
            {"fixture_id": "indic-v1", "answers": {"unknown": {}}},
            {"fixture_id": "indic-v1", "answers": {
                "INDIC-01-numerals": {"status": "done", "answer": "{}"}}},
            {"fixture_id": "indic-v1", "answers": {
                "INDIC-01-numerals": {"status": [], "answer": "{}"}}},
            {"fixture_id": "indic-v1", "answers": {
                "INDIC-01-numerals": {"status": "complete", "answer": {}}}},
        ]
        for document in mutations:
            with self.subTest(document=document), self.assertRaises(ValueError):
                grader.grade_document(document, self.checks)

    def test_cli_preserves_existing_output_and_records_hashes(self) -> None:
        """Reports have evidence hashes and refuse overwrite on repeat calls."""
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            answers, output = root / "answers.json", root / "grade.json"
            answers.write_text(json.dumps(self.receipt), encoding="utf-8")
            args = ["--answers", str(answers), "--output", str(output)]
            self.assertEqual(grader.main(args), 0)
            before = output.read_bytes()
            saved = json.loads(before)
            self.assertEqual(len(saved["provenance"]["answers_sha256"]), 64)
            with self.assertRaises(SystemExit) as raised:
                grader.main(args)
            self.assertEqual(raised.exception.code, 2)
            self.assertEqual(output.read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
