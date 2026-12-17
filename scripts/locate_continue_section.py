"""Locate one ATX section in one approved Markdown file, without printing its text."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import stat
from pathlib import Path

from scripts.check_continue_span import assess

MAX_FILE = 4 * 1024 * 1024
MAX_SECTION = 8192
MAX_LINES = 80
ATX = re.compile(r"^ {0,3}(#{1,6})(?:[ \t]+(.*)|$)")
FENCE = re.compile(r"^ {0,3}(\x60{3,}|~{3,})(.*)$")


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_approved(root: Path, relative: str) -> bytes:
    """Read a named file under a trusted root. Never enumerate a directory."""
    if not relative or "\\" in relative or ":" in relative or "\x00" in relative:
        raise ValueError("Use a relative path with forward slashes")
    parts = relative.split("/")
    if any(p in {"", ".", ".."} or p.endswith((" ", ".")) for p in parts):
        raise ValueError("Invalid path segment")
    if not relative.lower().endswith((".md", ".markdown")):
        raise ValueError("Expected a Markdown source")
    base = root.resolve(strict=True)
    path = base
    for part in parts:
        path = path / part
        details = path.lstat()
        if stat.S_ISLNK(details.st_mode) or getattr(details, "st_file_attributes", 0) & 1024:
            raise ValueError("Linked paths are outside this check")
    if not path.resolve(strict=True).is_relative_to(base) or not stat.S_ISREG(details.st_mode):
        raise ValueError("Expected an ordinary file under the selected root")
    if details.st_nlink != 1 or details.st_size > MAX_FILE:
        raise ValueError("Linked or oversized file")
    with path.open("rb") as stream:
        data = stream.read(MAX_FILE + 1)
    if len(data) != details.st_size or path.stat().st_mtime_ns != details.st_mtime_ns:
        raise ValueError("File changed during the scan")
    return data


def headings(lines: list[str]) -> list[tuple[int, int, str]]:
    """Recognize plain ATX headings outside top-level fenced examples."""
    found = []
    opened = ""
    for number, line in enumerate(lines, 1):
        line = line.removesuffix("\r")
        fence = FENCE.match(line)
        if opened:
            if (fence and fence[1][0] == opened[0] and len(fence[1]) >= len(opened)
                    and not fence[2].strip()):
                opened = ""
            continue
        if fence:
            opened = fence[1]
            continue
        match = ATX.match(line)
        if match:
            text = re.sub(r"[ \t]+#+[ \t]*$", "", match[2] or "").strip()
            found.append((number, len(match[1]), text))
    if opened:
        raise ValueError("Unclosed fenced example")
    return found


def locate(source: bytes, title: str) -> dict:
    """Report an exact, unique section or a reason to avoid proposing an edit."""
    if not title.strip() or "\n" in title or "\r" in title or title != title.strip():
        raise ValueError("Use one unpadded title")
    if len(source) > MAX_FILE or b"\0" in source or b"\r" in source.replace(b"\r\n", b""):
        raise ValueError("Expected a bounded UTF-8 file with LF or CRLF endings")
    raw = source.split(b"\n")
    positions = headings(source.decode("utf-8-sig").split("\n"))
    hits = [(n, level) for n, level, text in positions if text == title]
    result = {"source_sha256": sha(source), "hits": len(hits), "title_sha256": sha(title.encode())}
    if len(hits) != 1:
        return dict(result, status="ambiguous" if hits else "missing")
    start, level = hits[0]
    end = next((n - 1 for n, depth, _ in positions if n > start and depth <= level), len(raw))
    while end > start and not raw[end - 1].strip():
        end -= 1
    if start == end:
        return dict(result, status="empty")
    span = b"\n".join(raw[start - 1:end])
    if end - start + 1 > MAX_LINES or len(span) > MAX_SECTION:
        return dict(result, status="oversize")
    return dict(result, status="ready", start=start, end=end, span_sha256=sha(span), size=len(span))


def verify(source: bytes, title: str, plan: dict, returned: bytes) -> str:
    """Validate both the file revision and the exact inclusive tool result."""
    if plan.get("source_sha256") != sha(source):
        return "changed"
    if plan.get("status") != "ready" or locate(source, title) != plan:
        return "invalid-plan"
    return assess(source, returned, plan["start"], plan["end"])["status"]


def main() -> int:
    """Print only a range and digests for the named file."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="Trusted workspace root")
    parser.add_argument("path", help="Approved, literal Markdown path relative to root")
    parser.add_argument("title", help="Exact heading text without leading hashes")
    args = parser.parse_args()
    try:
        result = locate(read_approved(args.root, args.path), args.title)
    except (OSError, ValueError):
        parser.error("Check path, size, UTF-8, heading and Markdown fences")
    print(json.dumps(result, sort_keys=True))
    return 0 if result["status"] == "ready" else 1


if __name__ == "__main__":
    raise SystemExit(main())
