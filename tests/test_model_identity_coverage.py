"""Protect distinctions between model identities, attempted arms and coverage."""
from __future__ import annotations

import unittest
from typing import Any, Dict

from scripts.model_identity_coverage import (
    summarize_identities, summarize_roster,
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


if __name__ == "__main__":
    unittest.main()
