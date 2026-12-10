"""Pinned local-model setup, guarded Windows launches and offline-friendly CLI."""
from __future__ import annotations

import argparse
import base64
import ctypes
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import socket
import stat
import subprocess
import sys
import tempfile
import time
from typing import Any
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parent
# The owned launcher uses Python -I, which omits the script directory. Import
# this trusted sibling explicitly ahead of any ambient working-directory path.
sys.path.insert(0, str(ROOT))
import cpu_runtime  # noqa: E402

GIB = 1024 ** 3
# Lab default stop floors (skill evaluation.md). A profile may raise them, never lower them:
# 0.5 GiB floors let available RAM reach 0.42 GiB under the owner's apps on 3 Nov.
LAB_MIN_STOP_RAM_FREE_GIB = 2.5
LAB_MIN_STOP_COMMIT_GIB = 1.0


def read_json(path: Path) -> Any:
    """Read UTF-8 JSON, tolerating PowerShell's BOM."""
    return json.loads(path.read_text(encoding="utf-8-sig"))


def save_json(path: Path, value: Any) -> None:
    """Write a readable evidence artifact without overwriting its parent tree."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")


def digest(path: Path) -> str:
    """Hash large files with bounded memory."""
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def verify(path: Path, spec: dict) -> None:
    """Reject both incomplete files and unexpected publisher content."""
    if path.stat().st_size != spec["bytes"]:
        raise ValueError(f"Size mismatch: {path.name}")
    if digest(path) != spec["sha256"]:
        raise ValueError(f"SHA256 mismatch: {path.name}")


def download(spec: dict, target: Path, *, reserve_bytes: int | None = None) -> None:
    """Resume a pinned download, then publish only verified bytes."""
    headroom = 512 * 1024 ** 2 if reserve_bytes is None else reserve_bytes
    if headroom < 0:
        raise ValueError("Disk reserve must be nonnegative")
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        verify(target, spec)
        print(f"Already verified: {target.name}")
        return
    partial = target.with_name(target.name + ".part")
    offset = partial.stat().st_size if partial.exists() else 0
    if offset > spec["bytes"]:
        raise ValueError("Oversized partial; inspect it before retrying")
    if offset == spec["bytes"]:
        verify(partial, spec)
        if reserve_bytes is not None and shutil.disk_usage(target.parent).free < headroom:
            raise ValueError("Disk reserve no longer fits after verification")
        partial.rename(target)
        return
    needed = spec["bytes"] - offset + headroom
    if shutil.disk_usage(target.parent).free < needed:
        raise ValueError("Insufficient disk space for download plus headroom")
    headers = {"User-Agent": "local-coding-lab/0.1"}
    if offset:
        headers["Range"] = f"bytes={offset}-"
    request = urllib.request.Request(spec["url"], headers=headers)
    with urllib.request.urlopen(request, timeout=60) as response:
        if offset and response.status == 206:
            expected = f"bytes {offset}-"
            if not response.headers.get("Content-Range", "").startswith(expected):
                raise ValueError("Server returned the wrong resume range")
            mode = "ab"
        elif response.status == 200:
            offset, mode = 0, "wb"
            if shutil.disk_usage(target.parent).free < spec["bytes"] + headroom:
                raise ValueError("Server cannot resume; need full download space")
        else:
            raise ValueError(f"Unexpected download status {response.status}")
        with partial.open(mode) as stream:
            total, announced = offset, time.monotonic()
            while block := response.read(4 * 1024 ** 2):
                if reserve_bytes is not None:
                    # Check before writing, including this block and all bytes still to come.
                    if shutil.disk_usage(target.parent).free < spec["bytes"] - total + headroom:
                        raise ValueError("Disk reserve no longer fits during download")
                total += len(block)
                if total > spec["bytes"]:
                    raise ValueError("Download exceeds pinned size")
                stream.write(block)
                if time.monotonic() - announced > 5:
                    print(f"{target.name}: {total / spec['bytes']:.1%}", flush=True)
                    announced = time.monotonic()
    verify(partial, spec)
    if reserve_bytes is not None and shutil.disk_usage(target.parent).free < headroom:
        raise ValueError("Disk reserve no longer fits after verification")
    partial.rename(target)


def extract_zip(archive: Path, destination: Path) -> None:
    """Extract only ordinary, contained files; reject path tricks and collisions."""
    with zipfile.ZipFile(archive) as bundle:
        members = bundle.infolist()
        for item in members:
            path = PurePosixPath(item.filename.replace("\\", "/"))
            mode = item.external_attr >> 16
            if (path.is_absolute() or ".." in path.parts
                    or any(":" in part for part in path.parts)
                    or stat.S_ISLNK(mode)):
                raise ValueError("Unsafe path or symlink in archive")
            target = destination.joinpath(*path.parts)
            if not target.resolve().is_relative_to(destination.resolve()):
                raise ValueError("Archive escapes installation directory")
            if target.exists() and not item.is_dir():
                raise ValueError("Overlapping runtime archive files")
        if sum(item.file_size for item in members) > 8 * GIB:
            raise ValueError("Unexpected runtime extraction size")
        for item in members:
            target = destination.joinpath(*PurePosixPath(
                item.filename.replace("\\", "/")).parts)
            if item.is_dir():
                target.mkdir(parents=True, exist_ok=True)
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                with bundle.open(item) as src, target.open("xb") as dst:
                    shutil.copyfileobj(src, dst)


def runtime_path(data: Path) -> Path:
    """Keep this installation independent from existing llama.cpp folders."""
    return data / "runtime" / "b11562-cuda12.4"


def install_runtime(data: Path, apply: bool) -> None:
    """Install both pinned runtime and CUDA DLL archives into a new directory."""
    spec = read_json(ROOT / "catalog/runtime.json")
    target = runtime_path(data)
    print(json.dumps({"destination": str(target), "assets": spec["assets"]}, indent=2))
    if not apply:
        print("Plan only. Add --apply to download and install.")
        return
    if target.exists():
        raise ValueError("Runtime destination exists; will not overwrite it")
    archives = []
    for asset in spec["assets"]:
        archive = data / "downloads" / asset["filename"]
        download(asset, archive)
        archives.append(archive)
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="runtime-", dir=target.parent) as tmp:
        stage = Path(tmp) / "contents"
        stage.mkdir()
        for archive in archives:
            extract_zip(archive, stage)
        if not list(stage.rglob("llama-server.exe")):
            raise ValueError("Runtime archive lacks llama-server.exe")
        save_json(stage / "installation.json", spec)
        stage.rename(target)
    print(f"Installed {target}")


def model_spec(key: str) -> dict:
    """Resolve a model to an immutable publisher revision and file hash.

    `filename` is the local path under the models directory; `remote_filename`
    (optional) is the publisher's relative file path when the local layout
    differs. Publisher subdirectories are valid and remain part of the URL.
    """
    model = dict(read_json(ROOT / "catalog/models.json")["models"][key])
    remote = model.get("remote_filename", model["filename"])
    model["url"] = (f"https://huggingface.co/{model['repo']}/resolve/"
                    f"{model['revision']}/{remote}")
    return model


def model_artifacts(spec: dict) -> list[dict]:
    """Resolve every required shard without trusting local path components."""
    additions = spec.get("additional_files", [])
    if not isinstance(additions, list):
        raise ValueError("additional_files must be a list of pinned artifacts")
    artifacts, seen = [], set()
    for entry in [spec, *additions]:
        if not isinstance(entry, dict):
            raise ValueError("Model artifact must be an object")
        name = entry["filename"]
        if (not isinstance(name, str) or not name or name in (".", "..")
                or any(character in name for character in ("/", "\\", ":"))
                or name.rstrip(" .") != name or name.casefold() in seen):
            raise ValueError("Model filenames must be unique plain local names")
        seen.add(name.casefold())
        checksum = entry["sha256"]
        if (not isinstance(checksum, str) or len(checksum) != 64
                or any(character not in "0123456789abcdef" for character in checksum)
                or not isinstance(entry["bytes"], int) or entry["bytes"] <= 0):
            raise ValueError("Every model artifact needs a positive size and SHA256")
        remote = entry.get("remote_filename", name)
        artifacts.append({**entry, "url":
            f"https://huggingface.co/{spec['repo']}/resolve/{spec['revision']}/{remote}"})
    return artifacts


def model_artifact_paths(first: Path, spec: dict) -> list[tuple[Path, dict]]:
    """Bind sibling shards to the selected first file's directory."""
    artifacts = model_artifacts(spec)
    if len(artifacts) > 1 and first.name != artifacts[0]["filename"]:
        raise ValueError("Split GGUF first-shard filename must match its catalog pin")
    directory = first.parent.resolve()
    targets = []
    for index, artifact in enumerate(artifacts):
        path = first if index == 0 else directory / artifact["filename"]
        if not path.resolve().is_relative_to(directory):
            raise ValueError("Model artifact escapes the selected directory")
        targets.append((path, artifact))
    return targets


