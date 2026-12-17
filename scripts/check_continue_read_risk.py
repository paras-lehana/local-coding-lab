"""Estimate Continue 2.0.0 closed-file exposure from the size of named local files."""
from __future__ import annotations

import argparse
import json
import stat
from pathlib import Path

from scripts.verify_continue_file_boundaries import LIMIT


def inspect_path(path: Path) -> dict:
    """Check metadata only. Actual token counts and read permissions remain unknown."""
    item = {"file": str(path), "bytes": None, "closed_read": "unverified"}
    try:
        info = path.lstat()
    except OSError:
        return item
    if not stat.S_ISREG(info.st_mode) or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
        return item
    size = info.st_size
    item["bytes"] = size
    if size == 0:
        item["closed_read"] = "empty-result-ambiguous"
    elif size > 10 * LIMIT:
        item["closed_read"] = "one-space-risk"
    elif size > LIMIT:
        item["closed_read"] = "prefix-only-risk"
    else:
        item["closed_read"] = "within-byte-limit"
    return item


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path, help="Explicit file names. No content is printed.")
    args = parser.parse_args()
    print(json.dumps({
        "scope": "Continue 2.0.0 read_file on closed local files. Token limits and access checks still apply.",
        "files": [inspect_path(path) for path in args.files],
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
