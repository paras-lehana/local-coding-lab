"""Verify the file-bound activation and fixed context reserve."""

from copy import deepcopy
import json
import unittest

from benchmark import read_fixture
from scripts.file_probe_final_budget import budget_after_reads


class FinalBudgetTests(unittest.TestCase):
    def setUp(self):
        self.sources = {"AGENTS.md": "Read docs/rule.md.", "docs/rule.md": "Rule"}
        self.payload = {"max_tokens": 1024, "messages": [
            {"role": "user", "content": "Start with AGENTS.md."},
        ]}
        for number, path in enumerate(self.sources):
            identifier = str(number)
            self.payload["messages"].extend([
                {"role": "assistant", "tool_calls": [
                    {"id": identifier, "function": {
                        "name": "read_file",
                        "arguments": json.dumps({"path": path}),
                    }},
                ]},
                {"role": "tool", "tool_call_id": identifier,
                 "content": read_fixture(path, self.sources)},
            ])

    def budget(self, arm, tokens=2440):
        return budget_after_reads(self.payload, self.sources, arm, tokens, 8192)

    def test_alters_only_one_field_after_both_exact_reads(self):
        self.assertEqual(
            self.budget("reasoning-256"),
            self.payload | {"reasoning_budget_tokens": 256},
        )
        self.assertEqual(
            self.budget("output-2048"), self.payload | {"max_tokens": 2048},
        )
        self.assertEqual(self.payload["max_tokens"], 1024)

    def test_unchanged_for_missing_or_unbound_read(self):
        result = self.payload["messages"].pop()
        self.assertIs(self.budget("reasoning-256"), self.payload)
        self.payload["messages"].insert(0, result)
        self.assertIs(self.budget("output-2048"), self.payload)

    def test_unchanged_for_altered_or_duplicated_return(self):
        result = self.payload["messages"][-1]
        self.payload["messages"].append(result.copy())
        self.assertIs(self.budget("output-2048"), self.payload)
        self.payload["messages"].pop()
        result["content"] = result["content"].replace("Rule", "Changed")
        self.assertIs(self.budget("reasoning-256"), self.payload)

    def test_unchanged_for_ambiguous_read_call_id(self):
        messages = self.payload["messages"]
        messages.extend(messages[-2:])
        self.assertIs(self.budget("reasoning-256"), self.payload)

    def test_unchanged_for_duplicate_path_key(self):
        function = self.payload["messages"][-2]["tool_calls"][0]["function"]
        function["arguments"] = '{"path":"different.md","path":"docs/rule.md"}'
        self.assertIs(self.budget("output-2048"), self.payload)

    def test_unchanged_for_blank_or_nontext_call_ids(self):
        for identifier in ("", "  ", None, 7):
            with self.subTest(identifier=identifier):
                payload = deepcopy(self.payload)
                payload["messages"][-2]["tool_calls"][0]["id"] = identifier
                payload["messages"][-1]["tool_call_id"] = identifier
                self.assertIs(budget_after_reads(
                    payload, self.sources, "output-2048", 2440, 8192,
                ), payload)

    def test_orphan_response_requires_fresh_call_id(self):
        messages = self.payload["messages"]
        messages.insert(1, messages[-1].copy())
        self.assertIs(self.budget("output-2048"), self.payload)

        retry = deepcopy(messages[-2:])
        retry[0]["tool_calls"][0]["id"] = "fresh-id"
        retry[1]["tool_call_id"] = "fresh-id"
        messages.extend(retry)
        self.assertEqual(self.budget("output-2048")["max_tokens"], 2048)

    def test_rejects_output_ceiling_beyond_the_fixed_slot(self):
        with self.assertRaisesRegex(ValueError, "exceeds native slot"):
            self.budget("output-2048", 6500)
