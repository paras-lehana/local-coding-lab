"""Owned controller failure paths without an engine, network or model files."""
from __future__ import annotations

import argparse
from datetime import datetime, timedelta, timezone
import errno
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import Mock, patch
import urllib.error
import urllib.request

from scripts import run_indic_candidate as controller


class IndicControllerTests(unittest.TestCase):
    """Protect ownership, fresh recovery context and bounded collection."""

    def authorization(self) -> dict:
        """Create an explicit recent operator-authored recovery fixture."""
        return {"schema_version": 1, "status": "authorized",
                "owner_authorization": "Owner resumed; prior events reviewed",
                "authored_utc": "2026-12-02T12:01:00+00:00",
                "reviewed_baseline_since": "2026-12-02T12:00:00+00:00",
                "profiles": ["fixture-profile"]}

    def now(self) -> datetime:
        """Freeze time without using the actual host recovery date."""
        return datetime(2026, 12, 2, 12, 2, tzinfo=timezone.utc)

    def test_guard_uses_base_interpreter_not_windows_venv_redirector(self):
        """Choose the actual interpreter while preserving strict PID checks."""
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory) / "base.exe"
            base.touch()
            with patch.object(controller.sys, "_base_executable", str(base)), \
                    patch.object(controller.sys, "executable", "venv.exe"):
                self.assertEqual(controller.guard_python(), base.resolve())

    @unittest.skipUnless(controller.sys.platform == "win32", "Windows PID")
    def test_actual_direct_python_reports_its_popen_pid(self) -> None:
        """A harmless stdlib child proves the Windows redirector is bypassed."""
        child = subprocess.Popen(
            [str(controller.guard_python()), "-I", "-c",
             "import os; print(os.getpid(), flush=True)"],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
            creationflags=controller.WINDOWLESS)
        try:
            stdout, stderr = child.communicate(timeout=10)
        finally:
            if child.poll() is None:
                child.kill()
                child.wait(timeout=5)
        self.assertEqual(child.returncode, 0, stderr)
        self.assertEqual(int(stdout.strip()), child.pid)

    def test_authorization_binds_profile_and_recent_reviewed_baseline(self):
        """An old queue stamp cannot authorize a new attempt implicitly."""
        good = self.authorization()
        self.assertEqual(controller.validate_authorization(
            good, "fixture-profile", self.now()),
            "2026-12-02T12:00:00+00:00")
        for change in (
                {"schema_version": True}, {"status": "planned"},
                {"profiles": ["other-profile"]},
                {"owner_authorization": ""},
                {"authored_utc": "2026-12-02T12:03:00+00:00"},
                {"reviewed_baseline_since": "2026-11-10T12:00:00Z"},
                {"reviewed_baseline_since": "2026-12-02T12:00:00"},
                {"reviewed_baseline_since": "2026-12-02T12:01:30Z"}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                controller.validate_authorization(
                    good | change, "fixture-profile", self.now())

    def test_invalid_authorization_never_launches_process(self) -> None:
        """Reject before creating an output directory or starting the guard."""
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            args = argparse.Namespace(
                profile="fixture-profile", runtime=root, model_path=root,
                output=root / "new", authorization=root / "auth.json",
                deadline=600, max_tokens=1024, greeting_max_tokens=64,
                greeting_only=False)
            with patch.object(controller.sys, "platform", "win32"), \
                    patch.object(controller.lab, "read_json", side_effect=[
                        {"args": ["--ctx-size", "4096"]}, {}]), \
                    patch.object(controller, "physical_path",
                                 side_effect=lambda path, **kwargs: path), \
                    patch.object(controller.subprocess, "Popen") as launch:
                with self.assertRaises(ValueError):
                    controller.execute(args)
                launch.assert_not_called()
                self.assertFalse(args.output.exists())

    def test_pinned_authorization_rejects_changed_profile_bytes(self):
        """A still-current name/date cannot authorize different settings."""
        pin = "a" * 64
        document = self.authorization() | {
            "profile_sha256": {"fixture-profile": pin}}
        with patch.object(controller.lab, "digest", return_value=pin):
            self.assertEqual(controller.validate_authorization(
                document, "fixture-profile", self.now()),
                "2026-12-02T12:00:00+00:00")
        with patch.object(controller.lab, "digest", return_value="b" * 64):
            with self.assertRaisesRegex(ValueError, "profile bytes changed"):
                controller.validate_authorization(
                    document, "fixture-profile", self.now())

    def test_malformed_profile_pins_never_read_a_profile(self):
        """Incomplete pins or non-hashes fail before native preparation."""
        for pins in (None, {}, {"other-profile": "a" * 64},
                     {"fixture-profile": True},
                     {"fixture-profile": "A" * 64}):
            with self.subTest(pins=pins), \
                    patch.object(controller.lab, "digest") as digest:
                with self.assertRaises(ValueError):
                    controller.validate_authorization(
                        self.authorization() | {"profile_sha256": pins},
                        "fixture-profile", self.now())
                digest.assert_not_called()

    def test_physical_path_rejects_escape_and_existing_output_is_fresh(self):
        """Output ownership requires containment and an unused directory."""
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory) / "allowed"
            base.mkdir()
            self.assertEqual(controller.physical_path(
                base / "future", must_exist=False, base=base), base / "future")
            with self.assertRaises(ValueError):
                controller.physical_path(base.parent, base=base)
            with self.assertRaises(FileExistsError):
                base.mkdir(exist_ok=False)

    def test_inventory_rejects_existing_engine_without_unloading(self) -> None:
        """No network call or process termination when a peer owns inference."""
        with tempfile.TemporaryDirectory() as directory, \
                patch.object(controller, "engine_inventory", return_value={
                    "engines": [{"pid": 42}], "ollama_process_count": 0}), \
                patch.object(controller.trial, "request_json") as request, \
                patch.object(controller.subprocess, "Popen") as launch:
            with self.assertRaises(ValueError):
                controller.ensure_no_engines(Path(directory))
            request.assert_not_called()
            launch.assert_not_called()

    @unittest.skipUnless(controller.sys.platform == "win32", "Windows PowerShell inventory")
    def test_inventory_distinguishes_engine_entrypoints_from_waiting_runs(self) -> None:
        """A benchmark directory name cannot make a Python observer an engine."""
        commands = {
            1: r'"C:\Program Files\Python\python.exe" -B E:\llm\runs\strata-telemetry\build_when_idle.py run',
            2: r'python -B E:\llm\runs\after-strata\advance_editor.py observe',
            3: r'python -B "E:\llm\Strata Engine\terminal\serve\server.py" --port 8080',
            4: r'python -m vllm.entrypoints.openai.api_server --port 8000',
            5: r'python -m sglang.launch_server --port 30000',
            6: r'python E:\llm\Strata\terminal\strata.py serve',
            7: r'python E:\scripts\evaluate.py --report E:\llm\strata-results.json',
            8: r'python -X utf8 -m text_generation_server.cli',
        }
        rows = [{"ProcessId": pid, "Name": "python.exe", "CommandLine": command}
                for pid, command in commands.items()]
        rows += [{"ProcessId": 9, "Name": "llama-server.exe", "CommandLine": "llama-server.exe"},
                 {"ProcessId": 10, "Name": "ollama.exe", "CommandLine": "ollama.exe serve"},
                 {"ProcessId": 11, "Name": "ollama.exe", "CommandLine": "ollama.exe runner"}]
        real_query = controller.powershell_json

        def fixture_query(script):
            fixture = json.dumps(rows).replace("'", "''")
            data = f"$rows=@(ConvertFrom-Json -InputObject '{fixture}' | ForEach-Object {{ " \
                   "$_ | Add-Member -NotePropertyName CreationDate -NotePropertyValue ([datetime]'2026-12-17'); $_ })"
            return real_query(script.replace("$rows=@(Get-CimInstance Win32_Process)", data))

        with patch.object(controller, "powershell_json", side_effect=fixture_query):
            result = controller.engine_inventory()
        self.assertEqual({row["pid"] for row in result["engines"]}, {3, 4, 5, 6, 8, 9, 11})
        self.assertEqual(result["ollama_process_count"], 2)

    def test_clean_admission_queries_wmi_once(self) -> None:
        """Keep the process, Ollama and port checks on the normal entry path."""
        inventory = {"engines": [], "ollama_process_count": 1}
        with tempfile.TemporaryDirectory() as directory, \
                patch.object(controller.subprocess, "run") as run, \
                patch.object(controller.trial, "request_json",
                             return_value={"models": []}) as request, \
                patch.object(controller.socket, "socket") as socket_type:
            run.return_value = subprocess.CompletedProcess(
                [], 0, stdout=json.dumps(inventory).encode("utf-8"),
                stderr=b"")
            self.assertEqual(controller.ensure_no_engines(Path(directory)),
                             inventory)
            run.assert_called_once()
            request.assert_called_once_with(
                "http://127.0.0.1:11434", "/api/ps", timeout=5)
            probe = socket_type.return_value.__enter__.return_value
            probe.bind.assert_called_once_with(("127.0.0.1", controller.PORT))

    def test_wmi_failure_prevents_admission(self) -> None:
        """Unavailable native inventory cannot fall through to the port check."""
        with tempfile.TemporaryDirectory() as directory, \
                patch.object(controller.subprocess, "run") as run, \
                patch.object(controller.trial, "request_json") as request:
            run.return_value = subprocess.CompletedProcess(
                [], 1, stdout=b"", stderr=b"fixture inventory unavailable")
            with self.assertRaisesRegex(RuntimeError, "inventory exited"):
                controller.ensure_no_engines(Path(directory))
            run.assert_called_once()
            request.assert_not_called()

    def test_ollama_absent_differs_from_inventory_unknown(self) -> None:
        """A running daemon with unreadable inventory must fail closed."""
        refused = urllib.error.URLError(
            OSError(errno.ECONNREFUSED, "fixture refused"))
        with tempfile.TemporaryDirectory() as directory, \
                patch.object(controller, "engine_inventory", return_value={
                    "engines": [], "ollama_process_count": 1}), \
                patch.object(controller.trial, "request_json",
                             side_effect=refused):
            with self.assertRaises(ValueError):
                controller.ensure_no_engines(Path(directory))

    def test_ollama_loaded_model_rejected(self) -> None:
        """An empty supported-native process list is insufficient admission."""
        with tempfile.TemporaryDirectory() as directory, \
                patch.object(controller, "engine_inventory", return_value={
                    "engines": [], "ollama_process_count": 1}), \
                patch.object(controller.trial, "request_json", return_value={
                    "models": [{"name": "loaded-fixture"}]}):
            with self.assertRaises(ValueError):
                controller.ensure_no_engines(Path(directory))

    def test_launcher_loss_stops_only_owned_collector(self) -> None:
        """A dead guard cannot leave the collector advancing through cases."""
        child, launcher = Mock(pid=123), Mock(pid=456)
        launcher.poll.return_value = 1
        with tempfile.TemporaryDirectory() as directory, \
                patch.object(controller, "stop_owned_worker") as stop:
            with self.assertRaises(RuntimeError):
                controller.watch_worker(child, launcher,
                                        Path(directory) / "stop.request", 600)
            stop.assert_called_once_with(child)
            launcher.kill.assert_not_called()
            launcher.terminate.assert_not_called()

    def test_collector_deadline_stops_owned_tree(self) -> None:
        """No unchanged-input retry occurs after the finite wall budget."""
        child, launcher = Mock(pid=123), Mock(pid=456)
        launcher.poll.return_value = None
        child.poll.return_value = None
        with tempfile.TemporaryDirectory() as directory, \
                patch.object(controller.time, "monotonic",
                             side_effect=[0, 601]), \
                patch.object(controller, "stop_owned_worker") as stop:
            with self.assertRaises(TimeoutError):
                controller.watch_worker(child, launcher,
                                        Path(directory) / "stop.request", 600)
            stop.assert_called_once_with(child)

    def test_stop_request_prevents_next_child(self) -> None:
        """A stop requested between cases must prevent a new worker spawn."""
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            stop = root / "stop.request"
            stop.touch()
            launcher = Mock()
            launcher.poll.return_value = None
            with patch.object(controller.subprocess, "Popen") as launch:
                with self.assertRaises(RuntimeError):
                    controller.collect_child(
                        ["never-run"], root / "worker.log", launcher, stop, 600)
                launch.assert_not_called()

    def test_taskkill_targets_only_owned_live_pid_tree(self) -> None:
        """No global image-name kill or unrelated launcher termination."""
        child = Mock(pid=123)
        child.poll.return_value = None
        with patch.object(controller.sys, "platform", "win32"), \
                patch.object(controller.subprocess, "run") as run:
            controller.stop_owned_worker(child)
            self.assertEqual(run.call_args.args[0],
                             ["taskkill.exe", "/PID", "123", "/T", "/F"])
            child.wait.assert_called_once_with(timeout=10)

    def make_owned_receipts(self, root: Path, launcher_pid: int = 456) -> None:
        """Create synthetic process/stop receipts, never a running process."""
        run = root / "server/runs/fixture"
        run.mkdir(parents=True)
        controller.save_json(run / "process.json", {
            "pid": 123, "launcher_pid": launcher_pid,
            "stop_file": str(root / "stop.request")})
        controller.save_json(run / "stop.json", {"status": "requested_stop"})

    def test_normal_stop_uses_only_owned_stop_file(self) -> None:
        """The guard performs native teardown and confirms normal completion."""
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_owned_receipts(root)
            launcher = Mock(pid=456, returncode=0)
            launcher.poll.return_value = None
            result = controller.stop_server(root, launcher)
            self.assertTrue((root / "stop.request").is_file())
            self.assertEqual(result["native_pid"], 123)
            launcher.wait.assert_called_once_with(timeout=45)
            launcher.kill.assert_not_called()
            launcher.terminate.assert_not_called()

    def test_foreign_or_abnormal_stop_cannot_pass(self) -> None:
        """A receipt from another launcher cannot certify this run stopped."""
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_owned_receipts(root, launcher_pid=999)
            launcher = Mock(pid=456, returncode=0)
            launcher.poll.return_value = 0
            with self.assertRaises(ValueError):
                controller.stop_server(root, launcher)
            self.assertFalse((root / "stop.request").exists())

    def test_listener_ownership_is_checked(self) -> None:
        """A successful health response from the wrong server is insufficient."""
        row = {"LocalAddress": "127.0.0.1", "LocalPort": 8081,
               "RemoteAddress": "0.0.0.0", "RemotePort": 0,
               "State": 1, "OwningProcess": 999}
        with patch.object(controller, "powershell_json", return_value=[row]):
            with self.assertRaises(ValueError):
                controller.assert_owned_listener({"pid": 123})

    def test_listener_does_not_depend_on_state_enum(self) -> None:
        """A mislabelled bound socket passes only with the exact owned PID."""
        row = {"LocalAddress": "::", "LocalPort": 8081,
               "RemoteAddress": "::", "RemotePort": 0,
               "State": 1, "OwningProcess": 123}
        with patch.object(controller, "powershell_json",
                          return_value=[row]) as query:
            result = controller.assert_owned_listener({"pid": 123})
            self.assertEqual(result["bound_endpoints"], [row])
            self.assertNotIn("-State", query.call_args.args[0])
        for invalid in ({"RemotePort": 53678}, {"LocalAddress": "10.1.2.3"},
                        {"RemoteAddress": "10.1.2.3"},
                        {"OwningProcess": True}, {"LocalPort": 8082}):
            with self.subTest(invalid=invalid), \
                    patch.object(controller, "powershell_json",
                                 return_value=[row | invalid]), \
                    self.assertRaises(ValueError):
                controller.assert_owned_listener({"pid": 123})
        with patch.object(controller, "powershell_json", return_value=[
                row, row | {"OwningProcess": 999}]), \
                self.assertRaises(ValueError):
            controller.assert_owned_listener({"pid": 123})

    def test_powershell_error_is_bounded_and_omits_encoded_command(self):
        """Inventory failure should explain stderr rather than dump base64."""
        reply = Mock(returncode=1, stderr=b"query failed " + b"x" * 1600)
        with patch.object(controller.subprocess, "run", return_value=reply):
            with self.assertRaises(RuntimeError) as caught:
                controller.powershell_json("private command text")
        self.assertLess(len(str(caught.exception)), 1600)
        self.assertNotIn("EncodedCommand", str(caught.exception))

    @unittest.skipUnless(controller.sys.platform == "win32", "Windows TCP")
    def test_actual_http_socket_matches_owned_pid_without_state(self) -> None:
        """Prove HTTP reachability and native PID on a tiny owned HTTP child."""
        source = (
            "from http.server import HTTPServer, BaseHTTPRequestHandler\n"
            "class Handler(BaseHTTPRequestHandler):\n"
            " def do_GET(self):\n"
            "  self.send_response(200); self.end_headers()\n"
            "  self.wfile.write(b'owned-http-probe')\n"
            " def log_message(self, *args): pass\n"
            "server=HTTPServer(('127.0.0.1',0),Handler)\n"
            "print(server.server_port,flush=True)\n"
            "server.handle_request()\n"
            "import time; time.sleep(15)\n")
        child = subprocess.Popen(
            [str(controller.guard_python()), "-I", "-c", source],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
            creationflags=controller.WINDOWLESS)
        try:
            port = int(child.stdout.readline().strip())
            opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
            with opener.open(f"http://127.0.0.1:{port}/", timeout=3) as reply:
                self.assertEqual(reply.read(), b"owned-http-probe")
            result = controller.assert_owned_listener({"pid": child.pid}, port)
            self.assertTrue(result["bound_endpoints"])
            with self.assertRaises(ValueError):
                controller.assert_owned_listener({"pid": child.pid + 1}, port)
        finally:
            if child.poll() is None:
                child.kill()
            child.communicate(timeout=5)

    def test_missing_cases_cannot_claim_collection_complete(self) -> None:
        """Partial manifests remain incomplete independently of exit code."""
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            controller.save_json(root / "collect.json", {
                "fixture_id": "indic-v1", "cohort": "diagnostic",
                "tasks": [], "not_run": []})
            with self.assertRaises(ValueError):
                controller.validate_collection(root)


if __name__ == "__main__":
    unittest.main()
