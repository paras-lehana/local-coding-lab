"""Exercise the sync collector over a local streamed API with no model load."""

from argparse import Namespace
from collections import deque
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Event, Thread
import unittest

from lab import digest, read_json
from scripts import collect_sync_planner_candidate as collect
from scripts import review_sync_planner_sources as review
from scripts import stage_sync_planner_fixture as fixture


def call(name: str, **arguments: object) -> dict:
    """Define one scripted action without exposing its sequence to the client."""
    return {"name": name, "arguments": json.dumps(arguments)}


@contextmanager
def loopback(actions: list[dict | str], *, break_stream: bool = False,
             context_overflow: bool = False, wrong_usage: bool = False,
             strip_tool_text: bool = False, silent_turn: int | None = None,
             signal_on_silent_turn: Event | None = None):
    """Serve matching template, tokenizer, and streamed completion controls."""
    pending = deque(actions)
    requests = []
    release = Event()

    class MockServer(BaseHTTPRequestHandler):
        """Provide only the routes used by the collector."""

        def log_message(self, *_: object) -> None:
            """Keep the test output focused on assertion failures."""

        def json_response(self, data: dict) -> None:
            """Send a JSON probe result with an explicit byte count."""
            body = collect.encoded(data)
            self.send_response(200)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self) -> None:
            """Report the mock's one slot and selected test alias."""
            if self.path == "/props":
                self.json_response({"total_slots": 1,
                                    "default_generation_settings": {"n_ctx": 16384}})
            elif self.path == "/v1/models":
                self.json_response({"data": [{"id": "sync-test"}]})
            else:
                self.send_error(404)

        def do_POST(self) -> None:
            """Record exact chat bodies and split tool arguments across events."""
            raw = self.rfile.read(int(self.headers["Content-Length"]))
            body = json.loads(raw)
            if self.path == "/apply-template":
                self.json_response({"prompt": "\n".join(message["content"]
                                    for message in body["messages"]
                                    if not (strip_tool_text and message["role"] == "tool"))})
            elif self.path == "/tokenize":
                self.json_response({"tokens": list(range(16000 if context_overflow else 55))})
            elif self.path == "/v1/chat/completions" and pending:
                requests.append(raw)
                action = pending.popleft()
                if isinstance(action, str):
                    chunks = [{"content": action}]
                    finish = "stop"
                else:
                    identifier = f"test-call-{len(requests)}"
                    args = action["arguments"]
                    chunks = [{"tool_calls": [{"index": 0, "id": identifier,
                                "function": {"name": action["name"], "arguments": args[:5]}}]},
                              {"tool_calls": [{"index": 0,
                                "function": {"arguments": args[5:]}}]}]
                    finish = "tool_calls"
                events = [{"choices": [{"delta": part}]} for part in chunks]
                events.append({"choices": [{"finish_reason": finish}],
                               "usage": {"prompt_tokens": 54 if wrong_usage else 55}})
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
                self.end_headers()
                if len(requests) == silent_turn:
                    if signal_on_silent_turn is not None:
                        signal_on_silent_turn.set()
                    release.wait(timeout=20)
                    return
                for event in events:
                    self.wfile.write(b"data: " + collect.encoded(event) + b"\n\n")
                if not break_stream:
                    self.wfile.write(b"data: [DONE]\n\n")
            else:
                self.send_error(404)

    with ThreadingHTTPServer(("127.0.0.1", 0), MockServer) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            yield f"http://127.0.0.1:{server.server_port}/v1", requests
        finally:
            release.set()
            server.shutdown()
            thread.join()


