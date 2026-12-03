"""Run one owned Windows native process under pre-execution commit limits.

Cleanup revised 3 December 2026; revised native validation is pending. This is not a model
launcher, admission policy, sandbox, runtime verifier, or resource monitor.
The caller owns those checks. There is deliberately no command-line entrypoint.
"""
from __future__ import annotations

import ctypes as C
from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import json
import math
import os
from pathlib import Path
import subprocess
import sys
import time
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence

DWORD, BOOL, WORD = C.c_uint32, C.c_int32, C.c_uint16
HANDLE, SIZE_T, LPVOID = C.c_void_p, C.c_size_t, C.c_void_p
LONGLONG, ULONGLONG = C.c_int64, C.c_uint64
LIMIT_FLAGS = 0x2000 | 0x0100 | 0x0200 | 0x0008
CREATE_FLAGS = 0x00000004 | 0x08000000 | 0x00000400 | 0x00080000
TERMINATED_BY_OWNER = 0xE0000001
WAIT_OBJECT_0, WAIT_TIMEOUT = 0, 258


class BasicLimits(C.Structure):
    """Use the Windows ABI, including pointer-width SIZE_T fields."""

    _fields_ = [("user_time", LONGLONG), ("job_time", LONGLONG),
                ("flags", DWORD), ("minimum_ws", SIZE_T),
                ("maximum_ws", SIZE_T), ("active_limit", DWORD),
                ("affinity", SIZE_T), ("priority", DWORD),
                ("scheduling", DWORD)]


class ExtendedLimits(C.Structure):
    """Represent JOBOBJECT_EXTENDED_LIMIT_INFORMATION."""

    _fields_ = [("basic", BasicLimits), ("io", ULONGLONG * 6),
                ("process_memory", SIZE_T), ("job_memory", SIZE_T),
                ("peak_process", SIZE_T), ("peak_job", SIZE_T)]


class Accounting(C.Structure):
    """Read active process counts without reopening any PID."""

    _fields_ = [("times", LONGLONG * 4), ("faults", DWORD),
                ("total", DWORD), ("active", DWORD), ("terminated", DWORD)]


class SecurityAttributes(C.Structure):
    """Make only the intended log and NUL handles inheritable."""

    _fields_ = [("length", DWORD), ("descriptor", LPVOID),
                ("inherit", BOOL)]


class StartupInfo(C.Structure):
    """Represent STARTUPINFOW with explicit standard handles."""

    _fields_ = [("cb", DWORD), ("reserved", C.c_wchar_p),
                ("desktop", C.c_wchar_p), ("title", C.c_wchar_p),
                ("x", DWORD), ("y", DWORD), ("xsize", DWORD),
                ("ysize", DWORD), ("xchars", DWORD), ("ychars", DWORD),
                ("fill", DWORD), ("flags", DWORD), ("show", WORD),
                ("reserved_size", WORD), ("reserved_bytes", LPVOID),
                ("stdin", HANDLE), ("stdout", HANDLE), ("stderr", HANDLE)]


class StartupInfoEx(C.Structure):
    """Bind handle inheritance and atomic job assignment at creation."""

    _fields_ = [("startup", StartupInfo), ("attributes", LPVOID)]


class ProcessInfo(C.Structure):
    """Keep original native handles, never a reopened PID-only identity."""

    _fields_ = [("process", HANDLE), ("thread", HANDLE),
                ("pid", DWORD), ("tid", DWORD)]


@dataclass(frozen=True)
class Limits:
    """Declare independent per-process and whole-job committed-byte limits."""

    process_bytes: int
    job_bytes: int

    def validate(self) -> None:
        """Reject booleans, wrapping integers and a weaker job ceiling."""
        maximum = min(8 * 1024**3, 2 ** (8 * C.sizeof(SIZE_T)) - 1)
        if (type(self.process_bytes) is not int
                or type(self.job_bytes) is not int
                or not 0 < self.process_bytes <= self.job_bytes <= maximum):
            raise ValueError("Require integer process <= job limits <=8GiB")

    def expected(self) -> Dict[str, int]:
        """Describe queried limits, including no child processes/breakaway."""
        return {"flags": LIMIT_FLAGS, "process_bytes": self.process_bytes,
                "job_bytes": self.job_bytes, "active_process_limit": 1}


