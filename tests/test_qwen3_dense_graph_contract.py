"""Dense model identity/placement regressions; no native or model execution."""
from copy import deepcopy
import unittest

from scripts import qwen3_dense_graph_contract as graph
from scripts import run_context_ladder_candidate as context


class DenseGraphTests(unittest.TestCase):
    def test_native_dense_header_has_own_geometry_and_capacity(self):
        for control, device in (('gpu16k-f16-off', 'CUDA0'), ('cpu16k-f16-off', 'CPU')):
            profile = graph.profile_skeleton(control)
            result = graph.validate_metadata(graph.reviewed_header(graph.MODEL_ID), profile)
            self.assertEqual(result['source_expected_attention_kv_capacity_bytes'], 1792*1024**2)
            self.assertEqual(result['source_expected_attention_kv_backend'], device)
            self.assertEqual(result['source_expected_recurrent_capacity_bytes'], 0)
            self.assertEqual(result['tensor_review']['count'], 310)
            self.assertIs(context.graph_contract(profile), graph)

    def test_hybrid_model_header_cannot_authorize_dense_weights(self):
        profile = graph.profile_skeleton('gpu16k-f16-off')
        header = deepcopy(graph.reviewed_header(graph.MODEL_ID))
        header['general.architecture'] = 'qwen35'
        with self.assertRaises(ValueError):
            graph.validate_metadata(header, profile)

    def test_tensor_identity_corruption_is_rejected(self):
        profile = graph.profile_skeleton('gpu16k-f16-off')
        header = deepcopy(graph.reviewed_header(graph.MODEL_ID))
        header['tensors'][5]['type'] = 0
        with self.assertRaises(ValueError):
            graph.validate_metadata(header, profile)

    def test_changed_resource_gate_is_not_an_approved_profile(self):
        profile = graph.profile_skeleton('gpu16k-f16-off')
        profile['load_min_commit_available_gib'] = 6
        with self.assertRaises(ValueError):
            graph.profile_context(profile)

    def test_unknown_trained_identity_cannot_reuse_small_dense_authority(self):
        profile = graph.profile_skeleton('gpu16k-f16-off')
        profile['model'] = 'qwen3-4b-instruct2507-q6'
        with self.assertRaises(ValueError):
            graph.profile_context(profile)

    def test_open_thinking_prefix_cannot_attest_thinking_off(self):
        profile = graph.profile_skeleton('gpu16k-f16-off')
        with self.assertRaises(ValueError):
            graph.validate_native_probe(profile, {'prompt': graph.USER_PREFIX + '<think>\n'})

    def test_on_uses_own_plain_prefix_and_rejects_borrowed_or_closed_blocks(self):
        profile = graph.profile_skeleton('gpu16k-f16-on')
        observed = graph.validate_native_probe(profile, {'prompt': graph.USER_PREFIX})
        self.assertTrue(observed['enable_thinking'])
        self.assertIsNone(observed['reasoning_effort'])
        for suffix in ('<think>\n', graph.CLOSED_THINK, 'extra'):
            with self.subTest(suffix=suffix), self.assertRaises(ValueError):
                graph.validate_native_probe(profile, {'prompt': graph.USER_PREFIX + suffix})

    def test_on_changes_only_mode_in_native_args_without_lowering_gates(self):
        before = graph.profile_skeleton('gpu16k-f16-off')
        after = graph.profile_skeleton('gpu16k-f16-on')
        flags = before['args'].copy()
        flags[flags.index('--reasoning') + 1] = 'on'
        self.assertEqual(after['args'], flags)
        self.assertEqual(after['template_kwargs'], {'enable_thinking': True})
        for key in before:
            if key.startswith(('load_min_', 'stop_')) or key.startswith('working_set_'):
                self.assertEqual(after[key], before[key])
        self.assertEqual(graph.profile_context(after), 16384)
        self.assertIs(context.graph_contract(after), graph)

    def test_both_off_complete_profile_fingerprints_remain_exact(self):
        self.assertEqual(graph.fingerprint(graph.profile_skeleton('gpu16k-f16-off')),
                         'c336b651bb00a30bd4445e406992eed7406da506f30cd2e42e8346bd767f572a')
        self.assertEqual(graph.fingerprint(graph.profile_skeleton('cpu16k-f16-off')),
                         'f3020b345cee31f879f783a95bc2991bdd37426968a77848c7d88de01f8dc726')

    def test_distinct_instruct_header_and_q8_cache_are_bound(self):
        profile = graph.profile_skeleton(graph.INSTRUCT_CONTROL)
        header = graph.reviewed_header(graph.INSTRUCT_ID)
        result = graph.validate_metadata(header, profile)
        self.assertEqual(result['tensor_review']['count'], 398)
        self.assertEqual(result['source_expected_attention_kv_capacity_bytes'], 1224*1024**2)
        self.assertFalse(result['trained_thinking_switch_supported'])
        self.assertIs(context.graph_contract(profile), graph)
        self.assertEqual(graph.profile_context(profile), 16384)

    def test_instruct_has_own_plain_renderer_and_no_effort_switch(self):
        profile = graph.profile_skeleton(graph.INSTRUCT_CONTROL)
        result = graph.validate_native_probe(profile, {'prompt': graph.USER_PREFIX})
        self.assertIsNone(result['enable_thinking'])
        self.assertIsNone(result['reasoning_effort'])
        with self.assertRaises(ValueError):
            graph.validate_native_probe(profile, {'prompt': graph.USER_PREFIX + graph.CLOSED_THINK})

    def test_instruct_and_original_model_headers_cannot_be_exchanged(self):
        profile = graph.profile_skeleton(graph.INSTRUCT_CONTROL)
        with self.assertRaises(ValueError):
            graph.validate_metadata(graph.reviewed_header(graph.MODEL_ID), profile)
        profile['template_kwargs'] = {'enable_thinking': True}
        with self.assertRaises(ValueError):
            graph.profile_context(profile)


if __name__ == '__main__':
    unittest.main()
