"""Finite request-cap regressions; no native or generated code execution."""
from copy import deepcopy
from types import SimpleNamespace
import unittest

from experiments.flint import collect_coding as collector
from scripts import qwen3_dense_graph_contract as graph
from scripts import run_coding_candidate as controller


class CodingReasoningBudgetTests(unittest.TestCase):
    def options(self, **changes):
        values = dict(reasoning_budget_tokens=512, max_tokens=2048, seed=73,
                      temperature=0.0, deadline=1200.0, extended_diagnostic=False,
                      tasks='ttl_lru,js_merge', greeting_max_tokens=1024)
        return SimpleNamespace(**(values | changes))

    def test_optional_budget_preserves_default_wire_and_original_object(self):
        original = {'model':'own','messages':[],'max_tokens':2048}
        before = deepcopy(original)
        self.assertEqual(collector.apply_reasoning_budget(original,None),before)
        self.assertEqual(collector.apply_reasoning_budget(original,512),
                         before | {'reasoning_budget_tokens':512})
        self.assertEqual(original,before)
        for bad in (True,512.0,'512',1024,-1):
            with self.subTest(value=bad), self.assertRaises(ValueError):
                collector.apply_reasoning_budget(original,bad)

    def test_cap_requires_own_native_on_with_equal_frozen_budgets(self):
        profile = graph.profile_skeleton('gpu16k-f16-on')
        self.assertEqual(controller.reasoning_budget_option(self.options(),profile),512)
        for change in ({'max_tokens':4096},{'deadline':600.0},{'temperature':True},
                       {'seed':74},{'greeting_max_tokens':64},{'tasks':'intervals'},
                       {'extended_diagnostic':True}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                controller.reasoning_budget_option(self.options(**change),profile)
        with self.assertRaises(ValueError):
            controller.reasoning_budget_option(self.options(),graph.profile_skeleton('gpu16k-f16-off'))

    def test_full12_and_selected_pair_are_explicit_cap_scopes(self):
        self.assertEqual(controller.reasoning_budget_option(self.options(
            tasks=','.join(sorted(controller.BUDGET_FULL12)))),512)
        self.assertIsNone(controller.reasoning_budget_option(SimpleNamespace()))
        for tasks in ('ttl_lru','ttl_lru,ttl_lru','ttl_lru,js_merge,unknown'):
            with self.subTest(tasks=tasks), self.assertRaises(ValueError):
                controller.reasoning_budget_option(self.options(tasks=tasks))

    def test_trained_thinking_cap_cannot_be_used_for_instruct_or_wrong_mode(self):
        """The additional request arm is bound to the exact trained model."""
        profile = graph.profile_skeleton(graph.THINK_CONTROL)
        self.assertEqual(controller.reasoning_budget_option(self.options(), profile), 512)
        self.assertIsNone(controller.reasoning_budget_option(
            self.options(reasoning_budget_tokens=None), profile))
        for altered in (dict(profile, template_kwargs={'enable_thinking': True}),
                        dict(profile, qwen3_dense_control='gpu16k-f16-on'),
                        graph.profile_skeleton(graph.INSTRUCT_CONTROL),
                        graph.profile_skeleton(graph.INSTRUCT_CPU_CONTROL)):
            with self.assertRaises(ValueError):
                controller.reasoning_budget_option(self.options(), altered)


if __name__=='__main__':
    unittest.main()
