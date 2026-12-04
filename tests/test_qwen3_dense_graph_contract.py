"""Dense model identity/placement regressions; no native or model execution."""
from copy import deepcopy
import json
import unittest

from scripts import qwen3_dense_graph_contract as graph
from scripts import run_context_ladder_candidate as context


class DenseGraphTests(unittest.TestCase):
    def test_original06b_16k_binds_own_header_and_calibrated_cpu_budget(self):
        """The larger cache arm must not borrow the hybrid model's geometry."""
        profile = graph.profile_skeleton(graph.TINY_CPU_CONTROL)
        result = graph.validate_metadata(graph.reviewed_header(graph.TINY_ID), profile)
        self.assertIs(context.graph_contract(profile), graph)
        self.assertEqual(graph.profile_context(profile), 16384)
        self.assertEqual(result['source_expected_attention_kv_capacity_bytes'], 952*1024**2)
        self.assertEqual(result['source_expected_attention_kv_backend'], 'CPU')
        self.assertEqual(result['source_expected_recurrent_capacity_bytes'], 0)
        self.assertEqual(profile['load_min_commit_available_gib'], 3.5)
        self.assertEqual(profile['load_min_ram_free_gib'], 5.25)
        self.assertEqual(profile['runtime_variant']['id'], 'b11838-noprefetch-cpu-v1')
        graph.validate_native_probe(profile, {'prompt': graph.USER_PREFIX + graph.CLOSED_THINK})
        with self.assertRaises(ValueError):
            graph.validate_metadata(graph.reviewed_header(graph.MODEL_ID), profile)

    def test_original06b_legacy_2k_dispatch_and_budget_stay_independent(self):
        """Adding the identity must not silently reroute the old 2K experiment."""
        path = graph.ROOT / 'profiles/qwen3-0.6b-q8-cpu-subset-cpukv2k-off-no-repack.json'
        legacy = json.loads(path.read_text(encoding='utf-8-sig'))
        self.assertFalse(graph.accepts_profile(legacy))
        with self.assertRaisesRegex(ValueError, 'No reviewed graph contract'):
            context.graph_contract(legacy)
        self.assertEqual(legacy['load_min_commit_available_gib'], 2.25)
        self.assertEqual(legacy['working_set_limit_gib'], 1.75)
        with self.assertRaises(ValueError):
            graph.profile_context(legacy)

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

    def test_thinking_checkpoint_requires_its_own_header_and_open_prefix(self):
        """Same geometry cannot substitute another trained checkpoint's bytes."""
        profile = graph.profile_skeleton(graph.THINK_CONTROL)
        result = graph.validate_metadata(graph.reviewed_header(graph.THINK_ID), profile)
        self.assertEqual(result['tensor_review']['count'], 398)
        self.assertEqual(result['trained_thinking_mode'], 'thinking-only')
        self.assertEqual(result['source_expected_attention_kv_capacity_bytes'], 1224*1024**2)
        probe = graph.validate_native_probe(profile, {'prompt': graph.USER_PREFIX + graph.OPEN_THINK})
        self.assertIsNone(probe['enable_thinking'])
        self.assertIsNone(probe['reasoning_effort'])
        with self.assertRaises(ValueError):
            graph.validate_metadata(graph.reviewed_header(graph.INSTRUCT_ID), profile)
        for suffix in ('', graph.CLOSED_THINK):
            with self.subTest(suffix=suffix), self.assertRaises(ValueError):
                graph.validate_native_probe(profile, {'prompt': graph.USER_PREFIX + suffix})

    def test_cpu_instruct_keeps_context_cache_and_gpu_admission_unchanged(self):
        """The new CPU arm changes placement without weakening the GPU gate."""
        cpu = graph.profile_skeleton(graph.INSTRUCT_CPU_CONTROL)
        gpu = graph.profile_skeleton(graph.INSTRUCT_CONTROL)
        flags = cpu['args'].copy()
        flags.remove('--no-kv-offload')
        flags.remove('--no-op-offload')
        flags[flags.index('--gpu-layers') + 1] = '37'
        self.assertEqual(flags, gpu['args'])
        self.assertEqual(gpu['load_min_commit_available_gib'], 7.5)
        self.assertEqual(cpu['load_min_commit_available_gib'], 4.625)
        result = graph.validate_metadata(graph.reviewed_header(graph.INSTRUCT_ID), cpu)
        self.assertEqual(result['source_expected_attention_kv_backend'], 'CPU')
        self.assertEqual(result['source_expected_attention_kv_capacity_bytes'], 1224*1024**2)
        self.assertEqual(graph.profile_context(cpu), 16384)

    def test_new_controls_reject_changed_modes_and_self_reapproved_gates(self):
        """A matching ad hoc fingerprint cannot approve a different skeleton."""
        from unittest.mock import patch
        for control in (graph.THINK_CONTROL, graph.INSTRUCT_CPU_CONTROL,
                        graph.INSTRUCT_PARTIAL_CONTROL):
            for field, value in (('template_kwargs', {'enable_thinking': True}),
                                 ('load_min_commit_available_gib', 1)):
                profile = graph.profile_skeleton(control)
                profile[field] = value
                name = graph.control_contract(control)['profile']
                with self.subTest(control=control, field=field), patch.dict(
                        graph.PROFILE_FINGERPRINTS, {name: graph.fingerprint(profile)}):
                    with self.assertRaises(ValueError):
                        graph.profile_context(profile)

    def test_partial_thinking_places_kv_on_cpu_and_counts_output_in_gpu_layers(self):
        """Ten offloaded layers mean nine repeating blocks plus tied output."""
        profile = graph.profile_skeleton(graph.THINK_PARTIAL_CONTROL)
        result = graph.validate_metadata(graph.reviewed_header(graph.THINK_ID), profile)
        self.assertEqual(result['source_expected_attention_kv_backend'], 'CPU')
        self.assertEqual(result['source_expected_attention_kv_capacity_bytes'], 1224*1024**2)
        self.assertEqual(result['source_expected_gpu_repeating_blocks'], list(range(27, 36)))
        self.assertEqual(result['source_expected_gpu_tensor_storage_bytes'], 1064382976)
        self.assertEqual(result['source_expected_cpu_tensor_storage_bytes'], 2554987008)
        self.assertFalse(result['source_tensor_spans_are_runtime_allocations'])
        self.assertIs(context.graph_contract(profile), graph)
        probe = graph.validate_native_probe(profile, {'prompt': graph.USER_PREFIX + graph.OPEN_THINK})
        self.assertEqual(probe['trained_thinking_mode'], 'thinking-only')

    def test_partial_instruct_retains_own_header_and_plain_assistant(self):
        """The placement bundle does not exchange trained checkpoint or mode."""
        profile = graph.profile_skeleton(graph.INSTRUCT_PARTIAL_CONTROL)
        result = graph.validate_metadata(graph.reviewed_header(graph.INSTRUCT_ID), profile)
        self.assertEqual(result['source_expected_attention_kv_backend'], 'CPU')
        self.assertEqual(result['source_expected_attention_kv_capacity_bytes'], 1224*1024**2)
        self.assertEqual(result['source_expected_gpu_tensor_storage_bytes'], 1064382976)
        self.assertEqual(result['source_expected_cpu_tensor_storage_bytes'], 2554987008)
        self.assertEqual(graph.profile_context(profile), 16384)
        proof = graph.validate_native_probe(profile, {'prompt': graph.USER_PREFIX})
        self.assertIsNone(proof['reasoning_effort'])
        self.assertIsNone(proof['enable_thinking'])
        with self.assertRaises(ValueError):
            graph.validate_native_probe(profile, {'prompt': graph.USER_PREFIX + graph.OPEN_THINK})
        with self.assertRaises(ValueError):
            graph.validate_metadata(graph.reviewed_header(graph.THINK_ID), profile)
        self.assertEqual(graph.profile_skeleton(graph.INSTRUCT_CONTROL)['load_min_commit_available_gib'], 7.5)
        self.assertEqual(graph.profile_skeleton(graph.INSTRUCT_CPU_CONTROL)['load_min_ram_free_gib'], 9.25)

    def test_partial_placement_preserves_prior_cpu_and_gpu_gates(self):
        """An independent placement budget cannot change any historical gate."""
        partial = graph.profile_skeleton(graph.THINK_PARTIAL_CONTROL)
        self.assertEqual(partial['load_min_commit_available_gib'], 5.5)
        self.assertEqual(partial['load_min_ram_free_gib'], 8.0)
        self.assertEqual(graph.profile_skeleton(graph.THINK_CONTROL)['load_min_commit_available_gib'], 7.5)
        self.assertEqual(graph.profile_skeleton(graph.INSTRUCT_CPU_CONTROL)['load_min_ram_free_gib'], 9.25)
        changed = deepcopy(partial)
        changed['args'].remove('--no-kv-offload')
        with self.assertRaises(ValueError):
            graph.profile_context(changed)


if __name__ == '__main__':
    unittest.main()