def verify_model_files(first: Path, spec: dict) -> None:
    """Never start an engine with an unverified automatic sibling shard."""
    for path, artifact in model_artifact_paths(first, spec):
        verify(path, artifact)


def download_model_files(spec: dict, directory: Path) -> None:
    """Check whole-set capacity, then resume and verify every required file."""
    targets = model_artifact_paths(directory / spec["filename"], spec)
    directory.mkdir(parents=True, exist_ok=True)
    remaining = 0
    for path, artifact in targets:
        if path.exists():
            verify(path, artifact)
            continue
        partial = path.with_name(path.name + ".part")
        if not partial.resolve().is_relative_to(directory.resolve()):
            raise ValueError("Model partial escapes the selected directory")
        offset = partial.stat().st_size if partial.exists() else 0
        if offset > artifact["bytes"]:
            raise ValueError("Oversized partial; inspect it before retrying")
        remaining += artifact["bytes"] - offset
    if remaining and shutil.disk_usage(directory).free < remaining + 512 * 1024 ** 2:
        raise ValueError("Insufficient disk space for the whole model set plus headroom")
    for path, artifact in targets:
        download(artifact, path)


def memory_snapshot() -> dict:
    """Read Windows physical RAM and GPU 0; never count shared RAM as VRAM."""
    result: dict = {"time": time.time(), "platform": sys.platform}
    if sys.platform == "win32":
        class Memory(ctypes.Structure):
            _fields_ = [("length", ctypes.c_ulong), ("load", ctypes.c_ulong)] + [
                (name, ctypes.c_ulonglong) for name in (
                    "total", "free", "page_total", "page_free", "virt_total",
                    "virt_free", "extended")]
        memory = Memory()
        memory.length = ctypes.sizeof(memory)
        if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(memory)):
            raise OSError("Windows physical-memory query failed")
        # Commit fields may reflect a tighter limit on this calling process.
        result.update(ram_total_gib=memory.total / GIB,
                      ram_free_gib=memory.free / GIB,
                      commit_limit_gib=memory.page_total / GIB,
                      commit_available_gib=memory.page_free / GIB)
    try:
        command = ["nvidia-smi", "--id=0", "--query-gpu=memory.total,memory.free,temperature.gpu,name,driver_version", "--format=csv,noheader,nounits"]
        query = subprocess.run(command, capture_output=True, text=True,
                               timeout=5, check=True)
        values = [value.strip() for value in query.stdout.splitlines()[0].split(",")]
        result.update(vram_total_mib=float(values[0]), vram_free_mib=float(values[1]),
                      gpu_c=float(values[2]), gpu=values[3], driver=values[4])
    except (OSError, subprocess.SubprocessError, ValueError, IndexError):
        result["gpu_error"] = "Cannot read GPU 0 through nvidia-smi"
    return result


