"""Check screenshot result binding and unchanged-output grading."""

from base64 import b64encode
from hashlib import sha256
import json
import unittest

from scripts import grade_visual_diagnostics as vision


def encode(data):
    return json.dumps(data).encode("utf-8")


PROMPT = "Read the exact screenshot."
PNG = b"fixture image bytes"
EXPECTED = {"diagnostics": [{"code": "W7", "line": 1}], "build_commit": None}
BATCH_LOG = b"I decoding image batch 1/1, n_tokens_batch = 13\nI image decoded (batch 1/1) in 14 ms"
FINISHED = {"resumed": True, "owned_job_empty": True, "owned_process_exited": True,
            "cleanup_errors": []}


def capture(answer, *, supplied=True, finish="stop"):
    content = [{"type": "text", "text": PROMPT}]
    if supplied:
        content.append({"type": "image_url",
                        "image_url": {"url": "data:image/png;base64," + b64encode(PNG).decode()}})
    request = {"deadline": 5, "payload": {"stream": True, "cache_prompt": False,
                                        "messages": [{"role": "user", "content": content}]}}
    usage, timing = {"prompt_tokens": 55}, {"prompt_n": 55}
    response = {"choices": [{"message": {"content": answer}, "finish_reason": finish}],
                "benchmark": {"wall_seconds": 0.8, "error": None},
                "usage": usage, "timings": timing}
    events = [{"seconds": 0.3, "event": {"choices": [{"delta": {"content": answer}, "finish_reason": None}]}},
              {"seconds": 0.7, "event": {"choices": [{"delta": {}, "finish_reason": finish}]}},
              {"seconds": 0.8, "event": {"choices": [], "usage": usage, "timings": timing}}]
    files = {"request": encode(request), "response": encode(response),
             "job": encode(FINISHED), "rubric": encode({"expected": EXPECTED}),
             "log": BATCH_LOG if supplied else b"I slot stop processing",
             "events": b"\n".join(map(encode, events))}
    return files


def pins(files):
    return {key: sha256(value).hexdigest() for key, value in files.items()} | {
        "prompt_text": sha256(PROMPT.encode("utf-8")).hexdigest(),
        "image": sha256(PNG).hexdigest(),
    }


class ReviewTests(unittest.TestCase):
    def verify(self, files, supplied=True):
        return vision.review(files, pins(files), supplied=supplied)

    def test_present_and_omission_reach_separate_exact_results(self):
        present = self.verify(capture(json.dumps(EXPECTED)))
        omitted = self.verify(capture(json.dumps(vision.OMITTED), supplied=False), supplied=False)
        self.assertTrue(present["exact"])
        self.assertTrue(omitted["exact"])
        self.assertEqual(present["native_media"]["decoded_media_tokens"], 13)
        self.assertEqual(omitted["native_media"]["decoded_media_tokens"], 0)

    def test_fenced_result_remains_diagnostic(self):
        answer = "```json\n" + json.dumps(EXPECTED) + "\n```"
        grade = self.verify(capture(answer))
        self.assertFalse(grade["exact"])
        self.assertIsNone(grade["strict_result"])
        self.assertTrue(grade["unchanged_fence_diagnostic"]["exact"])
        self.assertIsNone(self.verify(capture(answer + "\nexample"))["unchanged_fence_diagnostic"])

    def test_json_typing_duplicate_keys_and_output_limit(self):
        wrong_types = self.verify(capture('{"diagnostics":[{"code":"W7","line":true}],"build_commit":null}'))
        self.assertEqual(wrong_types["strict_result"]["diagnostic_fields_correct"], 1)
        self.assertFalse(wrong_types["exact"])
        duplicate = self.verify(capture('{"diagnostics":[],"diagnostics":[],"build_commit":null}'))
        self.assertFalse(duplicate["strict_json_delivered"])
        self.assertIsNone(self.verify(capture(json.dumps(EXPECTED), finish="length"))["exact"])
        late = capture(json.dumps(EXPECTED))
        payload = json.loads(late["response"])
        payload["benchmark"]["wall_seconds"] = 5.001
        late["response"] = encode(payload)
        self.assertIsNone(self.verify(late)["exact"])

    def test_switching_artifacts_or_skipping_decode_cannot_score(self):
        files = capture(json.dumps(EXPECTED))
        fixed_pins = pins(files)
        files["response"] += b" "
        with self.assertRaisesRegex(ValueError, "digest"):
            vision.review(files, fixed_pins, supplied=True)
        files["log"] = BATCH_LOG.splitlines()[0]
        self.assertIsNone(self.verify(files)["exact"])
        files["job"] = encode(FINISHED | {"owned_job_empty": False})
        with self.assertRaisesRegex(ValueError, "closure"):
            self.verify(files)

    def test_mismatched_stream_or_image_leaves_no_grade(self):
        files = capture(json.dumps(EXPECTED))
        events = list(map(json.loads, files["events"].splitlines()))
        events[0]["event"]["choices"][0]["delta"]["content"] = "a different answer"
        files["events"] = b"\n".join(map(encode, events))
        self.assertIsNone(self.verify(files)["exact"])
        manifest = pins(files) | {"image": sha256(b"a different image").hexdigest()}
        with self.assertRaisesRegex(ValueError, "frozen"):
            vision.review(files, manifest, supplied=True)

    def test_stream_without_requested_usage_requires_timings_on_the_stop_event(self):
        answer = json.dumps(EXPECTED)
        files = capture(answer)
        response = json.loads(files["response"])
        response.pop("usage")
        events = [json.loads(line) for line in files["events"].splitlines()][:2]
        events[-1]["event"]["timings"] = response["timings"].copy()
        stream = "\n".join(map(json.dumps, events))
        self.assertFalse(vision.check_stream(stream, response, answer, 5))
        self.assertTrue(vision.check_stream(stream, response, answer, 5, require_usage=False))
        response["timings"]["prompt_n"] += 1
        self.assertFalse(vision.check_stream(stream, response, answer, 5, require_usage=False))
