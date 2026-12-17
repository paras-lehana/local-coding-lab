"""Compare raw UTF-8 tool content with a known local source version. Print no file text."""
from __future__ import annotations

import argparse
import json
import stat
from pathlib import Path


def assess(source: bytes, returned: bytes, start: int, end: int) -> dict:
    """Lines are one-based and inclusive. No stripping or newline normalization."""
    if type(start) is not int or type(end) is not int or not 1 <= start <= end:
        raise ValueError("Use positive line numbers in ascending order")
    source.decode("utf-8")
    returned.decode("utf-8")
    lines = source.split(b"\n")
    report = {"start": start, "end": end, "source_lines": len(lines), "received_bytes": len(returned),
              "verified": False}
    if end > len(lines):
        return dict(report, status="outside-source")
    expected = b"\n".join(lines[start - 1:end])
    report["expected_bytes"] = len(expected)
    if not expected.strip():
        return dict(report, status="blank-unverified")
    if returned == expected:
        return dict(report, status="exact", verified=True)
    if start == end and returned == b"\n" + expected:
        return dict(report, status="extra-leading-lf")
    return dict(report, status="mismatch")


def read_regular(path: Path) -> bytes:
    """Use only explicitly named regular files. Do not follow a final link or reparse point."""
    metadata = path.lstat()
    if not stat.S_ISREG(metadata.st_mode) or getattr(metadata, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
        raise ValueError("Expected a regular file")
    return path.read_bytes()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Trusted saved file or exact snapshot of the intended buffer")
    parser.add_argument("returned", type=Path, help="Raw UTF-8 tool content without outer JSON or an added newline")
    parser.add_argument("start", type=int)
    parser.add_argument("end", type=int)
    args = parser.parse_args()
    try:
        result = assess(read_regular(args.source), read_regular(args.returned), args.start, args.end)
    except (OSError, ValueError):
        parser.error("Check the positive range and readable UTF-8 input files")
    print(json.dumps(result))
    return 0 if result["verified"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
