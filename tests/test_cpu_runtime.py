"""Offline CPU closure boundaries with synthetic PE bytes and fake children."""
import argparse
from copy import deepcopy
import contextlib
import ctypes
import hashlib
import io
import json
import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
from types import SimpleNamespace
from typing import Any
import unittest
from unittest import mock

import cpu_runtime as cpu
import lab


def pe_bytes(normal: str = "kernel32.dll", delay: str = "") -> bytes:
    """Create tiny non-executable PE table data for the parser's boundaries."""
    data = bytearray(4096)
    data[:2] = b"MZ"
    struct.pack_into("<I", data, 0x3c, 0x80)
    data[0x80:0x84] = b"PE\0\0"
    struct.pack_into("<HHIIIHH", data, 0x84, 0x8664, 1, 0, 0, 0, 240, 0)
    optional = 0x98
    struct.pack_into("<H", data, optional, 0x20b)
    struct.pack_into("<Q", data, optional + 24, 0x140000000)
    struct.pack_into("<I", data, optional + 60, 0x400)
    struct.pack_into("<I", data, optional + 108, 16)
    struct.pack_into("<IIII", data, optional + 240 + 8,
                     0xc00, 0x1000, 0xc00, 0x400)
    if normal:
        struct.pack_into("<II", data, optional + 120, 0x1000, 40)
        struct.pack_into("<IIIII", data, 0x400, 0, 0, 0, 0x1100, 0)
        encoded = normal.encode("ascii") + b"\0"
        data[0x500:0x500 + len(encoded)] = encoded
    if delay:
        struct.pack_into("<II", data, optional + 112 + 13 * 8, 0x1040, 64)
        struct.pack_into("<IIIIIIII", data, 0x440, 1, 0x1140, 0, 0, 0, 0, 0, 0)
        encoded = delay.encode("ascii") + b"\0"
        data[0x540:0x540 + len(encoded)] = encoded
    return bytes(data)


