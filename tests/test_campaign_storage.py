"""Offline split-ledger integrity, portability and publication contracts."""
from copy import deepcopy
import contextlib
import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest import mock

import campaign


def sample_ledger() -> dict:
    """Retain sparse cells, false/zero, Unicode, ordering and sealed history."""
    data = {
        "schema_version": 1, "registry_version": 1,
        "dimensions": [{"id": "runtime", "label": "Runtime",
                        "type": "string", "required": True}],
        "metrics": [{"id": "facts", "label": "Facts", "kind": "score",
                     "denominator": 7},
                    {"id": "json", "label": "JSON", "kind": "boolean"}],
        "candidates": [], "attempts": [],
        "notes": {"preserve": "हिन्दी / 0 / false", "nested": [None, False, 0]}}
    for owner in ("alpha", "beta"):
        candidate = {"id": owner, "name": owner,
                     "artifact": {"state": "unknown"}, "configurations": []}
        for number in range(2):
            candidate["configurations"].append({
                "id": owner + str(number), "label": owner + str(number),
                "status": "planned", "cohort": "diagnostic",
                "benchmark_id": "fixture-v1",
                "requested": {"runtime": "pinned"},
                "effective": {"runtime": "pinned"},
                "cells": {} if number == 0 else {
                    "json": {"status": "not-applicable",
                             "reason": "Plain text contract."}}})
        data["candidates"].append(candidate)
    row = data["candidates"][0]["configurations"][0]
    for number in range(6):
        data = campaign.record_attempt(data, {
            "id": "attempt" + str(number), "run_id": "run" + str(number),
            "configuration_id": row["id"], "status": "reported",
            "cohort": row["cohort"], "benchmark_id": row["benchmark_id"],
            "requested": row["requested"], "effective": row["effective"],
            "outcome": "completed", "metrics": {
                "facts": {"value": 0, "denominator": 7, "complete": True},
                "json": {"value": False, "complete": True}},
            "evidence": [{"path": "reports/example.json",
                          "sha256": "a" * 64}]},
            select=True, reason="Keep exact zero and false.")
    return data


