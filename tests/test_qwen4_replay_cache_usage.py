"""Check the native replay's treatment of a measured cold or warm cache count."""
import unittest

from scripts.replay_qwen4_file_final import native_usage


def packet(cache_prompt):
    return {"label": "measured", "request": {"cache_prompt": cache_prompt},
            "render": {"input_tokens": 1765, "prefix_tokens_with_staged_warm_primer": 1151}}


def turn(cached, prompt=1765):
    return {"usage": {"prompt_tokens": prompt, "prompt_tokens_details": {"cached_tokens": cached}}}


class ReplayCacheUsage(unittest.TestCase):
    def test_original_warm_arm_requires_reuse(self):
        with self.assertRaisesRegex(ValueError, "outside the staged primer"):
            native_usage(packet(True), turn(0))
        self.assertEqual(native_usage(packet(True), turn(1151)), turn(1151)["usage"])

    def test_separate_cpu_diagnostic_can_record_a_miss(self):
        self.assertEqual(native_usage(packet(True), turn(0), allow_warm_cache_miss=True),
                         turn(0)["usage"])
        for cached in (-1, 1153):
            with self.subTest(cached=cached), self.assertRaises(ValueError):
                native_usage(packet(True), turn(cached), allow_warm_cache_miss=True)

    def test_cold_reuse_or_changed_input_remains_invalid(self):
        with self.assertRaisesRegex(ValueError, "cold request reused"):
            native_usage(packet(False), turn(1), allow_warm_cache_miss=True)
        with self.assertRaisesRegex(ValueError, "calibrated input"):
            native_usage(packet(True), turn(0, 1766), allow_warm_cache_miss=True)