def fingerprint(value: Any) -> str:
    """Bind arguments/environment without putting their contents in receipts."""
    raw = json.dumps(value, sort_keys=True, ensure_ascii=False,
                     separators=(",", ":"), allow_nan=False).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def physical_path(path: Path, *, exists: bool = True) -> Path:
    """Reject currently observable symlinks/junctions before resolving paths."""
    path = Path(os.path.abspath(path))
    for item in (path, *path.parents):
        if item.exists() or item.is_symlink():
            attrs = getattr(item.lstat(), "st_file_attributes", 0)
            if item.is_symlink() or attrs & 0x400:
                raise ValueError("Reparse/symlink path is not accepted")
    return path.resolve(strict=exists)


def validate_request(argv: Sequence[str], cwd: Path, output: Path,
                     limits: Limits, timeout_seconds: float,
                     environment: Mapping[str, str]) -> tuple:
    """Validate explicit paths and a finite deadline without starting anything."""
    limits.validate()
    if (isinstance(argv, (str, bytes)) or not argv
            or any(not isinstance(item, str) or "\0" in item for item in argv)):
        raise ValueError("Require a nonempty argument vector without NUL")
    if (type(timeout_seconds) not in (int, float)
            or not math.isfinite(timeout_seconds)
            or not 0 < timeout_seconds <= 600):
        raise ValueError("Stage deadline must be finite and <=600seconds")
    if not Path(argv[0]).is_absolute():
        raise ValueError("An absolute native executable path is required")
    executable = physical_path(Path(argv[0]))
    if executable.suffix.lower() != ".exe" or not executable.is_file():
        raise ValueError("Only an existing native .exe is accepted")
    cwd = physical_path(cwd)
    output = physical_path(output, exists=False)
    if not cwd.is_dir() or not output.parent.is_dir() or output.exists():
        raise ValueError("Require existing cwd/parent and a fresh output path")
    env = dict(environment)
    folded = set()
    for key, value in env.items():
        if (not isinstance(key, str) or not isinstance(value, str)
                or not key or "=" in key or "\0" in key + value
                or key.casefold() in folded):
            raise ValueError("Invalid or duplicate Windows environment key")
        folded.add(key.casefold())
    command = [str(executable), *argv[1:]]
    if len(subprocess.list2cmdline(command)) >= 32767:
        raise ValueError("Windows command line is too long")
    return command, cwd, output, env


