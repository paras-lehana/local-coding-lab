"""Apply a final-answer budget only after exact synthetic file delivery."""

import json

from benchmark import read_fixture
from scripts.run_coding_candidate import require_reserve


BUDGET_CHANGES = {
    "reasoning-256": {"reasoning_budget_tokens": 256},
    "output-2048": {"max_tokens": 2048},
}


def exact_read_paths(messages: list[dict], sources: dict[str, str]) -> set[str]:
    """Find exact returns linked to unambiguous assistant read calls."""
    pending = {}
    delivered = {}
    seen = set()
    ambiguous = set()
    for message in messages:
        if message["role"] == "assistant":
            pending.clear()
            for call in message.get("tool_calls") or []:
                identifier = call["id"]
                if identifier in seen:
                    ambiguous.add(identifier)
                seen.add(identifier)
                function = call["function"]
                if function["name"] != "read_file":
                    continue
                try:
                    arguments = json.loads(function["arguments"])
                except (ValueError, TypeError):
                    continue
                if (isinstance(arguments, dict) and set(arguments) == {"path"}
                        and isinstance(arguments["path"], str)
                        and arguments["path"] in sources):
                    pending[identifier] = arguments["path"]
        elif message["role"] == "tool":
            identifier = message["tool_call_id"]
            if identifier in delivered:
                ambiguous.add(identifier)
            path = pending.pop(identifier, None)
            if path is not None and message["content"] == read_fixture(path, sources):
                delivered[identifier] = path
        else:
            pending.clear()
    return {path for key, path in delivered.items() if key not in ambiguous}


def budget_after_reads(
    payload: dict, sources: dict[str, str], arm: str,
    input_tokens: int, capacity: int,
) -> dict:
    """Preserve earlier tool requests and set just the selected budget."""
    if not sources or payload["max_tokens"] != 1024:
        raise ValueError("Expected a frozen file probe with a 1024-token budget")
    if "reasoning_budget_tokens" in payload:
        raise ValueError("The baseline already sets a reasoning ceiling")
    change = BUDGET_CHANGES[arm]
    if exact_read_paths(payload["messages"], sources) != sources.keys():
        return payload
    adjusted = payload | change
    require_reserve(input_tokens, adjusted["max_tokens"], capacity)
    return adjusted
