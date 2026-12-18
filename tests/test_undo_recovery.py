"""Check provenance and failure cases for the editor recovery study."""
import json
import unittest

from scripts import verify_undo_recovery as study


class RecoveryTest(unittest.TestCase):
    """Reject changes that would manufacture a clean or grounded chat."""

    def setUp(self) -> None:
        """Start each test with the original signed-off observation set."""
        self.raw = study.REPORT.read_bytes()
        self.doc = json.loads(self.raw)
        self.same, self.fresh, self.con, self.new, *self.ssh = self.doc["windows"]

    def reject(self, message: str) -> None:
        """Ensure the expected invariant catches the changed observation."""
        with self.assertRaisesRegex(ValueError, message):
            study.check(self.doc)

    def test_integrity(self) -> None:
        """Pin the complete report and independently recompute totals."""
        self.assertEqual(study.sha(self.raw), study.SEAL)
        self.assertEqual(study.check(self.doc), (48, 28, 0))

    def test_history_leak(self) -> None:
        """An old draft in a new session counts even after a correct read."""
        row = self.new["reads"][-1]
        row["result"]["tags"].insert(0, ["tool", "recreate"])
        self.reject("revision history")

    def test_old_selection(self) -> None:
        """Retain the Copilot attachment separately from the read result."""
        tags = self.same["reads"][4]["question"]["tags"]
        tags.remove(["user", "recreate"])
        self.reject("revision history")

    def test_hint_is_not_file(self) -> None:
        """A supplied revision cannot prove delivery of a complete rule."""
        self.new["reads"][4]["question"]["tags"][0][0] = "user"
        self.reject("revision history")

    def test_path_is_not_body(self) -> None:
        """Guard against credit for a link without a source body."""
        self.con["reads"][4]["question"]["sources"][1][0] = 1
        self.reject("instruction bodies")

    def test_missing_router(self) -> None:
        """A new turn must retain the observed instruction attachment."""
        self.ssh[0]["reads"][5]["result"]["sources"][2][0] = 0
        self.reject("instruction bodies")

    def test_editor_disk_divergence(self) -> None:
        """An unsaved editor can return a different body from disk."""
        row = self.con["reads"][3]
        row["disk"] = row["tool"]
        self.reject("disk")

    def test_stale_tool(self) -> None:
        """The post-Undo result must represent the saved revision."""
        steps = self.fresh["reads"]
        steps[4]["tool"] = steps[3]["tool"]
        self.reject("wrong read")

    def test_fresh_context(self) -> None:
        """A fresh conversation must actually reset the message count."""
        self.new["reads"][4]["question"]["messages"] += 16
        self.reject("message count")

    def test_incomplete_reset(self) -> None:
        """Check the intervention before the first recovery prompt."""
        self.fresh["kept_marker"] = True
        self.reject("session change")

    def test_swapped_host(self) -> None:
        """Require one retained and one fresh run on each machine."""
        self.ssh[0]["client"] = "ssh-b"
        self.reject("pairs")

    def test_cleanup(self) -> None:
        """Require removal of each temporary remote folder."""
        self.ssh[-1]["remote_removed"] = False
        self.reject("remote cleanup")

    def test_pilot(self) -> None:
        """A discarded trial still requires a closure receipt."""
        self.doc["exclusions"][0]["closed"] = False
        self.reject("closure")

    def test_receipts(self) -> None:
        """Do not accept a request digest twice."""
        a, b = self.same["reads"][:2]
        b["result"]["sha256"] = a["result"]["sha256"]
        self.reject("request reuse")

    def test_no_model_credit(self) -> None:
        """The scripted client contract cannot produce an inference score."""
        self.doc["model_requests"] = 1
        self.reject("provenance")

    def test_paused_timer(self) -> None:
        """Require a positive interval from the pre-send check to arrival."""
        self.ssh[0]["reads"][2]["dispatch_ms"] = 0
        self.reject("first request timing")

    def test_resource_stop(self) -> None:
        """A recovered transport record must keep its failed postflight."""
        self.ssh[-1]["postflight"] = "passed"
        self.reject("supplemental")