class Win32:
    """Small direct API adapter; importing this module never loads kernel32."""

    def __init__(self) -> None:
        """Bind explicit signatures only when a real Windows run is requested."""
        if sys.platform != "win32" or C.sizeof(HANDLE) != 8:
            raise OSError("This helper requires 64-bit Windows10 or later")
        self.k = C.WinDLL("kernel32", use_last_error=True)
        self.warnings: List[str] = []
        signatures = {
            "CreateJobObjectW": (HANDLE, [LPVOID, C.c_wchar_p]),
            "SetInformationJobObject": (BOOL, [HANDLE, DWORD, LPVOID, DWORD]),
            "QueryInformationJobObject": (
                BOOL, [HANDLE, DWORD, LPVOID, DWORD, LPVOID]),
            "CreateFileW": (HANDLE, [C.c_wchar_p, DWORD, DWORD, LPVOID,
                                      DWORD, DWORD, HANDLE]),
            "InitializeProcThreadAttributeList": (
                BOOL, [LPVOID, DWORD, DWORD, C.POINTER(SIZE_T)]),
            "UpdateProcThreadAttribute": (
                BOOL, [LPVOID, DWORD, SIZE_T, LPVOID, SIZE_T, LPVOID, LPVOID]),
            "DeleteProcThreadAttributeList": (None, [LPVOID]),
            "CreateProcessW": (BOOL, [C.c_wchar_p, C.c_wchar_p, LPVOID,
                LPVOID, BOOL, DWORD, LPVOID, C.c_wchar_p, LPVOID, LPVOID]),
            "IsProcessInJob": (BOOL, [HANDLE, HANDLE, C.POINTER(BOOL)]),
            "GetProcessId": (DWORD, [HANDLE]),
            "GetThreadId": (DWORD, [HANDLE]),
            "GetProcessIdOfThread": (DWORD, [HANDLE]),
            "GetProcessTimes": (
                BOOL, [HANDLE, LPVOID, LPVOID, LPVOID, LPVOID]),
            "QueryFullProcessImageNameW": (
                BOOL, [HANDLE, DWORD, C.c_wchar_p, C.POINTER(DWORD)]),
            "ResumeThread": (DWORD, [HANDLE]),
            "WaitForSingleObject": (DWORD, [HANDLE, DWORD]),
            "GetExitCodeProcess": (BOOL, [HANDLE, C.POINTER(DWORD)]),
            "TerminateJobObject": (BOOL, [HANDLE, DWORD]),
            "TerminateProcess": (BOOL, [HANDLE, DWORD]),
            "CloseHandle": (BOOL, [HANDLE]),
        }
        for name, (restype, argtypes) in signatures.items():
            function = getattr(self.k, name)
            function.restype, function.argtypes = restype, argtypes

    def checked(self, result: Any, operation: str) -> Any:
        """Report only the API/error number, never arguments or environment."""
        if not result:
            raise OSError(C.get_last_error(), operation)
        return result

    def create_job(self, limits: Limits) -> int:
        """Configure a new unnamed, non-inheritable job before any child."""
        job = self.checked(self.k.CreateJobObjectW(None, None), "CreateJob")
        information = ExtendedLimits()
        information.basic.flags = LIMIT_FLAGS
        information.basic.active_limit = 1
        information.process_memory = limits.process_bytes
        information.job_memory = limits.job_bytes
        try:
            self.checked(self.k.SetInformationJobObject(
                job, 9, C.byref(information), C.sizeof(information)),
                "SetJobLimits")
        except BaseException:
            if not self.close(job):
                self.warnings.append("UnconfiguredJobHandleCloseFailed")
            raise
        return job

    def query_limits(self, job: int) -> Dict[str, int]:
        """Read enforced job fields and independent peak commit accounting."""
        information = ExtendedLimits()
        self.checked(self.k.QueryInformationJobObject(
            job, 9, C.byref(information), C.sizeof(information), None),
            "QueryJobLimits")
        return {"flags": information.basic.flags,
                "process_bytes": information.process_memory,
                "job_bytes": information.job_memory,
                "active_process_limit": information.basic.active_limit,
                "peak_process_bytes": information.peak_process,
                "peak_job_bytes": information.peak_job}

    def active(self, job: int) -> int:
        """Read job-owned active-process count without enumerating other apps."""
        value = Accounting()
        self.checked(self.k.QueryInformationJobObject(
            job, 1, C.byref(value), C.sizeof(value), None), "QueryJobActive")
        return value.active

    def start_suspended(self, command: List[str], cwd: Path,
                        environment: Dict[str, str], log: Path,
                        job: int) -> ProcessInfo:
        """Atomically assign the suspended child to its already limited job."""
        attributes = None
        handles: List[int] = []
        process = ProcessInfo()
        sa = SecurityAttributes(C.sizeof(SecurityAttributes), None, True)
        try:
            for path, access, disposition, share in (
                    (str(log), 0x40000000, 1, 1),
                    ("NUL", 0x80000000, 3, 3)):
                handle = self.k.CreateFileW(
                    path, access, share, C.byref(sa), disposition, 0x80, None)
                if handle in (None, C.c_void_p(-1).value):
                    raise OSError(C.get_last_error(), "CreateStageLogOrNUL")
                handles.append(handle)
            size = SIZE_T()
            self.k.InitializeProcThreadAttributeList(None, 2, 0,
                                                     C.byref(size))
            if not size.value:
                raise OSError("No process attribute storage size")
            storage = C.create_string_buffer(size.value)
            self.checked(self.k.InitializeProcThreadAttributeList(
                storage, 2, 0, C.byref(size)), "InitializeAttributes")
            attributes = storage
            inherited = (HANDLE * 2)(*handles)
            job_list = (HANDLE * 1)(job)
            for key, values in ((0x20002, inherited), (0x2000D, job_list)):
                self.checked(self.k.UpdateProcThreadAttribute(
                    attributes, 0, key, C.cast(values, LPVOID),
                    C.sizeof(values), None, None), "UpdateAttributes")
            startup = StartupInfoEx()
            startup.startup.cb = C.sizeof(startup)
            startup.startup.flags = 0x100
            startup.startup.stdin = handles[1]
            startup.startup.stdout = startup.startup.stderr = handles[0]
            startup.attributes = C.cast(attributes, LPVOID)
            line = C.create_unicode_buffer(subprocess.list2cmdline(command))
            block = "\0".join(f"{key}={environment[key]}" for key in sorted(
                environment, key=str.casefold)) + "\0\0"
            env_buffer = C.create_unicode_buffer(block)
            self.checked(self.k.CreateProcessW(
                command[0], line, None, None, True, CREATE_FLAGS,
                env_buffer, str(cwd), C.byref(startup), C.byref(process)),
                "CreateSuspendedProcess")
            return process
        finally:
            if attributes is not None:
                self.k.DeleteProcThreadAttributeList(attributes)
            for handle in handles:
                if not self.close(handle):
                    self.warnings.append("InheritedParentHandleCloseFailed")

    def identity(self, process: ProcessInfo, job: int) -> Dict[str, Any]:
        """Bind native handles to PID/thread, start time, image and membership."""
        pid = self.k.GetProcessId(process.process)
        tid = self.k.GetThreadId(process.thread)
        thread_pid = self.k.GetProcessIdOfThread(process.thread)
        member = BOOL()
        self.checked(self.k.IsProcessInJob(
            process.process, job, C.byref(member)), "IsOwnedProcessInJob")
        times = (ULONGLONG * 4)()
        self.checked(self.k.GetProcessTimes(
            process.process, C.byref(times, 0), C.byref(times, 8),
            C.byref(times, 16), C.byref(times, 24)), "GetProcessTimes")
        image = C.create_unicode_buffer(32768)
        size = DWORD(len(image))
        self.checked(self.k.QueryFullProcessImageNameW(
            process.process, 0, image, C.byref(size)), "QueryProcessImage")
        if (pid != process.pid or tid != process.tid or thread_pid != pid
                or not pid or not times[0] or not member.value):
            raise RuntimeError("Owned native process identity mismatch")
        return {"pid": pid, "tid": tid, "creation_filetime_100ns": times[0],
                "image_path": image.value, "in_owned_job": True}

    def resume(self, process: ProcessInfo) -> int:
        """Return previous suspend count; the owner requires exactly one."""
        result = self.k.ResumeThread(process.thread)
        if result == 0xFFFFFFFF:
            raise OSError(C.get_last_error(), "ResumeThread")
        return result

    def wait(self, process: ProcessInfo, milliseconds: int) -> bool:
        """Wait for the original process handle for a bounded interval."""
        result = self.k.WaitForSingleObject(process.process, milliseconds)
        if result not in (WAIT_OBJECT_0, WAIT_TIMEOUT):
            raise OSError(C.get_last_error(), "WaitForOwnedProcess")
        return result == WAIT_OBJECT_0

    def exit_code(self, process: ProcessInfo) -> int:
        """Read the process result only after its handle has signaled."""
        value = DWORD()
        self.checked(self.k.GetExitCodeProcess(
            process.process, C.byref(value)), "GetOwnedExitCode")
        return value.value

    def terminate_job(self, job: int) -> None:
        """Terminate only this newly created job, never names or outside PIDs."""
        self.checked(self.k.TerminateJobObject(job, TERMINATED_BY_OWNER),
                     "TerminateOwnedJob")

    def terminate_process(self, process: ProcessInfo) -> None:
        """Fallback targets the original created handle, never a reopened PID."""
        self.checked(self.k.TerminateProcess(
            process.process, TERMINATED_BY_OWNER), "TerminateOwnedProcess")

    def close(self, handle: int) -> bool:
        """Close an owned handle while allowing cleanup failures to be recorded."""
        succeeded = not handle or bool(self.k.CloseHandle(handle))
        self.last_close_error = None if succeeded else C.get_last_error()
        return succeeded


