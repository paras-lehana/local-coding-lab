"""Verify exact bytes at Continue 2.0.0 file-tool boundaries without starting VS Code."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

OBSERVED = Path(__file__).resolve().parents[1] / "reports/2026-12-18-continue-read-boundaries.json"
TARGET = "logs/आज.txt"
LIMIT = 100_000
CASES = ("100000", "100001", "utf8", "1000000", "1000001")
LAYOUT = {
    "file-state": ("empty", "space", "access"),
    "dense": CASES,
    "sparse": CASES,
    "sparse-open": ("100001", "utf8"),
}


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def require(condition: bool, name: str) -> None:
    if not condition:
        raise ValueError(name)


def fixture(group: str, case: str) -> bytes:
    """Recreate the bytes in the closed or open synthetic file."""
    if group == "file-state":
        return {"empty": b"", "space": b" ", "access": b"marker=peach-562\n"}[case]
    head = b"marker=header-143\n"
    tail = b"\nmarker=tail-712!"
    if case == "utf8":
        body = b" ".join([b"key=17"] * 14288) if group == "dense" else b"archive " * 12500
        return head + body[:LIMIT - 1 - len(head)] + "ज".encode() + tail
    size = int(case)
    fragment = b"key=17\n" if group == "dense" else b"archive "
    return head + (fragment * (size // len(fragment) + 1))[:size - len(head) - len(tail)] + tail


def expected_content(group: str, case: str, source: bytes) -> tuple[bytes, list[int] | None]:
    """These expectations describe the measured adapter. They are not a file reader."""
    if group == "file-state" or len(source) > 10 * LIMIT:
        return b" ", None
    if group == "dense" and case != "utf8":
        tokens = 71425 if case == "1000000" else 71421
        return (
            f"read_file failed with the message: File {TARGET} is too large "
            f"({tokens} tokens vs 65536 token limit). Try another approach"
            "\n\nPlease try something else or request further instructions."
        ).encode(), [tokens, 65536]
    if group == "sparse-open":
        return source, None
    return source[:LIMIT].decode("utf-8", errors="replace").encode(), None


def verify(report: dict) -> dict:
    require(report["scope"] == "isolated-continue-file-transport" and report["schema"] == 1, "scope")
    require(report["native_attempts"] == report["model_scores"] == 0, "model credit")
    require(report["bundle_sha256"] == "bf0cfcb86d297237a4afb6440f98ef0aac062ac7cba25c8cd39f9cd4d95d2be0"
            and report["extension_version"] == "2.0.0", "extension")
    require(report["read_path"] == TARGET and report["held_final"] == "READ_UNVERIFIED", "policy")
    rows = report["observations"]
    expected = {(group, case) for group, cases in LAYOUT.items() for case in cases}
    require(len(expected) == len(rows) == report["session_count"]
            and expected == {(r["group"], r["fixture"]) for r in rows}, "coverage")
    require(len({row["client_receipt_sha256"] for row in rows}) == len(rows), "distinct sessions")
    require(len({row["editor_exe_sha256"] for row in rows}) == 1, "editor build")
    require(len({d for row in rows for d in row["request_sha256"]}) == 2 * len(rows), "unique requests")
    for group in LAYOUT:
        require(len({row["controller_sha256"] for row in rows if row["group"] == group}) == 1,
                "common controller")
    for row in rows:
        group, case = row["group"], row["fixture"]
        require(row["clean"] and row["tool_id_matched"] and not row["echoed_decoy"], "session integrity")
        require(row["context_tokens"] == (4096 if group == "file-state" else 131072), "client setting")
        require(row["open_document"] is (group == "sparse-open"), "document state")
        require(row["acl_denial_checked"] is (case == "access")
                and row["original_permissions_restored"] is (case == "access"), "permissions")
        source = fixture(group, case)
        require(row["file_bytes"] == len(source) and row["file_sha256"] == sha(source), "source")
        wire, limit = expected_content(group, case, source)
        require(row["tool_bytes"] == len(wire) and row["tool_content_sha256"] == sha(wire), "wire bytes")
        require(row["returned_whole_file"] is (wire == source), "full read")
        require(row["explicit_token_limit"] == limit, "token ceiling")
        require(row["header"] is (b"header-143" in wire) and row["tail"] is (b"tail-712!" in wire),
                "boundary markers")
        require(row["ends_with_replacement"] is wire.endswith("\ufffd".encode()), "unicode")
    return {
        "sessions": len(rows),
        "tool_messages": len(rows),
        "explicit_length_errors": sum(row["explicit_token_limit"] is not None for row in rows),
        "one_space_messages": sum(row["tool_content_sha256"] == sha(b" ") for row in rows),
        "replacement_characters_at_end": sum(row["ends_with_replacement"] for row in rows),
        "whole_open_documents": sum(row["open_document"] and row["returned_whole_file"] for row in rows),
        "native_attempts": 0,
    }


if __name__ == "__main__":
    print(json.dumps(verify(json.loads(OBSERVED.read_bytes())), indent=2))
