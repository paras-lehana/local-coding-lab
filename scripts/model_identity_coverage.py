"""Count reviewed model identities separately from quant/configuration rows.

The pure functions consume explicit identity and evidence records. The CLI can
also verify public report hashes and show each model's recorded checklist.
"""
from __future__ import annotations

import argparse
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
import re
from typing import Any, Dict, Iterable, List, Mapping, Optional, Set


STAGES = {
    "announced": 0,
    "artifact_verified": 1,
    "native_loaded": 2,
    "response_observed": 3,
    "benchmark_reported": 4,
    "full_checklist_complete": 5,
}
MAX_CATALOG_BYTES = 1024 * 1024

# Common questions only. Keep model-specific diagnostics in the model record.
COMPARISON_AXES = (
    "common_coding", "actual_file_grounding", "live_vscode_latest",
    "long_context", "useful_precision_and_settings", "model_specific_usp",
    "seeds_and_held_out", "report_retirement_review",
)


def _identity(record: Mapping[str, Any]) -> str:
    """Require an explicit reviewed identity rather than guessing a family."""
    value = record.get("trained_checkpoint_id")
    if (
        not isinstance(value, str) or not value.strip()
        or value != value.strip()
    ):
        raise ValueError("Missing reviewed trained checkpoint identity")
    return value


def _digest(value: Any) -> bool:
    """Recognize an exact lowercase SHA256 pin without computing a hash."""
    return isinstance(value, str) and re.fullmatch(
        r"[0-9a-f]{64}", value
    ) is not None


def _public_reference(value: Any) -> bool:
    """Keep response evidence tied to portable public reports."""
    if not isinstance(value, str) or "\\" in value or ":" in value:
        return False
    path = PurePosixPath(value)
    return (
        value.startswith("reports/")
        and not path.is_absolute()
        and ".." not in path.parts
        and path.suffix in {".json", ".md"}
    )


def summarize_identities(
    records: Iterable[Mapping[str, Any]],
) -> Dict[str, Any]:
    """Count each reviewed trained identity once at its highest evidence stage.

    Response evidence requires a public report reference, report SHA256 and
    exact artifact SHA256. These are previously reviewed source attestations;
    the function does not verify files or infer quality from their existence.
    Full completion additionally requires the reviewed model checklist.
    """
    maxima: Dict[str, int] = {}
    names: Dict[str, Set[str]] = {}
    total = 0
    for record in records:
        total += 1
        identity = _identity(record)
        stage = record.get("stage")
        if not isinstance(stage, str) or stage not in STAGES:
            raise ValueError("Unknown evidence stage")
        rank = STAGES[stage]
        if rank >= STAGES["response_observed"]:
            if not _public_reference(record.get("evidence_reference")):
                raise ValueError("Response observation needs a public report")
            if not _digest(record.get("artifact_sha256")):
                raise ValueError("Response observation needs artifact identity")
            if not _digest(record.get("evidence_sha256")):
                raise ValueError("Response observation needs a report SHA256")
        if stage == "full_checklist_complete" and (
            record.get("checklist_complete") is not True
            or not record.get("checklist_reference")
        ):
            raise ValueError("Full completion needs a reviewed checklist")
        maxima[identity] = max(maxima.get(identity, 0), rank)
        label = record.get("display_name", identity)
        names.setdefault(identity, set()).add(str(label))
    observed = sorted(
        identity for identity, rank in maxima.items()
        if rank >= STAGES["response_observed"]
    )
    complete = sorted(
        identity for identity, rank in maxima.items()
        if rank == STAGES["full_checklist_complete"]
    )
    return {
        "record_count": total,
        "planned_identity_count": len(maxima),
        "observed_inference_identity_count": len(observed),
        "full_checklist_identity_count": len(complete),
        "observed_identities": observed,
        "full_checklist_identities": complete,
        "display_aliases": {
            identity: sorted(labels) for identity, labels in names.items()
        },
    }


