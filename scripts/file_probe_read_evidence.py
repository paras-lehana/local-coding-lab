"""Bind file-probe tool responses to unambiguous read calls."""

from collections.abc import Collection
from typing import TypeGuard

from scripts.grade_indic_v1 import strict_json


ReadCall = tuple[str, str, str]


def valid_call_id(identifier: object) -> TypeGuard[str]:
    """Require a nonblank string without normalizing the original ID."""
    return isinstance(identifier, str) and bool(identifier.strip())


def parse_read_arguments(
    function: object, allowed: Collection[str],
) -> tuple[str, str] | None:
    """Return the original JSON arguments and their one literal path."""
    if not isinstance(function, dict) or function.get("name") != "read_file":
        return None
    arguments = function.get("arguments")
    if not isinstance(arguments, str):
        return None
    try:
        supplied = strict_json(arguments)
    except ValueError:
        return None
    if not isinstance(supplied, dict) or supplied.keys() != {"path"}:
        return None
    path = supplied["path"]
    if isinstance(path, str) and path in allowed:
        return arguments, path
    return None


def parse_read_call(call: object, allowed: Collection[str]) -> ReadCall | None:
    """Return an exact call signature for one allowed, literal file path."""
    if not isinstance(call, dict):
        return None
    identifier = call.get("id")
    if not valid_call_id(identifier):
        return None
    parsed = parse_read_arguments(call.get("function"), allowed)
    return (identifier, *parsed) if parsed is not None else None


def read_response_pairs(
    messages: list[dict], allowed: Collection[str],
) -> list[tuple[ReadCall, dict, str]]:
    """Find current-turn replies with uniquely assigned call and response IDs."""
    pending = {}
    calls_seen, replies_seen, ambiguous = set(), set(), set()
    pairs = []
    for message in messages:
        role = message.get("role")
        if role != "tool":
            pending.clear()
        if role == "assistant":
            calls = message.get("tool_calls")
            if not isinstance(calls, list):
                continue
            for call in calls:
                identifier = call.get("id") if isinstance(call, dict) else None
                if not valid_call_id(identifier):
                    continue
                if identifier in calls_seen:
                    ambiguous.add(identifier)
                calls_seen.add(identifier)
                signature = parse_read_call(call, allowed)
                if signature is not None:
                    pending[identifier] = signature, call
        elif role == "tool":
            identifier = message.get("tool_call_id")
            if not valid_call_id(identifier):
                continue
            if identifier in replies_seen:
                ambiguous.add(identifier)
            replies_seen.add(identifier)
            binding = pending.pop(identifier, None)
            content = message.get("content")
            if binding is not None and isinstance(content, str):
                signature, call = binding
                pairs.append((signature, call, content))
    return [pair for pair in pairs if pair[0][0] not in ambiguous]
