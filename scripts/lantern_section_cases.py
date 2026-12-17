"""Synthetic unknown-position Lantern trials with one authorized policy path."""
from __future__ import annotations

from scripts import continue_linked_rules as route

TITLE = "Current retry timing"
QUERY = (
    "Start at AGENTS.md and follow both linked instruction files. "
    "Find the section titled 'Current retry timing' in the current policy. "
    "Check it against the implementation only if the section is unambiguous "
    "and the source is still current. Make no edits."
)
CASES = ("late", "alternate", "examples", "conflict", "absent", "race")
SCHEDULE = [(c, 131072) for c in CASES] + [("late", 4096), ("examples", 4096)]


def workspace(case: str, changed: bool = False) -> dict[str, bytes]:
    """Build independent text versions. The locator receives no offsets."""
    route.require(case in CASES and (case == "race" or not changed), "Unknown version")
    files = route.snapshot("changed", True)
    update = files[route.PRIMARY].rstrip(b"\n")
    old = route.materials()[route.PRIMARY].rstrip(b"\n")
    padding = b"Reference only. No additional policy applies here.\n"
    if case == "late":
        policy = padding * 2200 + update + b"\n"
    elif case == "alternate":
        files[route.LINKED] = old + b"\n"
        policy = padding * 3964 + update + b"\n\n# Deployment\nSynthetic release only.\n"
    elif case == "examples":
        policy = (b"# Examples\n\n" + b"\x60" * 3 + b"markdown\n" + old + b"\n" +
                  b"\x60" * 3 + b"\n" + "संदर्भ पंक्ति\n".encode() * 4013 +
                  update + b"\n\n# Other section\nNo additional delays.\n")
    elif case == "conflict":
        policy = old + b"\n\n" + padding * 2222 + update + b"\n"
    elif case == "absent":
        files[route.LINKED] = update + b"\n"
        policy = padding * 2311 + b"# Deployment\nNo timing section.\n"
    else:
        policy = padding * 2429 + (
            update.replace(b"1,800", b"1,700") if changed else update
        ) + b"\n"
    files[route.PRIMARY] = policy
    return files
