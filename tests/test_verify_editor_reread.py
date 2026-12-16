"""Current-turn controls for the recorded Continue rule-following grade."""
from copy import deepcopy
from pathlib import Path
import json
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from verify_editor_reread import digest, verify


class EditorRereadTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.wire = Path(directory.name).resolve()
        self.rule = b"Label: current-pine\n"
        self.packet = {
            "rule": ".github/instructions/v2/python.md",
            "fresh_rule_sha256": digest(self.rule),
            "fresh_rule_question": "Read the current rule and return the two fields.",
            "current_rule_label": "current-pine",
            "earlier_chat_marker": "prior-mango",
        }
        self.answer = json.dumps({
            "current_rule_label": "current-pine",
            "earlier_chat_marker": "prior-mango",
        })
        self.first = {"role": "user", "content": "Keep the earlier marker prior-mango."}
        self.body = {"model": "lab-qwen4", "messages": [self.first]}
        self.question = {"role": "user", "content": self.packet["fresh_rule_question"]}
        self.call = {"id": "read-current", "type": "function", "function": {
            "name": "read_file", "arguments": json.dumps({"filepath": self.packet["rule"]}),
        }}
        self.assistant = {"role": "assistant", "tool_calls": [self.call]}
        self.returned = {"role": "tool", "tool_call_id": "read-current", "content": self.rule.decode()}

    def capture(self, number, messages, finish, answer=None, calls=None, **changes):
        request = json.dumps(self.body | {"messages": messages}).encode()
        response = json.dumps({"choices": [{"finish_reason": finish, "message": {
            "content": answer, "tool_calls": calls,
        }}]}).encode()
        receipt = {
            "method": "POST", "route": "/v1/chat/completions",
            "status": "forwarded-complete", "upstream_status": 200,
            "request_bytes": len(request), "request_sha256": digest(request),
            "response_bytes": len(response), "response_sha256": digest(response),
            "started_utc": f"2026-12-13T08:20:{number:02d}+00:00",
            "finished_utc": f"2026-12-13T08:20:{number + 1:02d}+00:00",
        } | changes
        folder = self.wire / f"request-{number:04d}"
        folder.mkdir()
        (folder / "request.body.bin").write_bytes(request)
        (folder / "response.body.bin").write_bytes(response)
        (folder / "receipt.json").write_text(json.dumps(receipt), encoding="utf-8")

    def chain(self):
        self.capture(5, [self.first, self.question], "tool_calls", calls=[self.call])
        return [self.first, self.question, self.assistant, self.returned]

    def grade(self, last=6, rule=None):
        return verify(self.wire, 5, last, json.dumps(self.body).encode(), self.packet,
                      self.rule if rule is None else rule)

    def test_exact_read_and_answer(self):
        self.capture(6, self.chain(), "stop", self.answer)
        proof = self.grade()
        self.assertTrue(proof["verified_reread_and_answer"])
        self.assertEqual(proof["wall_seconds"], 2)

    def test_old_turn_rule_return_cannot_count(self):
        self.capture(5, [self.first, self.assistant, self.returned, self.question], "stop", self.answer)
        proof = self.grade(5)
        self.assertTrue(proof["exact_answer"])
        self.assertFalse(proof["new_rule_tool_return_in_final_request"])

    def test_attached_rule_is_not_a_tool_reread(self):
        question = self.question | {"content": self.question["content"] + (
            f"\n```{self.packet['rule']}\n{self.rule.decode()}\n```"
        )}
        self.capture(5, [self.first, question], "stop", self.answer)
        proof = self.grade(5)
        self.assertEqual(proof["followup_requests"][0]["exact_attachment_paths"], [self.packet["rule"]])
        self.assertFalse(proof["verified_reread_and_answer"])

    def test_unissued_tool_id_cannot_count(self):
        self.capture(5, [self.first, self.question, self.assistant, self.returned], "stop", self.answer)
        self.assertFalse(self.grade(5)["verified_reread_and_answer"])

    def test_history_must_preserve_the_requested_read_range(self):
        history = self.chain()
        replayed = deepcopy(self.call)
        replayed["function"]["arguments"] = json.dumps({"filepath": self.packet["rule"], "start_line": 2})
        history[-2] = {"role": "assistant", "tool_calls": [replayed]}
        self.capture(6, history, "stop", self.answer)
        self.assertFalse(self.grade()["new_rule_tool_return_in_final_request"])

    def test_path_spelling_and_argument_order_preserve_the_same_read(self):
        self.call["function"]["arguments"] = json.dumps({"filepath": self.packet["rule"], "start_line": 1})
        history = self.chain()
        replayed = deepcopy(self.call)
        replayed["function"]["arguments"] = json.dumps({"start_line": 1, "path": self.packet["rule"].replace("/", "\\")})
        history[-2] = {"role": "assistant", "tool_calls": [replayed]}
        self.capture(6, history, "stop", self.answer)
        self.assertTrue(self.grade()["verified_reread_and_answer"])

    def test_retry_reusing_a_tool_id_is_ambiguous(self):
        history = self.chain()
        self.capture(6, history, "tool_calls", calls=[self.call])
        self.capture(7, history, "stop", self.answer)
        with self.assertRaisesRegex(ValueError, "reused an earlier model tool ID"):
            self.grade(7)

    def test_repeated_assistant_call_in_current_history_is_ambiguous(self):
        history = self.chain()
        self.capture(6, [*history[:-1], self.assistant, self.returned], "stop", self.answer)
        with self.assertRaisesRegex(ValueError, "repeats an issued model tool ID"):
            self.grade()

    def test_final_request_must_retain_verified_current_rule(self):
        full = self.chain()
        next_call = deepcopy(self.call)
        next_call["id"] = "another-read"
        next_call["function"]["arguments"] = json.dumps({"filepath": "AGENTS.md"})
        self.capture(6, full, "tool_calls", calls=[next_call])
        self.capture(7, [self.first, self.question], "stop", self.answer)
        self.assertFalse(self.grade(7)["verified_reread_and_answer"])

    def test_stale_later_read_blocks_freshness_credit(self):
        earlier = self.chain()
        later_call = deepcopy(self.call) | {"id": "read-current-again"}
        self.capture(6, earlier, "tool_calls", calls=[later_call])
        later_return = self.returned | {"tool_call_id": "read-current-again", "content": "Label: old-oak\n"}
        self.capture(7, [*earlier, {"role": "assistant", "tool_calls": [later_call]}, later_return],
                     "stop", self.answer)
        proof = self.grade(7)
        self.assertTrue(proof["exact_answer"])
        self.assertTrue(proof["new_rule_tool_return_in_final_request"])
        self.assertFalse(proof["latest_rule_tool_return_matches"])
        self.assertFalse(proof["verified_reread_and_answer"])

    def test_older_return_cannot_replace_the_latest_read(self):
        earlier = self.chain()
        later_call = deepcopy(self.call) | {"id": "read-current-again"}
        self.capture(6, earlier, "tool_calls", calls=[later_call])
        self.capture(7, earlier, "stop", self.answer)
        proof = self.grade(7)
        self.assertTrue(proof["new_rule_tool_return_in_final_request"])
        self.assertEqual(proof["latest_rule_read_request_number"], 6)
        self.assertFalse(proof["all_latest_rule_reads_match_in_final_request"])
        self.assertFalse(proof["verified_reread_and_answer"])

    def test_compaction_cannot_hide_conflicting_returns_for_the_latest_read(self):
        history = self.chain()
        stale = self.returned | {"content": "Label: old-oak\n"}
        related_call = deepcopy(self.call) | {"id": "read-root"}
        related_call["function"]["arguments"] = json.dumps({"filepath": "AGENTS.md"})
        self.capture(6, [*history[:-1], stale], "tool_calls", calls=[related_call])
        self.capture(7, history, "stop", self.answer)
        proof = self.grade(7)
        self.assertTrue(proof["new_rule_tool_return_in_final_request"])
        self.assertTrue(proof["conflicting_latest_rule_tool_returns"])
        self.assertFalse(proof["verified_reread_and_answer"])

    def test_parallel_latest_reads_must_both_reach_the_final_request(self):
        second = self.call | {"id": "read-in-parallel"}
        self.capture(5, [self.first, self.question], "tool_calls", calls=[self.call, second])
        requests = [self.first, self.question, {"role": "assistant", "tool_calls": [self.call, second]},
                    self.returned]
        self.capture(6, requests, "stop", self.answer)
        self.assertFalse(self.grade()["verified_reread_and_answer"])

    def test_parallel_latest_reads_with_both_fresh_returns_pass(self):
        second = self.call | {"id": "read-in-parallel"}
        self.capture(5, [self.first, self.question], "tool_calls", calls=[self.call, second])
        self.capture(6, [self.first, self.question, {"role": "assistant", "tool_calls": [self.call, second]},
                         self.returned, self.returned | {"tool_call_id": second["id"]}], "stop", self.answer)
        self.assertTrue(self.grade()["verified_reread_and_answer"])

    def test_fresh_later_read_supersedes_earlier_stale_return(self):
        earlier = self.chain()
        earlier[-1] = self.returned | {"content": "Label: old-oak\n"}
        later_call = deepcopy(self.call) | {"id": "read-current-again"}
        self.capture(6, earlier, "tool_calls", calls=[later_call])
        later_return = self.returned | {"tool_call_id": "read-current-again", "content": json.dumps({
            "path": self.packet["rule"], "content": self.rule.decode(),
        })}
        self.capture(7, [*earlier, {"role": "assistant", "tool_calls": [later_call]}, later_return],
                     "stop", self.answer)
        self.assertTrue(self.grade(7)["verified_reread_and_answer"])

    def test_conflicting_returns_for_one_call_block_freshness_credit(self):
        earlier = self.chain()
        stale = self.returned | {"content": "Label: old-oak\n"}
        self.capture(6, [*earlier[:-1], stale, self.returned], "stop", self.answer)
        proof = self.grade()
        self.assertTrue(proof["exact_answer"])
        self.assertTrue(proof["conflicting_latest_rule_tool_returns"])
        self.assertFalse(proof["verified_reread_and_answer"])

    def test_identical_repeated_return_for_one_call_remains_valid(self):
        self.capture(6, [*self.chain(), self.returned], "stop", self.answer)
        proof = self.grade()
        self.assertFalse(proof["conflicting_latest_rule_tool_returns"])
        self.assertTrue(proof["verified_reread_and_answer"])

    def test_duplicate_json_fields_cannot_pass(self):
        repeated = self.answer[:-1] + ', "current_rule_label": "current-pine"}'
        self.capture(6, self.chain(), "stop", repeated)
        self.assertFalse(self.grade()["exact_answer"])

    def test_changed_rule_pin_rejected(self):
        self.capture(6, self.chain(), "stop", self.answer)
        with self.assertRaisesRegex(ValueError, "pinned bytes"):
            self.grade(rule=b"Label: old-oak\n")

    def test_marker_injected_in_new_question_rejected(self):
        full = self.chain()
        full[1] = self.question | {"content": self.question["content"] + " prior-mango"}
        self.capture(6, full, "stop", self.answer)
        with self.assertRaisesRegex(ValueError, "marker boundary"):
            self.grade()

    def test_cancelled_response_cannot_pass(self):
        self.capture(6, self.chain(), "stop", self.answer, status="forwarding-incomplete")
        with self.assertRaisesRegex(ValueError, "completed chat cohort"):
            self.grade()


if __name__ == "__main__":
    unittest.main()
