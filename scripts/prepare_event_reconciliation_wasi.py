"""Prepare an isolated WASI grade packet for reviewed event-reconciliation code.

The CLI reads bytes and writes a packet. Candidate code runs only when that
packet is sent to the separately verified, networkless WASI Python guest.
"""

import argparse
import base64
from hashlib import sha256
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CHECKER = ROOT / "benchmarks/checks/event-reconciliation-v1/behavior_checks.py"
CHECKER_SHA256 = "df631069544857aeba8e50c6c74f3248137df871b6458dd422ab19e045920cb6"


# This code runs in the guest, after the launcher removes network and mounts.
GUEST = '''
import base64
from contextlib import redirect_stderr, redirect_stdout
import json
import os
import socket
import sys
from types import ModuleType
import unittest


def require_denial(operation):
    try:
        operation()
    except (OSError, NotImplementedError) as error:
        return type(error).__name__
    raise RuntimeError("The WASI capability preflight failed")


class ConsoleWrites:
    def __init__(self):
        self.observed = False

    def write(self, text):
        self.observed |= bool(text)
        return len(text)

    def flush(self):
        pass


class GroupResults(unittest.TestResult):
    def __init__(self):
        super().__init__()
        self.groups = {}

    def addSuccess(self, test):
        super().addSuccess(test)
        self.groups[test._testMethodName] = "pass"

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self.groups[test._testMethodName] = "failure"

    def addError(self, test, err):
        super().addError(test, err)
        self.groups[test._testMethodName] = "error"


def load_source(name, encoded):
    module = ModuleType(name)
    module.__file__ = "/virtual/" + name + ".py"
    sys.modules[name] = module
    exec(compile(base64.b64decode(encoded, validate=True), module.__file__, "exec"), module.__dict__)
    return module


if sys.platform != "wasi" or os.environ:
    raise RuntimeError("A WASI Python guest with no inherited environment is required")

boundary = {
    "directory_listing": require_denial(lambda: os.listdir("/")),
    "file_creation": require_denial(lambda: open("/event-grade-probe", "wb")),
    "network_socket": require_denial(lambda: socket.socket()),
}
result = {"schema": "event-reconciliation-wasi-grade-v1", "boundary": boundary,
          "candidate_sha256": CANDIDATE_SHA256, "checker_sha256": CHECKER_SHA256}
contract = load_source("event_contract_v1", CHECKER_SOURCE)
console = ConsoleWrites()
with redirect_stdout(console), redirect_stderr(console):
    try:
        candidate = load_source("candidate", CANDIDATE_SOURCE)
        reconcile = candidate.reconcile_events
        if not callable(reconcile):
            raise TypeError("reconcile_events must be callable")
    except (Exception, SystemExit) as error:
        result.update(status="load-error", error_type=type(error).__name__, groups=None)
    else:
        suite = contract.suite(reconcile)
        groups = GroupResults()
        suite.run(groups)
        if groups.testsRun != 12 or len(groups.groups) != 12:
            result.update(status="incomplete-groups", groups=None)
        else:
            result.update(status="graded", groups=groups.groups,
                          passed=sum(item == "pass" for item in groups.groups.values()), total=12)
result["console_write_observed"] = console.observed
print(json.dumps(result, sort_keys=True))
'''


def packet(candidate: bytes, expected_sha256: str) -> bytes:
    """Embed the exact reviewed implementation and frozen grader bytes."""
    if sha256(candidate).hexdigest() != expected_sha256:
        raise ValueError("Candidate differs from the reviewed SHA-256")
    checker = CHECKER.read_bytes()
    if sha256(checker).hexdigest() != CHECKER_SHA256:
        raise ValueError("The frozen behavior checker differs from its preflight SHA-256")
    candidate_source = base64.b64encode(candidate).decode("ascii")
    checker_source = base64.b64encode(checker).decode("ascii")
    declaration = (
        f"CANDIDATE_SHA256 = {expected_sha256!r}\n"
        f"CHECKER_SHA256 = {CHECKER_SHA256!r}\n"
        f"CANDIDATE_SOURCE = {candidate_source!r}\n"
        f"CHECKER_SOURCE = {checker_source!r}\n"
    )
    return (declaration + GUEST).encode("utf-8")


def main() -> None:
    """Create a new guest packet without importing the candidate."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidate", type=Path, required=True)
    parser.add_argument("--candidate-sha256", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    data = packet(args.candidate.read_bytes(), args.candidate_sha256)
    with args.output.open("xb") as stream:
        stream.write(data)


if __name__ == "__main__":
    main()
