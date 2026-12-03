"""Exact CPU-only runtime closure and native-child context for one reviewed ID.

This module never installs or launches anything on import. Other runtime
variants retain their existing launcher behavior. PE reads do not load DLLs.
"""
from __future__ import annotations

from dataclasses import dataclass
import ctypes
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import struct
import subprocess
from typing import Any

VARIANT_ID = "b11838-noprefetch-cpu-v1"
MANIFEST_NAME = "lab-runtime-variant.json"
TOOLS = {"llama-server.exe", "llama-tokenize.exe", "llama-fit-params.exe"}
DLL_NAME = re.compile(r"[a-z0-9_.-]+\.dll\Z")
SHA256 = re.compile(r"[0-9a-f]{64}\Z")


def is_cpu_variant(profile: dict) -> bool:
    """Select only the exact opt-in ID; no generic CPU profile is affected."""
    return (profile.get("runtime_variant") or {}).get("id") == VARIANT_ID


def physical_path(path: Path, *, missing_leaf: bool = False) -> Path:
    """Reject redirects on every existing ancestor before resolving a path."""
    absolute = Path(os.path.abspath(path))
    for candidate in (absolute, *absolute.parents):
        try:
            info = candidate.lstat()
        except FileNotFoundError:
            if missing_leaf and candidate == absolute:
                continue
            raise ValueError("Missing physical path: " + str(candidate))
        if (stat.S_ISLNK(info.st_mode)
                or getattr(info, "st_file_attributes", 0) & 0x400):
            raise ValueError("Redirected runtime path: " + str(candidate))
    return absolute.resolve(strict=not missing_leaf)


def file_hash(path: Path) -> str:
    """Stream a binary digest without retaining its payload in memory."""
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def unique_json(path: Path) -> dict:
    """Reject ambiguous duplicate keys in runtime identity documents."""
    def pairs(items: list) -> dict:
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError("Duplicate runtime JSON member: " + key)
            result[key] = value
        return result
    value = json.loads(path.read_text(encoding="utf-8-sig"),
                       object_pairs_hook=pairs)
    if not isinstance(value, dict):
        raise ValueError("Runtime identity must be an object")
    return value


def policy(catalog: dict) -> dict:
    """Require fixed file pins and CPU roots in the maintained catalog."""
    entry = catalog.get("reviewed_runtime_variants", {}).get(VARIANT_ID)
    if not isinstance(entry, dict):
        raise ValueError("CPU runtime variant is not catalog-pinned")
    closure = entry.get("cpu_closure", {})
    files = closure.get("files", {})
    if (closure.get("schema_version") != 1
            or closure.get("backend_policy") != "cpu-only"
            or not SHA256.fullmatch(closure.get("parent_manifest_sha256", ""))
            or not isinstance(files, dict) or not TOOLS <= files.keys()
            or files.get("llama.dll") != entry.get("llama_sha256")):
        raise ValueError("Invalid CPU closure policy")
    for name, digest in files.items():
        if (not isinstance(name, str) or name != name.lower()
                or not re.fullmatch(r"[a-z0-9_.-]+\.(dll|exe)", name)
                or not isinstance(digest, str) or not SHA256.fullmatch(digest)
                or forbidden_dependency(name)):
            raise ValueError("Invalid or forbidden CPU file pin")
    roots = closure.get("dynamic_cpu_roots")
    expected_roots = sorted(n for n in files if n.startswith("ggml-cpu-"))
    if not expected_roots or roots != expected_roots:
        raise ValueError("CPU dynamic roots differ from pinned inventory")
    return entry


def forbidden_dependency(name: str) -> bool:
    """Block accelerator/remote imports even if present in System32."""
    name = name.lower()
    if name.startswith("ggml-"):
        return name != "ggml-base.dll" and not name.startswith("ggml-cpu-")
    return name.startswith(("cudart", "cublas", "nvrtc", "nvcuda", "nvml",
                            "amdhip", "hiprtc", "opencl", "vulkan"))


