import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from collect_tandem_replay_turn import analyze_turn, read_frozen_request
from prepare_tandem_replay import ROUTE, SEEDS, digest, frozen_inputs, packets


class TandemReplayPreparationTest(unittest.TestCase):
    def test_matched_edits_change_only_the_current_retry_field(self):
        question, sources = frozen_inputs()
        seen = set()
        for seed in SEEDS:
            with self.subTest(seed=seed):
                pair = packets(seed, question, sources)
                self.assertNotIn(pair["cold"], seen)
                seen.add(pair["cold"])
                self.assertEqual(pair["cold"].count(b"retries = 0"), 1)
                self.assertEqual(pair["cold"].replace(b"retries = 0", b"retries = 2"), pair["middle-edit"])
                request = json.loads(pair["cold"])
                self.assertEqual(request["seed"], seed)
                self.assertEqual(request["tool_choice"], "none")
                self.assertTrue(request["cache_prompt"])
                self.assertEqual(request["chat_template_kwargs"], {"enable_thinking": False})
                self.assertEqual(request["max_tokens"], 1024)

    def test_replay_keeps_all_six_tool_returns_and_their_paths(self):
        question, sources = frozen_inputs()
        pair = packets(SEEDS[0], question, sources)
        for label, raw in pair.items():
            with self.subTest(label=label):
                messages = json.loads(raw)["messages"]
                path_for_call = {
                    call["id"]: json.loads(call["function"]["arguments"])["path"]
                    for msg in messages for call in msg.get("tool_calls", [])
                }
                returned = {path_for_call[msg["tool_call_id"]]: msg["content"]
                            for msg in messages if msg["role"] == "tool"}
                expected = dict(sources)
                if label == "middle-edit":
                    expected[ROUTE] = expected[ROUTE].replace("retries = 0\n", "retries = 2\n", 1)
                self.assertEqual(returned, expected)

    def test_declared_hash_cannot_substitute_new_request_bytes(self):
        seed = SEEDS[0]
        raw = packets(seed, *frozen_inputs())["cold"]
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            packet = directory / f"seed-{seed}-cold.json"
            manifest = directory / "manifest.json"
            for candidate in (raw, raw + b"\n"):
                packet.write_bytes(candidate)
                manifest.write_text(json.dumps({"seeds": {str(seed): {"repeat": {
                    "file": packet.name, "sha256": digest(candidate),
                }}}}), encoding="utf-8")
                if candidate == raw:
                    self.assertEqual(read_frozen_request(directory, seed, "repeat"), raw)
                else:
                    with self.assertRaisesRegex(ValueError, "frozen replay"):
                        read_frozen_request(directory, seed, "repeat")

    def test_cache_reuse_controls_separate_from_answer_completion(self):
        reply = {"finish_reason": "stop", "content": "{}", "usage": {
            "prompt_tokens": 2125, "prompt_tokens_details": {"cached_tokens": 1254}},
            "timings": {"cache_n": 1254, "prompt_n": 871}}
        self.assertTrue(analyze_turn("middle-edit", reply)["matches_token_controls"])
        cold = analyze_turn("cold", reply)
        self.assertTrue(cold["complete_final"])
        self.assertFalse(cold["matches_token_controls"])
        reply["usage"]["prompt_tokens_details"]["cached_tokens"] = 1255
        reply["timings"].update(cache_n=1255, prompt_n=870)
        self.assertFalse(analyze_turn("middle-edit", reply)["matches_token_controls"])
        self.assertTrue(analyze_turn("repeat", reply)["matches_token_controls"])
        reply["finish_reason"] = "length"
        self.assertFalse(analyze_turn("repeat", reply)["complete_final"])
        reply["timings"]["draft_n"] = 1
        self.assertFalse(analyze_turn("repeat", reply)["matches_token_controls"])
