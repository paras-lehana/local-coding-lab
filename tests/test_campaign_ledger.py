"""Offline ledger contracts; no model, grader, network or weight files used."""
from copy import deepcopy
import contextlib
import csv
import io
import json
from pathlib import Path
import tempfile
from typing import Any, Dict
import unittest

import campaign


def base_ledger() -> Dict[str, Any]:
    """Provide a realistic matrix with three independent suite columns."""
    return {
        "schema_version": 1, "registry_version": 1,
        "dimensions": [
            {"id": "runtime", "label": "Runtime", "type": "string",
             "required": True},
            {"id": "quant", "label": "Quant", "type": "string"},
            {"id": "seed", "label": "Seed", "type": "integer"},
            {"id": "thinking", "label": "Thinking", "type": "boolean"}],
        "metrics": [
            {"id": "private", "label": "Private", "kind": "score",
             "denominator": 36},
            {"id": "public", "label": "Public", "kind": "score",
             "denominator": 60},
            {"id": "coding", "label": "Coding", "kind": "score",
             "denominator": 12}],
        "composite": {"weights": {"private": .5, "public": .3,
                                   "coding": .2}},
        "candidates": [{
            "id": "qwen", "name": "Qwen example", "model_id": "qwen-q4",
            "artifact": {"state": "installed", "catalog_id": "qwen-q4"},
            "configurations": [{
                "id": "qwen-q4-s73", "label": "Q4 seed73",
                "status": "planned", "cohort": "extended",
                "benchmark_id": "frozen-suite-v1",
                "requested": {"runtime": "pinned", "quant": "q4",
                              "seed": 73, "thinking": True},
                "effective": {"runtime": "pinned", "quant": "q4",
                              "seed": 73, "thinking": True},
                "cells": {}}]}],
        "attempts": []}


def snapshot(data: dict, suffix: str = "a") -> dict:
    """Make an unsealed run whose values must retain zero correctly."""
    config = data["candidates"][0]["configurations"][0]
    return {
        "id": "attempt-" + suffix, "run_id": "run-" + suffix,
        "configuration_id": config["id"], "status": "graded",
        "cohort": config["cohort"], "benchmark_id": config["benchmark_id"],
        "requested": deepcopy(config["requested"]),
        "effective": deepcopy(config["effective"]), "outcome": "completed",
        "metrics": {"private": {"value": 0, "denominator": 36,
                                "complete": True}},
        "evidence": [{"path": "reports/run-a.json", "sha256": "a" * 64}]}


