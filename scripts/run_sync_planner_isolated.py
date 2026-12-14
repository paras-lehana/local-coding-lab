"""Grade one reviewed sync-planner phase using the pinned Linux namespace."""

import argparse
import json
import os
from pathlib import Path
import shutil
import sys

from scripts.run_isolated import base_command, bounded


INPUT_FILES = ("planner.py", "validation.py", "behavior_checks.py", "model_tests.py")


def verify_namespace_command(base: list[str]) -> list[str]:
    """Probe isolation and the exact four-file mount before opening a reply."""
    host_network = os.readlink("/proc/self/ns/net")
    probe = (
        "import json,os,pathlib; "
        "assert all(not pathlib.Path(root).exists() "
        "for root in ('/home','/mnt','/root')); "
        f"assert os.readlink('/proc/self/ns/net') != {host_network!r}; "
        "assert set(os.environ) <= {'HOME','PATH','LC_CTYPE','PWD'}; "
        "assert os.environ['PWD'] == '/work'; "
        "assert {path.name for path in pathlib.Path('/work').iterdir()} "
        f"== set({INPUT_FILES!r}); "
        "print(json.dumps({'isolated_network':True,'no_host_homes':True,"
        "'mounted_files':sorted(os.listdir('/work')),'python':os.sys.version.split()[0]}))"
    )
    return base + ["/usr/bin/python3", "-B", "-c", probe]


def main() -> int:
    """Use the existing sandbox limits and execute only reviewed source files."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase", type=int, choices=(1, 2), required=True)
    parser.add_argument("--directory", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if sys.platform != "linux" or not shutil.which("bwrap"):
        parser.error("Requires Linux/WSL with bubblewrap; no host fallback")
    directory = args.directory.resolve()
    files = [directory / name for name in INPUT_FILES]
    if any(not path.is_file() or path.is_symlink() or path.stat().st_size > 100_000
           for path in files):
        parser.error("Expected four regular files under 100 KB: " + ", ".join(INPUT_FILES))
    if args.output.exists() or args.output.is_symlink():
        parser.error("Output exists; preserve previous grading evidence")

    base = base_command(files)
    record = {"phase": args.phase, "probe": bounded(verify_namespace_command(base)),
              "limits": {"wall_seconds_per_process": 20, "cpu_seconds": 10,
                         "address_space_mib": 512},
              "runs": {}}
    if record["probe"]["returncode"] == 0:
        command = base + ["/usr/bin/python3", "-B"]
        record["runs"]["behavior_checks.py"] = bounded(
            command + ["/work/behavior_checks.py", "--phase", str(args.phase)])
        record["runs"]["model_tests.py"] = bounded(command + ["/work/model_tests.py"])
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("x", encoding="utf-8", newline="\n") as out:
        json.dump(record, out, indent=2)
        out.write("\n")
    print(json.dumps(record, indent=2))
    return 0 if (record["probe"]["returncode"] == 0 and all(
        run["returncode"] == 0 for run in record["runs"].values())) else 1


if __name__ == "__main__":
    raise SystemExit(main())