def check_stop_floors(profile: dict) -> None:
    """Refuse a profile whose stop floors are below the lab defaults."""
    if profile.get("stop_min_ram_free_gib", 0) < LAB_MIN_STOP_RAM_FREE_GIB:
        raise ValueError(f"stop_min_ram_free_gib must be at least {LAB_MIN_STOP_RAM_FREE_GIB}")
    # Profiles from before the WDDM commit finding have no commit floor; a set one cannot be lower.
    if profile.get("stop_min_commit_available_gib", LAB_MIN_STOP_COMMIT_GIB) < LAB_MIN_STOP_COMMIT_GIB:
        raise ValueError(f"stop_min_commit_available_gib must be at least {LAB_MIN_STOP_COMMIT_GIB}")


def check_memory(snapshot: dict, profile: dict, loading: bool) -> None:
    """Fail closed if telemetry is missing or the measured floor is crossed."""
    prefix = "load_min" if loading else "stop_min"
    for field in ("ram_free_gib", "vram_free_mib"):
        threshold = profile[f"{prefix}_{field}"]
        if field not in snapshot or snapshot[field] < threshold:
            raise ValueError(f"{field} below {threshold} or unavailable")
    commit_floor = profile.get(f"{prefix}_commit_available_gib")
    if commit_floor is not None and (
            "commit_available_gib" not in snapshot
            or snapshot["commit_available_gib"] < commit_floor):
        raise ValueError(f"commit_available_gib below {commit_floor} or unavailable")
    if snapshot.get("gpu_c", 100) >= profile["stop_gpu_c"]:
        raise ValueError("GPU temperature reached the profile stop threshold")


