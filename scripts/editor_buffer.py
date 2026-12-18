"""Reference states for a VS Code instruction read across save and undo."""

from dataclasses import dataclass

from scripts import editor_index as index
from scripts.continue_linked_rules import INDEX, require


@dataclass(frozen=True)
class Stage:
    """Record the expected file and open buffer independently."""

    name: str
    disk: str
    editor: str

    @property
    def dirty(self) -> bool:
        """Identify stages that can distinguish editor from disk."""
        return self.disk != self.editor

    def files(self) -> dict[str, bytes]:
        """Return every expected synthetic workspace file."""
        return index.sources(self.disk)

    def visible(self) -> str:
        """Return exact text expected in the visible editor."""
        return index.sources(self.editor)[INDEX].decode()


STAGES = (
    Stage("opened", "original", "original"),
    Stage("withdraw-draft", "original", "overwrite"),
    Stage("withdraw-saved", "overwrite", "overwrite"),
    Stage("restore-draft", "overwrite", "recreate"),
    Stage("restore-undone", "overwrite", "overwrite"),
)
SOURCES = ("original", "overwrite", "recreate")


def identify(text: str) -> str:
    """Accept the complete source with at most one omitted final line break."""
    require(isinstance(text, str), "non-text tool result")
    result = index.classify(text)
    require(result in SOURCES, "unexpected index body")
    return result
