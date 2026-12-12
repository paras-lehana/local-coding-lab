"""Validate and render experiment coverage without executing experiments.

The artifact catalog and historical scorecard remain separate authorities.
This tracks configuration cells and immutable evidence snapshots.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
import csv
import hashlib
import io
import json
import math
import os
from pathlib import Path, PurePosixPath
import re
import sys
from typing import Any, Dict, List, Optional, Tuple


SCHEMA_VERSION = 1
IDENTIFIER = re.compile(r"[A-Za-z][A-Za-z0-9_.-]{0,95}\Z")
SHA256 = re.compile(r"[0-9a-f]{64}\Z")
COHORTS = {"frozen-1200", "extended", "diagnostic"}
STAGES = ("not-tried", "planned", "blocked", "running", "collected",
          "reviewed", "graded", "reported")
MEASURED = {"collected", "reviewed", "graded", "reported"}
ARTIFACT_STATES = {"installed", "not-downloaded", "parked", "retired",
                   "deleted", "unknown"}
OUTCOMES = {"completed", "partial", "output-limited", "deadline",
            "transport-error", "hardware-stopped", "resource-stopped",
            "capacity-rejected", "harness-error", "unsupported"}
DIMENSION_TYPES = {"string", "integer", "number", "boolean", "string-list"}
METRIC_KINDS = {"number", "score", "text", "boolean"}
STORAGE_FORMAT = "local-coding-lab-ledger-parts"
STORAGE_VERSION = 1
MAX_STORAGE_BYTES = 1024 * 1024 - 1
DEFAULT_PART_BYTES = 512 * 1024
PART_KINDS = ("metadata", "candidates", "configurations", "attempts",
              "selection_history")


class LedgerError(ValueError):
    """The supplied ledger would create ambiguous or unsupported evidence."""


def require(condition: bool, message: str) -> None:
    """Raise a validation error instead of silently coercing data."""
    if not condition:
        raise LedgerError(message)


def object_keys(value: Any, allowed: set, required: set,
                label: str) -> None:
    """Reject typo fields as well as wrong container types."""
    require(isinstance(value, dict), f"{label} must be an object")
    require(set(value) <= allowed,
            f"{label}: unknown fields {sorted(set(value) - allowed)}")
    require(required <= set(value),
            f"{label}: missing fields {sorted(required - set(value))}")


def nonempty(value: Any, label: str) -> None:
    """Require meaningful strings while retaining the original contents."""
    require(isinstance(value, str) and bool(value.strip()),
            f"{label} must be a nonempty string")


def identifier(value: Any, label: str) -> None:
    """Keep registry and run identifiers stable and portable."""
    require(isinstance(value, str) and IDENTIFIER.fullmatch(value) is not None,
            f"{label} must be a plain identifier of at most 96 characters")


def finite_number(value: Any) -> bool:
    """Booleans and nonfinite floats are not measured numeric values."""
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        return False
    try:
        return math.isfinite(value)
    except OverflowError:
        return False


def evidence(entries: Any, label: str, required: bool = True) -> None:
    """Validate recorded references and hashes without reading sources."""
    require(isinstance(entries, list), f"{label} must be a list")
    require(not required or bool(entries), f"{label} cannot be empty")
    seen = set()
    for index, entry in enumerate(entries):
        where = f"{label}[{index}]"
        object_keys(entry, {"path", "sha256", "description"},
                    {"path", "sha256"}, where)
        nonempty(entry["path"], where + ".path")
        require(isinstance(entry["sha256"], str)
                and SHA256.fullmatch(entry["sha256"]) is not None,
                where + ".sha256 must be lowercase SHA256")
        require(entry["path"] not in seen, where + ": duplicate evidence path")
        seen.add(entry["path"])
        if "description" in entry:
            nonempty(entry["description"], where + ".description")


def index_registry(entries: Any, label: str) -> Dict[str, dict]:
    """Index a registry while refusing duplicate or malformed identifiers."""
    require(isinstance(entries, list), f"{label} must be a list")
    indexed = {}
    for entry in entries:
        require(isinstance(entry, dict), f"{label} entry must be an object")
        identifier(entry.get("id"), label + " id")
        require(entry["id"] not in indexed,
                f"{label}: duplicate id {entry['id']}")
        indexed[entry["id"]] = entry
    return indexed


def typed_value(value: Any, kind: str) -> bool:
    """Match dimension values without bool/int or null coercions."""
    if kind == "string":
        return isinstance(value, str) and bool(value.strip())
    if kind == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if kind == "number":
        return finite_number(value)
    if kind == "boolean":
        return isinstance(value, bool)
    return (isinstance(value, list)
            and all(isinstance(x, str) and x.strip() for x in value)
            and len(value) == len(set(value)))


def validate_registries(data: dict) -> Tuple[dict, dict]:
    """Check the versioned dimension and metric definitions."""
    dimensions = index_registry(data["dimensions"], "dimensions")
    metrics = index_registry(data["metrics"], "metrics")
    for entry in dimensions.values():
        object_keys(entry, {"id", "label", "type", "required", "values",
                            "description"}, {"id", "label", "type"},
                    "dimension " + entry["id"])
        nonempty(entry["label"], "dimension label")
        require(entry["type"] in DIMENSION_TYPES, "Unknown dimension type")
        require(isinstance(entry.get("required", False), bool),
                "Dimension required must be boolean")
        if "values" in entry:
            values = entry["values"]
            require(isinstance(values, list) and bool(values),
                    "Dimension values must be a nonempty list")
            require(all(typed_value(x, entry["type"]) for x in values),
                    "Dimension enum does not match its type")
    for entry in metrics.values():
        object_keys(entry, {"id", "label", "kind", "unit", "denominator",
                            "description"}, {"id", "label", "kind"},
                    "metric " + entry["id"])
        nonempty(entry["label"], "metric label")
        require(entry["kind"] in METRIC_KINDS, "Unknown metric kind")
        if "denominator" in entry:
            require(entry["kind"] == "score"
                    and finite_number(entry["denominator"])
                    and entry["denominator"] > 0,
                    "Only scores have positive denominators")
        for key in ("unit", "description"):
            if key in entry:
                nonempty(entry[key], "metric " + key)
    return dimensions, metrics


def settings(values: Any, dimensions: dict, label: str,
             require_all: bool = False) -> None:
    """Ensure requested/effective controls use registered, typed dimensions."""
    require(isinstance(values, dict), label + " must be an object")
    require(set(values) <= set(dimensions), label + ": unknown dimension")
    if require_all:
        missing = {key for key, spec in dimensions.items()
                   if spec.get("required") and key not in values}
        require(not missing, f"{label}: required dimensions absent {missing}")
    for key, value in values.items():
        spec = dimensions[key]
        require(typed_value(value, spec["type"]),
                f"{label}.{key}: invalid {spec['type']} value")
        if "values" in spec:
            require(value in spec["values"], f"{label}.{key}: unknown value")


def validate_candidates(data: dict, dimensions: dict) -> Dict[str, tuple]:
    """Index configurations independently from artifact availability."""
    candidates = index_registry(data["candidates"], "candidates")
    configs = {}
    for candidate in candidates.values():
        object_keys(candidate, {"id", "name", "model_id", "report", "notes",
                                "artifact", "configurations"},
                    {"id", "name", "artifact", "configurations"},
                    "candidate " + candidate["id"])
        nonempty(candidate["name"], "candidate name")
        artifact = candidate["artifact"]
        object_keys(artifact, {"state", "reason", "evidence", "catalog_id"},
                    {"state"}, "artifact")
        require(artifact["state"] in ARTIFACT_STATES, "Unknown artifact state")
        if artifact["state"] in {"retired", "deleted"}:
            nonempty(artifact.get("reason"), "Retirement reason")
            evidence(artifact.get("evidence"), "Retirement evidence")
        elif "evidence" in artifact:
            evidence(artifact["evidence"], "artifact evidence", required=False)
        for config in index_registry(candidate["configurations"],
                                     "configurations").values():
            object_keys(config, {"id", "label", "status", "cohort",
                                 "benchmark_id", "requested", "effective",
                                 "cells", "legacy_scorecard_refs", "notes"},
                        {"id", "label", "status", "cohort", "benchmark_id",
                         "requested", "effective", "cells"}, "configuration")
            require(config["id"] not in configs, "Duplicate configuration id")
            nonempty(config["label"], "configuration label")
            identifier(config["benchmark_id"], "benchmark_id")
            require(config["status"] in STAGES,
                    "Unknown config status; retirement is artifact-only")
            require(config["cohort"] in COHORTS, "Unknown cohort")
            settings(config["requested"], dimensions, "requested", True)
            settings(config["effective"], dimensions, "effective")
            refs = config.get("legacy_scorecard_refs", [])
            require(isinstance(refs, list),
                    "legacy_scorecard_refs must be list")
            for ref in refs:
                object_keys(ref, {"store", "run_id", "evidence"},
                            {"store", "run_id", "evidence"}, "legacy ref")
                nonempty(ref["store"], "legacy store")
                identifier(ref["run_id"], "legacy run_id")
                evidence(ref["evidence"], "legacy evidence")
            configs[config["id"]] = (candidate, config)
    return configs


def attempt_digest(attempt: dict) -> str:
    """Seal a snapshot including evidence references and all result values."""
    payload = {key: value for key, value in attempt.items()
               if key != "integrity_sha256"}
    encoded = json.dumps(payload, sort_keys=True, ensure_ascii=False,
                         separators=(",", ":"), allow_nan=False)
    encoded = encoded.encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def validate_measurement(result: Any, metric: dict, label: str) -> None:
    """Retain zero scores while rejecting missing and incompatible values."""
    object_keys(result, {"value", "denominator", "complete", "notes"},
                {"value", "complete"}, label)
    require(isinstance(result["complete"], bool), label + ": complete is bool")
    value, kind = result["value"], metric["kind"]
    if kind == "score":
        require(result["complete"],
                label + ": unfinished work has no score; use completion count")
        denominator = result.get("denominator")
        require(finite_number(value) and finite_number(denominator)
                and denominator > 0 and 0 <= value <= denominator,
                label + ": score needs value and positive denominator")
        require("denominator" not in metric
                or denominator == metric["denominator"],
                label + ": denominator differs from metric definition")
    else:
        require("denominator" not in result,
                label + ": denominator is only for score metrics")
        valid = (finite_number(value) if kind == "number" else
                 isinstance(value, bool) if kind == "boolean" else
                 isinstance(value, str) and bool(value.strip()))
        require(valid, label + ": invalid measured value")


def validate_attempts(data: dict, configs: dict, metrics: dict) -> dict:
    """Verify immutable snapshots and their exact configuration identity."""
    attempts = index_registry(data["attempts"], "attempts")
    run_owners = {}
    for attempt in attempts.values():
        object_keys(attempt, {"id", "run_id", "configuration_id", "status",
                             "cohort", "benchmark_id", "requested",
                             "effective", "outcome", "metrics", "evidence",
                             "integrity_sha256", "notes"},
                    {"id", "run_id", "configuration_id", "status", "cohort",
                     "benchmark_id", "requested", "effective", "outcome",
                     "metrics", "evidence", "integrity_sha256"}, "attempt")
        identifier(attempt["run_id"], "attempt run_id")
        require(attempt["configuration_id"] in configs,
                "Attempt references an unknown configuration")
        config = configs[attempt["configuration_id"]][1]
        for key in ("cohort", "benchmark_id", "requested", "effective"):
            require(attempt[key] == config[key],
                    f"Attempt {attempt['id']} differs from config {key}")
        dimensions = {d["id"]: d for d in data["dimensions"]}
        settings(attempt["effective"], dimensions, "attempt effective", True)
        previous = run_owners.setdefault(attempt["run_id"], config["id"])
        require(previous == config["id"], "run_id reused for another config")
        require(attempt["status"] in MEASURED | {"blocked"},
                "Attempt snapshots require a collected or blocked outcome")
        require(attempt["outcome"] in OUTCOMES, "Unknown attempt outcome")
        evidence(attempt["evidence"], "attempt evidence")
        require(isinstance(attempt["metrics"], dict), "metrics must be object")
        require(set(attempt["metrics"]) <= set(metrics), "Unknown metric id")
        for key, result in attempt["metrics"].items():
            validate_measurement(result, metrics[key], f"metric {key}")
            if metrics[key]["kind"] == "score":
                require(attempt["status"] in {"graded", "reported"},
                        "Score values require a graded snapshot")
        require(attempt["integrity_sha256"] == attempt_digest(attempt),
                f"Attempt {attempt['id']} changed after it was sealed")
    return attempts


def validate_cells(configs: dict, metrics: dict, attempts: dict) -> None:
    """Require explicit evidence selection for every displayed measurement."""
    for _, config in configs.values():
        cells = config["cells"]
        require(isinstance(cells, dict), "cells must be an object")
        require(set(cells) <= set(metrics), "Cell references unknown metric")
        for key, cell in cells.items():
            object_keys(cell, {"status", "reason", "attempt_id"},
                        {"status"}, "cell " + key)
            status = cell["status"]
            require(status in set(STAGES) | {"not-applicable"},
                    "Unknown cell status")
            if status in {"blocked", "not-applicable"}:
                nonempty(cell.get("reason"), status + " cell reason")
            if status in MEASURED:
                attempt = attempts.get(cell.get("attempt_id"))
                require(attempt is not None, "Measured cell needs attempt_id")
                require(attempt["configuration_id"] == config["id"],
                        "Cell borrows another configuration's result")
                require(key in attempt["metrics"], "Attempt lacks cell metric")
                require(STAGES.index(status) <=
                        STAGES.index(attempt["status"]),
                        "Cell claims a later stage than its evidence")
            else:
                require("attempt_id" not in cell,
                        "Unmeasured cell cannot select a measured attempt")


def validate(data: Any) -> None:
    """Validate all coverage and provenance contracts without side effects."""
    object_keys(data, {"schema_version", "registry_version", "dimensions",
                       "metrics", "candidates", "attempts", "composite",
                       "selection_history", "notes"},
                {"schema_version", "registry_version", "dimensions",
                 "metrics", "candidates", "attempts"}, "ledger")
    require(type(data["schema_version"]) is int
            and data["schema_version"] == SCHEMA_VERSION,
            "Unsupported schema_version")
    require(type(data["registry_version"]) is int
            and data["registry_version"] > 0, "Invalid registry_version")
    dimensions, metrics = validate_registries(data)
    configs = validate_candidates(data, dimensions)
    attempts = validate_attempts(data, configs, metrics)
    validate_cells(configs, metrics, attempts)
    if "composite" in data:
        spec = data["composite"]
        object_keys(spec, {"weights"}, {"weights"}, "composite")
        weights = spec["weights"]
        require(isinstance(weights, dict) and bool(weights),
                "Composite needs explicit component weights")
        require(set(weights) <= set(metrics), "Unknown composite metric")
        require(all(metrics[key]["kind"] == "score"
                    and finite_number(weight) and weight > 0
                    for key, weight in weights.items()),
                "Composite components require score metrics/positive weights")
        require(math.isclose(sum(weights.values()), 1.0, abs_tol=1e-9),
                "Composite weights must sum to one")
    history = data.get("selection_history", [])
    require(isinstance(history, list), "selection_history must be a list")
    for entry in history:
        object_keys(entry, {"configuration_id", "metric_id", "previous",
                            "selected", "reason"},
                    {"configuration_id", "metric_id", "previous",
                     "selected", "reason"}, "selection history")
        nonempty(entry["reason"], "selection reason")
        require(entry["configuration_id"] in configs
                and entry["metric_id"] in metrics
                and entry["selected"] in attempts,
                "Selection history references unknown identity")
        require(entry["previous"] is None or entry["previous"] in attempts,
                "Selection history previous attempt is unknown")
        for key in ("previous", "selected"):
            if entry[key] is not None:
                attempt = attempts[entry[key]]
                require(attempt["configuration_id"] ==
                        entry["configuration_id"]
                        and entry["metric_id"] in attempt["metrics"],
                        "Selection history crosses configurations or metrics")


def materialize(data: dict) -> dict:
    """Add explicit not-tried cells without modifying input or old attempts."""
    validate(data)
    result = deepcopy(data)
    for candidate in result["candidates"]:
        for config in candidate["configurations"]:
            for metric in result["metrics"]:
                config["cells"].setdefault(metric["id"],
                                           {"status": "not-tried"})
    return result


def add_metric(data: dict, definition: dict) -> dict:
    """Append a metric and initialize every old configuration as not-tried."""
    validate(data)
    require(isinstance(definition, dict),
            "Metric definition must be an object")
    result = deepcopy(data)
    require(definition.get("id") not in {m["id"] for m in data["metrics"]},
            "Metric id already exists; create a new versioned metric")
    result["metrics"].append(deepcopy(definition))
    result["registry_version"] += 1
    return materialize(result)


def record_attempt(data: dict, attempt: dict, select: bool = False,
                   reason: str = "") -> dict:
    """Append a sealed snapshot; selection never deletes earlier snapshots."""
    validate(data)
    require(isinstance(attempt, dict), "Attempt definition must be an object")
    result = deepcopy(data)
    require(attempt.get("id") not in {a["id"] for a in data["attempts"]},
            "Attempt id is immutable and already recorded")
    new = deepcopy(attempt)
    if "integrity_sha256" in new:
        require(new["integrity_sha256"] == attempt_digest(new),
                "Supplied attempt integrity hash does not match")
    new["integrity_sha256"] = attempt_digest(new)
    result["attempts"].append(new)
    validate(result)
    if select:
        nonempty(reason, "Selection reason")
        config = next(config for candidate in result["candidates"]
                      for config in candidate["configurations"]
                      if config["id"] == new["configuration_id"])
        for metric in new["metrics"]:
            previous = config["cells"].get(metric, {}).get("attempt_id")
            config["cells"][metric] = {"status": new["status"],
                                       "attempt_id": new["id"]}
            result.setdefault("selection_history", []).append({
                "configuration_id": config["id"], "metric_id": metric,
                "previous": previous, "selected": new["id"], "reason": reason})
        config["status"] = new["status"]
    validate(result)
    return result


def composite(data: dict, configuration_id: str) -> dict:
    """Return a descriptive complete score, never promote or rank a model."""
    normalized = materialize(data)
    config = next((c for model in normalized["candidates"]
                   for c in model["configurations"]
                   if c["id"] == configuration_id), None)
    require(config is not None, "Unknown configuration_id")
    spec = data.get("composite")
    if spec is None:
        return {"value": None, "reason": "no-composite-defined"}
    attempts = {a["id"]: a for a in data["attempts"]}
    total = 0.0
    for metric, weight in spec["weights"].items():
        cell = config["cells"][metric]
        if cell["status"] not in {"graded", "reported"}:
            return {"value": None, "reason": "incomplete-component:" + metric}
        result = attempts[cell["attempt_id"]]["metrics"][metric]
        if not result["complete"]:
            return {"value": None, "reason": "incomplete-component:" + metric}
        total += weight * result["value"] / result["denominator"]
    return {"value": round(100 * total, 6), "cohort": config["cohort"],
            "reason": "complete-compatible-components",
            "promotion": "not-assessed"}


def coverage(data: dict) -> dict:
    """Count coverage without treating missing/N/A/retirement as passes."""
    normalized = materialize(data)
    counts = {m["id"]: {s: 0 for s in (*STAGES, "not-applicable")}
              for m in data["metrics"]}
    configurations = 0
    for candidate in normalized["candidates"]:
        for config in candidate["configurations"]:
            configurations += 1
            for metric, cell in config["cells"].items():
                counts[metric][cell["status"]] += 1
    return {"candidates": len(data["candidates"]),
            "configurations": configurations,
            "attempts": len(data["attempts"]),
            "metrics": counts,
            "note": "Counts describe coverage, not quality or promotion."}


def display_cell(cell: dict, attempts: dict) -> str:
    """Keep value zero, denominator, status and evidence selection visible."""
    text = cell["status"]
    if cell["status"] in MEASURED:
        attempt = attempts[cell["attempt_id"]]
        result = attempt["metrics"][cell["metric_id"]]
        value = json.dumps(result["value"], ensure_ascii=False)
        if "denominator" in result:
            value += "/" + str(result["denominator"])
        text += ": " + value + " [" + attempt["id"] + "]"
        if not result["complete"]:
            text += " (incomplete)"
    if cell.get("reason"):
        text += ": " + cell["reason"]
    return text


def display_notes(value: Any) -> str:
    """Expose source caveats/corrections without dumping provenance objects."""
    if isinstance(value, str):
        return value
    if not isinstance(value, dict):
        return ""
    pieces = [str(value[key]) for key in (
        "conditions", "notes", "limitations", "question", "caution",
        "disposition", "execution") if value.get(key)]
    for addendum in value.get("addenda", []):
        if isinstance(addendum, dict) and addendum.get("text"):
            pieces.append("Addendum " + str(addendum.get("date", ""))
                          + ": " + addendum["text"])
    return " | ".join(pieces)


def table_rows(data: dict) -> Tuple[List[str], List[List[str]]]:
    """Expose requested/effective controls and every registered metric."""
    normalized = materialize(data)
    attempts = {a["id"]: a for a in data["attempts"]}
    headers = ["Candidate", "Configuration", "Configuration label", "Cohort",
               "Status", "Original status", "Recorded outcomes", "Artifact",
               "Model report", "Limitations / notes"]
    for stage in ("requested", "effective"):
        headers += [stage.title() + ": " + d["label"] + " (" + d["id"] + ")"
                    for d in data["dimensions"]]
    headers += [m["label"] + " (" + m["id"] + ")" for m in data["metrics"]]
    rows = []
    for candidate in normalized["candidates"]:
        for config in candidate["configurations"]:
            notes = config.get("notes", {})
            original = (notes.get("legacy_status", "not-recorded")
                        if isinstance(notes, dict) else "not-recorded")
            outcomes = sorted({a["outcome"] for a in attempts.values()
                               if a["configuration_id"] == config["id"]})
            row = [candidate["name"], config["id"], config["label"],
                   config["cohort"], config["status"], original,
                   ", ".join(outcomes) if outcomes else "not-recorded",
                   candidate["artifact"]["state"],
                   candidate.get("report", "not-recorded"),
                   display_notes(notes)]
            for stage in ("requested", "effective"):
                row += [json.dumps(config[stage][d["id"]], ensure_ascii=False)
                        if d["id"] in config[stage] else "not-recorded"
                        for d in data["dimensions"]]
            row += [display_cell(dict(config["cells"][m["id"]],
                                      metric_id=m["id"]), attempts)
                    for m in data["metrics"]]
            rows.append(row)
    return headers, rows


def render(data: dict, format_name: str) -> str:
    """Render portable JSON or escaped Markdown/CSV without file operations."""
    if format_name == "json":
        return json.dumps(materialize(data), indent=2,
                          ensure_ascii=False) + "\n"
    return render_table(*table_rows(data), format_name)


def render_table(headers: List[str], rows: List[List[str]],
                 format_name: str) -> str:
    """Share exact escaping across full and bounded table exports."""
    if format_name == "csv":
        stream = io.StringIO(newline="")
        writer = csv.writer(stream)
        for row in [headers, *rows]:
            # Spreadsheet labels remain data rather than formulas.
            writer.writerow(["'" + c if c.lstrip().startswith(
                ("=", "+", "-", "@", "\t", "\r")) else c for c in row])
        return stream.getvalue()
    require(format_name == "markdown", "Unknown render format")

    def escape(value: str) -> str:
        """Keep source labels inside a single Markdown table cell."""
        return (value.replace("\\", "\\\\").replace("|", "\\|")
                .replace("\r", " ").replace("\n", "<br>"))

    lines = ["# Experiment coverage", "", "| " + " | ".join(
        escape(c) for c in headers) + " |", "| " + " | ".join(
            "---" for _ in headers) + " |"]
    lines += ["| " + " | ".join(escape(c) for c in row) + " |" for row in rows]
    lines += ["", "Artifact retirement leaves pending cells unfinished.",
              "Legacy scorecard links are provenance, not imported scores.",
              "No model promotion is performed by this tool.", ""]
    return "\n".join(lines)


def write_paged_tables(directory: Path, data: dict,
                       part_bytes: int = DEFAULT_PART_BYTES) -> None:
    """Publish complete bounded Markdown/CSV pages without dropping columns.

    Each pair has identical configuration rows and all registered columns.
    A fresh index and hashes retain provenance as the campaign grows; existing
    monolithic exports and sealed evidence are left untouched.
    """
    validate(data)
    require(type(part_bytes) is int
            and 1024 <= part_bytes <= MAX_STORAGE_BYTES,
            "Table limit must be 1024 through 1048575 bytes")
    require(not directory.exists() and not directory.is_symlink(),
            "Refusing to reuse a table export directory")
    headers, rows = table_rows(data)
    files, pages, current = [], [], []

    def encoded(selected: List[List[str]]) -> Dict[str, bytes]:
        """Measure actual encoded bytes, including repeated headers."""
        return {kind: render_table(headers, selected, kind).encode("utf-8")
                for kind in ("markdown", "csv")}

    def append_page(selected: List[List[str]]) -> None:
        """Keep each complete row together and pin both portable formats."""
        page = {"number": len(pages) + 1,
                "configuration_ids": [row[1] for row in selected],
                "rows": len(selected), "files": []}
        for kind, content in encoded(selected).items():
            require(len(content) <= part_bytes,
                    "One table row/header exceeds the chosen page limit")
            extension = "md" if kind == "markdown" else "csv"
            name = f"page-{page['number']:04}.{extension}"
            page["files"].append({
                "path": name, "bytes": len(content),
                "sha256": hashlib.sha256(content).hexdigest()})
            files.append((name, content))
        pages.append(page)

    # Headers and footers stay fixed. Each encoded row adds the same bytes
    # whether it is alone or follows another row on the page.
    overhead = {kind: len(content) for kind, content in encoded([]).items()}
    sizes = overhead.copy()
    for row in rows:
        additions = {kind: len(content) - overhead[kind]
                     for kind, content in encoded([row]).items()}
        if current and any(sizes[kind] + length > part_bytes
                           for kind, length in additions.items()):
            append_page(current)
            current = []
            sizes = overhead.copy()
        for kind, length in additions.items():
            sizes[kind] += length
        require(all(size <= part_bytes for size in sizes.values()),
                "One table row/header exceeds the chosen page limit")
        current.append(row)
    if current or not rows:
        append_page(current)
    manifest = storage_bytes({
        "table_export_version": 1, "data_sha256": ledger_digest(data),
        "rows": len(rows), "columns": len(headers), "headers": headers,
        "page_limit_bytes": part_bytes, "pages": pages})
    lines = ["# Experiment coverage pages", "",
             f"{len(rows)} configurations; {len(headers)} columns per page.",
             "All registered settings and metrics are retained on every page.",
             "Missing tests remain not-tried; retirement is not completion.",
             "These are coverage tables, not a ranking or model promotion.",
             "", "[File hashes and source ledger identity](manifest.json)",
             "", "| Page | Configurations | Markdown | CSV |",
             "|---|---:|---|---|"]
    for page in pages:
        number = page["number"]
        lines.append(f"| {number} | {page['rows']} | "
                     f"[Table](page-{number:04}.md) | "
                     f"[Download](page-{number:04}.csv) |")
    index = ("\n".join(lines) + "\n").encode("utf-8")
    require(max(len(manifest), len(index)) <= MAX_STORAGE_BYTES,
            "Table index exceeds size limit; use a reviewed larger schema")
    # Validate and encode every page before touching the destination. An I/O
    # failure may leave an incomplete fresh directory, never a false manifest.
    directory.mkdir(parents=True, exist_ok=False)
    for name, content in [*files, ("index.md", index),
                          ("manifest.json", manifest)]:
        with (directory / name).open("xb") as output:
            output.write(content)
            output.flush()
            os.fsync(output.fileno())


def parse_json(text: str) -> Any:
    """Reject duplicate JSON keys and nonstandard numeric constants."""
    def pairs(items: List[tuple]) -> dict:
        """Detect data that ordinary json.load would silently overwrite."""
        result = {}
        for key, value in items:
            require(key not in result, "Duplicate JSON key: " + key)
            result[key] = value
        return result

    def bad_constant(value: str) -> None:
        """NaN and infinity have no valid place in a measurement ledger."""
        raise LedgerError("Nonfinite JSON constant: " + value)

    return json.loads(text, object_pairs_hook=pairs,
                      parse_constant=bad_constant)


def read_json(path: Path) -> Any:
    """Read strict JSON without interpreting storage indexes or references."""
    return parse_json(path.read_text(encoding="utf-8-sig"))


def storage_bytes(value: Any) -> bytes:
    """Encode stable portable bytes without discarding any ledger metadata."""
    return (json.dumps(value, ensure_ascii=False,
                       separators=(",", ":"), allow_nan=False) + "\n").encode(
                           "utf-8")


def ledger_digest(data: dict) -> str:
    """Hash exact assembled data; list order and sparse cells stay meaningful."""
    encoded = (json.dumps(data, sort_keys=True, ensure_ascii=False,
                          separators=(",", ":"), allow_nan=False) + "\n")
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def safe_part_path(root: Path, name: Any) -> Path:
    """Reject portable-path aliases, traversal and filesystem redirects."""
    nonempty(name, "part path")
    require("\\" not in name and not name.startswith("/"),
            "Part path must be relative POSIX syntax")
    parts = name.split("/")
    reserved = {"con", "prn", "aux", "nul", "conin$", "conout$"}
    reserved |= {prefix + str(n) for prefix in ("com", "lpt")
                 for n in range(10)}
    for segment in parts:
        require(segment not in ("", ".", "..")
                and not segment.endswith((" ", "."))
                and not any(ord(char) < 32 or char in '<>:"|?*'
                            for char in segment)
                and segment.split(".")[0].casefold() not in reserved,
                "Unsafe or nonportable part path")
    require(PurePosixPath(name).suffix == ".json",
            "Part path must name a JSON file")
    root = root.resolve()
    current = root
    for segment in parts:
        current /= segment
        is_junction = getattr(current, "is_junction", lambda: False)
        require(not current.is_symlink() and not is_junction(),
                "Part path cannot traverse symlinks or junctions")
    require(current.resolve().is_relative_to(root),
            "Part path escapes the index directory")
    return current


def read_part(root: Path, reference: dict, seen: set) -> dict:
    """Verify a bounded local part before decoding or joining its records."""
    object_keys(reference, {"kind", "path", "bytes", "sha256"},
                {"kind", "path", "bytes", "sha256"}, "part reference")
    require(reference["kind"] in PART_KINDS, "Unknown part kind")
    require(type(reference["bytes"]) is int
            and 0 < reference["bytes"] <= MAX_STORAGE_BYTES,
            "Part byte length exceeds the storage limit")
    require(isinstance(reference["sha256"], str)
            and SHA256.fullmatch(reference["sha256"]) is not None,
            "Invalid part SHA256")
    path = safe_part_path(root, reference["path"])
    collision_key = reference["path"].casefold()
    require(collision_key not in seen, "Duplicate/colliding part path")
    seen.add(collision_key)
    require(path.is_file(), "Missing ledger part: " + reference["path"])
    require(path.stat().st_size == reference["bytes"],
            "Ledger part byte length mismatch")
    with path.open("rb") as source:
        raw = source.read(MAX_STORAGE_BYTES + 1)
    require(len(raw) == reference["bytes"], "Ledger part changed while read")
    require(hashlib.sha256(raw).hexdigest() == reference["sha256"],
            "Ledger part SHA256 mismatch")
    part = parse_json(raw.decode("utf-8-sig"))
    key = "data" if reference["kind"] == "metadata" else "records"
    object_keys(part, {"kind", key}, {"kind", key}, "ledger part")
    require(part["kind"] == reference["kind"], "Part kind mismatch")
    return part


def load_ledger(path: Path) -> dict:
    """Load a legacy monolith or a verified split index into schema version1."""
    raw = path.read_bytes()
    index = parse_json(raw.decode("utf-8-sig"))
    if not isinstance(index, dict) or "storage_format" not in index:
        validate(index)
        return index
    require(len(raw) <= MAX_STORAGE_BYTES, "Ledger index exceeds size limit")
    object_keys(index, {"storage_format", "storage_version", "data_sha256",
                        "parts"},
                {"storage_format", "storage_version", "data_sha256", "parts"},
                "ledger index")
    require(index["storage_format"] == STORAGE_FORMAT
            and type(index["storage_version"]) is int
            and index["storage_version"] == STORAGE_VERSION,
            "Unsupported split-ledger storage version")
    require(isinstance(index["data_sha256"], str)
            and SHA256.fullmatch(index["data_sha256"]) is not None,
            "Invalid assembled ledger SHA256")
    require(isinstance(index["parts"], list) and bool(index["parts"]),
            "Split ledger requires ordered parts")
    seen, candidates = set(), {}
    data, phase = None, -1
    for reference in index["parts"]:
        part = read_part(path.parent, reference, seen)
        kind = part["kind"]
        next_phase = PART_KINDS.index(kind)
        require(next_phase >= phase, "Ledger parts are out of section order")
        phase = next_phase
        if kind == "metadata":
            require(data is None, "Duplicate metadata part")
            data = part["data"]
            require(isinstance(data, dict)
                    and data.get("candidates") == []
                    and data.get("attempts") == []
                    and ("selection_history" not in data
                         or data["selection_history"] == []),
                    "Metadata must contain empty record placeholders")
            continue
        require(data is not None, "Metadata must be the first part")
        records = part["records"]
        require(isinstance(records, list) and bool(records),
                "Record parts must contain a nonempty list")
        for record in records:
            if kind == "candidates":
                require(isinstance(record, dict)
                        and record.get("configurations") == [],
                        "Candidate headers require empty configurations")
                identifier(record.get("id"), "candidate header id")
                require(record["id"] not in candidates,
                        "Duplicate candidate header")
                candidates[record["id"]] = record
                data["candidates"].append(record)
            elif kind == "configurations":
                object_keys(record, {"candidate_id", "configuration"},
                            {"candidate_id", "configuration"},
                            "configuration record")
                identifier(record["candidate_id"], "configuration owner")
                require(record["candidate_id"] in candidates,
                        "Configuration references an unknown candidate")
                candidates[record["candidate_id"]]["configurations"].append(
                    record["configuration"])
            else:
                require(kind in data,
                        "Record section is absent from metadata")
                data[kind].append(record)
    require(data is not None, "Missing metadata part")
    require(ledger_digest(data) == index["data_sha256"],
            "Assembled ledger SHA256 mismatch")
    validate(data)
    return data


def pack_records(kind: str, records: list, limit: int) -> List[bytes]:
    """Split only between records so individual sealed attempts stay intact."""
    result, current = [], []
    for record in records:
        encoded = storage_bytes({"kind": kind,
                                 "records": [*current, record]})
        if len(encoded) > limit and current:
            result.append(storage_bytes({"kind": kind, "records": current}))
            current = []
            encoded = storage_bytes({"kind": kind, "records": [record]})
        require(len(encoded) <= limit,
                f"One {kind} record exceeds part limit; increase it below 1MiB")
        current.append(record)
    if current:
        result.append(storage_bytes({"kind": kind, "records": current}))
    return result


def write_split_ledger(path: Path, data: dict,
                       part_bytes: int = DEFAULT_PART_BYTES) -> None:
    """Write fresh bounded parts, then publish their complete index last."""
    validate(data)
    require(type(part_bytes) is int and 1024 <= part_bytes <= MAX_STORAGE_BYTES,
            "Part limit must be 1024 through 1048575 bytes")
    root = path.parent.resolve()
    directory = path.stem + ".parts"
    metadata = deepcopy(data)
    for key in ("candidates", "attempts", "selection_history"):
        if key in metadata:
            metadata[key] = []
    header = storage_bytes({"kind": "metadata", "data": metadata})
    require(len(header) <= part_bytes, "Metadata exceeds part limit")
    headers, configurations = [], []
    for candidate in data["candidates"]:
        item = deepcopy(candidate)
        item["configurations"] = []
        headers.append(item)
        configurations.extend({"candidate_id": candidate["id"],
                               "configuration": config}
                              for config in candidate["configurations"])
    batches = {"metadata": [header],
               "candidates": pack_records("candidates", headers, part_bytes),
               "configurations": pack_records("configurations",
                                               configurations, part_bytes),
               "attempts": pack_records("attempts", data["attempts"],
                                        part_bytes),
               "selection_history": pack_records("selection_history",
                                                  data.get("selection_history", []),
                                                  part_bytes)}
    references, files = [], []
    for kind in PART_KINDS:
        for number, content in enumerate(batches[kind], 1):
            name = f"{directory}/{kind}-{number:04}.json"
            target = safe_part_path(root, name)
            references.append({"kind": kind, "path": name,
                               "bytes": len(content),
                               "sha256": hashlib.sha256(content).hexdigest()})
            files.append((target, content))
    index = storage_bytes({"storage_format": STORAGE_FORMAT,
                           "storage_version": STORAGE_VERSION,
                           "data_sha256": ledger_digest(data),
                           "parts": references})
    require(len(index) <= MAX_STORAGE_BYTES, "Ledger index exceeds size limit")
    require(not path.exists() and not path.is_symlink(),
            "Refusing to overwrite ledger index")
    part_directory = root / directory
    require(not part_directory.exists() and not part_directory.is_symlink(),
            "Refusing to reuse an existing ledger parts directory")
    root.mkdir(parents=True, exist_ok=True)
    part_directory.mkdir()
    # Failures may leave an unreferenced fresh directory for manual review.
    # Never delete old parts or publish an index before every new part exists.
    for target, content in files:
        with target.open("xb") as output:
            output.write(content)
            output.flush()
            os.fsync(output.fileno())
    with path.open("xb") as output:
        output.write(index)
        output.flush()
        os.fsync(output.fileno())


def write_fresh(path: Optional[Path], text: str) -> None:
    """Refuse overwrite; updating a ledger produces a new reviewable file."""
    if path is None:
        print(text, end="")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8", newline="") as output:
        output.write(text)


def main(argv: Optional[List[str]] = None) -> int:
    """Provide validation and coverage; never launch inference or tools."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ledger", type=Path, required=True)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("validate")
    split = commands.add_parser("split")
    split.add_argument("--output", type=Path, required=True)
    split.add_argument("--part-bytes", type=int, default=DEFAULT_PART_BYTES)
    tables = commands.add_parser("render-pages")
    tables.add_argument("--output-dir", type=Path, required=True)
    tables.add_argument("--part-bytes", type=int, default=DEFAULT_PART_BYTES)
    for name in ("render", "coverage"):
        command = commands.add_parser(name)
        if name == "render":
            command.add_argument("--format",
                                 choices=("json", "markdown", "csv"),
                                 default="markdown")
        command.add_argument("--output", type=Path)
    for name in ("add-metric", "record-attempt"):
        command = commands.add_parser(name)
        command.add_argument("--definition", type=Path, required=True)
        command.add_argument("--output", type=Path, required=True)
        command.add_argument("--split-output", action="store_true")
        command.add_argument("--part-bytes", type=int,
                             default=DEFAULT_PART_BYTES)
        if name == "record-attempt":
            command.add_argument("--select", action="store_true")
            command.add_argument("--reason", default="")
    args = parser.parse_args(argv)
    try:
        data = load_ledger(args.ledger)
        if args.command == "validate":
            print(json.dumps({"valid": True, **coverage(data)}))
        elif args.command == "coverage":
            write_fresh(args.output,
                        json.dumps(coverage(data), indent=2) + "\n")
        elif args.command == "render":
            write_fresh(args.output, render(data, args.format))
        elif args.command == "split":
            write_split_ledger(args.output, data, args.part_bytes)
        elif args.command == "render-pages":
            write_paged_tables(args.output_dir, data, args.part_bytes)
        else:
            definition = read_json(args.definition)
            if args.command == "add-metric":
                data = add_metric(data, definition)
            else:
                data = record_attempt(data, definition,
                                      args.select, args.reason)
            if args.split_output:
                write_split_ledger(args.output, data, args.part_bytes)
            else:
                write_fresh(args.output, render(data, "json"))
        return 0
    except (LedgerError, OSError, UnicodeError,
            json.JSONDecodeError, TypeError) as exc:
        print(f"campaign: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
