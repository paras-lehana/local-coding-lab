import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))

import grade_worker_pool_settlement as grader


class WorkerPoolSettlementRunnerTest(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.directory = Path(directory.name)
        self.candidate = self.directory / "original.js"
        self.candidate.write_text("async function mapLimit() {}\n", encoding="utf-8")
        self.node = self.directory / "node"
        self.node.write_bytes(b"fixture for the pinned binary")
        self.output = self.directory / "result.json"
        self.argv = [
            str(SCRIPTS / "grade_worker_pool_settlement.py"),
            "--candidate", str(self.candidate),
            "--candidate-sha256", hashlib.sha256(self.candidate.read_bytes()).hexdigest(),
            "--node", str(self.node),
            "--node-sha256", hashlib.sha256(self.node.read_bytes()).hexdigest(),
            "--output", str(self.output),
        ]

    def test_hash_mismatch_refuses_candidate(self):
        with self.assertRaisesRegex(ValueError, "Digest mismatch"):
            grader.checked_file(self.candidate, "0" * 64, 100_000)

    def test_failed_namespace_preflight_sends_no_node_process(self):
        proof = {"status": "exited", "returncode": 0, "stdout": "other\n", "stderr": ""}
        with (
            patch.object(sys, "argv", self.argv),
            patch.object(sys, "platform", "linux"),
            patch.object(grader.shutil, "which", return_value="/usr/bin/bwrap"),
            patch.object(grader, "base_command", return_value=["/usr/bin/bwrap"]),
            patch.object(grader, "namespace_probe", return_value=proof),
            patch.object(grader, "bounded") as execute,
        ):
            self.assertEqual(grader.main(), 1)
        execute.assert_not_called()
        record = json.loads(self.output.read_bytes())
        self.assertIsNone(record["run"])
        self.assertIsNone(record["verdict"])

    def test_valid_diagnostic_preserves_failure_without_marking_execution_incomplete(self):
        result = {
            "checks": [{"name": name, "passed": index != 1} for index, name in enumerate(grader.CHECKS)],
            "unhandled_rejection": False,
        }
        run = {"status": "exited", "returncode": 0, "stdout": json.dumps(result), "stderr": ""}
        self.assertEqual(grader.read_outcome(run), result)
        self.assertIsNone(grader.read_outcome(run | {"status": "timeout"}))
        result["checks"].reverse()
        self.assertIsNone(grader.read_outcome(run | {"stdout": json.dumps(result)}))

    @unittest.skipUnless(sys.platform == "win32", "Windows-specific refusal")
    def test_refuses_local_windows_execution(self):
        completed = subprocess.run([sys.executable, "-B", *self.argv], capture_output=True, timeout=8)
        self.assertEqual(completed.returncode, 2)
        self.assertIn(b"no Windows fallback", completed.stderr)
        self.assertFalse(self.output.exists())
