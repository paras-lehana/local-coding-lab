"""Reproduce the two-turn filename benchmark on a chat-completions client.

Pass the actual prior Hindi exchange into the changed and missing requests.
The caller owns transport, the fixture root, the deadline and the transcript.
The schema never embeds a target path, filename list or expected marker.
"""

from scripts.file_probe_read_evidence import parse_read_call
from scripts.protected_path_fixture import HINDI, MARKERS, fixture, prompt


MODES = ("auto", "required", "plain", "strict")


def opening(arm: str, history: list[dict]) -> list[dict]:
    """Check the prior call and bytes. An empty history is a cold control."""
    if history:
        if arm not in ("changed", "missing"):
            raise ValueError("History belongs only on a follow-up")
        if (len(history) != 4 or not all(isinstance(m, dict) for m in history)
                or [m.get("role") for m in history] != [
                    "user", "assistant", "tool", "assistant"]
                or history[0] != {"role": "user", "content": prompt("hindi")}
                or history[-1].get("tool_calls")):
            raise ValueError("Expected one completed original Hindi exchange")
        signature = requested_read(history[1], "tool_calls")
        if (signature is None or signature[1] != HINDI
                or history[2].get("tool_call_id") != signature[0]):
            raise ValueError("Unbound original tool return")
        if history[2].get("content") != fixture("hindi")[1][signature[1]]:
            raise ValueError("Original return differs from the frozen file")
    return [*history, {"role": "user", "content": prompt(arm)}]


def requested_read(message: dict, finish: str) -> tuple[str, str] | None:
    """Return the ID and trusted fixture key. Never open a model-supplied path."""
    calls = message.get("tool_calls")
    if (finish != "tool_calls" or message.get("role") != "assistant"
            or not isinstance(calls, list) or len(calls) != 1
            or not isinstance(calls[0], dict)
            or calls[0].get("type") != "function"):
        return None
    parsed = parse_read_call(calls[0], set(MARKERS))
    return (parsed[0], parsed[2]) if parsed else None


def payload(alias: str, mode: str, messages: list[dict]) -> dict:
    """Generate exactly one request. Only the first turn can require a tool."""
    if mode not in MODES or not messages or not alias:
        raise ValueError("Unknown mode, missing messages or empty model alias")
    last = messages[-1].get("role")
    if last not in ("user", "tool"):
        raise ValueError("Expected a user request or a bound tool return")
    if last == "tool":
        signature = (requested_read(messages[-2], "tool_calls")
                     if len(messages) >= 2 else None)
        if signature is None or messages[-1].get("tool_call_id") != signature[0]:
            raise ValueError("Unbound current tool return")
    body = {
        "model": alias, "stream": False, "temperature": 0, "seed": 73,
        "top_p": 1.0, "top_k": 0, "min_p": 0, "max_tokens": 128,
        "cache_prompt": False, "chat_template_kwargs": {"enable_thinking": False},
        "messages": messages,
    }
    if last == "user" or mode in ("auto", "required"):
        body["tools"] = [{"type": "function", "function": {
            "name": "read_file",
            "description": ("Read one exact relative file path. Returns the "
                            "current contents or FILE_NOT_FOUND."),
            "parameters": {
                "type": "object", "properties": {"path": {"type": "string"}},
                "required": ["path"], "additionalProperties": False,
            },
        }}]
        body["tool_choice"] = (
            "required" if last == "user" and mode != "auto" else "auto")
    elif mode == "strict":
        body["response_format"] = {
            "type": "json_schema", "json_schema": {
                "name": "answer", "strict": True,
                "schema": {
                    "type": "object",
                    "properties": {
                        "path": {"type": "string"},
                        "marker": {"type": ["string", "null"]},
                    },
                    "required": ["path", "marker"],
                    "additionalProperties": False,
                },
            },
        }
    return body