class CampaignLedgerTests(unittest.TestCase):
    """Guard coverage, provenance and configuration compatibility."""

    def test_new_metric_fills_old_rows_without_mutating_input(self) -> None:
        """A schema extension cannot make earlier models appear evaluated."""
        original = base_ledger()
        before = deepcopy(original)
        result = campaign.add_metric(original, {
            "id": "context_recall", "label": "Context recall", "kind": "score",
            "denominator": 8})
        cell = result["candidates"][0]["configurations"][0]["cells"]
        self.assertEqual(cell["context_recall"], {"status": "not-tried"})
        self.assertEqual(result["registry_version"], 2)
        self.assertEqual(original, before)

    def test_zero_is_a_value_missing_is_not_tried(self) -> None:
        """A measured zero must survive JSON, Markdown and CSV exports."""
        data = base_ledger()
        data = campaign.record_attempt(data, snapshot(data), True, "first run")
        normalized = campaign.materialize(data)
        cells = normalized["candidates"][0]["configurations"][0]["cells"]
        self.assertEqual(cells["public"]["status"], "not-tried")
        for format_name in ("markdown", "csv"):
            self.assertIn("graded: 0/36", campaign.render(data, format_name))
        self.assertEqual(data["attempts"][0]["metrics"]["private"]["value"], 0)

    def test_not_applicable_requires_reason(self) -> None:
        """Unsupported modalities have an explicit N/A rather than zero."""
        data = campaign.add_metric(base_ledger(), {
            "id": "vision", "label": "Vision", "kind": "score"})
        cells = data["candidates"][0]["configurations"][0]["cells"]
        cells["vision"] = {"status": "not-applicable"}
        with self.assertRaises(campaign.LedgerError):
            campaign.validate(data)
        cells["vision"]["reason"] = "No image input supported by this artifact"
        report = campaign.coverage(data)
        self.assertEqual(report["metrics"]["vision"]["not-applicable"], 1)
        self.assertEqual(report["metrics"]["private"]["not-tried"], 1)

    def test_retiring_artifact_preserves_pending_tests(self) -> None:
        """Storage lifecycle must not erase incomplete model coverage."""
        data = base_ledger()
        data["candidates"][0]["artifact"] = {
            "state": "retired", "reason": "Storage rotation; can redownload",
            "evidence": [{"path": "reports/retired.json", "sha256": "b" * 64}]}
        campaign.validate(data)
        self.assertEqual(campaign.coverage(data)["metrics"]["coding"]
                         ["not-tried"], 1)
        self.assertIn("retired", campaign.render(data, "markdown"))
        data["candidates"][0]["configurations"][0]["status"] = "retired"
        with self.assertRaises(campaign.LedgerError):
            campaign.validate(data)

    def test_duplicate_attempt_id_refused_even_if_identical(self) -> None:
        """Results cannot be replaced in place under an existing identity."""
        data = base_ledger()
        attempt = snapshot(data)
        data = campaign.record_attempt(data, attempt)
        with self.assertRaises(campaign.LedgerError):
            campaign.record_attempt(data, attempt)

    def test_editing_evidence_or_results_breaks_integrity(self) -> None:
        """Accidental changes to a preserved receipt are detected."""
        data = base_ledger()
        data = campaign.record_attempt(data, snapshot(data))
        for field in ("value", "evidence", "run_id"):
            altered = deepcopy(data)
            attempt = altered["attempts"][0]
            if field == "value":
                attempt["metrics"]["private"]["value"] = 1
            elif field == "evidence":
                attempt["evidence"][0]["sha256"] = "b" * 64
            else:
                attempt["run_id"] = "renamed-run"
            with self.subTest(field=field), self.assertRaises(
                    campaign.LedgerError):
                campaign.validate(altered)

    def test_missing_measurement_evidence_refused(self) -> None:
        """A numeric claim needs an immutable evidence reference."""
        for entries in ([], None, [{"path": "report.json", "sha256": "bad"}]):
            data = base_ledger()
            attempt = snapshot(data)
            attempt["evidence"] = entries
            with self.subTest(entries=entries), self.assertRaises(
                    campaign.LedgerError):
                campaign.record_attempt(data, attempt)

    def test_incompatible_cohort_settings_or_benchmark_rejected(self) -> None:
        """A renamed model label cannot borrow another protocol's result."""
        for field, value in (("cohort", "frozen-1200"),
                             ("effective", {"runtime": "different"}),
                             ("benchmark_id", "changed-fixture")):
            data = base_ledger()
            attempt = snapshot(data)
            attempt[field] = value
            with self.subTest(field=field), self.assertRaises(
                    campaign.LedgerError):
                campaign.record_attempt(data, attempt)

    def test_partial_composite_omitted_and_complete_not_promoted(self) -> None:
        """No missing component is renormalized into a higher score."""
        data = base_ledger()
        attempt = snapshot(data)
        data = campaign.record_attempt(data, attempt, True, "first")
        self.assertIsNone(campaign.composite(data, "qwen-q4-s73")["value"])
        attempt = snapshot(data, "b")
        attempt["metrics"].update({
            "public": {"value": 60, "denominator": 60, "complete": True},
            "coding": {"value": 12, "denominator": 12, "complete": True}})
        data = campaign.record_attempt(data, attempt, True, "completed suites")
        result = campaign.composite(data, "qwen-q4-s73")
        self.assertEqual(result["value"], 50)
        self.assertEqual(result["cohort"], "extended")
        self.assertEqual(result["promotion"], "not-assessed")

    def test_incomplete_score_cannot_form_composite(self) -> None:
        """An unfinished task count belongs in a separate numeric metric."""
        data = base_ledger()
        attempt = snapshot(data)
        attempt["metrics"].update({
            "public": {"value": 60, "denominator": 60, "complete": True},
            "coding": {"value": 11, "denominator": 12, "complete": False}})
        with self.assertRaises(campaign.LedgerError):
            campaign.record_attempt(data, attempt, True, "partial evidence")
        self.assertIsNone(campaign.composite(data, "qwen-q4-s73")["value"])

    def test_collected_scores_need_grading(self) -> None:
        """Collection and source review cannot assign behavior grades alone."""
        data = base_ledger()
        attempt = snapshot(data)
        attempt["status"] = "collected"
        with self.assertRaises(campaign.LedgerError):
            campaign.record_attempt(data, attempt)

    def test_invalid_numeric_values_and_denominators(self) -> None:
        """Reject null, booleans, nonfinite and out-of-range scores."""
        for value in (None, True, -1, 37, float("nan"), float("inf")):
            data = base_ledger()
            attempt = snapshot(data)
            attempt["metrics"]["private"]["value"] = value
            with self.subTest(value=value), self.assertRaises(
                    (campaign.LedgerError, ValueError)):
                campaign.record_attempt(data, attempt)
        for denominator in (None, 0, True, 40):
            data = base_ledger()
            attempt = snapshot(data)
            attempt["metrics"]["private"]["denominator"] = denominator
            with self.subTest(denominator=denominator), self.assertRaises(
                    campaign.LedgerError):
                campaign.record_attempt(data, attempt)

    def test_dimensions_are_registered_and_typed(self) -> None:
        """Accidental seed booleans and unknown flags cannot enter a row."""
        for key, value in (("seed", True), ("typo_flag", "on")):
            data = base_ledger()
            config = data["candidates"][0]["configurations"][0]
            config["requested"][key] = value
            with self.subTest(key=key), self.assertRaises(
                    campaign.LedgerError):
                campaign.validate(data)

    def test_required_dimensions_and_duplicate_ids(self) -> None:
        """Identity must be complete before dispatch."""
        data = base_ledger()
        del data["candidates"][0]["configurations"][0]["requested"]["runtime"]
        with self.assertRaises(campaign.LedgerError):
            campaign.validate(data)

    def test_measurement_requires_observed_required_controls(self) -> None:
        """A planned runtime label does not establish the effective runtime."""
        data = base_ledger()
        data["candidates"][0]["configurations"][0]["effective"] = {}
        campaign.validate(data)
        with self.assertRaises(campaign.LedgerError):
            campaign.record_attempt(data, snapshot(data))

    def test_unknown_and_misspelled_fields_rejected(self) -> None:
        """Typos must not silently create untracked settings or scores."""
        data = base_ledger()
        data["candidates"][0]["configurations"][0]["efffective"] = {}
        with self.assertRaises(campaign.LedgerError):
            campaign.validate(data)
        data = base_ledger()
        data["metrics"].append(deepcopy(data["metrics"][0]))
        with self.assertRaises(campaign.LedgerError):
            campaign.validate(data)

    def test_metric_definition_cannot_overwrite_old_column(self) -> None:
        """Changed rubric or denominator requires a new metric identity."""
        data = base_ledger()
        with self.assertRaises(campaign.LedgerError):
            campaign.add_metric(data, {"id": "private", "label": "Changed",
                                       "kind": "score", "denominator": 40})

    def test_new_columns_do_not_rewrite_attempt_hashes(self) -> None:
        """Adding future evaluation coverage preserves historical snapshots."""
        data = base_ledger()
        data = campaign.record_attempt(data, snapshot(data), True, "first")
        prior = deepcopy(data["attempts"])
        result = campaign.add_metric(data, {
            "id": "hi_seconds", "label": "Greeting", "kind": "number",
            "unit": "seconds"})
        self.assertEqual(result["attempts"], prior)
        campaign.validate(result)

    def test_second_selection_keeps_old_snapshot_and_reason(self) -> None:
        """A later grade can be displayed without destroying an earlier one."""
        data = base_ledger()
        data = campaign.record_attempt(data, snapshot(data), True, "first")
        original = deepcopy(data["attempts"][0])
        second = snapshot(data, "b")
        second["metrics"]["private"]["value"] = 20
        data = campaign.record_attempt(data, second, True, "independent rerun")
        self.assertEqual(data["attempts"][0], original)
        self.assertEqual(data["selection_history"][-1]["previous"],
                         "attempt-a")
        self.assertEqual(data["selection_history"][-1]["reason"],
                         "independent rerun")

    def test_cell_cannot_claim_higher_stage_than_snapshot(self) -> None:
        """A selected grade is not automatically a published report."""
        data = base_ledger()
        data = campaign.record_attempt(data, snapshot(data), True, "first")
        data["candidates"][0]["configurations"][0]["cells"]["private"][
            "status"] = "reported"
        with self.assertRaises(campaign.LedgerError):
            campaign.validate(data)

    def test_row_status_never_fills_missing_columns(self) -> None:
        """A report for one task does not imply every task has been tried."""
        data = base_ledger()
        data["candidates"][0]["configurations"][0]["status"] = "reported"
        counts = campaign.coverage(data)
        self.assertEqual(counts["metrics"]["coding"]["not-tried"], 1)

    def test_duplicate_json_keys_and_nonfinite_constants_refused(self) -> None:
        """Strict parsing catches data lost by ordinary JSON decoders."""
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "ledger.json"
            for source in ('{"id":1,"id":2}', '{"value":NaN}'):
                path.write_text(source, encoding="utf-8")
                with self.assertRaises(campaign.LedgerError):
                    campaign.read_json(path)

    def test_export_escapes_markdown_and_spreadsheet_formulas(self) -> None:
        """Labels stay data in human-facing reports."""
        data = base_ledger()
        data["candidates"][0]["name"] = "=SUM(1,2)|line\nnext"
        self.assertIn("\\|line<br>next", campaign.render(data, "markdown"))
        self.assertIn("'=SUM", campaign.render(data, "csv"))

    def test_paged_export_matches_whole_rows_at_exact_byte_limit(self) -> None:
        """UTF-8, Markdown escaping and CSV quoting preserve page boundaries."""
        data = base_ledger()
        configs = data["candidates"][0]["configurations"]
        template = configs.pop()
        for index in (1, 2, 3):
            configs.append(deepcopy(template) | {
                "id": f"qwen-row-{index}",
                "label": '=SUM(1,2)|\\?????? ' * (index + 1) + '\r\n"next"',
            })
        headers, rows = campaign.table_rows(data)
        formats = (("markdown", "md"), ("csv", "csv"))
        limit = max(len(campaign.render_table(headers, rows[:2], fmt)
                        .encode("utf-8")) for fmt, _ in formats)
        with tempfile.TemporaryDirectory() as parent:
            output = Path(parent) / "pages"
            campaign.write_paged_tables(output, data, part_bytes=limit)
            manifest = campaign.read_json(output / "manifest.json")
            self.assertEqual([page["configuration_ids"]
                              for page in manifest["pages"]],
                             [["qwen-row-1", "qwen-row-2"], ["qwen-row-3"]])
            for number, selected in enumerate((rows[:2], rows[2:]), start=1):
                for fmt, extension in formats:
                    expected = campaign.render_table(headers, selected, fmt)
                    self.assertEqual(
                        (output / f"page-{number:04}.{extension}").read_bytes(),
                        expected.encode("utf-8"))

    def test_exports_show_requested_and_effective_dimensions(self) -> None:
        """A report distinguishes intent, observed settings and absent data."""
        data = base_ledger()
        config = data["candidates"][0]["configurations"][0]
        config["requested"]["seed"] = 0
        config["effective"].pop("seed", None)
        headers, rows = campaign.table_rows(data)
        requested = next(i for i, header in enumerate(headers)
                         if header.startswith("Requested:")
                         and "(seed)" in header)
        effective = next(i for i, header in enumerate(headers)
                         if header.startswith("Effective:")
                         and "(seed)" in header)
        self.assertEqual(rows[0][requested], "0")
        self.assertEqual(rows[0][effective], "not-recorded")

    def test_exports_keep_outcome_original_status_and_caveats(self) -> None:
        """A wide matrix must retain interruptions and source corrections."""
        data = base_ledger()
        data["candidates"][0]["report"] = "docs/model.md"
        config = data["candidates"][0]["configurations"][0]
        config["notes"] = {
            "legacy_status": "interrupted", "notes": "Original limitation",
            "addenda": [{"date": "2026-12-02", "text": "Corrected cause"}]}
        attempt = snapshot(data)
        attempt["outcome"] = "hardware-stopped"
        data = campaign.record_attempt(data, attempt, True, "import")
        headers, rows = campaign.table_rows(data)
        row = dict(zip(headers, rows[0]))
        self.assertEqual(row["Original status"], "interrupted")
        self.assertEqual(row["Recorded outcomes"], "hardware-stopped")
        self.assertEqual(row["Model report"], "docs/model.md")
        self.assertIn("Corrected cause", row["Limitations / notes"])

    def test_cli_writes_new_file_and_refuses_overwrite(self) -> None:
        """CLI export never silently replaces current evidence or ledger."""
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            ledger, output = root / "ledger.json", root / "matrix.csv"
            ledger.write_text(json.dumps(base_ledger()), encoding="utf-8")
            arguments = ["--ledger", str(ledger), "render", "--format", "csv",
                         "--output", str(output)]
            self.assertEqual(campaign.main(arguments), 0)
            before = output.read_bytes()
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(campaign.main(arguments), 2)
            self.assertEqual(output.read_bytes(), before)

    def test_cli_add_metric_roundtrip(self) -> None:
        """A real temporary-file mutation leaves the old source unchanged."""
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            ledger, definition = root / "ledger.json", root / "metric.json"
            output = root / "next.json"
            ledger.write_text(json.dumps(base_ledger()), encoding="utf-8")
            before = ledger.read_bytes()
            definition.write_text(json.dumps({"id": "hi", "label": "Hi",
                                               "kind": "number"}),
                                  encoding="utf-8")
            self.assertEqual(campaign.main([
                "--ledger", str(ledger), "add-metric", "--definition",
                str(definition), "--output", str(output)]), 0)
            self.assertEqual(ledger.read_bytes(), before)
            loaded = campaign.read_json(output)
            self.assertEqual(campaign.coverage(loaded)["metrics"]["hi"]
                             ["not-tried"], 1)