class CpuRuntimeTests(unittest.TestCase):
    """Reject unsafe discovery paths while preserving other runtime branches."""

    def setUp(self) -> None:
        """Build an entirely temporary small pinned CPU subset, never a DLL."""
        self.temp = tempfile.TemporaryDirectory(prefix="cpu closure ")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.runtime = self.root / cpu.VARIANT_ID
        self.runtime.mkdir()
        self.scratch = self.root / (cpu.VARIANT_ID + "-scratch")
        self.scratch.mkdir()
        self.system = self.root / "Windows/System32"
        self.system.mkdir(parents=True)
        (self.system / "kernel32.dll").write_bytes(b"not executed")
        blob = pe_bytes()
        self.pins = {name: hashlib.sha256(blob).hexdigest()
                     for name in cpu.TOOLS | {"llama.dll", "ggml-cpu-x64.dll"}}
        for name in self.pins:
            (self.runtime / name).write_bytes(blob)
        self.entry = {"base_commit": "a" * 40,
                      "llama_sha256": self.pins["llama.dll"],
                      "source_patch": "example.patch", "cpu_closure": {
                          "schema_version": 1, "backend_policy": "cpu-only",
                          "parent_manifest_sha256": "b" * 64,
                          "files": self.pins,
                          "dynamic_cpu_roots": ["ggml-cpu-x64.dll"]}}
        self.catalog = {"reviewed_runtime_variants": {cpu.VARIANT_ID: self.entry}}
        self.profile = {"runtime_variant": {"id": cpu.VARIANT_ID,
                        "llama_sha256": self.pins["llama.dll"]},
                        "template_kwargs": {"enable_thinking": False}}
        closure = cpu.dependency_closure(self.runtime, self.entry, self.system)
        self.document = cpu.manifest_document(self.entry, closure)
        (self.runtime / cpu.MANIFEST_NAME).write_text(
            json.dumps(self.document), encoding="utf-8")

    def prepare(self) -> cpu.NativeContext:
        """Substitute only Windows discovery; all fixture hashes/PE reads run."""
        with mock.patch.object(cpu, "windows_system_directory", return_value=self.system):
            return cpu.prepare(self.runtime, self.profile, self.catalog)

    def test_catalog_exact_pins_have_valid_shape(self) -> None:
        """The real new policy has 25 fixed files, 14 CPU roots and no CUDA."""
        entry = cpu.policy(lab.read_json(lab.ROOT / "catalog/runtime.json"))
        self.assertEqual(len(entry["cpu_closure"]["files"]), 25)
        self.assertEqual(len(entry["cpu_closure"]["dynamic_cpu_roots"]), 14)

    def test_isolated_cli_imports_trusted_sibling_from_foreign_cwd(self) -> None:
        """The actual -I launcher form must work without loading a cwd decoy."""
        foreign = self.root / "foreign-cwd"
        foreign.mkdir()
        (foreign / "cpu_runtime.py").write_text(
            "raise RuntimeError('foreign cwd module must never execute')\n",
            encoding="utf-8")
        result = subprocess.run([sys.executable, "-I", "-u",
                                 str(lab.ROOT / "lab.py"), "--help"],
                                cwd=foreign, capture_output=True, text=True,
                                timeout=30)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("install-runtime", result.stdout)
        self.assertNotIn("foreign cwd module", result.stderr)

    def test_normal_and_delay_imports_are_distinct(self) -> None:
        """Delay imports are not silently omitted from dependency verification."""
        path = self.root / "fixture.bin"
        path.write_bytes(pe_bytes("kernel32.dll", "libomp.dll"))
        self.assertEqual(cpu.pe_imports(path), {
            "normal": ["kernel32.dll"], "delay": ["libomp.dll"]})

    def test_malformed_pe_and_escape_names_fail(self) -> None:
        """Truncation, unknown architecture and path-shaped DLL names fail."""
        machine = bytearray(pe_bytes())
        struct.pack_into("<H", machine, 0x84, 0x14c)
        short_table = bytearray(pe_bytes())
        struct.pack_into("<I", short_table, 0x98 + 124, 20)
        for payload in (b"MZ", bytes(machine), bytes(short_table),
                        pe_bytes("../outside.dll")):
            path = self.root / "bad.bin"
            path.write_bytes(payload)
            with self.subTest(length=len(payload)), self.assertRaises(ValueError):
                cpu.pe_imports(path)

    def test_accelerator_import_in_system32_still_fails(self) -> None:
        """A present Windows driver must not satisfy a hidden GPU import."""
        (self.system / "nvcuda.dll").write_bytes(b"not loaded")
        (self.runtime / "llama.dll").write_bytes(pe_bytes(delay="nvcuda.dll"))
        with self.assertRaisesRegex(ValueError, "Forbidden"):
            cpu.dependency_closure(self.runtime, self.entry, self.system)

    def test_unknown_dependency_is_not_resolved_from_path(self) -> None:
        """Only exact local pins and System32 can satisfy a DLL dependency."""
        (self.runtime / "llama.dll").write_bytes(pe_bytes(delay="mystery.dll"))
        with mock.patch.dict(os.environ, {"PATH": str(self.root)}):
            with self.assertRaisesRegex(ValueError, "Unresolved"):
                cpu.dependency_closure(self.runtime, self.entry, self.system)

    def test_extra_or_missing_file_prevents_launch(self) -> None:
        """An unpinned plugin or absent dependency rejects the entire subset."""
        extra = self.runtime / "ggml-cuda.dll"
        extra.write_bytes(b"never loaded")
        with self.assertRaisesRegex(ValueError, "inventory"):
            self.prepare()
        extra.unlink()
        (self.runtime / "llama-tokenize.exe").unlink()
        with self.assertRaisesRegex(ValueError, "inventory"):
            self.prepare()

    def test_hash_and_manifest_changes_fail_closed(self) -> None:
        """Neither binary changes nor edited closure claims can authorize load."""
        dll = self.runtime / "llama.dll"
        original = dll.read_bytes()
        dll.write_bytes(b"changed")
        with self.assertRaisesRegex(ValueError, "SHA256"):
            self.prepare()
        dll.write_bytes(original)
        document = deepcopy(self.document)
        document["closure"]["system_imports"] = ["nvcuda.dll"]
        (self.runtime / cpu.MANIFEST_NAME).write_text(json.dumps(document))
        with self.assertRaisesRegex(ValueError, "manifest differs"):
            self.prepare()

    def test_redirect_detection_checks_ancestor_attributes(self) -> None:
        """Windows junction attributes are rejected without following them."""
        original = Path.lstat
        def redirected(path: Path) -> Any:
            if path == self.runtime.parent:
                return SimpleNamespace(st_mode=0o40755, st_file_attributes=0x400)
            return original(path)
        with mock.patch.object(Path, "lstat", redirected):
            with self.assertRaisesRegex(ValueError, "Redirected"):
                cpu.physical_path(self.runtime)

    def test_environment_ignores_all_inherited_backend_controls(self) -> None:
        """Mixed-case Windows variables and unrelated credentials never leak."""
        hostile = {"GGML_BACKEND_PATH": "old/ggml-cuda.dll", "Path": "old",
                   "LLAMA_ARG_MODEL": "foreign.gguf", "CUDA_PATH": "old",
                   "EXAMPLE_SECRET": "not exported"}
        with mock.patch.dict(os.environ, hostile):
            context = self.prepare()
        self.assertEqual(context.options()["cwd"], str(self.runtime.resolve()))
        self.assertEqual(context.env["PATH"], os.pathsep.join((
            str(self.runtime.resolve()), str(self.system))))
        for name in hostile:
            self.assertNotIn(name, context.env)
        self.assertEqual(context.env["TEMP"], str(self.scratch.resolve()))
        self.assertEqual(context.env["LLAMA_LAB_NO_MMAP_PREFETCH"], "1")

    def test_helper_modes_share_verified_context_and_refuse_overrides(self) -> None:
        """Devices/tokenizer/fit cannot reintroduce inherited cwd or PATH."""
        context = self.prepare()
        modes = (("llama-server.exe", ["--list-devices"]),
                 ("llama-tokenize.exe", ["--help"]),
                 ("llama-fit-params.exe", ["--help"]))
        with mock.patch.object(cpu.subprocess, "run") as run:
            for tool, argv in modes:
                context.run(tool, argv, timeout=30, capture_output=True)
                self.assertEqual(run.call_args.kwargs["env"], context.env)
                self.assertEqual(run.call_args.kwargs["cwd"], str(context.runtime))
            for kwargs in ({"env": {}}, {"cwd": "other"}, {"shell": True},
                           {"executable": "other.exe"}, {}):
                with self.assertRaises(ValueError):
                    context.run("llama-server.exe", [], **kwargs)

    def test_environment_only_api_cannot_bypass_cpu_cwd(self) -> None:
        """Old env-only API deliberately refuses the new scoped variant."""
        with self.assertRaisesRegex(ValueError, "environment AND cwd"):
            lab.runtime_environment(self.runtime, self.profile)

    def test_loaded_module_proof_requires_actual_cpu_and_rejects_external(self) -> None:
        """A missing inventory, CUDA driver or compiled external path cannot pass."""
        context = self.prepare()
        valid = [str(self.runtime / "llama-tokenize.exe"),
                 str(self.runtime / "ggml-cpu-x64.dll"),
                 str(self.system / "kernel32.dll")]
        result = cpu.validate_loaded_modules(valid, context, self.system)
        self.assertEqual(result["status"], "observed-cpu-only")
        self.assertEqual(result["cpu_backends"], ["ggml-cpu-x64.dll"])
        external = self.root / "ggml-cpu-x64.dll"
        external.write_bytes(pe_bytes())
        driver = self.system / "nvcuda.dll"
        driver.write_bytes(b"not executed")
        for paths in ([], valid[:1], valid + [str(external)],
                      valid + [str(driver)]):
            with self.subTest(paths=paths), self.assertRaises(ValueError):
                cpu.validate_loaded_modules(paths, context, self.system)

    @unittest.skipUnless(os.name == "nt", "Windows creation flags")
    def test_helper_forces_hidden_window(self) -> None:
        """Native helper callers cannot override the hidden-window requirement."""
        context = self.prepare()
        with mock.patch.object(cpu.subprocess, "run") as run:
            context.run("llama-server.exe", ["--version"], timeout=30)
            self.assertTrue(run.call_args.kwargs["creationflags"]
                            & subprocess.CREATE_NO_WINDOW)
            for flags in (subprocess.CREATE_NEW_CONSOLE, 0x8):
                with self.assertRaisesRegex(ValueError, "visible/detached"):
                    context.run("llama-server.exe", [], timeout=30,
                                creationflags=flags)

    @unittest.skipUnless(os.name == "nt", "Mocked Windows API signatures")
    def test_module_reader_matches_creation_time_and_closes_only_read_handle(self) -> None:
        """The native reader never queries a recycled PID or closes owner handles."""
        api = mock.Mock()
        api.OpenProcess.return_value = 12345
        api.CloseHandle.return_value = 1
        def times(_handle: int, created: Any, *_rest: Any) -> int:
            ctypes.cast(created, ctypes.POINTER(ctypes.c_uint64))[0] = 100
            return 1
        api.GetProcessTimes.side_effect = times
        def modules(_handle: int, array: Any, _size: int,
                    needed: Any, _flags: int) -> int:
            array[0] = 0x400000
            ctypes.cast(needed, ctypes.POINTER(ctypes.c_uint32))[0] = 8
            return 1
        api.K32EnumProcessModulesEx.side_effect = modules
        def filename(_handle: int, _module: int, buffer: Any, _size: int) -> int:
            buffer.value = "C:\\example\\llama-tokenize.exe"
            return len(buffer.value)
        api.K32GetModuleFileNameExW.side_effect = filename
        with mock.patch.object(cpu.ctypes, "WinDLL", return_value=api):
            self.assertEqual(cpu.read_module_inventory(42, 100),
                             ["C:\\example\\llama-tokenize.exe"])
        api.OpenProcess.assert_called_once_with(0x0410, False, 42)
        api.CloseHandle.assert_called_once_with(12345)
        api.reset_mock()
        with mock.patch.object(cpu.ctypes, "WinDLL", return_value=api):
            with self.assertRaisesRegex(ValueError, "identity mismatch"):
                cpu.read_module_inventory(42, 101)
        api.K32EnumProcessModulesEx.assert_not_called()
        api.CloseHandle.assert_called_once_with(12345)

    @unittest.skipUnless(os.name == "nt", "Mocked Windows API signatures")
    def test_module_reader_rejects_truncated_list_without_returning_partial(self) -> None:
        """Oversized lists cannot become a false no-CUDA observation."""
        api = mock.Mock()
        api.OpenProcess.return_value = 12345
        api.CloseHandle.return_value = 1
        def times(_handle: int, created: Any, *_rest: Any) -> int:
            ctypes.cast(created, ctypes.POINTER(ctypes.c_uint64))[0] = 100
            return 1
        api.GetProcessTimes.side_effect = times
        def modules(_handle: int, _array: Any, _size: int,
                    needed: Any, _flags: int) -> int:
            ctypes.cast(needed, ctypes.POINTER(ctypes.c_uint32))[0] = 513 * 8
            return 1
        api.K32EnumProcessModulesEx.side_effect = modules
        with mock.patch.object(cpu.ctypes, "WinDLL", return_value=api):
            with self.assertRaisesRegex(ValueError, "truncated or oversized"):
                cpu.read_module_inventory(42, 100)
        api.K32GetModuleFileNameExW.assert_not_called()
        api.CloseHandle.assert_called_once_with(12345)

    @unittest.skipUnless(os.name == "nt", "Windows lifecycle wrapper")
    def test_lab_verifies_before_probes_and_applies_context_to_server(self) -> None:
        """All three fake native starts see the verified CPU env and cwd."""
        profile = lab.read_json(lab.ROOT / "profiles/qwen36-reference.json")
        profile["runtime_variant"] = self.profile["runtime_variant"]
        profile["locally_tested"] = True
        catalog = lab.read_json(lab.ROOT / "catalog/runtime.json")
        context = self.prepare()
        order = []
        result = subprocess.CompletedProcess([], 0,
                    " ".join(profile["args"]) + " 4231b23dc", "")
        child = mock.Mock(pid=123, returncode=0)
        child.poll.return_value = 0
        def verified(*_args: Any) -> cpu.NativeContext:
            order.append("verified")
            return context
        def run(*_args: Any, **_kwargs: Any) -> Any:
            order.append("probe")
            return result
        args = argparse.Namespace(profile="qwen36-reference", experimental=True,
            model_path=str(self.root / "example.gguf"),
            runtime_dir=str(self.runtime), port=0, apply=True, stop_file=None)
        with contextlib.ExitStack() as stack:
            stack.enter_context(mock.patch.object(lab, "read_json", side_effect=
                lambda path: catalog if path.name == "runtime.json" else profile))
            for name in ("verify_model_files", "check_hardware_events",
                         "check_memory", "check_single_server"):
                stack.enter_context(mock.patch.object(lab, name))
            stack.enter_context(mock.patch.object(lab, "model_spec",
                                return_value={"filename": "example.gguf"}))
            stack.enter_context(mock.patch.object(lab, "memory_snapshot", return_value={}))
            stack.enter_context(mock.patch.object(cpu, "prepare", side_effect=verified))
            calls = stack.enter_context(mock.patch.object(lab.subprocess, "run", side_effect=run))
            popen = stack.enter_context(mock.patch.object(lab.subprocess, "Popen", return_value=child))
            stack.enter_context(contextlib.redirect_stdout(io.StringIO()))
            lab.run_server(args, self.root / "data")
        self.assertEqual(order, ["verified", "probe", "probe"])
        for call in [*calls.call_args_list, popen.call_args]:
            self.assertEqual(call.kwargs["env"], context.env)
            self.assertEqual(call.kwargs["cwd"], str(context.runtime))


if __name__ == "__main__":
    unittest.main()
