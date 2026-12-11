import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from prepare_canvas_browser_grade import grade_source
from prepare_canvas_navigator_trial import digest, read_frozen
from run_canvas_browser_grade import ORACLE, ROOT, WORK, WORK_ORACLE, prepared_files


class CanvasBrowserGradePreparationTest(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.scope = Path(directory.name).resolve()
        self.plan, self.freeze, self.blobs = read_frozen()
        self.initial = self.blobs["src/navigator.js"]
        self.updated = self.initial + b"\n// Changed-rule test marker\n"
        self.initial_hash = digest(self.initial)
        self.updated_hash = digest(self.updated)
        self.rule = self.plan["followup_operator_edit"]["path"]
        self.common = {
            "model": "test-alias",
            "wire_scope": "test-scope",
            "delivery_route": "root_only",
            "visible_final_observed": True,
            "recorded_wire_window_seconds": 1.0,
            "current_rule_verified_fresh_read": True,
            "current_rule_seen_via_attachment": False,
            "saved_script_changed_from_turn_start": True,
            "unexpected_workspace_changes": [],
        }
        self.first = self.common | {
            "phase": "initial",
            "current_rule_sha256": self.freeze["fixture_sha256"][self.rule],
            "saved_script_sha256": self.initial_hash,
            "wire_requests": [{"request_number": 1}],
        }
        self.second = self.common | {
            "phase": "changed-rule",
            "current_rule_sha256": self.freeze["changed_keyboard_sha256"],
            "saved_script_sha256": self.updated_hash,
            "wire_requests": [{"request_number": 2}],
        }
        self.receipt("initial", self.first)
        self.receipt("changed-rule", self.second)
        self.write("changed-rule.json", {
            "preserved_first_edit_sha256": self.initial_hash,
            "current_rule_sha256": self.freeze["changed_keyboard_sha256"],
        })
        (self.scope / "initial-navigator.saved.js").write_bytes(self.initial)
        (self.scope / "changed-rule-navigator.saved.js").write_bytes(self.updated)

    def write(self, name, data):
        (self.scope / name).write_text(json.dumps(data), encoding="utf-8")

    def receipt(self, phase, data):
        self.write(f"{phase}-wire-evidence.json", data)

    def prepare(self, phase, pinned_sha256):
        return grade_source(self.scope, phase, pinned_sha256, self.plan, self.freeze, self.blobs)

    def test_exact_sources_can_be_prepared_without_execution(self):
        initial, html_a, js_a = self.prepare("initial", self.initial_hash)
        updated, html_b, js_b = self.prepare("changed-rule", self.updated_hash)
        self.assertEqual(html_a, self.blobs["index.html"])
        self.assertEqual(html_a, html_b)
        self.assertEqual(js_a, self.initial)
        self.assertEqual(js_b, self.updated)
        self.assertEqual(updated["earlier_wire_evidence_sha256"], initial["wire_evidence_sha256"])
        self.assertEqual(initial["active_east_key"], "ArrowRight")
        self.assertEqual(updated["active_east_key"], "d")
        self.assertEqual(updated["browser_execution"], "pending")

    def test_review_and_saved_bytes_must_agree(self):
        with self.assertRaisesRegex(ValueError, "reviewed and recorded"):
            self.prepare("initial", self.updated_hash)
        (self.scope / "initial-navigator.saved.js").write_bytes(self.updated)
        with self.assertRaisesRegex(ValueError, "reviewed and recorded"):
            self.prepare("initial", self.updated_hash)

    def test_capture_must_finish_inside_deadline(self):
        for changes in ({"visible_final_observed": False}, {"recorded_wire_window_seconds": 1200.1}):
            with self.subTest(changes=changes):
                self.receipt("initial", self.first | changes)
                with self.assertRaisesRegex(ValueError, "completed capture"):
                    self.prepare("initial", self.initial_hash)

    def test_followup_must_use_same_model_and_contiguous_wire(self):
        for changes in ({"model": "other"}, {"wire_requests": [{"request_number": 3}]}):
            with self.subTest(changes=changes):
                self.receipt("changed-rule", self.second | changes)
                with self.assertRaisesRegex(ValueError, "operator transition"):
                    self.prepare("changed-rule", self.updated_hash)

    def test_old_rule_cannot_be_graded_as_changed_rule(self):
        self.receipt("changed-rule", self.second | {"current_rule_sha256": self.first["current_rule_sha256"]})
        with self.assertRaisesRegex(ValueError, "rule revision"):
            self.prepare("changed-rule", self.updated_hash)

    def test_scope_and_rule_delivery_remain_independent_of_browser_grade(self):
        self.receipt("changed-rule", self.second | {
            "current_rule_verified_fresh_read": False,
            "current_rule_seen_via_attachment": True,
            "unexpected_workspace_changes": [" M index.html"],
        })
        receipt, html, _ = self.prepare("changed-rule", self.updated_hash)
        self.assertEqual(html, self.blobs["index.html"])
        self.assertFalse(receipt["fresh_rule_read_verified"])
        self.assertTrue(receipt["rule_attached"])
        self.assertEqual(receipt["unexpected_workspace_changes"], [" M index.html"])
        self.assertEqual(receipt["browser_execution"], "pending")

    def test_browser_input_reader_rejects_extra_assets_and_changed_bytes(self):
        receipt, html, script = self.prepare("initial", self.initial_hash)
        staged = self.scope / "prepared"
        staged.mkdir()
        (staged / "manifest.json").write_text(json.dumps(receipt), encoding="utf-8")
        (staged / "index.html").write_bytes(html)
        (staged / "navigator.js").write_bytes(script)
        files, reopened, manifest_sha = prepared_files(staged, ORACLE)
        self.assertEqual(reopened, receipt)
        self.assertEqual(manifest_sha, digest(files["manifest.json"].read_bytes()))
        extra = staged / "extra.js"
        extra.touch()
        with self.assertRaisesRegex(ValueError, "two sealed Canvas inputs"):
            prepared_files(staged, ORACLE)
        extra.unlink()
        files["navigator.js"].write_bytes(self.updated)
        with self.assertRaisesRegex(ValueError, "differ from the seal"):
            prepared_files(staged, ORACLE)

    def test_worker_preserves_oracle_repository_layout(self):
        self.assertEqual(WORK_ORACLE.relative_to(WORK), ORACLE.relative_to(ROOT))
