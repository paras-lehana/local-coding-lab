"""Verify a frozen prompt against a single occupied llama.cpp context slot."""

from __future__ import annotations

from hashlib import sha256
import json


def verify_packet(
    props: dict,
    rendered: str,
    tokens: list[int],
    *,
    slot_tokens: int,
    expected_input_tokens: int,
    output_tokens: int,
    margin_tokens: int,
    expected_render_sha256: str,
    expected_vector_sha256: str,
) -> dict:
    """Verify the native slot, exact Unicode render and full integer token vector."""
    settings = props.get("default_generation_settings")
    observed_slot = settings.get("n_ctx") if isinstance(settings, dict) else None
    if (type(slot_tokens) is not int or slot_tokens <= 0
            or type(observed_slot) is not int or observed_slot != slot_tokens
            or type(props.get("total_slots")) is not int or props["total_slots"] != 1):
        raise ValueError("Context slot differs from the frozen single-slot profile")
    if (type(expected_input_tokens) is not int or expected_input_tokens <= 0
            or type(output_tokens) is not int or output_tokens <= 0
            or type(margin_tokens) is not int or margin_tokens < 0):
        raise ValueError("Invalid frozen input, output or margin budget")
    headroom = slot_tokens - expected_input_tokens - output_tokens - margin_tokens
    if headroom < 0:
        raise ValueError("Input, output and margin exceed the native slot")
    if (not isinstance(tokens, list) or len(tokens) != expected_input_tokens
            or any(type(value) is not int or value < 0 for value in tokens)):
        raise ValueError("Native tokenizer returned an invalid token vector")
    if not isinstance(rendered, str) or not rendered:
        raise ValueError("Native template returned an empty or invalid prompt")
    render_sha256 = sha256(rendered.encode("utf-8")).hexdigest()
    if render_sha256 != expected_render_sha256:
        raise ValueError("Native render differs from the frozen prompt")
    vector_sha256 = sha256(json.dumps(tokens, separators=(",", ":")).encode("ascii")).hexdigest()
    if vector_sha256 != expected_vector_sha256:
        raise ValueError("Native token IDs differ from the frozen vector")
    return {"slot_tokens": slot_tokens, "input_tokens": len(tokens),
            "slot_headroom_after_output_and_margin": headroom,
            "render_sha256": render_sha256, "token_vector_sha256": vector_sha256}
