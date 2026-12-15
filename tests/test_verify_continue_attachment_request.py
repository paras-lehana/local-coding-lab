"""Controls for matched editor input and refusal to accept changed source."""

import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from verify_continue_attachment_request import make_request, mismatched_fields


class ContinueAttachmentRequestTests(unittest.TestCase):
    def setUp(self):
        self.request = make_request("lab-model")

    def test_wire_order_and_formatting_do_not_change_the_request(self):
        reordered = dict(reversed(self.request.items()))
        self.assertEqual(mismatched_fields(self.request, json.dumps(reordered, indent=4)), [])

    def test_indentation_change_inside_an_attachment_is_detected(self):
        changed = make_request("lab-model")
        text = changed["messages"][-1]["content"]
        changed["messages"][-1]["content"] = text.replace("    result =", "result =", 1)
        self.assertEqual(mismatched_fields(self.request, json.dumps(changed)), ["messages"])

    def test_prior_turn_and_nonmatching_settings_are_detected(self):
        changed = make_request("other-model")
        changed["messages"].insert(1, {"role": "user", "content": "Earlier chat"})
        changed["max_tokens"] = 384
        changed["tools"] = []
        changed.pop("cache_prompt")
        self.assertEqual(mismatched_fields(self.request, json.dumps(changed)),
                         ["cache_prompt", "max_tokens", "messages", "model", "tools"])

    def test_duplicate_request_field_is_rejected(self):
        body = '{"max_tokens": 384, ' + json.dumps(self.request)[1:]
        with self.assertRaisesRegex(ValueError, "Duplicate JSON request field"):
            mismatched_fields(self.request, body)


if __name__ == "__main__":
    unittest.main()