def process_memory(pid: int) -> dict:
    """Measure resident/private bytes of the owned Windows server process."""
    if sys.platform != "win32":
        return {}
    from ctypes import wintypes

    class Counters(ctypes.Structure):
        _fields_ = [("cb", wintypes.DWORD), ("faults", wintypes.DWORD)] + [
            (name, ctypes.c_size_t) for name in (
                "peak_working", "working", "peak_paged", "paged",
                "peak_nonpaged", "nonpaged", "pagefile", "peak_pagefile",
                "private")]

    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    psapi = ctypes.WinDLL("psapi", use_last_error=True)
    kernel.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
    kernel.OpenProcess.restype = wintypes.HANDLE
    kernel.CloseHandle.argtypes = [wintypes.HANDLE]
    psapi.GetProcessMemoryInfo.argtypes = [wintypes.HANDLE,
                                          ctypes.POINTER(Counters), wintypes.DWORD]
    handle = kernel.OpenProcess(0x410, False, pid)
    if not handle:
        return {"process_memory_error": "Process exited or access unavailable"}
    try:
        counters = Counters()
        counters.cb = ctypes.sizeof(counters)
        if not psapi.GetProcessMemoryInfo(handle, ctypes.byref(counters), counters.cb):
            return {"process_memory_error": "GetProcessMemoryInfo failed"}
        return {"process_working_set_gib": counters.working / GIB,
                "process_private_gib": counters.private / GIB,
                "process_page_fault_count": counters.faults,
                "process_peak_working_set_gib": counters.peak_working / GIB}
    finally:
        kernel.CloseHandle(handle)


def limit_owned_working_set(pid: int, maximum_gib: float) -> dict:
    """Bound only an owned child's resident set for an explicit mmap trial.

    This is not an allocation/commit cap and does not change Windows pagefile
    settings. Page faults include soft faults; they are not disk-read counts.
    """
    if sys.platform != 'win32' or maximum_gib <= 0:
        raise ValueError('A positive Windows working-set limit is required')
    from ctypes import wintypes
    kernel = ctypes.WinDLL('kernel32', use_last_error=True)
    kernel.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
    kernel.OpenProcess.restype = wintypes.HANDLE
    kernel.CloseHandle.argtypes = [wintypes.HANDLE]
    kernel.SetProcessWorkingSetSizeEx.argtypes = [
        wintypes.HANDLE, ctypes.c_size_t, ctypes.c_size_t, wintypes.DWORD]
    kernel.GetProcessWorkingSetSizeEx.argtypes = [
        wintypes.HANDLE, ctypes.POINTER(ctypes.c_size_t),
        ctypes.POINTER(ctypes.c_size_t), ctypes.POINTER(wintypes.DWORD)]
    handle = kernel.OpenProcess(0x100 | 0x400, False, pid)
    if not handle:
        raise ctypes.WinError(ctypes.get_last_error())
    try:
        maximum = int(maximum_gib * GIB)
        # MIN_DISABLE (2), MAX_ENABLE (4): no minimum residency reservation.
        if not kernel.SetProcessWorkingSetSizeEx(handle, 204800, maximum, 6):
            raise ctypes.WinError(ctypes.get_last_error())
        minimum_read, maximum_read = ctypes.c_size_t(), ctypes.c_size_t()
        flags = wintypes.DWORD()
        if not kernel.GetProcessWorkingSetSizeEx(
                handle, ctypes.byref(minimum_read), ctypes.byref(maximum_read),
                ctypes.byref(flags)):
            raise ctypes.WinError(ctypes.get_last_error())
        if not flags.value & 4 or maximum_read.value > maximum + 4096:
            raise ValueError('Windows did not confirm the resident-set bound')
        return {'pid': pid, 'requested_maximum_gib': maximum_gib,
                'maximum_bytes': maximum_read.value,
                'minimum_bytes': minimum_read.value, 'flags': flags.value,
                'note': 'Resident working-set cap, not total commit or GPU allocation cap.'}
    finally:
        kernel.CloseHandle(handle)


