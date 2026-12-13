"""Apply a final-answer budget only after exact synthetic file delivery."""

from benchmark import read_fixture
from scripts.file_probe_read_evidence import read_response_pairs
from scripts.run_coding_candidate import require_reserve


BUDGET_CHANGES = {
    "reasoning-256": {"reasoning_budget_tokens": 256},
    "output-2048": {"max_tokens": 2048},
}


def exact_read_paths(messages: list[dict], sources: dict[str, str]) -> set[str]:
    """Find exact returns linked to unambiguous assistant read calls."""
    pairs = read_response_pairs(messages, sources)
    return {
        path for (_, _, path), _, content in pairs
        if content == read_fixture(path, sources)
    }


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
