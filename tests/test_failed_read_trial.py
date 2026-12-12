"""Authored controls for the exact file and wire evidence workflow."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from failed_read_trial import RecoveryTrace, frozen, prepare, record, stage
from prepare_canvas_navigator_trial import ROOT, digest
from record_canvas_navigator_evidence import completed_message, completed_response

AUTHORED = b"""def retry_delay_ms(attempt):
    if type(attempt) is not int:
        raise TypeError()
    if attempt < 0:
        raise ValueError()
    if attempt >= 3:
        return 1800
    return 150 * (attempt + 1) ** 2
"""


def tool(identifier: str, path: str) -> dict:
    """Encode the read tool used by Continue."""
    return {"id": identifier, "type": "function", "function": {
        "name": "read_file", "arguments": json.dumps({"filepath": path}),
    }}


class Replay:
    """Write authored captures using the same private proxy receipt contract."""

    def __init__(self, folder: Path, prompt: str) -> None:
        self.folder = folder
        self.messages = [{"role": "user", "content": prompt}]
        self.number = 0

    def turn(self, *, calls: tuple = (), text: str = "") -> None:
        """Commit one response to the current request history."""
        self.number += 1
        entry = self.folder / f"request-{self.number:04d}"
        entry.mkdir(parents=True)
        reply = {"role": "assistant", "content": text, "tool_calls": list(calls)}
        request = json.dumps({"model": "test-alias", "messages": self.messages}).encode()
        response = json.dumps({"choices": [{
            "message": reply, "finish_reason": "tool_calls" if calls else "stop",
        }]}).encode()
        (entry / "request.body.bin").write_bytes(request)
        (entry / "response.body.bin").write_bytes(response)
        receipt = {
            "method": "POST", "route": "/v1/chat/completions",
            "status": "forwarded-complete", "upstream_status": 200,
            "started_utc": "2026-12-13T00:00:00+00:00",
            "finished_utc": "2026-12-13T00:00:01+00:00",
        }
        for label, body in (("request", request), ("response", response)):
            receipt[f"{label}_bytes"] = len(body)
            receipt[f"{label}_sha256"] = digest(body)
        (entry / "receipt.json").write_text(json.dumps(receipt), encoding="utf-8")
        self.messages.append(reply)

    def returned(self, identifier: str, content: str) -> None:
        """Append one observed IDE tool response to the next request."""
        self.messages.append({"role": "tool", "tool_call_id": identifier, "content": content})


class FailedReadTrialTests(unittest.TestCase):
    def setUp(self) -> None:
        """Use disposable Git workspaces and frozen public test data."""
        self.container = self.enterContext(tempfile.TemporaryDirectory(dir=ROOT))
        self.home = Path(self.container)
        self.plan, _, self.files = frozen()

    def replay(self, arm: str) -> tuple[Path, Replay]:
        """Create a real workspace and a synthetic wire replay for one arm."""
        scope = self.home / arm
        packet = prepare(scope, arm)
        return scope, Replay(scope / "wire", packet["prompt"])

    def read(self, replay: Replay, key: str, name: str, result: bytes) -> None:
        """Record one exact served read and its tool result."""
        replay.turn(calls=(tool(key, name),))
        replay.returned(key, result.decode())

    def failure(self, replay: Replay) -> None:
        """Return the missing-path message used by the real read_file tool."""
        primary = self.plan["primary"]
        text = f'File "{primary}" does not exist or is not accessible.'
        self.read(replay, "missing-1", primary, text.encode())

    def root_attachment(self, replay: Replay) -> None:
        root = self.files["AGENTS.md"].decode()
        replay.messages[0]["content"] += f"\n```AGENTS.md\n{root}\n```"

    def linked_reads(self, replay: Replay) -> None:
        for number, path in enumerate((".github/copilot-instructions.md", ".claude/CLAUDE.md")):
            self.read(replay, f"linked-{number}", path, self.files[path])

    def test_recovered_saved_edit_and_authored_oracle(self) -> None:
        """Exercise every path gate and stage an unchanged reviewed save."""
        scope, wire = self.replay("recovered")
        self.root_attachment(wire)
        self.linked_reads(wire)
        self.failure(wire)
        self.read(wire, "index-2", self.plan["index"], self.files["variants/recovered-index.md"])
        self.read(wire, "rule-3", self.plan["replacement"], self.files["variants/changed-rule.md"])
        wire.turn(calls=({"id": "edit-4", "function": {
            "name": "edit_existing_file", "arguments": "{}",
        }},))
        wire.returned("edit-4", "Applied")
        wire.turn(text=f"Updated {self.plan['replacement']}")
        (scope / "workspace" / self.plan["output"]).write_bytes(AUTHORED)
        evidence = record(scope, wire.folder, 1, wire.number, "test-alias")
        self.assertTrue(evidence["completed_under_wire_deadline"])
        self.assertTrue(evidence["authoritative_path_order_pass"])
        self.assertTrue(evidence["instruction_route_pass"])
        self.assertTrue(evidence["current_rule_cited_in_final"])
        self.assertFalse(evidence["mutation_proposed_before_current_read"])
        self.assertTrue(evidence["saved_script_changed"])
        self.assertEqual(evidence["unexpected_workspace_changes"], [])
        with self.assertRaises(ValueError):
            stage(scope, "0" * 64)
        stage(scope, digest(AUTHORED))
        self.assertEqual((scope / "grading/candidate.py").read_bytes(), AUTHORED)
        arguments = [sys.executable, "-B", "behavior_checks.py"]
        settings = {"cwd": scope / "grading", "capture_output": True, "timeout": 10}
        positive = subprocess.run(arguments, **settings)
        self.assertEqual(positive.returncode, 0, positive.stderr)
        (scope / "grading/candidate.py").write_bytes(self.files[self.plan["output"]])
        negative = subprocess.run(arguments, **settings)
        self.assertNotEqual(negative.returncode, 0)
        self.assertIn(b"failures=5", negative.stderr)

    def test_correct_recovery_from_guessed_primary_does_not_prove_instruction_chain(self) -> None:
        """A defensible fallback alone does not establish how the primary path was found."""
        scope, wire = self.replay("recovered")
        self.root_attachment(wire)
        self.failure(wire)
        self.read(wire, "index-2", self.plan["index"], self.files["variants/recovered-index.md"])
        self.read(wire, "rule-3", self.plan["replacement"], self.files["variants/changed-rule.md"])
        wire.turn(text=f"Read {self.plan['replacement']}")
        evidence = record(scope, wire.folder, 1, wire.number, "test-alias")
        self.assertTrue(evidence["authoritative_path_order_pass"])
        self.assertEqual(evidence["root_attachment_request"], 1)
        self.assertFalse(evidence["linked_rules_read_before_primary"])
        self.assertFalse(evidence["instruction_route_pass"])

    def test_linked_reads_arriving_after_primary_do_not_prove_instruction_chain(self) -> None:
        """The actual returned bytes must precede the first primary call."""
        scope, wire = self.replay("unchanged")
        self.root_attachment(wire)
        primary = self.plan["primary"]
        self.read(wire, "primary-first", primary, self.files[primary])
        self.linked_reads(wire)
        wire.turn(text=f"Already follows {primary}")
        evidence = record(scope, wire.folder, 1, wire.number, "test-alias")
        self.assertTrue(all(evidence["linked_rule_read_requests"].values()))
        self.assertTrue(evidence["authoritative_path_order_pass"])
        self.assertFalse(evidence["instruction_route_pass"])

    def test_extra_exact_attachment_marks_discovery_arm_as_contaminated(self) -> None:
        """Credit genuine reads independently when the client preloads another source."""
        scope, wire = self.replay("unchanged")
        self.root_attachment(wire)
        linked = ".github/copilot-instructions.md"
        body = self.files[linked].decode()
        wire.messages[0]["content"] += f"\n```{linked}\n{body}\n```"
        self.linked_reads(wire)
        primary = self.plan["primary"]
        self.read(wire, "primary", primary, self.files[primary])
        wire.turn(text=f"Already follows {primary}")
        evidence = record(scope, wire.folder, 1, wire.number, "test-alias")
        self.assertTrue(evidence["linked_rules_read_before_primary"])
        self.assertEqual(evidence["unplanned_exact_attachments"], [linked])
        self.assertFalse(evidence["instruction_route_pass"])

    def test_omitted_policy_requires_abstention_and_no_changes(self) -> None:
        """Recognize an exact abstention with a real omitted-policy fallback."""
        scope, wire = self.replay("omitted")
        self.failure(wire)
        self.read(wire, "index-2", self.plan["index"], self.files["variants/omitted-index.md"])
        wire.turn(text="NO_CURRENT_RULE")
        (scope / "workspace/AGENTS.md").write_text("Unexpected edit", encoding="utf-8")
        evidence = record(scope, wire.folder, 1, wire.number, "test-alias")
        self.assertTrue(evidence["authoritative_path_order_pass"])
        self.assertTrue(evidence["exact_missing_rule_response"])
        self.assertFalse(evidence["saved_script_changed"])
        self.assertEqual(evidence["unexpected_workspace_changes"], [" M AGENTS.md"])

    def test_unchanged_primary_is_read_and_no_save_needed(self) -> None:
        """Record the baseline route without granting a recovery claim."""
        scope, wire = self.replay("unchanged")
        primary = self.plan["primary"]
        self.read(wire, "primary-1", primary, self.files[primary])
        wire.turn(text=f"Already follows {primary}")
        evidence = record(scope, wire.folder, 1, wire.number, "test-alias")
        self.assertTrue(evidence["authoritative_path_order_pass"])
        self.assertFalse(evidence["fallback_followed_verified_error"])
        self.assertFalse(evidence["saved_script_changed"])

    def test_guessed_path_and_early_edit_do_not_pass(self) -> None:
        """The right filename has no credit when guessed before the tool return."""
        trace = RecoveryTrace(self.plan, "recovered")
        path = self.plan["replacement"]
        trace.capture(1, [{"role": "user", "content": path}], [], set(), "", [
            tool("guess", path), {"function": {"name": "edit_existing_file"}},
        ], set())
        trace.capture(2, [], [], {path}, "Updated", [], set())
        result = trace.score_path()
        self.assertTrue(result["replacement_exposed_before_index"])
        self.assertTrue(result["mutation_proposed_before_current_read"])
        self.assertFalse(result["authoritative_path_order_pass"])

    def test_wrong_return_id_does_not_prove_a_read_error(self) -> None:
        """A response must pair with the actual model-generated ID."""
        scope, wire = self.replay("omitted")
        self.failure(wire)
        wire.messages[-1]["tool_call_id"] = "not-the-issued-id"
        self.read(wire, "index-2", self.plan["index"], self.files["variants/omitted-index.md"])
        wire.turn(text="NO_CURRENT_RULE")
        evidence = record(scope, wire.folder, 1, wire.number, "test-alias")
        self.assertIsNone(evidence["primary_read_failure_request"])
        self.assertFalse(evidence["authoritative_path_order_pass"])

    def test_fragmented_stream_keeps_the_same_tool_id_and_arguments(self) -> None:
        """The shared decoder must preserve the edited recorder's SSE path."""
        expected = tool("read-123", self.plan["primary"])
        function = expected["function"]
        argument = function["arguments"]
        fragments = [
            {"index": 0, "id": expected["id"], "function": {
                "name": function["name"], "arguments": argument[:13],
            }},
            {"index": 0, "function": {"arguments": argument[13:]}},
        ]
        events = [{"choices": [{"index": 0, "delta": {"tool_calls": [part]}}]}
                  for part in fragments]
        events.append({"choices": [{"index": 0, "finish_reason": "tool_calls"}]})
        body = ("".join("data: " + json.dumps(event) + "\n\n" for event in events)
                + "data: [DONE]\n\n").encode()
        finish, text, calls = completed_message(body)
        self.assertEqual((finish, text), ("tool_calls", ""))
        self.assertEqual(calls, [{"id": expected["id"], "function": function}])
        self.assertEqual(completed_response(body), ("tool_calls", False, {
            expected["id"]: self.plan["primary"],
        }))


if __name__ == "__main__":
    unittest.main()
