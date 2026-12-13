import csv
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from scripts import grade_csv_chunk_diagnostics as grader

spec = importlib.util.spec_from_file_location("csv_diagnostic_fixture_runner", grader.RUNNER)
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)


def trusted_reference(chunks):
    text = "".join(chunks)
    return [row or [""] for row in csv.reader(io.StringIO(text, newline=""), strict=True)]


class CsvChunkDiagnostics(unittest.TestCase):
    def setUp(self):
        self.cases = runner.load_cases(grader.FIXTURE)
        self.expected = grader.expected_checks(json.loads(grader.FIXTURE.read_bytes()))

    def test_fixture_agrees_with_the_oracle_on_all_partitions(self):
        self.assertEqual(hashlib.sha256(grader.FIXTURE.read_bytes()).hexdigest(), grader.FIXTURE_PIN)
        rows = runner.run_checks(trusted_reference, self.cases)
        self.assertEqual(len(rows), 32)
        self.assertTrue(all(r["passed"] for r in rows))
        self.assertTrue(all("" in c["partitions"]["internal-empty"][1:-1] for c in self.cases))
        self.assertTrue(any(
            any(a.endswith("\r") and b.startswith("\n") for a, b in zip(parts, parts[1:]))
            and any(a.endswith('"') and b.startswith('"') for a, b in zip(parts, parts[1:]))
            for parts in (case["partitions"]["targeted"] for case in self.cases)
        ))

    def test_fixture_detects_per_chunk_parsing_and_iterator_length(self):
        def parse_whole_chunks(chunks):
            return [row for chunk in chunks for row in trusted_reference((chunk,))]

        def require_length(chunks):
            len(chunks)
            return trusted_reference(chunks)

        naive = runner.run_checks(parse_whole_chunks, self.cases)
        self.assertTrue(all(r["passed"] for r in naive if r["partition"] == "single"))
        self.assertTrue(any(not r["passed"] for r in naive if r["partition"] == "targeted"))
        bad = runner.run_checks(require_length, self.cases)
        self.assertTrue(all(r["error"] == "TypeError" and not r["passed"] for r in bad))

    def test_result_requires_a_complete_ordered_isolated_run(self):
        checks = runner.run_checks(trusted_reference, self.cases)
        result = {"status": "completed", "passed": 32, "checks": checks}
        report = {"status": "exited", "returncode": 0, "stdout": json.dumps(result)}
        self.assertEqual(grader.verdict(report, self.expected)["checks_total"], 32)
        self.assertIsNone(grader.verdict(report | {"status": "timeout"}, self.expected))
        for adjusted in (result | {"passed": 31}, result | {"checks": checks[:-1]},
                         result | {"checks": list(reversed(checks))}):
            self.assertIsNone(grader.verdict(report | {"stdout": json.dumps(adjusted)}, self.expected))

    def test_namespace_probe_failure_sends_no_candidate_process(self):
        proof = {"status": "exited", "returncode": 0, "stdout": "unexpected", "stderr": ""}
        with TemporaryDirectory() as temp:
            candidate = Path(temp) / "source.py"
            candidate.write_bytes(b"def parse_csv_chunks(chunks):\n    return []\n")
            output = Path(temp) / "result.json"
            opts = [str(Path(grader.__file__)), "--candidate", str(candidate),
                    "--candidate-sha256", hashlib.sha256(candidate.read_bytes()).hexdigest(),
                    "--output", str(output)]
            with (patch.object(sys, "argv", opts),
                  patch.object(sys, "platform", "linux"),
                  patch.object(grader.shutil, "which", return_value="/usr/bin/bwrap"),
                  patch.object(grader, "base_command", return_value=["/usr/bin/bwrap"]),
                  patch.object(grader, "namespace_probe", return_value=proof),
                  patch.object(grader, "bounded") as execute):
                self.assertEqual(grader.main(), 1)
            execute.assert_not_called()
            self.assertIsNone(json.loads(output.read_bytes())["run"])

    @unittest.skipUnless(sys.platform == "win32", "Windows-specific refusal")
    def test_windows_has_no_candidate_execution_fallback(self):
        result = subprocess.run([sys.executable, str(Path(grader.__file__)),
                                 "--candidate", "unopened.py", "--candidate-sha256", "0" * 64,
                                 "--output", "unused.json"], capture_output=True, timeout=8)
        self.assertEqual(result.returncode, 2)
        self.assertIn(b"no Windows fallback", result.stderr)