def working_set_cap(profile: dict, snapshot: dict) -> float:
    """Use available RAM up to an explicit cap while preserving host headroom."""
    maximum = float(profile['working_set_limit_gib'])
    if 'working_set_reserve_gib' in profile:
        reserve = float(profile['working_set_reserve_gib'])
        if reserve < profile['stop_min_ram_free_gib']:
            raise ValueError('Working-set reserve cannot be below the RAM stop floor')
        maximum = min(maximum, snapshot['ram_free_gib'] - reserve)
    if maximum <= 0:
        raise ValueError('No resident working-set allowance remains')
    return maximum


def check_reasoning_settings(profile: dict) -> None:
    """Reject a profile whose CLI silently overrides its declared thinking mode."""
    intended = profile.get("template_kwargs", {}).get("enable_thinking")
    if not isinstance(intended, bool):
        return
    args = profile.get("args", [])
    explicit = None
    for index, argument in enumerate(args):
        if argument in ("--reasoning", "-rea") and index + 1 < len(args):
            explicit = args[index + 1]
        elif argument.startswith("--reasoning="):
            explicit = argument.split("=", 1)[1]
    if explicit in ("on", "off") and (explicit == "on") != intended:
        raise ValueError("Profile enable_thinking conflicts with explicit --reasoning mode")


def build_command(exe: Path, model: Path, profile: dict, port: int) -> list[str]:
    """Build an argument array, never interpolate paths into shell commands."""
    check_reasoning_settings(profile)
    return [str(exe), "-m", str(model), "--host", "127.0.0.1", "--port", str(port),
            "--alias", profile["alias"], "--parallel", "1", *profile["args"]]


def is_hardware_stop_event(event: dict) -> bool:
    """Match event providers as well as IDs; a TPM18 is not a WHEA18."""
    provider, event_id, level = (
        event.get("provider"), event.get("id"), event.get("level"))
    if (not isinstance(provider, str) or type(event_id) is not int
            or type(level) is not int):
        raise ValueError("Malformed Windows hardware-event record")
    if provider == "Microsoft-Windows-WHEA-Logger":
        return True
    return (provider, event_id) in {
        ("Microsoft-Windows-Kernel-Power", 41),
        ("EventLog", 6008),
        ("Microsoft-Windows-WER-SystemErrorReporting", 1001),
        ("Microsoft-Windows-WER-SystemErrorReporting", 1019),
        ("Display", 4101),
    } or (provider.casefold() == "nvlddmkm" and level in (1, 2, 3))


def check_hardware_events(since: str) -> None:
    """Refuse new WHEA, GPU recovery, bugcheck or unexpected-restart evidence.

    This cannot prevent a kernel crash. It prevents an empty WHEA query from
    being mistaken for a clean postflight when Windows recorded a GPU TDR.
    """
    when = datetime.fromisoformat(since.replace("Z", "+00:00"))
    utc = when.astimezone(timezone.utc).isoformat(timespec="milliseconds")
    utc = utc.replace("+00:00", "Z")
    providers = (
        "Microsoft-Windows-WHEA-Logger", "Microsoft-Windows-Kernel-Power",
        "EventLog", "Microsoft-Windows-WER-SystemErrorReporting",
        "Display", "nvlddmkm",
    )
    selectors = " or ".join(f"Provider[@Name='{name}']"
                            for name in providers)
    query = f"*[System[TimeCreated[@SystemTime >= '{utc}'] and ({selectors})]]"
    # Both interpolated values are generated from validated dates/constants.
    # XPath avoids treating an unregistered optional provider as query failure.
    script = (
        "$ErrorActionPreference='Stop'; "
        f'$query="{query}"; '
        "try { $events=@(Get-WinEvent -LogName System -FilterXPath $query "
        "-ErrorAction Stop) } catch { "
        "if ($_.FullyQualifiedErrorId -like 'NoMatchingEventsFound*') { exit 0 }; exit 3 }; "
        "@($events | ForEach-Object { [pscustomobject]@{ "
        "time=$_.TimeCreated.ToUniversalTime().ToString('o'); "
        "provider=$_.ProviderName; id=[int]$_.Id; level=[int]$_.Level; "
        "record_id=$_.RecordId } }) | ConvertTo-Json -Compress; exit 0"
    )
    encoded = base64.b64encode(script.encode("utf-16-le")).decode("ascii")
    result = subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive",
                             "-EncodedCommand", encoded], capture_output=True,
                            timeout=10, creationflags=subprocess.CREATE_NO_WINDOW)
    if result.returncode:
        raise ValueError("Could not check Windows hardware events")
    try:
        content = result.stdout.decode("utf-8-sig").strip()
        records = json.loads(content) if content else []
        records = [records] if isinstance(records, dict) else records
        if not isinstance(records, list):
            raise ValueError("Event response is not a list")
        if any(not isinstance(row, dict) for row in records):
            raise ValueError("Event response contains a non-object")
        stopping = [row for row in records if is_hardware_stop_event(row)]
    except (ValueError, UnicodeError) as error:
        raise ValueError("Could not validate Windows hardware events") from error
    if stopping:
        details = "; ".join(
            f"{row['provider']}:{row['id']} at {row.get('time', 'unknown')}"
            for row in stopping[:8])
        raise ValueError("New Windows hardware/display/restart event; "
                         f"preserve logs before another load: {details}")