class SeededCampaignTests(unittest.TestCase):
    """Audit the frozen public import without reading private host files."""

    @classmethod
    def setUpClass(cls) -> None:
        """Load only small checked-in ledger and sanitized source metadata."""
        cls.root = Path(__file__).resolve().parents[1]
        cls.source_name = "reports/2026-12-02-legacy-scorecard.json"
        cls.source_path = cls.root / cls.source_name
        cls.source = campaign.read_json(cls.source_path)
        cls.raw_ledger = campaign.load_ledger(
            cls.root / "catalog/experiment-ledger.json")
        cls.ledger = campaign.materialize(cls.raw_ledger)
        cls.configs = {
            c["id"]: c for model in cls.ledger["candidates"]
            for c in model["configurations"]}
        cls.attempts = {a["id"]: a for a in cls.ledger["attempts"]}

    def test_sparse_defaults_preserve_explicit_states_and_sealed_attempts(self) -> None:
        """Storage omissions expand only defaults; evidence and reasons survive."""
        self.assertEqual(self.ledger["attempts"], self.raw_ledger["attempts"])
        metric_ids = {m["id"] for m in self.raw_ledger["metrics"]}
        for model in self.raw_ledger["candidates"]:
            for raw_config in model["configurations"]:
                expanded = self.configs[raw_config["id"]]["cells"]
                self.assertEqual(set(expanded), metric_ids)
                for metric, original in raw_config["cells"].items():
                    self.assertEqual(expanded[metric], original)
                for metric in metric_ids - set(raw_config["cells"]):
                    self.assertEqual(expanded[metric], {"status": "not-tried"})

    def test_all_80_historical_ids_preserved_once(self) -> None:
        """Every original run maps to one row and its explicit source ref."""
        campaign.validate(self.ledger)
        source_ids = {r["id"] for r in self.source["runs"]}
        imported = {
            c["id"] for c in self.configs.values()
            if any(ref["store"] == self.source_name
                   for ref in c.get("legacy_scorecard_refs", []))}
        self.assertEqual(len(self.source["runs"]), 80)
        self.assertEqual(len(source_ids), 80)
        self.assertEqual(imported, source_ids)
        for record in self.source["runs"]:
            config = self.configs[record["id"]]
            self.assertEqual(config["cohort"], record["cohort"])
            self.assertEqual(config["notes"]["legacy_status"],
                             record["status"])
            self.assertEqual(config["notes"]["addenda"],
                             record.get("addenda", []))

    def test_imported_full_components_match_original_values(self) -> None:
        """Null suites stay missing; completed scores and zeros stay exact."""
        totals = {"private": 0, "public": 0, "coding": 0}
        for record in self.source["runs"]:
            config = self.configs[record["id"]]
            for name, denominator in (("private", 36), ("public", 60),
                                      ("coding", 12)):
                cell = config["cells"]["legacy_" + name]
                original = record[name]
                if original is None:
                    self.assertIn(cell["status"], {"not-tried", "blocked"})
                    self.assertNotIn("attempt_id", cell)
                    continue
                result = self.attempts[cell["attempt_id"]][
                    "metrics"]["legacy_" + name]
                self.assertEqual(result["value"], original[0])
                self.assertEqual(result["denominator"],
                                 original[1] or denominator)
                self.assertTrue(result["complete"])
                totals[name] += 1
        self.assertEqual(totals, {"private": 17, "public": 8, "coding": 3})
        self.assertNotIn("composite", self.ledger)

    def test_new_coverage_not_backfilled_from_legacy_scores(self) -> None:
        """Unrun Hindi, citation and vision tests cannot inherit old grades."""
        for record in self.source["runs"]:
            cells = self.configs[record["id"]]["cells"]
            for metric in ("hindi8_v1", "citation_precision_v1",
                           "vision_ocr_v1", "long_context_recall_v1"):
                self.assertEqual(cells[metric]["status"], "not-tried")
        plan_ids = {f"plan-c{i:02d}" for i in range(1, 37)}
        self.assertTrue(plan_ids <= set(self.configs))
        self.assertTrue(all(self.configs[key]["notes"]["kind"] ==
                            "nov10-plan-group" for key in plan_ids))

    def test_provisional_and_incomplete_are_not_full_scores(self) -> None:
        """Flint partial output and provisional routers remain unranked."""
        config = self.configs["flint-q3xl-native72-completion-20261202"]
        cells = config["cells"]
        self.assertEqual(cells["legacy_public"]["status"], "blocked")
        self.assertEqual(cells["legacy_coding"]["status"], "blocked")
        attempt = self.attempts[cells["coding_completed_answers"][
            "attempt_id"]]
        self.assertEqual(attempt["metrics"]["coding_completed_answers"][
            "value"], 11)
        self.assertEqual(attempt["metrics"]["coding_completed_passes"][
            "value"], 10)
        router = self.configs["flint-q3xl-c-budget1024-20261027"]["cells"]
        self.assertEqual(router["legacy_part_router"]["status"], "not-tried")
        self.assertEqual(router["legacy_router_provisional"]["status"],
                         "collected")

    def test_retirement_keeps_historical_snapshot(self) -> None:
        """Retirement evidence survives later storage state changes."""
        targets = {"qwen36-q4", "flint-q3xl", "gemma4-12b-qat"}
        for model in self.ledger["candidates"]:
            if model["id"] in targets:
                self.assertTrue(any("model-retirement" in e["path"]
                                    for e in model["artifact"]["evidence"]))
        source = next(r for r in self.source["runs"]
                      if r["id"] == "flint-q3xl-native72-completion-20261202")
        self.assertEqual(source["weights_file"], "installed")
        self.assertEqual(self.configs["plan-c02"]["cells"]["hindi8_v1"][
            "status"], "not-tried")

    def test_public_snapshot_hash_and_current_pages_match(self) -> None:
        """Preserve old CSV bytes and require complete current paged data."""
        digest = campaign.hashlib.sha256(
            self.source_path.read_bytes()).hexdigest()
        for config in self.configs.values():
            for ref in config.get("legacy_scorecard_refs", []):
                if ref["store"] == self.source_name:
                    self.assertEqual(ref["evidence"][0]["sha256"], digest)
        csv_path = self.root / "reports/2026-12-02-experiment-matrix.csv"
        self.assertEqual(campaign.hashlib.sha256(csv_path.read_bytes()).hexdigest(),
                         "7cd22c916b39fa5d87d18b72797f49073cdb563fa9b1ab634542f70f89eb900e")
        digest = campaign.ledger_digest(self.raw_ledger)
        manifests = [(path, campaign.read_json(path)) for path in
                     (self.root / "reports").glob("*experiment-tables*/manifest.json")]
        current = [(path, value) for path, value in manifests
                   if value["data_sha256"] == digest]
        self.assertEqual(len(current), 1)
        path, manifest = current[0]
        navigation = (self.root / "docs/experiment-matrix.md").read_text(
            encoding="utf-8")
        self.assertIn(path.relative_to(self.root).as_posix(), navigation)
        collected = []
        for page in manifest["pages"]:
            for ref in page["files"]:
                raw = (path.parent / ref["path"]).read_bytes()
                self.assertEqual(len(raw), ref["bytes"])
                self.assertEqual(campaign.hashlib.sha256(raw).hexdigest(),
                                 ref["sha256"])
                if ref["path"].endswith(".csv"):
                    rows = list(csv.reader(io.StringIO(raw.decode("utf-8"))))
                    self.assertEqual(rows[0], manifest["headers"])
                    self.assertEqual([row[1] for row in rows[1:]],
                                     page["configuration_ids"])
                    collected.extend(rows[1:])
        expected = list(csv.reader(io.StringIO(
            campaign.render(self.raw_ledger, "csv"))))
        self.assertEqual(collected, expected[1:])
        self.assertEqual(manifest["rows"], len(collected))


if __name__ == "__main__":
    unittest.main()