def summarize_roster(
    records: Iterable[Mapping[str, Any]],
    observed_identities: Iterable[str],
) -> Dict[str, Any]:
    """Validate a planned roster without converting targets into tested models."""
    targets: Set[str] = set()
    for record in records:
        identity = _identity(record)
        if identity in targets:
            raise ValueError("Duplicate trained identity in candidate roster")
        targets.add(identity)
        source = record.get("source")
        artifact = record.get("artifact")
        if not isinstance(source, Mapping) or not isinstance(artifact, Mapping):
            raise ValueError("Candidate needs source and artifact pins")
        for pin in (source, artifact):
            repo = pin.get("repo")
            revision = pin.get("revision")
            if (
                not isinstance(repo, str) or not repo.strip()
                or not isinstance(revision, str)
                or not re.fullmatch(r"[0-9a-f]{40}", revision)
            ):
                raise ValueError("Candidate repository/revision is not pinned")
        if source["repo"] != identity:
            raise ValueError("Source repository differs from reviewed identity")
        files = artifact.get("files")
        if not isinstance(files, list) or not files:
            raise ValueError("Candidate needs an exact artifact set")
        for file in files:
            if (
                not isinstance(file, Mapping)
                or not isinstance(file.get("filename"), str)
                or type(file.get("bytes")) is not int
                or file["bytes"] <= 0
                or not _digest(file.get("expected_sha256"))
            ):
                raise ValueError("Candidate artifact is not exactly pinned")
    observed = set(observed_identities)
    if not observed.issubset(targets):
        raise ValueError("Observed identity is missing from the planned roster")
    return {
        "source_pinned_roster_identity_count": len(targets),
        "observed_inference_identity_count": len(observed),
        "untried_target_identity_count": len(targets - observed),
        "all_roster_models_tested": targets == observed,
    }


def _verify_report_pins(pins: Iterable[tuple[str, str]], root: Path) -> int:
    """Check each referenced public report once against every expected digest."""
    report_root = root.resolve() / "reports"
    verified: Dict[str, str] = {}
    for reference, expected in pins:
        if not _public_reference(reference) or not _digest(expected):
            raise ValueError("Evidence needs a public report and an exact SHA256")
        path = (root / reference).resolve()
        if not path.is_relative_to(report_root):
            raise ValueError(f"Report evidence path escapes reports: {reference}")
        if reference not in verified:
            digest = sha256()
            try:
                with path.open("rb") as report:
                    for block in iter(lambda: report.read(65536), b""):
                        digest.update(block)
            except OSError as exc:
                raise ValueError(f"Cannot read response evidence: {reference}") from exc
            verified[reference] = digest.hexdigest()
        if verified[reference] != expected:
            raise ValueError(f"Response evidence SHA256 differs: {reference}")
    return len(verified)


def verify_report_hashes(records: Iterable[Mapping[str, Any]], root: Path) -> int:
    """Hash each published response report and reject missing or changed bytes."""
    return _verify_report_pins(
        ((record.get("evidence_reference"), record.get("evidence_sha256"))
         for record in records if STAGES[record["stage"]] >= STAGES["response_observed"]),
        root,
    )


def _checklist_evidence(record: Mapping[str, Any]) -> Mapping[str, Any]:
    """Require evidence to name an actual checklist axis and one exact report."""
    evidence = record.get("checklist_evidence", {})
    if not isinstance(evidence, Mapping):
        raise ValueError("Checklist evidence must be keyed by checklist axis")
    checklist = record.get("checklist")
    axes = set(checklist) if isinstance(checklist, Mapping) else set()
    axes -= {"status", "full_checklist_complete"}
    for axis, report in evidence.items():
        if (axis not in axes or not isinstance(report, Mapping)
                or not _public_reference(report.get("evidence_reference"))
                or not _digest(report.get("evidence_sha256"))):
            raise ValueError(f"Invalid checklist report pin for {axis}")
    return evidence


def verify_checklist_report_hashes(records: Iterable[Mapping[str, Any]], root: Path) -> int:
    """Hash checklist evidence without giving it native-response credit."""
    return _verify_report_pins(
        ((item["evidence_reference"], item["evidence_sha256"])
         for model in records for item in _checklist_evidence(model).values()),
        root,
    )


