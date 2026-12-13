"""Check frozen tool inputs and collection outcomes without any model load."""
from __future__ import annotations

import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch

from scripts import run_file_probe_candidate as controller


class FileProbeControllerTests(unittest.TestCase):
    """Keep grading answers outside inputs and preserve partial evidence."""

    def test_real_fixture_freezes_only_six_allowlisted_sources(self) -> None:
        """Pinned public fixture can prepare with no engine or network call."""
        with tempfile.TemporaryDirectory() as directory:
            run = Path(directory) / "probe"
            receipt = controller.freeze_probe(run, "fixture-alias", 600, 1024)
            sources = controller.lab.read_json(run / "sources.json")
            self.assertEqual(list(sources), list(controller.ALLOWED))
            self.assertNotIn("README.md", sources)
            self.assertNotIn("fingerprints.json", sources)
            self.assertEqual((run / "question.txt").read_bytes(),
                             (controller.FIXTURE / "question.txt").read_bytes())
            manifest = controller.lab.read_json(run / "manifest.json")
            self.assertEqual(manifest["mode"], "tools")
            self.assertEqual(manifest["deadline_seconds"], 600)
            self.assertIsNone(manifest["reasoning_budget"])
            self.assertEqual(receipt["grader_only_sha256"],
                             controller.lab.digest(controller.CHECKS))
            with self.assertRaises(FileExistsError):
                controller.freeze_probe(run, "fixture-alias", 600, 1024)

    def test_allowlist_cannot_add_metadata_or_escape(self) -> None:
        """Even a changed map cannot introduce a rubric or arbitrary path."""
        mapping = controller.lab.read_json(controller.FIXTURE / "file-map.json")
        pins = controller.lab.read_json(controller.FIXTURE / "fingerprints.json")
        for name in ("README.md", "../../checks/file-probe-v1.json",
                     "E:/fixture-outside/not-allowed.txt"):
            with self.subTest(name=name), \
                    tempfile.TemporaryDirectory() as directory, \
                    patch.object(controller.lab, "read_json", side_effect=[
                        mapping | {"allowed_paths": list(controller.ALLOWED)
                                   + [name]}, pins]):
                run = Path(directory) / "probe"
                with self.assertRaises(ValueError):
                    controller.freeze_probe(run, "fixture-alias", 600, 1024)
                self.assertFalse(run.exists())

    def test_fingerprint_mismatch_prevents_freeze(self) -> None:
        """Changed bytes cannot silently keep an old fixture identity."""
        with tempfile.TemporaryDirectory() as directory, \
                patch.object(controller.lab, "digest", return_value="0" * 64):
            run = Path(directory) / "probe"
            with self.assertRaises(ValueError):
                controller.freeze_probe(run, "fixture-alias", 600, 1024)
            self.assertFalse(run.exists())

    def test_root_only_removes_path_listing_without_changing_tool_delivery(self) -> None:
        """Compare the normal and root-only requests through the shared worker."""
        with tempfile.TemporaryDirectory() as directory:
            standard = Path(directory) / "standard"
            root = Path(directory) / "root"
            outputs = {}
            for folder, root_only in ((standard, False), (root, True)):
                controller.freeze_probe(folder, "fixture-alias", 1200, 1024,
                                        root_only=root_only, reasoning_budget=512)
                call = {"id": "exact-root", "type": "function", "function": {
                    "name": "read_file", "arguments": '{"path":"AGENTS.md"}',
                }}
                with patch.object(controller.benchmark, "stream_turn", side_effect=[
                    {"finish_reason": "tool_calls", "content": "", "reasoning_content": "",
                     "tool_calls": [call]},
                    {"finish_reason": "stop", "content": "{}", "tool_calls": []},
                ]):
                    self.assertEqual(controller.benchmark.worker(folder), 0)
                opening = controller.lab.read_json(folder / "request-00.json")
                followup = controller.lab.read_json(folder / "request-01.json")
                self.assertEqual(opening["reasoning_budget_tokens"], 512)
                self.assertEqual(followup["messages"][-1], {
                    "role": "tool", "tool_call_id": "exact-root",
                    "content": controller.benchmark.read_fixture(
                        "AGENTS.md", controller.lab.read_json(folder / "sources.json")),
                })
                outputs[folder] = [opening, followup]
            for reference, treatment in zip(outputs[standard], outputs[root], strict=True):
                original = reference["messages"][1]["content"]
                question, paths = original.split("\nAvailable paths:\n", 1)
                self.assertEqual(paths.splitlines(), list(controller.ALLOWED))
                reference["messages"][1]["content"] = question
                self.assertEqual(reference, treatment)

    def test_reads_require_exact_returned_content_and_matching_tool(self):
        """Listed paths, guessed content and invalid tool calls are not reads."""
        sources = {"AGENTS.md": "one\ntwo", "second.md": "other"}
        valid = {
            "call": {"function": {"name": "read_file",
                                  "arguments": '{"path":"AGENTS.md"}'}},
            "response": json.loads(controller.benchmark.read_fixture(
                "AGENTS.md", sources)),
        }
        entries = [
            {"response": {"path": "second.md", "content": "invented"}},
            valid,
            valid | {"call": {"function": {"name": "run_command",
                                           "arguments": "{}"}}},
            valid | {"response": {"error": "Path unavailable"}},
        ]
        with tempfile.TemporaryDirectory() as directory:
            run = Path(directory)
            controller.owner.save_json(run / "sources.json", sources)
            controller.owner.save_json(run / "tools.json", entries)
            result = controller.read_observations(run)
            self.assertEqual(result["successful_read_paths"], ["AGENTS.md"])
            self.assertEqual(result["successful_read_calls"], 1)
            self.assertEqual(result["first_successful_read"], "AGENTS.md")
            self.assertEqual(result["followup_delivery"]["observed_tool_return_calls"], 0)

    def test_file_returns_need_a_followup_response_and_exact_message(self) -> None:
        """Distinguish a logged read, an acknowledged return and a terminal turn."""
        sources = {"AGENTS.md": "root", "rules.md": "policy", "pending.md": "pending",
                   "changed.md": "original"}
        entries = []
        with tempfile.TemporaryDirectory() as directory:
            run = Path(directory)
            controller.owner.save_json(run / "sources.json", sources)
            for number, path in enumerate(sources, start=1):
                key = f"read-{number}"
                call = {"id": key, "type": "function", "function": {
                    "name": "read_file", "arguments": json.dumps({"path": path}),
                }}
                returned = controller.benchmark.read_fixture(path, sources)
                entries.append({"call": call, "response": json.loads(returned)})
                if path == "changed.md":
                    returned = json.dumps({"path": path, "content": "stale"})
                controller.owner.save_json(run / f"request-{number:02d}.json", {"messages": [
                    {"role": "assistant", "tool_calls": [call]},
                    {"role": "tool", "tool_call_id": key, "content": returned},
                ]})
                if path != "pending.md":
                    stream = run / f"stream-{number:02d}.jsonl"
                    event = {"event": {"choices": [{"delta": {"content": "mock"},
                             "finish_reason": None if path == "AGENTS.md" else "stop"}]}}
                    stream.write_text(json.dumps(event) + "\n", encoding="utf-8")
            controller.owner.save_json(run / "tools.json", entries)
            result = controller.read_observations(run)
            self.assertEqual(result["successful_read_calls"], 4)
            self.assertEqual(result["followup_delivery"], {
                "observed_tool_return_calls": 2,
                "observed_tool_return_paths": ["AGENTS.md", "rules.md"],
                "terminal_followup_calls": 1,
                "terminal_followup_paths": ["rules.md"],
            })

    def test_missing_tools_cannot_claim_file_delivery(self) -> None:
        """A completed answer alone does not establish actual retrieval."""
        with tempfile.TemporaryDirectory() as directory:
            run = Path(directory)
            controller.owner.save_json(run / "sources.json", {"AGENTS.md": "x"})
            result = controller.read_observations(run)
            self.assertFalse(result["tool_reads_observed"])
            self.assertEqual(result["successful_read_paths"], [])

    def test_local_read_and_unbound_delivery_stay_separate(self) -> None:
        """A successful local read does not settle an ambiguous wire reply."""
        sources = {"AGENTS.md": "root"}
        content = controller.benchmark.read_fixture("AGENTS.md", sources)
        call = {"id": "root", "function": {
            "name": "read_file", "arguments": '{"path":"AGENTS.md"}',
        }}
        entry = {"call": call, "response": json.loads(content)}
        assistant = {"role": "assistant", "tool_calls": [call]}
        tool = {"role": "tool", "tool_call_id": call["id"], "content": content}
        cases = (
            ("late", [assistant, {"role": "user", "content": "Next."}, tool],
             [entry]),
            ("duplicate receipt", [assistant, tool], [entry, entry]),
        )
        for label, messages, entries in cases:
            with self.subTest(label=label), tempfile.TemporaryDirectory() as tmp:
                run = Path(tmp)
                controller.owner.save_json(run / "sources.json", sources)
                controller.owner.save_json(run / "tools.json", entries)
                controller.owner.save_json(run / "request-00.json", {
                    "messages": messages,
                })
                (run / "stream-00.jsonl").write_text(json.dumps({"event": {
                    "choices": [{"finish_reason": "stop"}],
                }}) + "\n", encoding="utf-8")
                result = controller.read_observations(run)
                self.assertEqual(result["successful_read_paths"], ["AGENTS.md"])
                self.assertEqual(result["followup_delivery"]["terminal_followup_paths"], [])

    def test_deadline_is_one_whole_worker_budget_and_is_unscored(self):
        """All tool turns share the same parent cap; no next retry occurs."""
        with tempfile.TemporaryDirectory() as directory, \
                patch.object(controller.owner, "collect_child",
                             side_effect=TimeoutError("whole-workflow")) as run:
            output = Path(directory)
            (output / "probe").mkdir()
            with self.assertRaises(TimeoutError):
                controller.collect_probe(output, Mock(), 600)
            self.assertEqual(run.call_args.args[-1], 600)
            receipt = controller.lab.read_json(
                output / "probe/collection.json")
            self.assertEqual(receipt["status"], "deadline")
            self.assertFalse(receipt["scored"])
            self.assertEqual(run.call_count, 1)

    def test_partial_worker_does_not_promote_answer_file(self) -> None:
        """A nonempty partial answer cannot become a completed collection."""
        with tempfile.TemporaryDirectory() as directory, \
                patch.object(controller.owner, "collect_child", return_value=2):
            output = Path(directory)
            probe = output / "probe"
            probe.mkdir()
            controller.owner.save_json(probe / "sources.json", {})
            controller.owner.save_json(probe / "result.json", {
                "status": "incomplete", "reason": "length", "scored": False})
            (probe / "answer.txt").write_text("partial", encoding="utf-8")
            result = controller.collect_probe(output, Mock(), 600)
            self.assertEqual(result["status"], "collection-stopped")
            self.assertFalse(result["complete"])
            self.assertFalse(result["scored"])


if __name__ == "__main__":
    unittest.main()
