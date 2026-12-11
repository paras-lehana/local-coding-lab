import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from prepare_tandem_replay import ROUTE, SEEDS, frozen_inputs, packets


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
