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
from pathlib import Path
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
    headers, rows = table_rows(data)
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


def read_json(path: Path) -> dict:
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

    return json.loads(path.read_text(encoding="utf-8-sig"),
                      object_pairs_hook=pairs, parse_constant=bad_constant)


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
        if name == "record-attempt":
            command.add_argument("--select", action="store_true")
            command.add_argument("--reason", default="")
    args = parser.parse_args(argv)
    try:
        data = read_json(args.ledger)
        validate(data)
        if args.command == "validate":
            print(json.dumps({"valid": True, **coverage(data)}))
        elif args.command == "coverage":
            write_fresh(args.output,
                        json.dumps(coverage(data), indent=2) + "\n")
        elif args.command == "render":
            write_fresh(args.output, render(data, args.format))
        else:
            definition = read_json(args.definition)
            if args.command == "add-metric":
                data = add_metric(data, definition)
            else:
                data = record_attempt(data, definition,
                                      args.select, args.reason)
            write_fresh(args.output, render(data, "json"))
        return 0
    except (LedgerError, OSError, json.JSONDecodeError, TypeError) as exc:
        print(f"campaign: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
