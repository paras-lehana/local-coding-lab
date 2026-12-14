"""Check body provenance, stale-body redaction and typed revision scores."""

from copy import deepcopy
import json
import unittest

from scripts import verify_archived_long_history as archive
from scripts import verify_history_terminal_delivery as terminal


class TerminalDeliveryTests(unittest.TestCase):
    def setUp(self):
        path = archive.RUNTIME
        self.case = {"sources": {path: "Revision: 1\nretryLimit: 4\n", "AGENTS.md": "Read docs/runtime.md\n"},
                     "phases": [{}, {"updates": {path: "Revision: 2\nretryLimit: 0\n"}}]}
        self.trace = []
        self.request = {"messages": [{"role": "system", "content": "Read the workspace."}]}
        for index, (name, phase) in enumerate((("AGENTS.md", 0), (path, 0), (path, 1))):
            returned = archive.expected_read(self.case, phase, name)
            self.request["messages"].append({"role": "tool", "tool_call_id": str(index), "content": json.dumps(returned)})
            self.trace.append({"id": str(index), "phase": phase, "path": name, "success": True,
                               "content_sha256": archive.digest(returned["content"].encode())})

    def test_inventory_checks_versions_against_read_order(self):
        self.assertEqual([row["origin_phase"] for row in terminal.inventory(self.request, self.case, self.trace)], [0, 0, 1])
        forged = deepcopy(self.request)
        forged["messages"][3]["content"] = forged["messages"][2]["content"]
        with self.assertRaisesRegex(ValueError, "source version"):
            terminal.inventory(forged, self.case, self.trace)

    def test_omits_only_older_body_after_verified_refresh(self):
        before = deepcopy(self.request)
        original, current = [item["content_sha256"] for item in self.trace[1:]]
        modified, indices = terminal.omit_old_runtime(self.request, original, current)
        self.assertEqual(indices, [2])
        self.assertEqual(self.request, before)
        self.assertEqual(modified["messages"][:2], before["messages"][:2])
        self.assertEqual(modified["messages"][3], before["messages"][3])
        self.assertEqual(modified["messages"][2]["tool_call_id"], "1")
        self.assertEqual(json.loads(modified["messages"][2]["content"])["path"], archive.RUNTIME)
        with self.assertRaisesRegex(ValueError, "both versions"):
            terminal.omit_old_runtime({"messages": before["messages"][:3]}, original, current)

    def test_wire_edit_keeps_whitespace_and_unicode_elsewhere(self):
        self.request["messages"][0]["content"] = "Read café.md."
        original, current = [item["content_sha256"] for item in self.trace[1:]]
        edited, indices = terminal.omit_old_runtime(self.request, original, current)
        raw = json.dumps(self.request, indent=2, ensure_ascii=False).replace("\n", "\r\n").encode()
        patched = terminal.exact_wire_edit(raw, self.request, edited, indices)
        self.assertEqual(json.loads(patched), edited)
        self.assertEqual(patched.count(b"\r\n"), raw.count(b"\r\n"))
        self.assertIn("café.md".encode(), patched)

    def test_classifies_old_values_and_rejects_bool_or_duplicate(self):
        old = {"runtimeRevision": 1, "retryLimit": 4}
        fresh = {"runtimeRevision": 2, "retryLimit": 0}
        self.assertEqual(terminal.runtime_answer('{"runtimeRevision":1,"retryLimit":false}', old, fresh)["fields"],
                         {"runtimeRevision": "original", "retryLimit": "missing-or-wrong-type"})
        self.assertIsNone(terminal.runtime_answer('{"runtimeRevision":2,"runtimeRevision":1}', old, fresh)["fields"])
