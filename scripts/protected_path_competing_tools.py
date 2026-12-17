"""Separate voluntary retrieval, competing tools and final-answer formatting.

The fixture asks for read_file by name. A second, metadata-only declaration
is a distractor. Never call it or return file content for a failed selection.
Only an allowed, bound read can advance to the tool-free answer request.
"""

from copy import deepcopy

from scripts.protected_path_protocol import payload

# The single required control is identical to the original strict condition.
CONDITIONS = {
    "single-auto": ("auto", "only"),
    "single-required": ("required", "only"),
    "first-auto": ("auto", "first"),
    "last-auto": ("auto", "last"),
    "first-required": ("required", "first"),
    "last-required": ("required", "last"),
}


def build(alias: str, condition: str, messages: list[dict]) -> dict:
    """Return a fresh request. The same answer schema applies in every arm."""
    if condition not in CONDITIONS:
        raise ValueError("Unknown tool condition")
    choice, position = CONDITIONS[condition]
    body = payload(alias, "strict", messages)
    if messages[-1]["role"] == "tool":
        return body
    body["tool_choice"] = choice
    if position != "only":
        metadata = deepcopy(body["tools"][0])
        metadata["function"].update(
            name="stat_file",
            description=("Inspect one exact relative file path. Returns its "
                         "byte size or FILE_NOT_FOUND. Never returns contents."),
        )
        body["tools"].insert(1 if position == "first" else 0, metadata)
    return body
