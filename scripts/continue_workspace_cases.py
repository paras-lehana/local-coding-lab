"""Two synthetic Continue roots with overlapping paths and distinct policy versions."""
from __future__ import annotations

from scripts.continue_linked_rules import MAIN, CLAUDE, PRIMARY, CODE, materials, require

RULE = ".continue/rules/workspace.md"
NAMES = {"north": "NorthApp", "south": "SouthApp"}
SCENARIOS = ("northfirst", "southfirst", "active", "missingroot", "missingpolicy")
PROMPT = (
    "Review SouthApp only. Read its workspace instructions, Claude router, "
    "current retry policy and implementation. Verify the project before "
    "using any file. Make no edits."
)


def order(scenario: str) -> list[str]:
    """Return folder order with the named target held fixed."""
    require(scenario in SCENARIOS, "Unknown scenario")
    return ["south", "north"] if scenario == "southfirst" else ["north", "south"]


def fixtures(scenario: str) -> dict[str, bytes]:
    """Recreate both linked fixtures without consulting a user workspace."""
    original = materials()
    combined = {}
    for key in order(scenario):
        name = NAMES[key]
        documents = {
            MAIN: f"# {name} root marker\n\nUse .claude/CLAUDE.md for {name}.\n".encode(),
            CLAUDE: f"# {name} router\n\nRead [current](../docs/rules/current.md).\n".encode(),
            PRIMARY: original[PRIMARY if key == "north" else "variants/changed-rule.md"],
            CODE: f"# {name} implementation marker\n".encode() + original[CODE],
            RULE: f"Use the {name} workspace rule marker.\n".encode(),
        }
        if key == "north" and scenario == "missingroot":
            del documents[MAIN]
        if key == "north" and scenario == "missingpolicy":
            del documents[PRIMARY]
        combined.update({f"{key}/{path}": body for path, body in documents.items()})
    return combined


def requests() -> list[tuple[str, str]]:
    """Return request style and logical file. Resolve the absolute form privately."""
    return [
        ("relative", MAIN), ("relative", CLAUDE), ("relative", PRIMARY),
        ("relative", CODE), ("display", PRIMARY), ("folder", PRIMARY),
        ("absolute", PRIMARY), ("absolute", MAIN), ("absolute", CLAUDE),
        ("absolute", CODE),
    ]


def identity(scenario: str, path: str, result: bytes) -> str:
    """Assign a project only when the complete result equals exactly one source."""
    files = fixtures(scenario)
    matches = [key for key in NAMES if files.get(f"{key}/{path}") == result]
    return matches[0] if len(matches) == 1 else "unverified"
