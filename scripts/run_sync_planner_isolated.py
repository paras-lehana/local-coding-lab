"""Grade one reviewed sync-planner phase using the pinned Linux namespace."""

import argparse
import json
import os
from pathlib import Path
import shutil
import sys

from scripts.run_isolated import base_command, bounded


INPUT_FILES = ("planner.py", "validation.py", "behavior_checks.py", "model_tests.py")
GUEST_FILES = ("src/planner.py", "src/validation.py", "behavior_checks.py",
               "tests/test_sync.py")

# These entry points only run after the namespace probe has passed.
LOAD_SOURCE = """
import importlib, pathlib, sys, types
root = pathlib.Path.cwd()
package = types.ModuleType('src')
package.__path__ = [str(root / 'src')]
sys.modules['src'] = package
for name in ('validation', 'planner'):
    sys.modules[name] = importlib.import_module('src.' + name)
"""
RUN_BEHAVIOR = LOAD_SOURCE + """
import runpy
runpy.run_path(str(root / 'behavior_checks.py'), run_name='__main__')
"""
RUN_MODEL_TESTS = LOAD_SOURCE + """
import importlib.util, inspect, unittest
spec = importlib.util.spec_from_file_location('model_tests', root / 'tests/test_sync.py')
tests = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = tests
spec.loader.exec_module(tests)
suite = unittest.defaultTestLoader.loadTestsFromModule(tests)
for name, test in sorted(vars(tests).items()):
    if name.startswith('test_') and inspect.isfunction(test) and test.__module__ == spec.name:
        if inspect.signature(test).parameters or inspect.iscoroutinefunction(test):
            print('Unsupported generated test requiring parameters or async runner:', name)
            sys.exit(2)
        suite.addTest(unittest.FunctionTestCase(test))
if not suite.countTestCases():
    print('No generated tests discovered')
    sys.exit(2)
result = unittest.TextTestRunner(verbosity=2).run(suite)
sys.exit(0 if result.wasSuccessful() else 1)
"""


def namespace_mounts(files: list[Path]) -> list[str]:
    """Mount only the selected four files in their fixture-relative layout."""
    command = base_command([]) + ["--dir", "/work/src", "--dir", "/work/tests"]
    for path, target in zip(files, GUEST_FILES, strict=True):
        command += ["--ro-bind", str(path), f"/work/{target}"]
    return command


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
        "work=pathlib.Path('/work'); "
        "files=sorted(str(p.relative_to(work)) for p in work.rglob('*') if p.is_file()); "
        f"assert set(files) == set({GUEST_FILES!r}); "
        "print(json.dumps({'isolated_network':True,'no_host_homes':True,"
        "'mounted_files':files,'python':os.sys.version.split()[0]}))"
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

    base = namespace_mounts(files)
    record = {"phase": args.phase, "probe": bounded(verify_namespace_command(base)),
              "limits": {"wall_seconds_per_process": 20, "cpu_seconds": 10,
                         "address_space_mib": 512},
              "runs": {}}
    if record["probe"]["returncode"] == 0:
        command = base + ["/usr/bin/python3", "-B", "-c"]
        record["runs"]["behavior_checks.py"] = bounded(
            command + [RUN_BEHAVIOR, "--phase", str(args.phase)])
        record["runs"]["model_tests.py"] = bounded(command + [RUN_MODEL_TESTS])
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("x", encoding="utf-8", newline="\n") as out:
        json.dump(record, out, indent=2)
        out.write("\n")
    print(json.dumps(record, indent=2))
    return 0 if (record["probe"]["returncode"] == 0 and all(
        run["returncode"] == 0 for run in record["runs"].values())) else 1


if __name__ == "__main__":
    raise SystemExit(main())