def error_record(operation: str, exc: BaseException) -> Dict[str, Any]:
    """Retain the operation and exact numeric error without sensitive text."""
    return {"operation": operation, "type": type(exc).__name__,
            "winerror": getattr(exc, "winerror", None),
            "errno": getattr(exc, "errno", None)}


def require_limits(observed: dict, limits: Limits) -> None:
    """Reject missing, altered or unexpectedly permissive queried limits."""
    for key, expected in limits.expected().items():
        if type(observed.get(key)) is not int or observed[key] != expected:
            raise RuntimeError("Queried job limits differ: " + key)


def run_bounded(argv: Sequence[str], *, cwd: Path, output: Path,
                limits: Limits, timeout_seconds: float,
                environment: Mapping[str, str],
                monitor: Optional[Callable[[dict], Optional[str]]] = None
                ) -> Dict[str, Any]:
    """Run a short owned native stage and retain a receipt even on failure.

    Monitor runs before resume and at most every250ms while waiting; the caller
    must make it bounded. Global admission, hardware stops, runtime/model pins
    and CPU-only dependency selection remain the caller's responsibility.
    """
    command, cwd, output, env = validate_request(
        argv, cwd, output, limits, timeout_seconds, environment)
    return _run(Win32(), command, cwd, output, limits, timeout_seconds,
                env, monitor, time.monotonic)