def check_single_server() -> None:
    """Reject an existing supported inference engine; never stop another process."""
    script = ("$ErrorActionPreference='Stop'; try { "
              "$servers=@(Get-CimInstance Win32_Process -Filter \""
              "Name='llama-server.exe' OR Name='strata.exe' OR "
              "Name='strata-q36.exe'\"); "
              "if ($servers.Count) { exit 2 }; exit 0 } catch { exit 3 }")
    encoded = base64.b64encode(script.encode('utf-16-le')).decode('ascii')
    result = subprocess.run(['powershell.exe', '-NoProfile', '-NonInteractive',
                             '-EncodedCommand', encoded], capture_output=True,
                            timeout=10, creationflags=subprocess.CREATE_NO_WINDOW)
    if result.returncode:
        raise ValueError('Another inference engine exists or process inventory is unavailable')


def process_gpu_snapshot(pid: int) -> dict:
    """Sample WDDM process counters; do not infer an exclusive VRAM partition."""
    if sys.platform != 'win32' or not isinstance(pid, int) or pid <= 0:
        return {'error': 'Windows process ID required'}
    script = ("$ErrorActionPreference='Stop'; "
              "@(Get-CimInstance Win32_PerfFormattedData_GPUPerformanceCounters_GPUProcessMemory | "
              f"Where-Object Name -like 'pid_{pid}_*phys_0' | "
              "Select-Object Name,DedicatedUsage,SharedUsage) | ConvertTo-Json -Compress")
    encoded = base64.b64encode(script.encode('utf-16-le')).decode('ascii')
    try:
        result = subprocess.run(['powershell.exe', '-NoProfile', '-NonInteractive',
                                 '-EncodedCommand', encoded], capture_output=True,
                                text=True, timeout=15, check=True,
                                creationflags=subprocess.CREATE_NO_WINDOW)
        value = json.loads(result.stdout)
        rows = value if isinstance(value, list) else [value]
        return {'time': time.time(), 'pid': pid, 'rows': rows,
                'dedicated_gib': sum(row['DedicatedUsage'] for row in rows)/GIB,
                'shared_gib': sum(row['SharedUsage'] for row in rows)/GIB,
                'note': 'WDDM process counters can overlap across processes and have reporting limitations. Do not sum them as exclusive physical VRAM; compare device-wide headroom and loader buffers. Shared usage also overlaps host RAM; do not add it to process working set.'}
    except (ValueError, TypeError, KeyError, OSError, subprocess.SubprocessError):
        return {'time': time.time(), 'pid': pid, 'error': 'WDDM counters unavailable'}


def runtime_environment(runtime: Path, profile: dict) -> tuple[dict, dict | None]:
    """Require an explicit identity for the isolated mmap-prefetch experiment."""
    if cpu_runtime.is_cpu_variant(profile):
        raise ValueError('CPU variant requires verified native environment AND cwd')
    env = dict(os.environ)
    env.pop('LLAMA_LAB_NO_MMAP_PREFETCH', None)
    env['LLAMA_ARG_CHAT_TEMPLATE_KWARGS'] = json.dumps(profile['template_kwargs'])
    requested = profile.get('runtime_variant')
    manifest_path = runtime / 'lab-runtime-variant.json'
    if not requested:
        if manifest_path.exists():
            raise ValueError('Modified runtime requires an explicit runtime_variant profile')
        return env, None
    manifest = read_json(manifest_path)
    catalog = read_json(ROOT / 'catalog/runtime.json')
    # Preserve the historical control; newer experiments also require a
    # catalog-pinned DLL, rather than trusting a profile/manifest pair alone.
    if requested.get('id') == 'b11562-noprefetch-v1':
        expected_commit = catalog['commit']
    else:
        reviewed = catalog.get('reviewed_runtime_variants', {}).get(
            requested.get('id'), {})
        expected_commit = reviewed.get('base_commit')
        if (not expected_commit or reviewed.get('llama_sha256')
                != requested.get('llama_sha256')):
            raise ValueError('Modified runtime variant is not catalog-pinned')
    if (not expected_commit
            or manifest.get('id') != requested['id']
            or manifest.get('base_commit') != expected_commit
            or manifest.get('llama_sha256') != requested.get('llama_sha256')
            or digest(runtime / 'llama.dll') != requested['llama_sha256']):
        raise ValueError('Modified runtime identity or llama.dll hash differs from profile')
    env['LLAMA_LAB_NO_MMAP_PREFETCH'] = '1'
    return env, manifest


