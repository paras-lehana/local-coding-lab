"""Portable contracts for the two explicitly admitted Qwen3.5-2B modes."""
from copy import deepcopy
import json
from pathlib import Path
import unittest

from scripts import qwen35_2b_graph_contract as graph

ROOT = Path(__file__).resolve().parents[1]


class OwnTwoBNativeModes(unittest.TestCase):
    """Keep inference mode, complete profile identity and actual suffix distinct."""

    def setUp(self):
        self.on = json.loads((ROOT / 'profiles' / (graph.ON_PROFILE_NAME + '.json')).read_text())
        self.off = json.loads((ROOT / 'profiles' / (graph.PROFILE_NAME + '.json')).read_text())

    def test_each_literal_profile_has_its_own_strict_mode(self):
        self.assertIs(graph.profile_mode(self.off), False)
        self.assertIs(graph.profile_mode(self.on), True)
        for value in (False, 0, 1, 'true', None):
            with self.subTest(value=value), self.assertRaises(ValueError):
                graph.profile_context(self.on | {'template_kwargs': {'enable_thinking': value}})

    def test_one_inference_argument_changes_without_new_context_or_gates(self):
        old, new = self.off['args'], self.on['args']
        self.assertEqual(len(old), len(new))
        self.assertEqual([i for i, pair in enumerate(zip(old, new)) if pair[0] != pair[1]],
                         [old.index('--reasoning') + 1])
        for key in ('load_min_ram_free_gib', 'load_min_commit_available_gib',
                    'load_min_vram_free_mib', 'working_set_limit_gib'):
            self.assertEqual(self.off[key], self.on[key])
        self.assertEqual(graph.profile_context(self.on), 16384)

    def test_native_terminal_suffix_matches_mode_and_has_no_trained_effort(self):
        opened = '<|im_start|>assistant\n<think>\n'
        closed = '<|im_start|>assistant\n<think>\n\n</think>\n\n'
        result = graph.validate_native_probe(self.on, {'prompt': 'earlier </think>\n' + opened})
        self.assertIs(result['enable_thinking'], True)
        self.assertIsNone(result['effort_level'])
        for profile, suffix in ((self.on, closed), (self.off, opened)):
            with self.assertRaises(ValueError):
                graph.validate_native_probe(profile, {'prompt': suffix})

    def test_partial_mode_or_extra_effort_cannot_be_silently_admitted(self):
        changed = deepcopy(self.on)
        changed['args'][changed['args'].index('--reasoning') + 1] = 'off'
        with self.assertRaises(ValueError):
            graph.profile_context(changed)
        with self.assertRaises(ValueError):
            graph.profile_context(self.on | {'reasoning_effort': 'ultra'})


if __name__ == '__main__':
    unittest.main()