def _run(api: Any, command: List[str], cwd: Path, output: Path,
         limits: Limits, timeout: float, environment: Dict[str, str],
         monitor: Optional[Callable[[dict], Optional[str]]],
         clock: Callable[[], float]) -> Dict[str, Any]:
    """Keep sequencing separately testable without any real process creation."""
    output.mkdir(exist_ok=False)
    started = clock()
    deadline = started + timeout
    state: Dict[str, Any] = {
        "schema": "windows-job-stage-v1", "status": "preparing",
        "started_utc": datetime.now(timezone.utc).isoformat(),
        "executable": command[0], "argv_sha256": fingerprint(command),
        "environment_sha256": fingerprint(environment),
        "limits_requested": limits.expected(), "deadline_seconds": timeout,
        "cleanup_deadline_seconds": 15, "resumed": False,
        "memory_limit_hit": "not-inferred-without-limit-notification",
        "runtime_or_model_hash_verified_here": False,
        "global_resource_admission_checked_here": False,
        "cleanup_errors": [],
    }
    job = process = None
    events = (output / "events.jsonl").open("x", encoding="utf-8")

    def event(name: str) -> None:
        """Persist transitions before allowing the next action."""
        events.write(json.dumps({"event": name,
                                 "elapsed_seconds": clock() - started}) + "\n")
        events.flush()
        os.fsync(events.fileno())

    def check_clock() -> None:
        """Do not resume after setup consumed the declared stage budget."""
        if clock() >= deadline:
            raise TimeoutError("Owned stage deadline")

    try:
        event("preparing")
        check_clock()
        job = api.create_job(limits)
        state["limits_before_create"] = api.query_limits(job)
        require_limits(state["limits_before_create"], limits)
        event("limits-verified-before-create")
        check_clock()
        process = api.start_suspended(
            command, cwd, environment, output / "process.log", job)
        state["created_pid"] = process.pid
        event("created-suspended-in-job")
        identity = api.identity(process, job)
        state["identity"] = identity
        if os.path.normcase(os.path.abspath(identity["image_path"])) != \
                os.path.normcase(os.path.abspath(command[0])):
            raise RuntimeError("Native executable image differs")
        state["limits_before_resume"] = api.query_limits(job)
        require_limits(state["limits_before_resume"], limits)
        if api.active(job) != 1:
            raise RuntimeError("Unexpected owned job membership count")
        event("identity-and-limits-verified-before-resume")
        check_clock()
        reason = monitor(identity) if monitor else None
        if reason:
            state["status"], state["stop_reason"] = "observer-stop", reason
        else:
            check_clock()
            state["resume_requested"] = True
            previous = api.resume(process)
            state["resume_previous_suspend_count"] = previous
            if previous != 1:
                raise RuntimeError("Unexpected initial suspend count")
            state["resumed"] = True
            event("resumed")
            while True:
                check_clock()
                remaining_ms = max(1, min(250, int((deadline - clock()) * 1000)))
                exited = api.wait(process, remaining_ms)
                check_clock()
                if exited:
                    state["exit_code"] = api.exit_code(process)
                    state["status"] = "exited"
                    break
                check_clock()
                reason = monitor(identity) if monitor else None
                if reason:
                    state["status"] = "observer-stop"
                    state["stop_reason"] = reason
                    break
    except BaseException as exc:
        state["status"] = "deadline" if isinstance(exc, TimeoutError) \
            else "failed"
        state["error"] = {"type": type(exc).__name__,
                          "winerror": getattr(exc, "winerror", None),
                          "errno": getattr(exc, "errno", None)}
    finally:
        # Every mutation below uses an object/handle created in this invocation.
        # Neither termination nor cleanup reopens a PID or scans process names.
        end_cleanup = clock() + 15

        def cleanup_error(operation: str, exc: BaseException) -> None:
            """Keep real cleanup failures even when a later fallback succeeds."""
            state["cleanup_errors"].append(error_record(operation, exc))

        if job is not None:
            try:
                state["limits_at_cleanup"] = api.query_limits(job)
            except BaseException as exc:
                cleanup_error("QueryJobLimitsAtCleanup", exc)
            try:
                active = api.active(job)
            except BaseException as exc:
                cleanup_error("QueryJobActiveBeforeTermination", exc)
                active = None
            if active != 0:
                try:
                    api.terminate_job(job)
                    state["job_termination_requested"] = True
                except BaseException as exc:
                    cleanup_error("TerminateOwnedJob", exc)
                    # Only a failed job termination allows this fallback. A
                    # successful TerminateJobObject is asynchronous: calling
                    # TerminateProcess immediately can race the ongoing exit.
                    if process is not None:
                        try:
                            if not api.wait(process, 0):
                                api.terminate_process(process)
                                state["process_fallback_termination_requested"] = True
                        except BaseException as fallback:
                            cleanup_error("FallbackTerminateOwnedProcess", fallback)

        # An empty job is not proof that the process handle has signaled. Both
        # conditions must be observed, including after successful termination.
        state["owned_job_empty"] = job is None
        state["owned_process_exited"] = process is None
        while True:
            try:
                state["owned_job_empty"] = job is None or api.active(job) == 0
            except BaseException as exc:
                cleanup_error("QueryJobActiveDuringCleanup", exc)
                break
            try:
                state["owned_process_exited"] = (
                    process is None or api.wait(process, 0))
            except BaseException as exc:
                cleanup_error("PollOwnedProcessDuringCleanup", exc)
                break
            if state["owned_job_empty"] and state["owned_process_exited"]:
                break
            remaining = end_cleanup - clock()
            if remaining <= 0:
                cleanup_error("WaitForOwnedJobAndProcess",
                              TimeoutError("Owned cleanup deadline"))
                break
            if process is not None and not state["owned_process_exited"]:
                try:
                    api.wait(process, max(1, min(100, int(remaining * 1000))))
                except BaseException as exc:
                    cleanup_error("WaitForOwnedProcessDuringCleanup", exc)
                    break
            else:
                time.sleep(min(0.05, remaining))
        if process is not None and state["owned_process_exited"]:
            try:
                state["exit_code"] = api.exit_code(process)
            except BaseException as exc:
                cleanup_error("GetOwnedExitCodeDuringCleanup", exc)
        for name, handle in (("job", job),
                             ("thread", process.thread if process else None),
                             ("process", process.process if process else None)):
            if handle is not None:
                try:
                    if not api.close(handle):
                        cleanup_error("CloseOwned" + name.title() + "Handle",
                                      OSError(getattr(api, "last_close_error", None),
                                              "CloseHandle"))
                except BaseException as exc:
                    cleanup_error("CloseOwned" + name.title() + "Handle", exc)
        state["cleanup_errors"].extend(api.warnings)
        if (state["cleanup_errors"]
                or not state.get("owned_job_empty")
                or not state.get("owned_process_exited")):
            state["prior_status"] = state["status"]
            state["status"] = "cleanup-required"
        state["wall_seconds_including_cleanup"] = clock() - started
        try:
            event("finished-" + state["status"])
        finally:
            events.close()
            with (output / "receipt.json").open("x", encoding="utf-8") as file:
                json.dump(state, file, indent=2, ensure_ascii=False,
                          allow_nan=False)
                file.write("\n")
                file.flush()
                os.fsync(file.fileno())
    return state
