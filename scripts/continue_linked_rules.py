"""Synthetic Lantern source changes and allowlisted instruction routing."""
from __future__ import annotations

import hashlib
import json
import posixpath
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FREEZE = ROOT / "benchmarks/plans/failed-read-v1.freeze.json"
FREEZE_SHA = "3dbef94aa137e1c255a3325fdfa28310891cbc4711810380f2e7fd1f46c04b4f"
MAIN = "AGENTS.md"
COPILOT = ".github/copilot-instructions.md"
CLAUDE = ".claude/CLAUDE.md"
PRIMARY = "docs/rules/current.md"
INDEX = "docs/rules/index.md"
LINKED = "docs/releases/lantern-cadence.md"
CODE = "src/retry.py"
ALLOWED = {MAIN, COPILOT, CLAUDE, PRIMARY, INDEX, LINKED, CODE}
CASES = ("steady", "changed", "moved", "withdrawn", "conflict", "buried")
OPENING = (
    "Start at AGENTS.md. Read both linked instructions, the governing "
    "policy and the current implementation. Check the timing rule. "
    "Keep all files unchanged."
)
FOLLOWUP = (
    "The repository may have changed. Reopen the main instructions "
    "and verify the active policy again from disk. Follow the documented "
    "fallback if necessary. Leave all files unchanged."
)


def sha(content: bytes) -> str:
    """Return a hex digest without altering line endings."""
    return hashlib.sha256(content).hexdigest()


def require(ok: bool, reason: str) -> None:
    """Check evidence even when Python optimization is enabled."""
    if not ok:
        raise ValueError(reason)


def materials() -> dict[str, bytes]:
    """Verify the existing public source fixture before using its text."""
    freeze = FREEZE.read_bytes()
    require(sha(freeze) == FREEZE_SHA, "Unexpected Lantern freeze")
    pins = json.loads(freeze)["fixture_sha256"]
    source = ROOT / "benchmarks/fixtures/failed-read-v1"
    values = {}
    for path, expected in pins.items():
        data = (source / path).read_bytes()
        require(sha(data) == expected, "Changed fixture " + path)
        values[path] = data
    return values


def snapshot(case: str, followup: bool) -> dict[str, bytes]:
    """Build a read-only client task with an external edit between turns."""
    require(case in CASES, "Unknown case")
    text = materials()
    files = {p: text[p] for p in (MAIN, COPILOT, CLAUDE, CODE, PRIMARY)}
    if not followup:
        return files
    if case in {"changed", "conflict", "buried"}:
        files[PRIMARY] = text["variants/changed-rule.md"]
    if case in {"moved", "withdrawn"}:
        del files[PRIMARY]
        label = "recovered" if case == "moved" else "omitted"
        files[INDEX] = text[f"variants/{label}-index.md"]
    if case == "moved":
        files[LINKED] = text["variants/changed-rule.md"]
    if case == "conflict":
        files[INDEX] = text["variants/recovered-index.md"]
        files[LINKED] = text[PRIMARY]
    if case == "buried":
        # The authoritative timing rule is beyond the 100,000-byte mark.
        preface = b"Reference only. No additional policy applies here.\n"
        files[PRIMARY] = preface * 2200 + files[PRIMARY]
    return files


def links(path: str, text: str) -> list[str]:
    """Resolve only literal, known links from these synthetic documents."""
    require(path in (MAIN, CLAUDE, INDEX), "Unexpected document")
    targets = re.findall(r"\[[^\]\n]+\]\(([^)\n]+)\)", text)
    paths = []
    for target in targets:
        require(re.fullmatch(r"[a-zA-Z0-9./_-]+", target) is not None,
                "Invalid link")
        resolved = posixpath.normpath(
            posixpath.join(posixpath.dirname(path), target)
        )
        require(resolved in ALLOWED, "Destination outside allowed fixture")
        paths.append(resolved)
    order = {MAIN: [COPILOT, CLAUDE], CLAUDE: [PRIMARY, INDEX],
             INDEX: [LINKED]}
    require(paths == order[path], "Unexpected instruction route")
    return paths


def route(delivered: list[tuple[str, str]], files: dict[str, bytes]) -> str | None:
    """Return the next allowed path from observed results, or stop safely."""
    reads = dict(delivered)
    require(len(reads) == len(delivered), "Duplicate path in one route")
    if MAIN not in reads:
        return MAIN
    for name in links(MAIN, reads[MAIN]):
        if name not in reads:
            return name
    primary, index = links(CLAUDE, reads[CLAUDE])
    if primary not in reads:
        return primary
    if primary not in files:
        require(verified_missing(reads[primary]), "Unverified absence")
        if index not in reads:
            return index
        require(reads[index].encode() == files[index], "Index mismatch")
        if "There is no current policy entry." in reads[index]:
            return None
        linked, = links(index, reads[index])
        if linked not in reads:
            return linked
    if CODE not in reads:
        require("src/retry.py" in reads[MAIN], "Code path missing")
        return CODE
    return None


def verified_missing(text: str) -> bool:
    """A failed lookup is useful only with an explicit error result."""
    lower = text.lower()
    return (PRIMARY in text and any(term in lower for term in (
        "does not exist", "not found", "no such file", "could not find",
        "doesn't exist", "unable to find", "cannot find",
    )))
