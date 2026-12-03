"""Count reviewed model identities separately from quant/configuration rows.

The pure functions consume explicit identity and evidence records. The optional
CLI only reads small JSON catalogs and prints counts; it never loads a model,
downloads data, runs generated code, changes settings or retires weights.
"""
from __future__ import annotations

import argparse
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


def _read_models(path: Path) -> List[Mapping[str, Any]]:
    """Read only a small JSON catalog; no remote access or execution occurs."""
    if path.stat().st_size > MAX_CATALOG_BYTES:
        raise ValueError("Catalog exceeds the public metadata size limit")
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    models = data.get("models") if isinstance(data, dict) else None
    if not isinstance(models, list) or any(
        not isinstance(model, dict) for model in models
    ):
        raise ValueError("Catalog must contain a models array of records")
    return models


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
    args = parser.parse_args(argv)
    result = summarize_identities(_read_models(args.catalog))
    result["roster"] = summarize_roster(
        _read_models(args.roster), result["observed_identities"]
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