def run_server(args: argparse.Namespace, data: Path) -> None:
    """Own one foreground session, monitoring resources until it stops."""
    profile = read_json(ROOT / "profiles" / (args.profile + ".json"))
    check_stop_floors(profile)
    idle_seconds = getattr(args, "idle_seconds", None)
    if idle_seconds is not None:
        if not 1 <= idle_seconds <= 86400:
            raise ValueError("Idle timeout must be between 1 and 86400 seconds")
        if "--sleep-idle-seconds" in profile["args"]:
            raise ValueError("Profile already specifies an idle timeout")
        profile["args"].extend(["--sleep-idle-seconds", str(idle_seconds)])
    if not profile["locally_tested"] and not args.experimental:
        raise ValueError("Untested profile: inspect it, then use --experimental")
    spec = model_spec(profile["model"])
    model = Path(args.model_path).resolve() if args.model_path else data / "models" / spec["filename"]
    if args.runtime_dir:
        runtime = Path(args.runtime_dir).resolve()
    else:
        runtime = runtime_path(data)
    executables = list(runtime.rglob("llama-server.exe"))
    if len(executables) != 1:
        raise ValueError("Expected exactly one llama-server.exe in runtime directory")
    command = build_command(executables[0], model, profile, args.port)
    print(subprocess.list2cmdline(command))
    if not args.apply:
        print("Plan only; --apply starts the server. Ctrl+C stops only this child.")
        return
    if sys.platform != "win32":
        raise ValueError("Guarded CUDA launcher currently supports Windows only")
    stop_file = Path(args.stop_file).resolve() if args.stop_file else None
    if stop_file and stop_file.exists():
        raise ValueError("Stop file already exists; choose a fresh experiment path")
    verify_model_files(model, spec)
    since = datetime.now(timezone.utc).isoformat()
    check_hardware_events(since)
    preflight_memory = memory_snapshot()
    check_memory(preflight_memory, profile, loading=True)
    check_single_server()
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", args.port))
    # Only the explicit CPU subset needs this new early identity/closure gate.
    # Other variants retain their existing probe and environment behavior.
    cpu_context = None
    native_options = {}
    if cpu_runtime.is_cpu_variant(profile):
        cpu_context = cpu_runtime.prepare(
            runtime, profile, read_json(ROOT / 'catalog/runtime.json'))
        native_options = cpu_context.options()
    help_text = subprocess.run([str(executables[0]), "--help"], capture_output=True,
                               text=True, encoding="utf-8", errors="replace", timeout=30,
                               **native_options)
    if cpu_context is not None and help_text.returncode != 0:
        raise ValueError('CPU runtime help probe failed')
    for flag in profile["args"]:
        if flag.startswith("--") and flag not in help_text.stdout + help_text.stderr:
            raise ValueError(f"Runtime does not advertise {flag}")
    version = subprocess.run([str(executables[0]), "--version"], capture_output=True,
                             text=True, encoding="utf-8", errors="replace", timeout=30,
                             **native_options)
    if cpu_context is not None and version.returncode != 0:
        raise ValueError('CPU runtime version probe failed')
    runtime_catalog = read_json(ROOT / "catalog/runtime.json")
    reviewed = [runtime_catalog["commit"][:9]] + [
        alternate["commit"][:9] for alternate in runtime_catalog.get("reviewed_alternates", [])]
    if not any(commit in version.stdout + version.stderr for commit in reviewed):
        raise ValueError("Runtime commit is not the pinned b11562 or a reviewed alternate; "
                         "add a hash-verified entry to catalog/runtime.json reviewed_alternates")
    if cpu_context is None:
        env, variant = runtime_environment(runtime, profile)
    else:
        env, variant = cpu_context.env, cpu_context.manifest
    run_dir = data / "runs" / time.strftime("server-%Y%m%d-%H%M%S")
    run_dir.mkdir(parents=True, exist_ok=False)
    save_json(run_dir / "launch.json", {"command": command, "profile": profile,
                                        "preflight_memory": preflight_memory,
                                        "runtime_variant": variant,
                                        "mmap_prefetch_disabled": variant is not None})
    child = None
    next_events = time.monotonic() + 30
    outcome = {"status": "exited"}
    try:
        with (run_dir / "server.log").open("wb") as log:
            child = subprocess.Popen(command, stdout=log, stderr=log, env=env,
                                     creationflags=subprocess.CREATE_NO_WINDOW,
                                     **({'cwd': str(cpu_context.runtime)}
                                        if cpu_context is not None else {}))
            startup_watch_until = time.monotonic() + 120
            if profile.get('working_set_limit_gib') is not None:
                save_json(run_dir / 'working-set-limit.json',
                          limit_owned_working_set(
                              child.pid, working_set_cap(profile, preflight_memory)))
            save_json(run_dir / "process.json", {"pid": child.pid,
                      "launcher_pid": os.getpid(), "stop_file": str(stop_file) if stop_file else None})
            print(f"PID {child.pid}; loading. Logs: {run_dir}; health at localhost:{args.port}/health")
            with (run_dir / "memory.jsonl").open("a", encoding="utf-8") as telemetry:
                while child.poll() is None:
                    if stop_file and stop_file.exists():
                        outcome = {"status": "requested_stop"}
                        break
                    snapshot = memory_snapshot()
                    snapshot.update(process_memory(child.pid))
                    telemetry.write(json.dumps(snapshot) + "\n")
                    telemetry.flush()
                    check_memory(snapshot, profile, loading=False)
                    if time.monotonic() >= next_events:
                        check_hardware_events(since)
                        next_events = time.monotonic() + 30
                    time.sleep(1 if time.monotonic() < startup_watch_until else 5)
            if child.returncode:
                raise ValueError(f"llama-server exited {child.returncode}; see {run_dir}")
    except BaseException as exc:
        outcome = {"status": "stopped", "reason": str(exc) or type(exc).__name__}
        raise
    finally:
        if child is not None and child.poll() is None:
            child.terminate()
            try:
                child.wait(timeout=10)
            except subprocess.TimeoutExpired:
                child.kill()
                child.wait(timeout=10)
        save_json(run_dir / "stop.json", outcome)


