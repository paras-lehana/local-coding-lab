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


if __name__ == '__main__':
    unittest.main()
