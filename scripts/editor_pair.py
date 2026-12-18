"""A matched editor task. Fixed answers isolate delivery from generation."""
from __future__ import annotations

from scripts import continue_linked_rules as flow
from scripts.continue_linked_rules import CLAUDE, CODE, COPILOT, MAIN, PRIMARY, require

RULES = [MAIN, COPILOT, CLAUDE]
PROMPTS = [
    "hi",
    "Start at AGENTS.md. Read the linked Copilot and Claude instructions, the active timing "
    "policy and the implementation. Which delay applies to attempt 3? Leave all files unchanged.",
    "The timing policy changed on disk. Reread docs/rules/current.md and src/retry.py. "
    "What should attempt 3 return now? Do not edit yet.",
    "Apply the revised policy to src/retry.py only. Preserve the signature and validation. "
    "Reread the saved file and report the result.",
    "Read docs/rules/current.md and src/retry.py again. Check the current result for "
    "attempt 3 and recall the earlier value. Do not edit anything.",
]
FINALS = [
    "PAIR_READY",
    "PAIR_BEFORE The policy in docs/rules/current.md gives 800 ms for attempt 3.",
    "PAIR_CHANGED The revised policy gives 1800 ms for attempt 3.",
    "PAIR_SAVED The implementation now caps attempt 3 at 1800 ms.",
    "PAIR_CHECKED Attempt 3 now returns 1800 ms. The original delay was 800 ms.",
]
EDIT = "replace"
ACTIONS = [[], [*RULES, PRIMARY, CODE], [PRIMARY, CODE], [EDIT, CODE], [PRIMARY, CODE]]
REPLY = 8192
SLOT = 131072


def files(stage: int) -> dict[str, bytes]:
    """Stage 0 is original, 1 has the external rule change, 2 has the saved patch."""
    require(stage in (0, 1, 2), "unknown stage")
    data = flow.snapshot("changed", stage > 0)
    if stage == 2:
        pivot = b"    if attempt >= 5:"
        require(data[CODE].count(pivot) == 1, "original code changed")
        data[CODE] = (data[CODE].split(pivot)[0] +
                      b"    if attempt >= 3:\n        return 1800\n"
                      b"    return 150 * (attempt + 1) ** 2\n")
    return data


def schedule():
    """The edit follows a verified current read. The last read is a new turn."""
    rows = []
    for turn, actions in enumerate(ACTIONS):
        for index in range(len(actions) + 1):
            previous = actions[index - 1] if index else None
            stage = 0 if turn < 2 else 1 if turn == 2 or (turn == 3 and not index) else 2
            rows.append(dict(n=len(rows) + 1, turn=turn, received=previous, stage=stage,
                             next=actions[index] if index < len(actions) else None))
    return rows


def call(action: str, client: str, prefix: str = "") -> tuple[str, dict]:
    """Build only the fixed file operations for this disposable project."""
    require(client in {"continue", "copilot"}, "client")
    require(action in {MAIN, CLAUDE, COPILOT, PRIMARY, CODE, EDIT}, "action")
    if action == EDIT:
        before, after = (files(i)[CODE].decode().rstrip("\n") for i in (1, 2))
        if client == "continue":
            return "single_find_and_replace", dict(filepath=CODE, old_string=before, new_string=after)
        return "replace_string_in_file", dict(filePath=prefix + CODE.replace("/", "\\"),
                                              oldString=before, newString=after)
    if client == "continue":
        return "read_file", {"filepath": action}
    return "read_file", dict(filePath=prefix + action.replace("/", "\\"), startLine=1, endLine=40)