def main() -> int:
    """Dispatch explicit lab operations; downloads and launches default to plans."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", default=str(ROOT / "local-data"))
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("doctor", help="Read RAM/VRAM; does not load a model")
    sub.add_parser("list", help="List pinned downloadable candidates")
    runtime = sub.add_parser("install-runtime")
    runtime.add_argument("--apply", action="store_true")
    model = sub.add_parser("download-model")
    model.add_argument("model", choices=list(read_json(ROOT / "catalog/models.json")["models"]))
    model.add_argument("--apply", action="store_true")
    run = sub.add_parser("run")
    run.add_argument("--profile", choices=[p.stem for p in (ROOT / "profiles").glob("*.json")], required=True)
    run.add_argument("--model-path")
    run.add_argument("--runtime-dir")
    run.add_argument("--port", type=int, default=8080)
    run.add_argument("--apply", action="store_true")
    run.add_argument("--experimental", action="store_true")
    run.add_argument("--stop-file", help="Fresh file path; create it to stop only this session")
    run.add_argument("--idle-seconds", type=int,
                     help="Native idle unload timeout, 1..86400 seconds; next task reloads")
    args = parser.parse_args()
    data = Path(args.data_dir).resolve()
    try:
        if args.command == "doctor":
            print(json.dumps(memory_snapshot(), indent=2))
        elif args.command == "list":
            for key, value in read_json(ROOT / "catalog/models.json")["models"].items():
                print(f"{key:20s} {value['bytes'] / GIB:6.3f} GiB  {value['status']}")
        elif args.command == "install-runtime":
            install_runtime(data, args.apply)
        elif args.command == "download-model":
            spec = model_spec(args.model)
            print(json.dumps(spec, indent=2))
            if args.apply:
                download_model_files(spec, data / "models")
            else:
                print("Plan only. Add --apply to download.")
        elif args.command == "run":
            run_server(args, data)
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as exc:
        print(f"Stopped: {exc}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("Stopped this lab session.")
        return 130
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
