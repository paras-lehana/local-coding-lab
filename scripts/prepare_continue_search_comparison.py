"""Create an opt-in, isolated Windows Continue search control for a pinned build.

Pass a local extension directory and a fresh destination outside installed
extension directories. The source is never edited. This does not launch Code.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import stat
from pathlib import Path

NAME = "continue.continue-2.0.0-win32-x64"
BUNDLE = "out/extension.js"
PINS = {
    "package.json": "d857263a7062cd9d192ea8d2fd2dd5be962e3990340fab9cfe6860d73dbec772",
    BUNDLE: "bf0cfcb86d297237a4afb6440f98ef0aac062ac7cba25c8cd39f9cd4d95d2be0",
    "out/node_modules/@vscode/ripgrep/bin/rg.exe":
        "5075519d24e22733aacdddd218c7023fc94c49150397e1eda5c4f6b866c3174e",
}
CONTROL_SHA256 = "4d8851ac4b560b3479a9d0e5a1ad313ed1f5a4f658797082b8c5af784fd925fc"
OFFSET = 55801636
ADDED = b'"--path-separator", "/", '


def digest(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def control_bundle(original: bytes) -> bytes:
    if hashlib.sha256(original).hexdigest() != PINS[BUNDLE]:
        raise ValueError("Continue bundle differs from the tested build")
    if not original.startswith(b'"--heading",', OFFSET):
        raise ValueError("Search argument position changed")
    updated = original[:OFFSET] + ADDED + original[OFFSET:]
    if hashlib.sha256(updated).hexdigest() != CONTROL_SHA256:
        raise ValueError("Unexpected control digest")
    return updated


def inventory(root: Path) -> dict[str, str]:
    """Only copy real files and directories. Refuse links and Windows reparse points."""
    result = {}
    pending = [root]
    while pending:
        path = pending.pop()
        entry = path.lstat()
        if getattr(entry, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
            raise ValueError("Reparse point in extension")
        if stat.S_ISDIR(entry.st_mode):
            pending.extend(path.iterdir())
        elif stat.S_ISREG(entry.st_mode):
            result[path.relative_to(root).as_posix()] = digest(path)
        else:
            raise ValueError("Link or special file in extension")
    return result


def prepare(source: Path, destination: Path) -> dict:
    """Create a separate extensions directory only after checking the source."""
    if destination.exists() or destination.is_symlink():
        raise FileExistsError("Choose a new comparison directory")
    root = source.resolve(strict=True)
    if destination.resolve().is_relative_to(root):
        raise ValueError("Comparison directory must be outside the source")
    if source.name != NAME:
        raise ValueError("Expected the Windows Continue 2.0.0 extension folder")
    pins = inventory(source)
    if any(pins.get(k) != v for k, v in PINS.items()):
        raise ValueError("Source does not match the Windows build under study")
    code = control_bundle((source / BUNDLE).read_bytes())
    destination.mkdir(exist_ok=False)
    target = destination / NAME
    shutil.copytree(source, target, symlinks=True)
    if inventory(target) != pins:
        raise ValueError("Copy differs from the reviewed source")
    (target / BUNDLE).write_bytes(code)
    if inventory(target) != (pins | {BUNDLE: CONTROL_SHA256}) or inventory(source) != pins:
        raise ValueError("File inventory mismatch. Do not launch this copy")
    return {"source_unchanged": True, "files_checked": len(pins), "files_changed_in_copy": 1,
            "base_sha256": pins[BUNDLE], "control_sha256": CONTROL_SHA256}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="A local copy of " + NAME)
    parser.add_argument("destination", type=Path, help="A new test directory under an existing parent")
    args = parser.parse_args()
    try:
        print(json.dumps(prepare(args.source, args.destination), indent=2))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
