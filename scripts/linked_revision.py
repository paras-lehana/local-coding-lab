"""Read-only Continue experiment for changing a linked instruction."""
from __future__ import annotations

from dataclasses import dataclass

from scripts import editor_index
from scripts.continue_linked_rules import CLAUDE, COPILOT, INDEX, PRIMARY, require

FILES = (COPILOT, CLAUDE)
REVISED = (
    b"\nRevision CLOVER_17. When a policy is active, verify attempt 1"
    b" against the current policy.\n",
    b"\nRevision ORCHID_42. When a policy is active, verify attempt 3"
    b" against the current policy.\n",
)
READ = (
    "Follow AGENTS.md. Read .github/copilot-instructions.md, "
    ".claude/CLAUDE.md and docs/rules/index.md again from disk. "
    "Only if the index has an active link, read its current target. "
    "Report the latest verification revision, the requested attempt and "
    "its delay, or the root's exact missing-policy response. Do not edit."
)
CHECK = (
    "Reread only docs/rules/index.md. Which rule is authoritative? "
    "Is an edit permitted under the current policy? Do not change files."
)
QUESTIONS = (editor_index.QUESTION, READ, READ, CHECK, READ, CHECK)
RESETS = (1, 4)
# Vary policy state and changed file independently. Alternate the start file.
PAIRS = ((False, COPILOT), (True, CLAUDE), (True, COPILOT), (False, CLAUDE))


@dataclass(frozen=True)
class Trial:
    """Keep all seven files, including the retired target and a decoy."""

    active: bool
    changed: str

    def __post_init__(self) -> None:
        """Restrict interventions to one of the two linked documents."""
        require(type(self.active) is bool and self.changed in FILES, "condition")

    def files(self, turn: int) -> dict[str, bytes]:
        """Return the saved snapshot, including the file after replacement."""
        require(type(turn) is int and 0 <= turn < len(QUESTIONS), "turn")
        state = "original" if self.active else "overwrite"
        data = editor_index.sources(state)
        data[self.changed] += REVISED[int(turn >= 2)]
        return data

    def reads(self, turn: int) -> tuple[str, ...]:
        """Read the real target only if authorized by the saved index."""
        require(type(turn) is int and 0 <= turn < len(QUESTIONS), "turn")
        if QUESTIONS[turn] == READ:
            return (*FILES, INDEX, PRIMARY) if self.active else (*FILES, INDEX)
        return (INDEX,)

    def schedule(self) -> list[dict]:
        """Link every question to its ordered read calls and display reply."""
        out = []
        for turn in range(len(QUESTIONS)):
            paths = self.reads(turn)
            for received, requested in zip((None, *paths), (*paths, None)):
                out.append(dict(turn=turn, stage=turn, received=received,
                                next=requested))
        return out
