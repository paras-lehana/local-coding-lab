"""Protect distinctions between model identities, attempted arms and coverage."""
from __future__ import annotations

from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from typing import Any, Dict

from scripts.model_identity_coverage import (
    checklist_summary, summarize_identities, summarize_roster, verify_report_hashes,
    verify_checklist_report_hashes,
)


def observed(identity: str, label: str) -> Dict[str, Any]:
    """Use unmistakably synthetic metadata pins for pure policy tests."""
    return {
        "trained_checkpoint_id": identity,
        "display_name": label,
        "stage": "response_observed",
        "artifact_sha256": "a" * 64,
        "evidence_sha256": "b" * 64,
        "evidence_reference": "reports/fake-unit-fixture.json",
    }


def candidate(identity: str) -> Dict[str, Any]:
    """Build an untried candidate with complete synthetic remote identities."""
    return {
        "trained_checkpoint_id": identity,
        "source": {"repo": identity, "revision": "c" * 40},
        "artifact": {
            "repo": "quantizer/model", "revision": "d" * 40,
            "files": [{
                "filename": "model.gguf", "bytes": 1024,
                "expected_sha256": "e" * 64,
            }],
        },
    }


class IdentityCoverageTests(unittest.TestCase):
    """Guard against concrete ways configuration counts become misleading."""

    def test_quant_backend_and_effort_changes_do_not_create_models(
        self,
    ) -> None:
        """Several quants and settings of one trained checkpoint count once."""
        rows = [observed("owner/base", label) for label in (
            "Q4 CPU off", "Q6 CUDA thinking", "Q8 Strata xhigh"
        )]
        result = summarize_identities(rows)
        self.assertEqual(result["record_count"], 3)
        self.assertEqual(result["observed_inference_identity_count"], 1)

    def test_download_load_and_admission_rejection_are_not_answers(
        self,
    ) -> None:
        """No response count comes from storage or a ready engine alone."""
        result = summarize_identities([
            {"trained_checkpoint_id": "a", "stage": "artifact_verified"},
            {"trained_checkpoint_id": "b", "stage": "native_loaded"},
            {"trained_checkpoint_id": "c", "stage": "announced"},
        ])
        self.assertEqual(result["planned_identity_count"], 3)
        self.assertEqual(result["observed_inference_identity_count"], 0)

    def test_distinct_trained_thinking_and_instruct_checkpoints_count(
        self,
    ) -> None:
        """Explicit distinct post-training is separate from a runtime flag."""
        result = summarize_identities([
            observed("owner/4b-thinking", "4B thinking"),
            observed("owner/4b-instruct", "4B instruct"),
        ])
        self.assertEqual(result["observed_inference_identity_count"], 2)

    def test_greeting_or_partial_work_does_not_complete_checklist(
        self,
    ) -> None:
        """Real inference can coexist with no complete quality evaluation."""
        result = summarize_identities([observed("owner/base", "greeting")])
        self.assertEqual(result["observed_inference_identity_count"], 1)
        self.assertEqual(result["full_checklist_identity_count"], 0)

    def test_missing_identity_or_pins_fail_closed(self) -> None:
        """A name or planned metric cannot substitute for source evidence."""
        for field in (
            "trained_checkpoint_id", "evidence_reference", "artifact_sha256",
            "evidence_sha256",
        ):
            row = observed("owner/base", "base")
            row.pop(field)
            with self.subTest(field=field), self.assertRaises(ValueError):
                summarize_identities([row])

    def test_private_or_unrelated_reference_is_rejected(self) -> None:
        """Only portable public reports can substantiate the response count."""
        for reference in (
            "/private/run.json", "local-data/run.json", "../run.json",
            "reports/../run.json", "https://example.test/report.json",
        ):
            row = observed("owner/base", "base")
            row["evidence_reference"] = reference
            with self.subTest(reference=reference):
                with self.assertRaises(ValueError):
                    summarize_identities([row])

    def test_full_completion_needs_explicit_reviewed_checklist(self) -> None:
        """A complete status label alone must not count a completed model."""
        row = observed("owner/base", "base")
        row["stage"] = "full_checklist_complete"
        with self.assertRaises(ValueError):
            summarize_identities([row])
        row["checklist_complete"] = True
        row["checklist_reference"] = "docs/tasks/fake-checklist.md"
        self.assertEqual(
            summarize_identities([row])["full_checklist_identity_count"], 1
        )

    def test_duplicate_planned_identity_is_rejected(self) -> None:
        """The roster cannot reach50 by repeating an identity's quant arms."""
        with self.assertRaises(ValueError):
            summarize_roster([candidate("a"), candidate("a")], [])

    def test_untried_targets_remain_untried_and_observed_join_is_complete(
        self,
    ) -> None:
        """Two planned artifacts and one response are one observed model."""
        result = summarize_roster([candidate("a"), candidate("b")], ["a"])
        self.assertEqual(result["source_pinned_roster_identity_count"], 2)
        self.assertEqual(result["untried_target_identity_count"], 1)
        self.assertFalse(result["all_roster_models_tested"])
        with self.assertRaises(ValueError):
            summarize_roster([candidate("a")], ["a", "missing"])

    def test_unknown_stage_and_malformed_roster_pins_are_rejected(
        self,
    ) -> None:
        """Malformed arrays, booleans and missing revisions are not success."""
        row = observed("a", "a")
        row["stage"] = []
        with self.assertRaises(ValueError):
            summarize_identities([row])
        for field, value in (("bytes", True), ("expected_sha256", "bad")):
            planned = candidate("a")
            planned["artifact"]["files"][0][field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                summarize_roster([planned], [])

    def test_public_report_verification_uses_exact_bytes(self) -> None:
        row = observed("owner/model", "model")
        payload = b'{"measured": true}\n'
        row["evidence_sha256"] = sha256(payload).hexdigest()
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / row["evidence_reference"]
            path.parent.mkdir()
            path.write_bytes(payload)
            self.assertEqual(verify_report_hashes([row, row], root), 1)
            path.write_bytes(payload.replace(b"\n", b"\r\n"))
            with self.assertRaisesRegex(ValueError, "SHA256 differs"):
                verify_report_hashes([row], root)
            path.unlink()
            with self.assertRaisesRegex(ValueError, "Cannot read response evidence"):
                verify_report_hashes([row], root)

    def test_recorded_checklists_keep_response_target_and_completion_distinct(self) -> None:
        roster = {"target_distinct_models": 2, "models": [
            candidate("owner/a") | {"roster_id": "M1", "name": "A", "status": "observed-inference",
                                    "checklist": {"full_checklist_complete": False, "live_vscode_latest": "incomplete"}},
            candidate("owner/b") | {"roster_id": "M2", "name": "B", "status": "not-tried",
                                    "checklist": {"full_checklist_complete": False, "live_vscode_latest": "not-tried"}},
        ]}
        observed_once = summarize_identities([observed("owner/a", "A Q4"), observed("owner/a", "A Q8")])
        report = checklist_summary(roster, observed_once)
        self.assertEqual(report["additional_distinct_responses_needed"], 1)
        self.assertEqual(report["models_without_completed_checklists"], 2)
        self.assertEqual([m["response_observed"] for m in report["models"]], [True, False])
        self.assertEqual(report["models"][0]["checklist"]["live_vscode_latest"], "incomplete")
        roster["models"][0]["checklist"]["full_checklist_complete"] = True
        with self.assertRaisesRegex(ValueError, "completion differs"):
            checklist_summary(roster, observed_once)


    def test_axis_map_separates_evidence_from_passes_and_missing_notes(self) -> None:
        def row(key, labels):
            return candidate("owner/" + key) | {
                "roster_id": key, "name": key, "status": "incomplete",
                "checklist": {"full_checklist_complete": False, **labels},
            }

        axis = "live_vscode_latest"
        failed = row("M1", {axis: "admission failed"})
        failed["checklist_evidence"] = {axis: {
            "evidence_reference": "reports/no-requests.json", "evidence_sha256": "a" * 64,
        }}
        models = [failed, row("M2", {axis: "not-tried"}),
                  row("M3", {axis: "partial-or-not-tried"}), row("M4", {})]
        result = checklist_summary({"target_distinct_models": 4, "models": models},
                                   summarize_identities([]))
        self.assertEqual(result["evidence_by_axis"][axis], {
            "pinned": ["M1"], "explicitly_untried": ["M2"],
            "other_notes": ["M3"], "absent": ["M4"],
        })
        self.assertEqual(result["models_without_completed_checklists"], 4)
        self.assertEqual(result["additional_distinct_responses_needed"], 4)
        for groups in result["evidence_by_axis"].values():
            self.assertCountEqual(sum(groups.values(), []), ["M1", "M2", "M3", "M4"])

    def test_axis_map_requires_independent_roster_rows(self) -> None:
        first = candidate("owner/a") | {
            "roster_id": "M1", "name": "test", "status": "incomplete",
            "checklist": {"full_checklist_complete": False},
        }
        for changes in ({"roster_id": " "}, {"trained_checkpoint_id": "owner/b"},
                        {"roster_id": "M2"}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                checklist_summary({"target_distinct_models": 2, "models": [first, first | changes]},
                                  summarize_identities([]))

    def test_offline_checklist_evidence_does_not_count_as_native_response(self) -> None:
        payload = b'{"native_inference_attempted": false}\\n'
        reference = "reports/checklist-offline.json"
        evidence = {
            "evidence_reference": reference,
            "evidence_sha256": sha256(payload).hexdigest(),
        }
        model = candidate("owner/untested") | {
            "roster_id": "M1", "name": "Untested", "status": "not-tried",
            "checklist": {
                "full_checklist_complete": False,
                "useful_precision_and_settings": "offline-render-only",
            },
            "checklist_evidence": {"useful_precision_and_settings": evidence},
        }
        summary = checklist_summary(
            {"target_distinct_models": 1, "models": [model]},
            summarize_identities([]),
        )
        self.assertEqual(summary["additional_distinct_responses_needed"], 1)
        self.assertFalse(summary["models"][0]["response_observed"])
        self.assertEqual(
            summary["models"][0]["checklist_evidence"]["useful_precision_and_settings"],
            evidence,
        )
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            report = root / reference
            report.parent.mkdir()
            report.write_bytes(payload)
            self.assertEqual(verify_checklist_report_hashes([model], root), 1)
            report.write_bytes(payload.replace(b"false", b"true"))
            with self.assertRaisesRegex(ValueError, "SHA256 differs"):
                verify_checklist_report_hashes([model], root)
        model["checklist_evidence"] = {"full_checklist_complete": evidence}
        with self.assertRaisesRegex(ValueError, "Invalid checklist report pin"):
            checklist_summary(
                {"target_distinct_models": 1, "models": [model]},
                summarize_identities([]),
            )


if __name__ == "__main__":
    unittest.main()
