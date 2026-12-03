"""Offline sequencing contracts; no native process or allocation is started.

Asynchronous-cleanup regressions are prepared but unrun. These doubles cannot prove
the Win32 ABI, job-limit enforcement, handle inheritance or native cleanup.
"""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest

SOURCE = (Path(__file__).resolve().parents[1] / "experiments" /
          "cpu-memory" / "windows_job.py")
SPEC = importlib.util.spec_from_file_location("lab_windows_job_stage", SOURCE)
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


class Clock:
    """Advance only when the fake native wait does work."""

    def __init__(self):
        self.value = 0.0

    def __call__(self):
        return self.value


class FakeWin32:
    """Record handle-level ownership and simulated failure transitions."""

    def __init__(self, clock, *, complete_after=2, bad_query=0,
                 bad_identity=False, resume_count=1, fail_terminate=False,
                 exit_code=0, terminate_signal_after=0,
                 fail_process_terminate=False, fail_cleanup_query=False,
                 natural_signal_after=0):
        self.clock = clock
        self.complete_after = complete_after
        self.bad_query = bad_query
        self.bad_identity = bad_identity
        self.resume_count = resume_count
        self.fail_terminate = fail_terminate
        self.fail_process_terminate = fail_process_terminate
        self.fail_cleanup_query = fail_cleanup_query
        self.terminate_signal_after = terminate_signal_after
        self.natural_signal_after = natural_signal_after
        self.terminating = self.job_empty = False
        self.shutdown_waits = 0
        self.result = exit_code
        self.warnings = []
        self.calls = []
        self.queries = self.waits = 0
        self.started = self.resumed = self.done = False

    def create_job(self, limits):
        self.calls.append(("create-job", "owned-job"))
        self.limits = limits
        return "owned-job"

    def query_limits(self, job):
        self.calls.append(("query", job))
        self.queries += 1
        if self.fail_cleanup_query and self.queries == 3:
            raise OSError(5, "Fake cleanup query failure")
        result = self.limits.expected() | {
            "peak_process_bytes": 1234, "peak_job_bytes": 1234}
        if self.bad_query == self.queries:
            result["flags"] |= 0x800  # Unexpected breakaway must fail.
        return result

    def start_suspended(self, command, cwd, environment, log, job):
        self.calls.append(("create-suspended", job))
        self.command = command
        self.started = True
        log.write_text("fake child log; no native process\n", encoding="utf-8")
        return SimpleNamespace(process="owned-process", thread="owned-thread",
                               pid=777, tid=778)

    def identity(self, process, job):
        self.calls.append(("identity", process.process, job))
        if self.bad_identity:
            raise RuntimeError("Fake identity mismatch")
        return {"pid": 777, "tid": 778, "creation_filetime_100ns": 123,
                "image_path": self.command[0], "in_owned_job": True}

    def active(self, job):
        return int(self.started and not self.done and not self.job_empty)

    def resume(self, process):
        self.calls.append(("resume", process.thread))
        self.resumed = self.resume_count == 1
        return self.resume_count

    def wait(self, process, milliseconds):
        if self.done:
            return True
        self.clock.value += milliseconds / 1000
        if self.terminating:
            if milliseconds:
                self.shutdown_waits += 1
                self.done = self.shutdown_waits >= self.terminate_signal_after
            return self.done
        if self.resumed and milliseconds:
            self.waits += 1
            if self.waits >= self.complete_after:
                if self.natural_signal_after:
                    self.terminating = self.job_empty = True
                    self.terminate_signal_after = self.natural_signal_after
                else:
                    self.done = True
        return self.done

    def exit_code(self, process):
        return self.result

    def terminate_job(self, job):
        self.calls.append(("terminate-job", job))
        if self.fail_terminate:
            raise OSError(5, "Fake owned job termination failure")
        self.terminating = self.job_empty = True
        self.done = self.terminate_signal_after == 0
        self.result = MODULE.TERMINATED_BY_OWNER

    def terminate_process(self, process):
        self.calls.append(("terminate-process", process.process))
        if self.fail_process_terminate:
            raise OSError(5, "Fake owned process termination failure")
        self.done = True
        self.result = MODULE.TERMINATED_BY_OWNER

    def close(self, handle):
        self.calls.append(("close", handle))
        return True