def pe_imports(path: Path) -> dict[str, list[str]]:
    """Read bounded AMD64 normal and delay imports without DLL loading.

    Adapted from the source-reviewed Dhir installer, with explicit edge types
    and file-backed RVA/descriptor bounds for this fixed runtime subset.
    """
    with path.open("rb") as stream:
        length = os.fstat(stream.fileno()).st_size

        def at(offset: int, count: int) -> bytes:
            if (offset < 0 or not 0 <= count <= 8192
                    or offset + count > length):
                raise ValueError("Out-of-bounds PE read: " + path.name)
            stream.seek(offset)
            result = stream.read(count)
            if len(result) != count:
                raise ValueError("Truncated PE image")
            return result

        if at(0, 2) != b"MZ":
            raise ValueError("Not a PE image")
        base = struct.unpack("<I", at(0x3c, 4))[0]
        if at(base, 4) != b"PE\0\0":
            raise ValueError("Invalid PE signature")
        machine, sections, _, _, _, size, _ = struct.unpack(
            "<HHIIIHH", at(base + 4, 20))
        optional = at(base + 24, size)
        if (machine != 0x8664 or not 1 <= sections <= 128
                or len(optional) < 112
                or struct.unpack_from("<H", optional)[0] != 0x20b):
            raise ValueError("Expected bounded AMD64 PE32+ image")
        image_base = struct.unpack_from("<Q", optional, 24)[0]
        header_size = struct.unpack_from("<I", optional, 60)[0]
        ranges = []
        for index in range(sections):
            row = at(base + 24 + size + index * 40, 40)
            virtual_size, va, raw_size, offset = struct.unpack_from(
                "<IIII", row, 8)
            if offset + raw_size > length:
                raise ValueError("PE section exceeds file")
            ranges.append((va, max(virtual_size, raw_size), raw_size, offset))

        def rva_bytes(rva: int, count: int) -> bytes:
            if 0 <= rva and rva + count <= header_size:
                return at(rva, count)
            matches = [(va, raw, offset) for va, span, raw, offset in ranges
                       if va <= rva and rva + count <= va + span
                       and rva - va + count <= raw]
            if len(matches) != 1:
                raise ValueError("Unmapped or ambiguous PE RVA")
            va, _, offset = matches[0]
            return at(offset + rva - va, count)

        result = {"normal": [], "delay": []}
        directories = struct.unpack_from("<I", optional, 108)[0]
        for directory, width, kind in ((1, 20, "normal"), (13, 32, "delay")):
            if directories <= directory:
                continue
            position = 112 + directory * 8
            if position + 8 > len(optional):
                raise ValueError("Truncated PE directory array")
            rva, span = struct.unpack_from("<II", optional, position)
            if not rva and not span:
                continue
            if not rva or not width <= span <= 4096 * width:
                raise ValueError("Invalid PE import directory span")
            found = set()
            for index in range(span // width):
                row = struct.unpack("<" + "I" * (width // 4),
                                    rva_bytes(rva + index * width, width))
                if not any(row):
                    break
                name_rva = row[3] if kind == "normal" else row[1]
                if kind == "delay":
                    if row[0] not in (0, 1):
                        raise ValueError("Unsupported PE delay-import flags")
                    if not row[0]:
                        name_rva -= image_base
                name_bytes = bytearray()
                for char_index in range(260):
                    byte = rva_bytes(name_rva + char_index, 1)
                    if byte == b"\0":
                        break
                    name_bytes.extend(byte)
                else:
                    raise ValueError("Unterminated PE import name")
                name = name_bytes.decode("ascii").lower()
                if not DLL_NAME.fullmatch(name):
                    raise ValueError("Invalid PE import basename")
                found.add(name)
            else:
                raise ValueError("Unterminated PE import directory")
            result[kind] = sorted(found)
        return result


def windows_system_directory() -> Path:
    """Resolve Windows' own system directory, not an inherited PATH entry."""
    if os.name != "nt":
        raise ValueError("CPU native context requires Windows")
    buffer = ctypes.create_unicode_buffer(32768)
    count = ctypes.windll.kernel32.GetSystemDirectoryW(buffer, len(buffer))
    if not 0 < count < len(buffer):
        raise ValueError("Cannot resolve Windows System32")
    return physical_path(Path(buffer.value))


def dependency_closure(runtime: Path, entry: dict,
                       system: Path) -> dict:
    """Require every static edge inside the fixed subset or trusted Windows."""
    files = entry["cpu_closure"]["files"]
    edges, external = {}, set()
    for name in sorted(files):
        edges[name] = pe_imports(runtime / name)
        for needed in edges[name]["normal"] + edges[name]["delay"]:
            if forbidden_dependency(needed):
                raise ValueError("Forbidden CPU dependency: " + needed)
            if needed in files:
                continue
            if (needed.startswith(("api-ms-win-", "ext-ms-win-"))
                    or (system / needed).is_file()):
                external.add(needed)
                continue
            raise ValueError("Unresolved CPU dependency: " + needed)
    return {"imports": edges, "system_imports": sorted(external),
            "dynamic_cpu_roots": entry["cpu_closure"]["dynamic_cpu_roots"],
            "method": "bounded AMD64 PE normal/delay plus fixed CPU roots"}


def manifest_document(entry: dict, closure: dict) -> dict:
    """Derive all identity claims from catalog pins, not an installed manifest."""
    selected = entry["cpu_closure"]
    return {"id": VARIANT_ID, "base_commit": entry["base_commit"],
            "llama_sha256": entry["llama_sha256"],
            "backend_policy": "cpu-only",
            "parent_manifest_sha256": selected["parent_manifest_sha256"],
            "source_patch": entry["source_patch"],
            "files": selected["files"], "closure": closure}


def verify_inventory(runtime: Path, entry: dict) -> None:
    """Require exactly pinned flat binaries plus one metadata document."""
    expected = set(entry["cpu_closure"]["files"]) | {MANIFEST_NAME}
    found = {}
    for item in runtime.iterdir():
        physical_path(item)
        key = item.name.lower()
        if not item.is_file() or key in found or item.name != key:
            raise ValueError("CPU inventory contains a directory or collision")
        found[key] = item
    if set(found) != expected:
        raise ValueError("CPU runtime inventory differs from exact catalog pins")
    for name, expected_hash in entry["cpu_closure"]["files"].items():
        if file_hash(found[name]) != expected_hash:
            raise ValueError("CPU runtime SHA256 differs: " + name)


def child_environment(runtime: Path, system: Path, scratch: Path,
                      profile: dict) -> dict[str, str]:
    """Create a minimal child-only environment; inherit no backend controls."""
    # No arbitrary PATH, GGML_BACKEND_PATH, LLAMA_ARG_* or secrets are copied.
    return {"SystemRoot": str(system.parent), "WINDIR": str(system.parent),
            "PATH": os.pathsep.join((str(runtime), str(system))),
            "TEMP": str(scratch), "TMP": str(scratch),
            "LLAMA_LAB_NO_MMAP_PREFETCH": "1",
            "LLAMA_ARG_CHAT_TEMPLATE_KWARGS": json.dumps(
                profile.get("template_kwargs", {}))}


def validate_loaded_modules(paths: list[str], context: NativeContext,
                            system: Path) -> dict:
    """Qualify a real owned-process inventory, beyond static PE assumptions.

    The caller must collect paths from its owned native process. This validates
    that observation; it does not collect it or prove future DLL-search safety.
    An empty or short-lived missed inventory cannot qualify this runtime.
    """
    if not paths or not all(isinstance(item, str) for item in paths):
        raise ValueError("Native module inventory is absent")
    runtime = physical_path(context.runtime)
    system = physical_path(system)
    pinned = set(context.manifest["files"])
    local, external = set(), set()
    for value in paths:
        if not Path(value).is_absolute():
            raise ValueError("Native module inventory lacks an absolute path")
        path = physical_path(Path(value))
        name = path.name.lower()
        if forbidden_dependency(name):
            raise ValueError("Accelerator loaded during CPU qualification: " + name)
        if path.parent == runtime:
            if name not in pinned:
                raise ValueError("Unpinned native module loaded: " + name)
            local.add(name)
        elif name in pinned or not path.is_relative_to(system):
            raise ValueError("External native module path during qualification: " + name)
        else:
            external.add(name)
    backends = sorted(n for n in local if n.startswith("ggml-cpu-"))
    if not backends or not local & TOOLS:
        raise ValueError("Inventory does not establish an owned CPU executable/backend")
    return {"status": "observed-cpu-only", "runtime_modules": sorted(local),
            "system_modules": sorted(external), "cpu_backends": backends,
            "limit": "One owned-process observation, not proof of all future DLL loads."}


def read_module_inventory(pid: int, creation_filetime_100ns: int) -> list[str]:
    """Read one owned AMD64 process's modules using a new read-only handle.

    Match the original Job runner's creation time before enumerating. DLL-load
    races, truncation, process exit and query failures raise; no partial list is
    returned as proof. The caller may retry within its existing stage deadline.
    Only this function's new process handle is closed, never Job/native owners.
    """
    if (type(pid) is not int or not 0 < pid <= 0xffffffff
            or type(creation_filetime_100ns) is not int
            or not 0 < creation_filetime_100ns <= 0xffffffffffffffff):
        raise ValueError("Require original native PID and FILETIME identity")
    if os.name != "nt" or ctypes.sizeof(ctypes.c_void_p) != 8:
        raise OSError("Module inventory requires 64-bit Windows")
    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    handle_type, dword = ctypes.c_void_p, ctypes.c_uint32
    signatures = {
        "OpenProcess": (handle_type, [dword, ctypes.c_int, dword]),
        "CloseHandle": (ctypes.c_int, [handle_type]),
        "GetProcessTimes": (ctypes.c_int, [handle_type] + [ctypes.c_void_p] * 4),
        "K32EnumProcessModulesEx": (ctypes.c_int,
            [handle_type, ctypes.c_void_p, dword, ctypes.POINTER(dword), dword]),
        "K32GetModuleFileNameExW": (dword,
            [handle_type, handle_type, ctypes.c_wchar_p, dword]),
    }
    for name, (result, arguments) in signatures.items():
        function = getattr(kernel, name)
        function.restype, function.argtypes = result, arguments
    # PROCESS_QUERY_INFORMATION | PROCESS_VM_READ; no terminate/write rights.
    handle = kernel.OpenProcess(0x0400 | 0x0010, False, pid)
    if not handle:
        raise ctypes.WinError(ctypes.get_last_error())
    try:
        times = (ctypes.c_uint64 * 4)()
        if not kernel.GetProcessTimes(handle, ctypes.byref(times, 0),
                ctypes.byref(times, 8), ctypes.byref(times, 16),
                ctypes.byref(times, 24)):
            raise ctypes.WinError(ctypes.get_last_error())
        if times[0] != creation_filetime_100ns:
            raise ValueError("Native module reader process identity mismatch")
        modules = (handle_type * 512)()
        needed = dword()
        if not kernel.K32EnumProcessModulesEx(handle, modules,
                ctypes.sizeof(modules), ctypes.byref(needed), 0x03):
            raise ctypes.WinError(ctypes.get_last_error())
        width = ctypes.sizeof(handle_type)
        if (not needed.value or needed.value > ctypes.sizeof(modules)
                or needed.value % width):
            raise ValueError("Module inventory is empty, truncated or oversized")
        paths, characters = [], 0
        for module in modules[:needed.value // width]:
            if not module:
                raise ValueError("Null module handle in native inventory")
            buffer = ctypes.create_unicode_buffer(32768)
            count = kernel.K32GetModuleFileNameExW(
                handle, module, buffer, len(buffer))
            if not count:
                raise ctypes.WinError(ctypes.get_last_error())
            if count >= len(buffer):
                raise ValueError("Truncated native module filename")
            characters += count
            if characters > 262144:
                raise ValueError("Native module inventory text exceeds bound")
            paths.append(buffer.value)
        return paths
    finally:
        # A read handle is independent of the Job runner's original ownership.
        if not kernel.CloseHandle(handle):
            raise ctypes.WinError(ctypes.get_last_error())


@dataclass(frozen=True)
class NativeContext:
    """One verified runtime's native context; never the parent environment."""
    runtime: Path
    env: dict[str, str]
    manifest: dict

    def options(self) -> dict:
        """Supply the same environment/cwd to every native subprocess."""
        return {"env": dict(self.env), "cwd": str(self.runtime)}

    def run(self, tool: str, arguments: list[str], **kwargs: Any) -> Any:
        """Run a bounded reviewed helper using this already-verified context.

        The coordinator still owns memory/event admission and model guards.
        This method is shared by list-devices/tokenize/fit qualification callers.
        """
        if tool not in TOOLS or {"env", "cwd", "shell", "executable"} & kwargs.keys():
            raise ValueError("Invalid CPU native helper or context override")
        if type(kwargs.get("timeout")) not in (int, float):
            raise ValueError("CPU native helper requires a bounded timeout")
        if not 0 < kwargs["timeout"] <= 600:
            raise ValueError("CPU helper timeout outside qualification bounds")
        if os.name == "nt":
            flags = kwargs.get("creationflags", 0)
            if not isinstance(flags, int) or flags & (0x10 | 0x8):
                raise ValueError("CPU helper cannot request a visible/detached console")
            kwargs["creationflags"] = flags | subprocess.CREATE_NO_WINDOW
        return subprocess.run([str(self.runtime / tool), *arguments],
                              **self.options(), **kwargs)


def prepare(runtime: Path, profile: dict, catalog: dict) -> NativeContext:
    """Verify all pinned files and PE edges before any native child can start."""
    if not is_cpu_variant(profile):
        raise ValueError("CPU context requires its exact explicit variant ID")
    entry = policy(catalog)
    requested = profile["runtime_variant"]
    if requested.get("llama_sha256") != entry["llama_sha256"]:
        raise ValueError("CPU profile DLL pin differs from catalog")
    runtime = physical_path(runtime)
    if not runtime.is_dir() or runtime.name != VARIANT_ID:
        raise ValueError("CPU runtime directory identity differs")
    verify_inventory(runtime, entry)
    system = windows_system_directory()
    scratch = physical_path(runtime.with_name(runtime.name + "-scratch"))
    if not scratch.is_dir():
        raise ValueError("CPU runtime scratch directory is missing")
    closure = dependency_closure(runtime, entry, system)
    expected = manifest_document(entry, closure)
    if unique_json(runtime / MANIFEST_NAME) != expected:
        raise ValueError("CPU runtime closure manifest differs")
    return NativeContext(runtime, child_environment(
        runtime, system, scratch, profile), expected)
