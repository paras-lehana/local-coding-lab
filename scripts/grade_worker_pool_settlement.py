"""Run the post-review worker-pool checks only in the Linux grading namespace."""

import argparse
from hashlib import file_digest, sha256
import json
import os
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory

from run_isolated import base_command, bounded


CHECK_DIR = Path(__file__).resolve().parents[1] / "benchmarks/checks"
FIXTURE = CHECK_DIR / "js-pool-settlement-v1.cjs"
RUNNER = CHECK_DIR / "js-pool-settlement-runner.cjs"
CHECKS = (
    "reject-before-unresolved-peer-finishes",
    "wait-for-replacement-worker",
    "preserve-null-rejection-and-stop",
)
LIMITS = {"address_space_mib": 8192, "cpu_seconds": 3, "wall_seconds": 5}


def checked_file(path: Path, expected: str, ceiling: int) -> Path:
    """Require a physical, hash-pinned regular file."""
    if path.is_symlink() or not path.is_file():
        raise ValueError("Expected a regular file: " + path.name)
    if path.stat().st_size > ceiling:
        raise ValueError("File exceeds its size bound: " + path.name)
    with path.open("rb") as stream:
        if file_digest(stream, "sha256").hexdigest() != expected.lower():
            raise ValueError("Digest mismatch: " + path.name)
    return path.resolve(strict=True)


def namespace_probe(command: list[str], names: list[str]) -> dict:
    """Prove separate namespaces and exactly the intended mounted files."""
    outside = {name: os.readlink("/proc/self/ns/" + name) for name in ("net", "mnt", "pid")}
    probe = (
        "import os,pathlib; "
        f"outside={outside!r}; "
        "assert all(os.readlink('/proc/self/ns/'+k)!=v for k,v in outside.items()); "
        "assert not any(pathlib.Path(p).exists() for p in ('/home','/mnt','/root')); "
        "assert set(os.environ)<= {'HOME','PATH','LC_CTYPE','PWD'}; "
        f"assert sorted(p.name for p in pathlib.Path('/work').iterdir())=={names!r}; "
        "mounts=pathlib.Path('/proc/self/mountinfo').read_text().splitlines(); "
        "assert all(any(line.split()[4]=='/work/'+name and "
        f"'ro' in line.split()[5].split(',') for line in mounts) for name in {names!r}); "
        "print('verified')"
    )
    return bounded(command + ["/usr/bin/python3", "-I", "-B", "-c", probe])


def read_outcome(run: dict) -> dict | None:
    """Keep invalid or incomplete worker output outside of behavior scores."""
    if run["status"] != "exited" or run["returncode"] != 0:
        return None
    try:
        result = json.loads(run["stdout"])
    except (ValueError, TypeError):
        return None
    if not isinstance(result, dict) or type(result.get("unhandled_rejection")) is not bool:
        return None
    rows = result.get("checks")
    if not isinstance(rows, list) or len(rows) != len(CHECKS):
        return None
    for name, row in zip(CHECKS, rows, strict=True):
        if not isinstance(row, dict) or row.get("name") != name or type(row.get("passed")) is not bool:
            return None
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidate", type=Path, required=True)
    parser.add_argument("--candidate-sha256", required=True)
    parser.add_argument("--node", type=Path, required=True)
    parser.add_argument("--node-sha256", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if sys.platform != "linux" or not shutil.which("bwrap"):
        parser.error("Linux with bubblewrap is required. There is no Windows fallback.")
    if args.output.exists():
        parser.error("Use a fresh output path to preserve earlier grading evidence.")

    candidate = checked_file(args.candidate, args.candidate_sha256, 100_000)
    node = checked_file(args.node, args.node_sha256, 200 * 1024**2)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="pool-settlement-", dir=args.output.parent) as work:
        root = Path(work)
        staged = root / "candidate.js"
        source = candidate.read_bytes()
        if sha256(source).hexdigest() != args.candidate_sha256.lower():
            raise ValueError("Candidate changed after verification.")
        staged.write_bytes(source)
        files = [staged, FIXTURE, RUNNER]
        command = base_command(files) + ["--ro-bind", str(node), "/work/node"]
        proof = namespace_probe(command, sorted([file.name for file in files] + ["node"]))
        record = {
            "scope": "post-review worker-pool settlement",
            "source_sha256": args.candidate_sha256.lower(),
            "node_sha256": args.node_sha256.lower(),
            "fixture_sha256": sha256(FIXTURE.read_bytes()).hexdigest(),
            "runner_sha256": sha256(RUNNER.read_bytes()).hexdigest(),
            "limits": LIMITS | {"node_heap_mib": 64},
            "probe": proof,
            "run": None,
            "verdict": None,
        }
        if proof["status"] == "exited" and proof["returncode"] == 0 and proof["stdout"].strip() == "verified":
            record["run"] = bounded(command + [
                "/work/node", "--max-old-space-size=64",
                "/work/" + RUNNER.name,
            ], **LIMITS)
            record["verdict"] = read_outcome(record["run"])

    with args.output.open("x", encoding="utf-8", newline="\n") as output:
        json.dump(record, output, indent=2)
        output.write("\n")
    return 0 if record["verdict"] is not None else 1


if __name__ == "__main__":
    raise SystemExit(main())