def _evidence_map(models: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Index exact report references. A referenced report may describe a failure."""
    result = {}
    for axis in COMPARISON_AXES:
        buckets: Dict[str, List[str]] = {
            "pinned": [], "explicitly_untried": [], "other_notes": [], "absent": [],
        }
        for model in models:
            checklist = model["checklist"]
            if axis in model.get("checklist_evidence", {}):
                bucket = "pinned"
            elif axis not in checklist:
                bucket = "absent"
            elif checklist[axis] == "not-tried":
                bucket = "explicitly_untried"
            else:
                bucket = "other_notes"
            buckets[bucket].append(model["roster_id"])
        result[axis] = buckets
    return result


def checklist_summary(
    roster: Mapping[str, Any], observations: Mapping[str, Any],
) -> Dict[str, Any]:
    """Join the exact roster checklist to the reviewed identity evidence stage."""
    target = roster.get("target_distinct_models")
    if type(target) is not int or not 0 < target <= len(roster["models"]):
        raise ValueError("Target count must be a positive integer within the roster")
    observed = set(observations["observed_identities"])
    completed = set(observations["full_checklist_identities"])
    models = []
    seen_ids: Set[str] = set()
    seen_models: Set[str] = set()
    for record in roster["models"]:
        identity = _identity(record)
        key = record.get("roster_id")
        if not isinstance(key, str) or not key.strip() or key != key.strip():
            raise ValueError("Missing or invalid roster ID")
        if key in seen_ids or identity in seen_models:
            raise ValueError("Duplicate roster ID or trained checkpoint")
        seen_ids.add(key)
        seen_models.add(identity)
        checklist = record.get("checklist")
        if not isinstance(checklist, Mapping):
            raise ValueError(f"Missing recorded checklist: {identity}")
        if checklist.get("full_checklist_complete") is not (identity in completed):
            raise ValueError(f"Checklist completion differs from reviewed evidence: {identity}")
        entry = {
            "roster_id": record["roster_id"],
            "trained_checkpoint_id": identity,
            "display_name": record["name"],
            "response_observed": identity in observed,
            "status": record["status"],
            "checklist": dict(checklist),
            "model_report": record.get("model_report"),
        }
        evidence = _checklist_evidence(record)
        if evidence:
            entry["checklist_evidence"] = dict(evidence)
        models.append(entry)
    return {
        "distinct_response_target": target,
        "additional_distinct_responses_needed": max(0, target - len(observed)),
        "models_without_completed_checklists": len(models) - len(completed),
        "evidence_by_axis": _evidence_map(models),
        "models": models,
    }


def _read_catalog(path: Path) -> Dict[str, Any]:
    """Read only a small JSON catalog; no remote access or execution occurs."""
    if path.stat().st_size > MAX_CATALOG_BYTES:
        raise ValueError("Catalog exceeds the public metadata size limit")
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    models = data.get("models") if isinstance(data, dict) else None
    if not isinstance(models, list) or any(
        not isinstance(model, dict) for model in models
    ):
        raise ValueError("Catalog must contain a models array of records")
    return data


def main(argv: Optional[List[str]] = None) -> int:
    """Print transparent identity and roster counts from reviewed public JSON."""
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--catalog", type=Path,
        default=root / "catalog" / "model-identities.json",
    )
    parser.add_argument(
        "--roster", type=Path,
        default=root / "catalog" / "candidate-roster-50.json",
    )
    parser.add_argument(
        "--verify-report-hashes", action="store_true",
        help="Verify response and checklist report SHA256 pins against the checkout.",
    )
    parser.add_argument(
        "--include-checklists", action="store_true",
        help="Include checklists and roster IDs by evidence type. Pins are not pass counts.",
    )
    args = parser.parse_args(argv)
    records = _read_catalog(args.catalog)["models"]
    roster = _read_catalog(args.roster)
    result = summarize_identities(records)
    result["roster"] = summarize_roster(roster["models"], result["observed_identities"])
    if args.verify_report_hashes:
        result["verified_response_reports"] = verify_report_hashes(records, root)
        result["verified_checklist_reports"] = verify_checklist_report_hashes(roster["models"], root)
    if args.include_checklists:
        result["campaign_checklists"] = checklist_summary(roster, result)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
