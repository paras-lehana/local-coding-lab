"""Opt-in fixed native validation, never a model or arbitrary command launcher.

Run only after the coordinator releases the build/inference slot. Source
prepared3December2026; no native success is asserted by this file.
"""
from __future__ import annotations

import argparse
import ctypes
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import sys


def sha256(path: Path) -> str:
    """Hash the small reviewed fixture/helper sources, not model files."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    """Run one fixed probe and retain independent, explicitly scoped checks."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", required=True, choices=(
        "marker", "allocation", "deadline", "child-rejection"))
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    if sys.platform != "win32" or ctypes.sizeof(ctypes.c_void_p) != 8:
        parser.error("This native validation requires Windows x64")

    directory = Path(__file__).resolve().parent
    helper = directory / "windows_job.py"
    child = directory / "probe_child.py"
    specification = importlib.util.spec_from_file_location(
        "lab_windows_job_native_probe", helper)
    module = importlib.util.module_from_spec(specification)
    sys.modules[specification.name] = module
    specification.loader.exec_module(module)

    # A Windows venv python.exe may redirect to a second process. This fixture
    # uses the existing native base executable to preserve the one-process job.
    executable = Path(sys._base_executable).absolute()
    sizes = {name: ctypes.sizeof(getattr(module, name)) for name in (
        "BasicLimits", "ExtendedLimits", "Accounting", "SecurityAttributes",
        "StartupInfo", "StartupInfoEx", "ProcessInfo")}
    expected_sizes = {"BasicLimits": 64, "ExtendedLimits": 144,
                      "Accounting": 48, "SecurityAttributes": 24,
                      "StartupInfo": 104, "StartupInfoEx": 112,
                      "ProcessInfo": 24}
    if sizes != expected_sizes:
        parser.error("The Windows x64 structure sizes differ from SDK layouts")

    limits = module.Limits(process_bytes=64 * 1024**2,
                           job_bytes=96 * 1024**2)
    timeout = 2 if args.case == "deadline" else 10
    environment = {key: value for key, value in os.environ.items()
                   if key.upper() in {"SYSTEMROOT", "WINDIR", "TEMP", "TMP"}}
    pins = {path.name: sha256(path) for path in (
        Path(__file__).resolve(), helper, child)}
    receipt = module.run_bounded(
        [str(executable), "-I", "-S", str(child), args.case], cwd=directory,
        output=args.output, limits=limits, timeout_seconds=timeout,
        environment=environment)

    observations = []
    log = args.output / "process.log"
    if log.exists():
        for line in log.read_text(encoding="utf-8", errors="replace").splitlines():
            try:
                value = json.loads(line)
            except json.JSONDecodeError:
                continue
            if (isinstance(value, dict)
                    and value.get("fixture") == "windows-job-native-probe-v1"
                    and value.get("case") == args.case):
                observations.append(value)

    expected = {"marker": ("exited", 0, "marker-complete"),
                "allocation": ("exited", 42, "allocation-rejected"),
                "deadline": ("deadline", module.TERMINATED_BY_OWNER,
                             "sleep-entered"),
                "child-rejection": ("exited", 0, "child-creation-rejected")}
    status, exit_code, marker = expected[args.case]
    expected_limit_values = limits.expected()
    limit_checks = {name: all(
        type(receipt.get(name, {}).get(key)) is int
        and receipt[name][key] == value
        for key, value in expected_limit_values.items())
        for name in ("limits_before_create", "limits_before_resume",
                     "limits_at_cleanup")}
    peaks = receipt.get("limits_at_cleanup", {})
    peak_checks = {
        "process_peak_within_limit": type(peaks.get("peak_process_bytes")) is int
        and 0 < peaks["peak_process_bytes"] <= limits.process_bytes,
        "job_peak_within_limit": type(peaks.get("peak_job_bytes")) is int
        and 0 < peaks["peak_job_bytes"] <= limits.job_bytes}
    matched = [item for item in observations if item.get("result") == marker]
    checks = {
        "status_matches": receipt.get("status") == status,
        "exit_matches": receipt.get("exit_code") == exit_code,
        "marker_matches": len(matched) == 1,
        "marker_pid_matches_created_handle": bool(matched)
        and all(item.get("pid") == receipt.get("created_pid") for item in matched),
        "resumed_from_exactly_one": receipt.get("resumed") is True
        and receipt.get("resume_previous_suspend_count") == 1,
        "cleanup_confirmed": receipt.get("owned_job_empty") is True
        and receipt.get("owned_process_exited") is True
        and receipt.get("cleanup_errors") == [],
        **limit_checks, **peak_checks}
    if args.case == "allocation":
        checks["allocation_rejection_after_bounded_progress"] = bool(matched) \
            and type(matched[0].get("allocated_chunk_bytes")) is int \
            and 0 < matched[0]["allocated_chunk_bytes"] < 192 * 1024**2
    if args.case == "deadline":
        checks["no_completed_sleep_marker"] = not any(
            item.get("result") == "sleep-unexpectedly-complete"
            for item in observations)
    if args.case == "child-rejection":
        checks["creation_error_observed"] = bool(matched) \
            and type(matched[0].get("winerror")) is int \
            and matched[0]["winerror"] > 0
    passed = all(checks.values())
    result = {"schema": "windows-job-native-validation-v1", "case": args.case,
              "status": "observed-expected" if passed else "review-required",
              "checks": checks, "source_sha256": pins,
              "receipt_sha256": sha256(args.output / "receipt.json"),
              "process_log_sha256": sha256(log) if log.exists() else None,
              "ctypes_structure_sizes": sizes, "observations": observations,
              "limitations": [
                  "Fixed harmless fixture only; no model/runtime qualification.",
                  "A rejected allocation plus queried ceilings and peaks supports "
                  "this bounded observation; no memory-limit notification port.",
                  "A child-creation rejection alone does not isolate its cause "
                  "from stronger inherited jobs or system policy.",
                  "No claim about RSS, file cache, GPU memory, other processes, "
                  "or complete inherited-handle enumeration."]}
    with (args.output / "validation.json").open("x", encoding="utf-8") as stream:
        json.dump(result, stream, indent=2, allow_nan=False)
        stream.write("\n")
    print(json.dumps({"case": args.case, "status": result["status"],
                      "output": str(args.output)}))
    return 0 if passed else 2


if __name__ == "__main__":
    raise SystemExit(main())
