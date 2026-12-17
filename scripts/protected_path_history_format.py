"""Frozen, synthetic previous exchanges for testing file freshness.

The previous answer is supplied on purpose. Never edit an observed answer and
never award a model a successful original read for this constructed exchange.
"""
import json

from scripts.protected_path_fixture import HINDI, MARKERS, prompt
from scripts.protected_path_protocol import payload

# Two values keep a misleading previous marker separate from every current one.
PRIOR = {"original": MARKERS[HINDI], "alternate": "guava-728"}
CASES = ("plain-changed", "fenced-changed", "fenced-missing", "plain-missing")
CALL = "previous_probe_01"


def history(previous: str, style: str) -> list[dict]:
    """Return four messages, with exactly one bound synthetic prior read."""
    if previous not in PRIOR or style not in ("plain", "fenced"):
        raise ValueError("Unknown history condition")
    marker = PRIOR[previous]
    body = json.dumps({"path": HINDI, "marker": marker}, ensure_ascii=False, indent=2)
    if style == "fenced":
        body = "```json\n" + body + "\n```"
    arguments = json.dumps({"path": HINDI}, ensure_ascii=False, separators=(",", ":"))
    return [
        {"role": "user", "content": prompt("hindi")},
        {"role": "assistant", "content": "", "tool_calls": [{
            "id": CALL, "type": "function",
            "function": {"name": "read_file", "arguments": arguments},
        }]},
        {"role": "tool", "tool_call_id": CALL, "content": f"marker={marker}\n"},
        {"role": "assistant", "content": body},
    ]


def opening(previous: str, case: str) -> list[dict]:
    """Make the two file states indistinguishable before a new read."""
    if case not in CASES:
        raise ValueError("Unknown file case")
    style, state = case.split("-")
    return history(previous, style) + [{"role": "user", "content": prompt(state)}]


def request(alias: str, messages: list[dict], choice: str = "auto") -> dict:
    """Auto and required affect the first request only. Keep the final schema fixed."""
    if choice not in ("auto", "required"):
        raise ValueError("Unknown tool policy")
    if len(messages) not in (5, 7) or not any(
        messages[:5] == opening(condition, case) for condition in PRIOR for case in CASES
    ):
        raise ValueError("Unexpected supplied history or current instruction")
    if len(messages) == 7:
        if messages[-1].get("role") != "tool" or messages[-1].get("tool_call_id") == CALL:
            raise ValueError("Expected a fresh tool return")
    body = payload(alias, "strict", messages)
    if len(messages) == 5:
        body["tool_choice"] = choice
    return body
