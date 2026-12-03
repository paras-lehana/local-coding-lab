"""Fixed harmless native fixtures; run only through validate_native.py.

No model, network, user-provided source or unbounded allocation is accepted.
Prepared source only; native validation is pending.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import time


def emit(case: str, result: str, **fields: object) -> None:
    """Emit a single small machine-readable observation."""
    print(json.dumps({"fixture": "windows-job-native-probe-v1", "case": case,
                      "result": result, "pid": os.getpid(), **fields}),
          flush=True)


def main() -> int:
    """Use only fixed cases and modest bounded work."""
    if len(sys.argv) != 2:
        return 64
    case = sys.argv[1]
    if case == "marker":
        emit(case, "marker-complete")
        return 0
    if case == "allocation":
        chunks = []
        size = 4 * 1024 * 1024
        allocated = 0
        try:
            for _ in range(48):  # Hard maximum192MiB; process cap is64MiB.
                chunks.append(bytearray(size))
                allocated += size
        except MemoryError:
            # Release our buffers before formatting the small observation.
            chunks.clear()
            emit(case, "allocation-rejected", requested_chunk_bytes=size,
                 allocated_chunk_bytes=allocated, maximum_attempt_bytes=48*size)
            return 42
        chunks.clear()
        emit(case, "allocation-unexpectedly-complete",
             allocated_chunk_bytes=allocated)
        return 43
    if case == "deadline":
        emit(case, "sleep-entered")
        time.sleep(8)  # The wrapper gives this case only2seconds.
        emit(case, "sleep-unexpectedly-complete")
        return 44
    if case == "child-rejection":
        # A fixed harmless child, not a shell or arbitrary command. The active
        # process limit should reject it. Even unexpected success is bounded.
        try:
            child = subprocess.Popen(
                [sys.executable, "-I", "-S", "-c", "pass"],
                stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL, close_fds=True,
                creationflags=subprocess.CREATE_NO_WINDOW)
        except OSError as exc:
            emit(case, "child-creation-rejected", winerror=exc.winerror,
                 errno=exc.errno)
            return 0
        try:
            child.wait(timeout=2)
        except subprocess.TimeoutExpired:
            child.kill()  # Popen retains this exact created native handle.
            child.wait(timeout=2)
        emit(case, "child-creation-unexpectedly-accepted")
        return 45
    return 64


if __name__ == "__main__":
    raise SystemExit(main())
