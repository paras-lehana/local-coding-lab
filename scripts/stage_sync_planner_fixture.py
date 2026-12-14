"""Stage the synthetic sync workspace or deliver a bounded source range."""

import argparse
import hashlib
import json
import os
import stat
import time
from pathlib import Path, PurePosixPath
from tempfile import NamedTemporaryFile, TemporaryDirectory


FIXTURE = Path(__file__).resolve().parents[1] / "benchmarks/fixtures/sync-planner-v1"
MANIFEST = FIXTURE / "manifest.json"
EDITABLE_FILES = frozenset({"src/validation.py", "src/planner.py", "tests/test_sync.py"})


def digest(data: bytes) -> str:
    """Identify exact UTF-8 bytes without newline normalization."""
    return hashlib.sha256(data).hexdigest()


def fixture_manifest() -> dict:
    """Load the frozen file roster and both prompt identities."""
    manifest = json.loads(MANIFEST.read_bytes())
    if manifest["fixture_id"] != "sync-planner-v1":
        raise ValueError("unexpected synchronization fixture")
    return manifest


def regular_workspace_path(workspace: Path, name: str) -> Path:
    """Reject escapes and linked directories before opening a workspace file."""
    posix = PurePosixPath(name)
    if (posix.is_absolute() or posix.as_posix() != name
            or not posix.parts or ".." in posix.parts
            or "\\" in name or ":" in name):
        raise ValueError("expected a canonical workspace-relative path")
    path = workspace
    for part in ("", *posix.parts):
        path = path / part
        try:
            info = path.lstat()
        except FileNotFoundError:
            break
        if (stat.S_ISLNK(info.st_mode)
                or getattr(info, "st_file_attributes", 0)
                & stat.FILE_ATTRIBUTE_REPARSE_POINT):
            raise ValueError("fixture links and reparse points are unsupported")
    return workspace.joinpath(*posix.parts)


def pinned_file(root: Path, name: str, sha256: str) -> bytes:
    """Read one ordinary file and verify its version before use."""
    path = regular_workspace_path(root, name)
    if not path.is_file():
        raise ValueError(f"fixture file is absent: {name}")
    content = path.read_bytes()
    if digest(content) != sha256:
        raise ValueError(f"unexpected fixture file contents: {name}")
    return content


def prompt(phase: int) -> str:
    """Return the frozen model question without the evaluator manifest."""
    name, sha256 = fixture_manifest()["prompts"][str(phase)]
    return pinned_file(FIXTURE, name, sha256).decode("utf-8")


def publish_stage(staging: Path, workspace: Path) -> None:
    """Allow a brief Windows lock to clear while preserving an existing target."""
    waits = (0, 0.025, 0.05, 0.1, 0.2)
    for attempt, delay in enumerate(waits, 1):
        if delay:
            time.sleep(delay)
        if workspace.exists() or workspace.is_symlink():
            raise FileExistsError(workspace)
        try:
            staging.rename(workspace)
        except PermissionError as error:
            if getattr(error, "winerror", None) not in (5, 32, 33) or attempt == len(waits):
                raise
        else:
            return


def stage(workspace: Path) -> dict:
    """Materialize only phase-one files in a fresh workspace."""
    manifest = fixture_manifest()
    files = {name: pinned_file(FIXTURE / "workspace", name, sha256)
             for name, sha256 in manifest["workspace_files"].items()}
    if workspace.exists() or workspace.is_symlink():
        raise FileExistsError(workspace)
    with TemporaryDirectory(prefix=".sync-fixture-", dir=workspace.parent) as temp:
        staging = Path(temp) / "workspace"
        staging.mkdir()
        for name, content in files.items():
            path = regular_workspace_path(staging, name)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
        publish_stage(staging, workspace)
    return {"phase": 1, "files": manifest["workspace_files"]}


def replace_file(path: Path, content: bytes) -> None:
    """Replace a single file without exposing a partially written document."""
    with NamedTemporaryFile(dir=path.parent, prefix=".sync-phase-", delete=False) as f:
        temporary = Path(f.name)
    try:
        temporary.write_bytes(content)
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


def advance(workspace: Path) -> dict:
    """Change the two rule files between turns and preserve candidate edits."""
    manifest = fixture_manifest()
    before = {name: pinned_file(workspace, name, manifest["workspace_files"][name])
              for name in manifest["phase2_files"]}
    after = {name: pinned_file(FIXTURE / "phase2", name, sha256)
             for name, sha256 in manifest["phase2_files"].items()}
    replaced = []
    try:
        for name, content in after.items():
            path = regular_workspace_path(workspace, name)
            if path.read_bytes() != before[name]:
                raise ValueError(f"document changed during phase advance: {name}")
            replace_file(path, content)
            replaced.append(name)
    except (OSError, ValueError):
        for name in reversed(replaced):
            path = regular_workspace_path(workspace, name)
            if path.read_bytes() == after[name]:
                replace_file(path, before[name])
        raise
    return {"phase": 2, "replaced_files": manifest["phase2_files"]}


def read_range(workspace: Path, name: str, start: int = 1,
               end: int | None = None) -> dict:
    """Read one exact inclusive span, capped at the frozen tool page size."""
    manifest = fixture_manifest()
    page = manifest["maximum_read_lines"]
    if (name not in manifest["workspace_files"] and name not in EDITABLE_FILES
            and name != manifest["missing_path"]):
        raise ValueError("path is outside the frozen source roster")
    if (type(start) is not int or start < 1
            or end is not None and (type(end) is not int or end < start)):
        raise ValueError("expected positive inclusive line bounds")
    path = regular_workspace_path(workspace, name)
    if name == manifest["missing_path"] and path.exists():
        raise ValueError("the deliberately missing source was created")
    if not path.is_file():
        return {"path": name, "status": "missing"}
    raw = path.read_bytes()
    lines = raw.decode("utf-8").splitlines(keepends=True)
    stop = min(len(lines), start + page - 1, end if end is not None else len(lines))
    if start > stop:
        return {"path": name, "status": "range-unavailable"}
    delivered = "".join(lines[start - 1:stop])
    return {"path": name, "status": "read", "start_line": start, "end_line": stop,
            "has_later_lines": stop < len(lines), "source_sha256": digest(raw),
            "delivered_sha256": digest(delivered.encode("utf-8")), "text": delivered}


def main() -> None:
    """Expose staging and source delivery for an isolated synthetic workspace."""
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for command in ("stage", "advance"):
        commands.add_parser(command).add_argument("workspace", type=Path)
    read = commands.add_parser("read")
    read.add_argument("workspace", type=Path)
    read.add_argument("path")
    read.add_argument("--start", type=int, default=1)
    read.add_argument("--end", type=int)
    commands.add_parser("prompt").add_argument("phase", type=int, choices=(1, 2))
    args = parser.parse_args()
    if args.command == "prompt":
        print(prompt(args.phase), end="")
        return
    if args.command == "read":
        receipt = read_range(args.workspace, args.path, args.start, args.end)
    else:
        receipt = {"stage": stage, "advance": advance}[args.command](args.workspace)
    print(json.dumps(receipt, ensure_ascii=True))


if __name__ == "__main__":
    main()