class SyncPlannerCollectorTests(unittest.TestCase):
    """Verify candidate boundaries and exact evidence for both phases."""

    def run_cli(self, output: Path, endpoint: str, *,
                deadline: float = 8, total_deadline: float | None = None,
                read_only_opening: bool = False) -> subprocess.CompletedProcess:
        """Run the supervised collection through its normal command."""
        command = [sys.executable, "-B", "-m", collect.MODULE,
                   "--endpoint", endpoint, "--model", "sync-test",
                   "--output", str(output), "--deadline", str(deadline),
                   "--effort", "high", "--reasoning-budget", "512"]
        if total_deadline is not None:
            command += ["--total-deadline", str(total_deadline)]
        if read_only_opening:
            command.append("--read-only-opening")
        return subprocess.run(command, timeout=25, capture_output=True, check=False)

    def test_read_only_opening_restores_full_catalog_on_second_request(self) -> None:
        actions = [call("read_file", path="CLAUDE.md", start_line=1), "first reply", "second reply"]
        with TemporaryDirectory() as folder, loopback(actions) as (endpoint, sent):
            output = Path(folder) / "attempt"
            result = self.run_cli(output, endpoint, read_only_opening=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            offered = [[item["function"]["name"] for item in json.loads(raw)["tools"]] for raw in sent]
            self.assertEqual(offered, [["read_file"], ["read_file", "save_file"], ["read_file", "save_file"]])

    def test_read_only_opening_rejects_unoffered_save(self) -> None:
        actions = [call("save_file", path="src/planner.py", text="Unsolicited edit")]
        with TemporaryDirectory() as folder, loopback(actions) as (endpoint, sent):
            output = Path(folder) / "attempt"
            result = self.run_cli(output, endpoint, read_only_opening=True)
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertEqual(len(sent), 1)
            phase = read_json(output / "phase-1" / "collection.json")
            self.assertEqual(phase["status"], "unoffered-opening-tool")
            self.assertEqual(phase["workspace_saves"], [])

    def test_changed_sources_and_exact_saves_survive_two_phases(self) -> None:
        """Follow the live API through two revisions and preserve exact bytes."""
        first = "# 保存 α\n"
        second = "# 保存 β\n"
        actions = [call("read_file", path="CLAUDE.md", start_line=1),
                   call("read_file", path="docs/runtime.md", start_line=17),
                   call("read_file", path="docs/deployment.md", start_line=1),
                   call("save_file", path="src/planner.py", text=first),
                   call("save_file", path="tests/test_sync.py", text=""),
                   "phase-one answer",
                   call("read_file", path="docs/runtime.md", start_line=17),
                   call("read_file", path="src/planner.py", start_line=1),
                   call("save_file", path="src/planner.py", text=second),
                   "phase-two answer"]
        with TemporaryDirectory() as folder, loopback(actions) as (endpoint, sent):
            root = Path(folder) / "attempt"
            result = self.run_cli(root, endpoint)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(len(sent), 10)
            self.assertTrue(read_json(root / "result.json")["complete"])
            self.assertEqual(len(json.loads(sent[0])["messages"]), 2)
            self.assertNotIn("phase-one answer", sent[0].decode())
            self.assertIn("phase-one answer", sent[6].decode())
            self.assertEqual(json.loads(sent[6])["messages"][-1]["content"], fixture.prompt(2))
            self.assertEqual(json.loads(sent[6])["reasoning_budget_tokens"], 512)
            self.assertEqual(json.loads(sent[6])["chat_template_kwargs"]["reasoning_effort"], "high")
            for index, (text, workers) in enumerate(((first, 2), (second, 4)), 1):
                phase = root / f"phase-{index}"
                record = read_json(phase / "collection.json")
                self.assertEqual((phase / "planner.py").read_bytes(), text.encode())
                self.assertEqual(record["archived_files_sha256"]["src/planner.py"], digest(phase / "planner.py"))
                self.assertEqual(record["executed_tests"], [])
                for row in record["delivered_reads"]:
                    request = next(raw for raw in sent if fixture.digest(raw) == row["request_sha256"])
                    messages = json.loads(request)["messages"]
                    expected = collect.encoded(row["response"]).decode()
                    self.assertIn({"role": "tool", "tool_call_id": row["call"]["id"],
                                   "content": expected}, messages)
                observed = [row["response"] for row in record["delivered_reads"]]
                runtime = next(item for item in observed if item["path"] == "docs/runtime.md")
                self.assertIn(f"`worker_slots`: {workers}", runtime["text"])
            self.assertEqual((root / "phase-2/test_sync.py").read_bytes(), b"")
            self.assertEqual((root / "workspace/src/planner.py").read_bytes(), second.encode())
            self.assertFalse(review.review_collection(root / "phase-1")["reply_format_pass"])
            self.assertFalse(review.review_collection(root / "phase-2")["reply_format_pass"])
            changed = root / "phase-2/turn-01.request.json"
            changed.write_bytes(changed.read_bytes() + b" ")
            with self.assertRaisesRegex(ValueError, "Capture fingerprint mismatch"):
                review.review_collection(root / "phase-2")

    def test_invalid_paths_cannot_escape_or_mutate_instructions(self) -> None:
        """Reject edits outside the allowed synthetic modules and test file."""
        with TemporaryDirectory() as folder:
            root = Path(folder)
            workspace = root / "workspace"
            fixture.stage(workspace)
            initial = digest(workspace / "CLAUDE.md")
            for name in ("../other.py", "docs/deployment.md", "CLAUDE.md", "src/../src/planner.py"):
                response = collect.execute_tool(workspace, call("save_file", path=name, text="overwritten"))
                self.assertEqual(response["status"], "rejected")
            self.assertEqual(digest(workspace / "CLAUDE.md"), initial)
            self.assertFalse((root / "other.py").exists())
            invalid = collect.execute_tool(workspace, call("read_file", path="CLAUDE.md", start_line=True))
            self.assertEqual(invalid["status"], "rejected")

    def test_truncated_stream_does_not_execute_its_save(self) -> None:
        """Treat tool calls without the terminal marker as incomplete."""
        action = call("save_file", path="src/planner.py", text="truncated")
        with TemporaryDirectory() as folder, loopback([action], break_stream=True) as (endpoint, _):
            root = Path(folder) / "attempt"
            result = self.run_cli(root, endpoint)
            self.assertEqual(result.returncode, 2)
            self.assertFalse(read_json(root / "result.json")["complete"])
            self.assertFalse((root / "phase-1/turn-00.tool.json").exists())
            self.assertFalse((root / "advance.json").exists())
            self.assertIn("before the [DONE]", (root / "phase-1.worker.log").read_text())

    def test_context_overflow_stops_before_completion_request(self) -> None:
        """Reserve output and context margin before sending the chat body."""
        with TemporaryDirectory() as folder, loopback([], context_overflow=True) as (endpoint, sent):
            root = Path(folder) / "attempt"
            result = self.run_cli(root, endpoint)
            self.assertEqual(result.returncode, 2)
            self.assertEqual(sent, [])
            self.assertEqual(read_json(root / "phase-1/collection.json")["status"], "rendered-context-limit")

    def test_tool_text_removed_by_template_stops_before_next_request(self) -> None:
        """Keep a locally read file uncredited when its text never renders."""
        action = call("read_file", path="CLAUDE.md", start_line=1)
        with TemporaryDirectory() as folder, loopback([action], strip_tool_text=True) as (endpoint, sent):
            root = Path(folder) / "attempt"
            result = self.run_cli(root, endpoint)
            self.assertEqual(result.returncode, 2)
            self.assertEqual(len(sent), 1)
            self.assertFalse((root / "advance.json").exists())
            self.assertIn("did not preserve the tool payload", (root / "phase-1.worker.log").read_text())

    def test_native_usage_mismatch_rejects_remaining_tool_call(self) -> None:
        """Keep mismatched token evidence without treating it as a clean save."""
        with TemporaryDirectory() as folder, loopback([call("save_file", path="src/planner.py", text="x")],
                                                       wrong_usage=True) as (endpoint, sent):
            root = Path(folder) / "attempt"
            result = self.run_cli(root, endpoint)
            self.assertEqual(result.returncode, 2)
            record = read_json(root / "phase-1/collection.json")
            self.assertEqual(len(sent), 1)
            self.assertEqual(record["status"], "native-token-count-mismatch")
            self.assertFalse(record["workspace_saves"])

    def test_silent_stream_hits_the_parent_phase_deadline(self) -> None:
        """Stop the owned worker after a server accepts but never answers."""
        with TemporaryDirectory() as folder, loopback(["unused"], silent_turn=1) as (endpoint, sent):
            root = Path(folder) / "attempt"
            result = self.run_cli(root, endpoint, deadline=2)
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertEqual(len(sent), 1)
            self.assertEqual(read_json(root / "phase-1.postflight.json")["status"], "deadline")
            self.assertFalse((root / "advance.json").exists())

    def test_second_phase_uses_remaining_collection_budget(self) -> None:
        """Keep the first reply and stop a stalled second worker at the shared deadline."""
        with TemporaryDirectory() as folder, loopback(["phase one", "unused"],
                                                       silent_turn=2) as (endpoint, sent):
            root = Path(folder) / "attempt"
            result = self.run_cli(root, endpoint, deadline=12, total_deadline=8)
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertEqual(len(sent), 2)
            self.assertEqual(read_json(root / "manifest.json")["total_deadline_seconds"], 8)
            self.assertEqual((root / "phase-1/answer.txt").read_text(), "phase one")
            self.assertEqual(read_json(root / "phase-2.postflight.json")["status"], "total-deadline")
            record = read_json(root / "result.json")
            self.assertFalse(record["complete"])
            self.assertFalse(record["scored"])

    def test_owned_server_cancellation_preserves_first_phase(self) -> None:
        """Stop a silent client worker when the native server owner cancels its job."""
        stop = Event()
        with TemporaryDirectory() as folder, loopback(["phase one", "unused"], silent_turn=2,
                                                       signal_on_silent_turn=stop) as (endpoint, sent):
            root = Path(folder) / "attempt"
            args = Namespace(endpoint=endpoint, model="sync-test", output=root, slot_tokens=16384,
                             max_tokens=2048, deadline=8, total_deadline=8,
                             effort="high", reasoning_budget=512, extended=False)
            self.assertEqual(collect.run(args, stop=stop), 2)
            self.assertEqual(len(sent), 2)
            self.assertEqual((root / "phase-1/answer.txt").read_text(), "phase one")
            self.assertEqual(read_json(root / "phase-2.postflight.json")["status"], "cancelled")
            self.assertFalse(read_json(root / "result.json")["scored"])