class WindowsJobStageContracts(unittest.TestCase):
    """Exercise failure semantics without using kernel32 or model artifacts."""

    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.executable = self.root / "fake native.exe"
        self.executable.write_bytes(b"offline placeholder; never executed")
        self.output = self.root / "fresh"
        self.limits = MODULE.Limits(64 * 1024**2, 80 * 1024**2)

    def run_fake(self, *, timeout=5, monitor=None, **options):
        clock = Clock()
        api = FakeWin32(clock, **options)
        result = MODULE._run(
            api, [str(self.executable), "private prompt"], self.root,
            self.output, self.limits, timeout, {"PRIVATE_TEST_VALUE": "secret"},
            monitor, clock)
        saved = json.loads((self.output / "receipt.json").read_text())
        self.assertEqual(result, saved)
        return result, api

    def test_limits_and_identity_precede_resume_and_handles_close(self):
        """The child cannot proceed before both queried-limit checkpoints."""
        result, api = self.run_fake()
        names = [call[0] for call in api.calls]
        self.assertEqual(names[:6], ["create-job", "query",
                         "create-suspended", "identity", "query", "resume"])
        self.assertEqual(result["status"], "exited")
        self.assertEqual(result["exit_code"], 0)
        self.assertTrue(result["owned_job_empty"])
        self.assertTrue(result["owned_process_exited"])
        self.assertEqual(api.calls[-3:], [("close", "owned-job"),
                         ("close", "owned-thread"),
                         ("close", "owned-process")])

    def test_query_failure_before_create_never_starts_process(self):
        """A changed breakaway flag fails before there is a native child."""
        result, api = self.run_fake(bad_query=1)
        self.assertEqual(result["status"], "failed")
        self.assertFalse(api.started)
        self.assertFalse(result["resumed"])

    def test_query_failure_after_create_stops_suspended_owned_job(self):
        """A later mismatch cannot proceed by relying on an earlier query."""
        result, api = self.run_fake(bad_query=2)
        self.assertFalse(api.resumed)
        self.assertEqual(result["status"], "failed")
        self.assertIn(("terminate-job", "owned-job"), api.calls)
        self.assertTrue(result["owned_process_exited"])

    def test_identity_failure_preserves_receipt_and_stops_only_owned_job(self):
        """Failed start identity never falls back to a PID-name kill."""
        result, api = self.run_fake(bad_identity=True)
        self.assertEqual(result["status"], "failed")
        self.assertFalse(api.resumed)
        self.assertIn(("terminate-job", "owned-job"), api.calls)

    def test_setup_monitor_stop_prevents_resume(self):
        """A caller resource stop before resume remains an unrun stage."""
        result, api = self.run_fake(monitor=lambda identity: "headroom-low")
        self.assertEqual(result["status"], "observer-stop")
        self.assertFalse(api.resumed)
        self.assertEqual(result["stop_reason"], "headroom-low")

    def test_finite_deadline_stops_and_retains_owned_exit(self):
        """Deadline is independent of silent output or eventual child result."""
        result, api = self.run_fake(timeout=0.4, complete_after=100)
        self.assertEqual(result["status"], "deadline")
        self.assertIn(("terminate-job", "owned-job"), api.calls)
        self.assertEqual(result["exit_code"], MODULE.TERMINATED_BY_OWNER)
        self.assertTrue(result["owned_job_empty"])

    def test_unexpected_suspend_count_never_becomes_success(self):
        """Resume return values other than exactly one fail closed."""
        result, api = self.run_fake(resume_count=2)
        self.assertEqual(result["status"], "failed")
        self.assertTrue(result["resume_requested"])
        self.assertFalse(result["resumed"])
        self.assertIn(("terminate-job", "owned-job"), api.calls)

    def test_termination_error_uses_original_handle_and_stays_visible(self):
        """Successful fallback cleanup does not erase a failed job operation."""
        result, api = self.run_fake(monitor=lambda identity: "stop",
                                    fail_terminate=True)
        self.assertEqual(result["status"], "cleanup-required")
        self.assertIn(("terminate-process", "owned-process"), api.calls)
        self.assertTrue(result["owned_process_exited"])
        self.assertTrue(result["cleanup_errors"])
        self.assertEqual(result["cleanup_errors"][0], {
            "operation": "TerminateOwnedJob", "type": "OSError",
            "winerror": None, "errno": 5})

    def test_empty_job_waits_for_asynchronous_process_signal(self):
        """Job-empty can precede exit; do not race it with a second terminate."""
        result, api = self.run_fake(timeout=0.4, complete_after=100,
                                    terminate_signal_after=3)
        self.assertEqual(result["status"], "deadline")
        self.assertTrue(result["owned_job_empty"])
        self.assertTrue(result["owned_process_exited"])
        self.assertEqual(result["cleanup_errors"], [])
        self.assertEqual(api.shutdown_waits, 3)
        self.assertGreaterEqual(result["wall_seconds_including_cleanup"], 0.7)
        self.assertNotIn(("terminate-process", "owned-process"), api.calls)

    def test_naturally_empty_job_also_waits_without_termination(self):
        """A natural exit in progress needs no extra termination request."""
        result, api = self.run_fake(timeout=0.4, complete_after=2,
                                    natural_signal_after=3)
        self.assertEqual(result["status"], "deadline")
        self.assertEqual(result["exit_code"], 0)
        self.assertTrue(result["owned_job_empty"])
        self.assertTrue(result["owned_process_exited"])
        self.assertEqual(result["cleanup_errors"], [])
        self.assertEqual(api.shutdown_waits, 3)
        self.assertNotIn(("terminate-job", "owned-job"), api.calls)
        self.assertNotIn(("terminate-process", "owned-process"), api.calls)

    def test_process_signal_timeout_keeps_cleanup_unconfirmed(self):
        """An empty job cannot turn an unsignaled handle into successful cleanup."""
        result, api = self.run_fake(timeout=0.4, complete_after=10000,
                                    terminate_signal_after=10000)
        self.assertEqual(result["status"], "cleanup-required")
        self.assertEqual(result["prior_status"], "deadline")
        self.assertTrue(result["owned_job_empty"])
        self.assertFalse(result["owned_process_exited"])
        self.assertEqual(result["cleanup_errors"][0]["operation"],
                         "WaitForOwnedJobAndProcess")
        self.assertNotIn(("terminate-process", "owned-process"), api.calls)

    def test_both_termination_failures_remain_explicit(self):
        """Fallback failure retains each API operation and its numeric error."""
        result, _ = self.run_fake(monitor=lambda identity: "stop",
                                  fail_terminate=True,
                                  fail_process_terminate=True)
        self.assertEqual(result["status"], "cleanup-required")
        errors = result["cleanup_errors"]
        self.assertEqual([item["operation"] for item in errors[:2]],
                         ["TerminateOwnedJob", "FallbackTerminateOwnedProcess"])
        self.assertTrue(all(item["errno"] == 5 for item in errors[:2]))
        self.assertFalse(result["owned_process_exited"])

    def test_cleanup_query_failure_does_not_skip_owned_termination(self):
        """Telemetry failure cannot bypass cleanup or disappear afterward."""
        result, api = self.run_fake(monitor=lambda identity: "stop",
                                    fail_cleanup_query=True)
        self.assertEqual(result["status"], "cleanup-required")
        self.assertTrue(result["owned_job_empty"])
        self.assertTrue(result["owned_process_exited"])
        self.assertIn(("terminate-job", "owned-job"), api.calls)
        self.assertEqual(result["cleanup_errors"][0]["operation"],
                         "QueryJobLimitsAtCleanup")

    def test_nonzero_exit_is_recorded_without_an_oom_or_quality_claim(self):
        """Completion and error classification remain the caller's decision."""
        result, _ = self.run_fake(exit_code=42)
        self.assertEqual(result["status"], "exited")
        self.assertEqual(result["exit_code"], 42)
        self.assertEqual(result["memory_limit_hit"],
                         "not-inferred-without-limit-notification")

    def test_receipt_does_not_publish_prompt_or_environment_values(self):
        """Hashes bind sensitive inputs while raw values remain out of JSON."""
        self.run_fake()
        receipt = (self.output / "receipt.json").read_text()
        self.assertNotIn("private prompt", receipt)
        self.assertNotIn("secret", receipt)
        self.assertNotIn("PRIVATE_TEST_VALUE", receipt)

    def test_request_validation_rejects_ambiguous_or_unbounded_inputs(self):
        """No native API is needed to reject unsafe setup contracts."""
        base = dict(argv=[str(self.executable), "hi"], cwd=self.root,
                    output=self.output, limits=self.limits,
                    timeout_seconds=1, environment={"Path": "explicit"})
        MODULE.validate_request(**base)
        for change in ({"timeout_seconds": True}, {"timeout_seconds": 0},
                       {"timeout_seconds": float("inf")},
                       {"timeout_seconds": 601}, {"argv": "not-a-vector"},
                       {"argv": ["relative.exe"]},
                       {"argv": [str(self.executable), "bad\0argument"]},
                       {"environment": {"PATH": "a", "Path": "b"}}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                MODULE.validate_request(**(base | change))
        self.output.mkdir()
        with self.assertRaises(ValueError):
            MODULE.validate_request(**base)

    def test_invalid_and_boolean_memory_limits_are_rejected(self):
        """A too-small job limit or integer wrapping cannot be accepted."""
        for process, job in ((True, 100), (0, 100), (101, 100),
                             (100, False), (1, 9 * 1024**3)):
            with self.subTest(process=process, job=job):
                with self.assertRaises(ValueError):
                    MODULE.Limits(process, job).validate()


if __name__ == "__main__":
    unittest.main()