class SplitLedgerTests(unittest.TestCase):
    """Use fresh temporary data only; no model or private evidence access."""

    def setUp(self) -> None:
        """Create an isolated complete index for each destructive fixture."""
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.index = self.root / "ledger.json"
        self.data = sample_ledger()
        campaign.write_split_ledger(self.index, self.data, part_bytes=2048)

    def manifest(self) -> dict:
        """Read the raw index, without following its parts."""
        return campaign.read_json(self.index)

    def write_index(self, index: dict) -> None:
        """Intentionally corrupt only this test's disposable index."""
        self.index.write_bytes(campaign.storage_bytes(index))

    def rewrite_part(self, kind: str, change, assembled=None) -> None:
        """Update fixture hashes so semantic rejection is tested separately."""
        index = self.manifest()
        ref = next(p for p in index["parts"] if p["kind"] == kind)
        path = self.root / ref["path"]
        part = campaign.read_json(path)
        change(part)
        raw = campaign.storage_bytes(part)
        path.write_bytes(raw)
        ref.update(bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())
        if assembled is not None:
            index["data_sha256"] = campaign.ledger_digest(assembled)
        self.write_index(index)

    def test_exact_roundtrip_preserves_seals_sparse_cells_and_exports(self):
        """Partitioning is storage-only: every assembled value stays equal."""
        loaded = campaign.load_ledger(self.index)
        self.assertEqual(loaded, self.data)
        self.assertEqual(loaded["attempts"], self.data["attempts"])
        self.assertEqual(campaign.materialize(loaded),
                         campaign.materialize(self.data))
        for format_name in ("markdown", "csv", "json"):
            self.assertEqual(campaign.render(loaded, format_name),
                             campaign.render(self.data, format_name))
        self.assertGreater(sum(p["kind"] == "attempts"
                               for p in self.manifest()["parts"]), 1)
        for ref in self.manifest()["parts"]:
            self.assertLessEqual(ref["bytes"], 2048)

    def test_monolithic_input_and_json_export_remain_supported(self):
        """Legacy files and portable merged JSON require no storage marker."""
        legacy = self.root / "old.json"
        legacy.write_text(json.dumps(self.data), encoding="utf-8")
        self.assertEqual(campaign.load_ledger(legacy), self.data)
        exported = self.root / "merged.json"
        self.assertEqual(campaign.main([
            "--ledger", str(self.index), "render", "--format", "json",
            "--output", str(exported)]), 0)
        self.assertEqual(campaign.load_ledger(exported),
                         campaign.materialize(self.data))

    def test_optional_empty_history_and_empty_candidates_are_preserved(self):
        """Absent and explicitly empty optional sections remain distinct."""
        for explicit_history in (False, True):
            data = deepcopy(self.data)
            data.update(candidates=[], attempts=[])
            data.pop("selection_history", None)
            if explicit_history:
                data["selection_history"] = []
            path = self.root / (str(explicit_history) + ".json")
            campaign.write_split_ledger(path, data)
            self.assertEqual(campaign.load_ledger(path), data)

    def test_missing_part_fails_without_partial_data(self):
        """No caller receives an apparently complete ledger with lost rows."""
        ref = self.manifest()["parts"][-1]
        (self.root / ref["path"]).unlink()
        with self.assertRaisesRegex(campaign.LedgerError, "Missing"):
            campaign.load_ledger(self.index)

    def test_changed_part_and_assembled_hash_are_rejected(self):
        """Both file identity and the joined record set are pinned."""
        ref = self.manifest()["parts"][0]
        path = self.root / ref["path"]
        original = path.read_bytes()
        path.write_bytes(original.replace(b'"schema_version":1',
                                          b'"schema_version":2'))
        with self.assertRaisesRegex(campaign.LedgerError, "SHA256"):
            campaign.load_ledger(self.index)
        path.write_bytes(original)
        index = self.manifest()
        index["data_sha256"] = "0" * 64
        self.write_index(index)
        with self.assertRaisesRegex(campaign.LedgerError, "Assembled"):
            campaign.load_ledger(self.index)

    def test_unsafe_absolute_traversal_alias_and_device_paths(self):
        """Indexes cannot name parent, ADS, UNC or device files on Windows."""
        original = self.manifest()
        bad_names = ("../outside.json", "/absolute.json", "C:/data.json",
                     "\\\\host\\share\\x.json", "ledger.parts\\x.json",
                     "ledger.parts//x.json", "ledger.parts/./x.json",
                     "ledger.parts/x.json:stream", "ledger.parts /x.json",
                     "ledger.parts/CON.json", "ledger.parts/NUL.json")
        for name in bad_names:
            with self.subTest(name=name):
                index = deepcopy(original)
                index["parts"][0]["path"] = name
                self.write_index(index)
                with self.assertRaises(campaign.LedgerError):
                    campaign.load_ledger(self.index)

    def test_case_collision_and_duplicate_part_paths(self):
        """Case-folded duplicate references are ambiguous across platforms."""
        original = self.manifest()
        for upper in (False, True):
            index = deepcopy(original)
            duplicate = deepcopy(index["parts"][0])
            if upper:
                duplicate["path"] = duplicate["path"].upper().replace(
                    ".JSON", ".json")
            index["parts"].insert(1, duplicate)
            self.write_index(index)
            with self.assertRaisesRegex(campaign.LedgerError, "colliding"):
                campaign.load_ledger(self.index)

    def test_symlink_or_junction_path_is_rejected(self):
        """Redirect rejection does not rely on Windows symlink privileges."""
        with mock.patch.object(Path, "is_symlink", return_value=True):
            with self.assertRaisesRegex(campaign.LedgerError, "symlinks"):
                campaign.load_ledger(self.index)
        if hasattr(Path, "is_junction"):
            with mock.patch.object(Path, "is_junction", return_value=True):
                with self.assertRaisesRegex(campaign.LedgerError, "junctions"):
                    campaign.load_ledger(self.index)

    def test_duplicate_candidate_configuration_and_attempt_ids(self):
        """Correctly hashed malicious parts still cannot duplicate identities."""
        for kind in ("candidates", "configurations", "attempts"):
            with self.subTest(kind=kind):
                path = self.root / (kind + ".json")
                campaign.write_split_ledger(path, self.data)
                old_index = self.index
                self.index = path
                changed = deepcopy(self.data)
                if kind == "candidates":
                    changed["candidates"].append(
                        deepcopy(changed["candidates"][0]))
                elif kind == "configurations":
                    configs = changed["candidates"][0]["configurations"]
                    configs.append(deepcopy(configs[0]))
                else:
                    changed["attempts"].append(
                        deepcopy(changed["attempts"][0]))
                self.rewrite_part(kind, lambda part: part["records"].append(
                    deepcopy(part["records"][0])), changed)
                with self.assertRaisesRegex(campaign.LedgerError,
                                            "Duplicate|duplicate"):
                    campaign.load_ledger(path)
                self.index = old_index

    def test_orphan_configuration_is_rejected(self):
        """Joining must never silently drop an unknown owner or its rows."""
        self.rewrite_part("configurations", lambda p: p["records"][0].update(
            candidate_id="missing"))
        with self.assertRaisesRegex(campaign.LedgerError, "unknown candidate"):
            campaign.load_ledger(self.index)

    def test_snapshot_seal_failure_survives_valid_storage_hashes(self):
        """Part integrity cannot authorize rewriting an immutable attempt."""
        changed = deepcopy(self.data)
        changed["attempts"][0]["outcome"] = "partial"
        self.rewrite_part("attempts", lambda p: p["records"][0].update(
            outcome="partial"), changed)
        with self.assertRaisesRegex(campaign.LedgerError, "changed after"):
            campaign.load_ledger(self.index)

    def test_index_version_order_and_unknown_fields_fail(self):
        """No lenient fallback accepts an unsupported index schema."""
        original = self.manifest()
        for edit in (lambda i: i.update(storage_version=2),
                     lambda i: i.update(unknown=True),
                     lambda i: i["parts"].reverse()):
            index = deepcopy(original)
            edit(index)
            self.write_index(index)
            with self.assertRaises(campaign.LedgerError):
                campaign.load_ledger(self.index)

    def test_fresh_output_refuses_index_or_parts_collision(self):
        """Writing never replaces a published index or an existing directory."""
        before = self.index.read_bytes()
        with self.assertRaisesRegex(campaign.LedgerError, "overwrite"):
            campaign.write_split_ledger(self.index, self.data)
        self.assertEqual(self.index.read_bytes(), before)
        other = self.root / "occupied.json"
        (self.root / "occupied.parts").mkdir()
        with self.assertRaisesRegex(campaign.LedgerError, "reuse"):
            campaign.write_split_ledger(other, self.data)
        self.assertFalse(other.exists())

    def test_index_is_not_published_after_part_write_failure(self):
        """A partial new parts directory never becomes a referenced dataset."""
        target = self.root / "failure.json"
        original_open = Path.open

        def fail_attempt_part(path, *args, **kwargs):
            if path.name.startswith("attempts-") and args == ("xb",):
                raise OSError("Injected write failure")
            return original_open(path, *args, **kwargs)

        with mock.patch.object(Path, "open", fail_attempt_part):
            with self.assertRaisesRegex(OSError, "Injected"):
                campaign.write_split_ledger(target, self.data)
        self.assertFalse(target.exists())
        self.assertEqual(campaign.load_ledger(self.index), self.data)

    def test_oversized_record_fails_before_publishing_anything(self):
        """Records are never truncated or stripped merely to fit a part."""
        data = deepcopy(self.data)
        data["candidates"][0]["configurations"][1]["notes"] = "x" * 4000
        target = self.root / "oversized.json"
        with self.assertRaisesRegex(campaign.LedgerError, "record exceeds"):
            campaign.write_split_ledger(target, data, part_bytes=2048)
        self.assertFalse(target.exists())
        self.assertFalse((self.root / "oversized.parts").exists())

    def test_cli_split_and_split_mutation_preserve_source(self):
        """Both conversion and mutation produce separate reviewable indexes."""
        before = self.index.read_bytes()
        output = self.root / "next version.json"
        self.assertEqual(campaign.main([
            "--ledger", str(self.index), "split", "--output", str(output),
            "--part-bytes", "2048"]), 0)
        self.assertEqual(campaign.load_ledger(output), self.data)
        definition = self.root / "metric.json"
        definition.write_text(json.dumps({"id": "new", "label": "New",
                                          "kind": "boolean"}))
        added = self.root / "added.json"
        self.assertEqual(campaign.main([
            "--ledger", str(output), "add-metric", "--definition",
            str(definition), "--output", str(added), "--split-output"]), 0)
        changed = campaign.load_ledger(added)
        self.assertEqual(changed["attempts"], self.data["attempts"])
        self.assertEqual(changed["metrics"][-1]["id"], "new")
        self.assertEqual(self.index.read_bytes(), before)
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(campaign.main([
                "--ledger", str(output), "split", "--output", str(added)]), 2)


if __name__ == "__main__":
    unittest.main()
