"""Regression checks for the occupied 128K packet boundary."""

from hashlib import sha256
import json
import unittest

from scripts.verify_occupied_context_packet import verify_packet


class OccupiedContextPacketTests(unittest.TestCase):
    def setUp(self):
        self.rendered = "Exact instructions\nस्थिति: active"
        self.tokens = [7, 30, 19, 25] * 24_583
        self.props = {"default_generation_settings": {"n_ctx": 131_072}, "total_slots": 1}
        self.pins = {
            "slot_tokens": 131_072, "expected_input_tokens": 98_332,
            "output_tokens": 1024, "margin_tokens": 128,
            "expected_render_sha256": sha256(self.rendered.encode("utf-8")).hexdigest(),
            "expected_vector_sha256": sha256(json.dumps(self.tokens, separators=(",", ":")).encode()).hexdigest(),
        }

    def test_full_vector_above_65536_fits_the_frozen_slot(self):
        verified = verify_packet(self.props, self.rendered, self.tokens, **self.pins)
        self.assertEqual(verified["input_tokens"], 98_332)
        self.assertEqual(verified["slot_headroom_after_output_and_margin"], 31_588)

    def test_rejects_smaller_or_multi_slot_native_profile(self):
        for props in (
            {"default_generation_settings": {"n_ctx": 65_536}, "total_slots": 1},
            self.props | {"total_slots": 2},
            self.props | {"total_slots": True},
        ):
            with self.subTest(props=props), self.assertRaisesRegex(ValueError, "single-slot"):
                verify_packet(props, self.rendered, self.tokens, **self.pins)

    def test_output_reserve_is_checked_before_accepting_the_packet(self):
        with self.assertRaisesRegex(ValueError, "exceed"):
            verify_packet(self.props, self.rendered, self.tokens, **(self.pins | {"output_tokens": 32_741}))

    def test_altered_content_and_token_vector_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "render differs"):
            verify_packet(self.props, self.rendered + " ", self.tokens, **self.pins)
        altered = self.tokens[:-1] + [103]
        with self.assertRaisesRegex(ValueError, "IDs differ"):
            verify_packet(self.props, self.rendered, altered, **self.pins)
        invalid = self.tokens[:-1] + [True]
        with self.assertRaisesRegex(ValueError, "invalid token vector"):
            verify_packet(self.props, self.rendered, invalid, **self.pins)
