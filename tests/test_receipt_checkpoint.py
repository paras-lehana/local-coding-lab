"""Atomic receipts survive brief Windows locks without hiding real failures."""
from __future__ import annotations

import ctypes
import errno
import json
from pathlib import Path
import sys
import tempfile
import threading
import unittest
from unittest.mock import patch

from scripts import run_indic_candidate as controller


def windows_error(code: int) -> OSError:
    """Represent an OS-reported Windows error without relying on this host."""
    error = OSError(errno.EACCES, "synthetic checkpoint error")
    error.winerror = code
    return error


class ReceiptCheckpointTests(unittest.TestCase):
    """Keep replacement atomic, finite and specific to Windows sharing errors."""

    def test_retry_keeps_original_until_same_temporary_is_replaced(self):
        """No reserialization or second temporary file can alter retry bytes."""
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "receipt.json"
            target.write_text("old receipt", encoding="utf-8")
            value = {"status": "running", "value": "Hindi: \u0939\u093e\u0901"}
            attempts = []
            original_replace = Path.replace

            def replace(source: Path, destination: Path) -> Path:
                """Observe the real file while simulating brief sharing errors."""
                attempts.append((source, source.read_bytes()))
                self.assertEqual(target.read_text(encoding="utf-8"),
                                 "old receipt")
                if len(attempts) <= 3:
                    raise windows_error((5, 32, 33)[len(attempts) - 1])
                return original_replace(source, destination)

            with patch.object(controller.sys, "platform", "win32"), \
                    patch.object(Path, "replace", replace), \
                    patch.object(controller.time, "sleep") as sleep:
                controller.save_json(target, value)
            self.assertEqual(len(attempts), 4)
            self.assertEqual(len(set(attempts)), 1)
            self.assertEqual(sleep.call_count, 3)
            self.assertEqual(json.loads(target.read_text(encoding="utf-8")),
                             value)
            self.assertEqual(list(Path(directory).glob("*.tmp")), [])
            self.assertTrue(target.read_bytes().endswith(b"\n"))

    def test_exhaustion_preserves_prior_and_temporary(self):
        """Persistent access denial is bounded and still fails visibly."""
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "receipt.json"
            target.write_text("old receipt", encoding="utf-8")
            error = windows_error(5)
            with patch.object(controller.sys, "platform", "win32"), \
                    patch.object(Path, "replace", side_effect=error) as move, \
                    patch.object(controller.time, "sleep") as sleep:
                with self.assertRaises(OSError) as caught:
                    controller.save_json(target, {"new": True})
            self.assertIs(caught.exception, error)
            self.assertEqual(move.call_count, 20)
            self.assertEqual(sleep.call_count, 19)
            self.assertTrue(all(call.args == (0.1,)
                                for call in sleep.call_args_list))
            self.assertEqual(target.read_text(encoding="utf-8"), "old receipt")
            pending = list(Path(directory).glob("*.tmp"))
            self.assertEqual(len(pending), 1)
            self.assertEqual(json.loads(pending[0].read_text(encoding="utf-8")),
                             {"new": True})

    def test_other_errors_and_non_windows_fail_without_retry(self):
        """Do not turn missing paths, disk errors or Unix ACLs into retries."""
        cases = (("win32", windows_error(2)),
                 ("win32", windows_error(112)),
                 ("win32", PermissionError(errno.EACCES, "no winerror")),
                 ("linux", windows_error(32)))
        for platform, error in cases:
            with self.subTest(platform=platform, error=error), \
                    tempfile.TemporaryDirectory() as directory, \
                    patch.object(controller.sys, "platform", platform), \
                    patch.object(Path, "replace", side_effect=error) as move, \
                    patch.object(controller.time, "sleep") as sleep:
                with self.assertRaises(OSError) as caught:
                    controller.save_json(Path(directory) / "receipt.json", {})
                self.assertIs(caught.exception, error)
                self.assertEqual(move.call_count, 1)
                sleep.assert_not_called()

    def test_nonfinite_serialization_never_replaces_prior_receipt(self):
        """The existing strict JSON contract still fails before replacement."""
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "receipt.json"
            target.write_text("old receipt", encoding="utf-8")
            with patch.object(Path, "replace") as move:
                with self.assertRaises(ValueError):
                    controller.save_json(target, {"value": float("nan")})
            move.assert_not_called()
            self.assertEqual(target.read_text(encoding="utf-8"), "old receipt")

    @unittest.skipUnless(sys.platform == "win32", "Windows sharing contract")
    def test_real_temporary_reader_lock_released_before_retry(self):
        """A harmless owned file proves native no-delete-share recovery."""
        from ctypes import wintypes

        kernel = ctypes.WinDLL("kernel32", use_last_error=True)
        kernel.CreateFileW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD,
                                      wintypes.DWORD, wintypes.LPVOID,
                                      wintypes.DWORD, wintypes.DWORD,
                                      wintypes.HANDLE]
        kernel.CreateFileW.restype = wintypes.HANDLE
        kernel.CloseHandle.argtypes = [wintypes.HANDLE]
        kernel.CloseHandle.restype = wintypes.BOOL
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "receipt.json"
            target.write_text("old receipt", encoding="utf-8")
            # GENERIC_READ; share read/write, deliberately omit FILE_SHARE_DELETE.
            handle = kernel.CreateFileW(str(target), 0x80000000, 3,
                                        None, 3, 0x80, None)
            if handle == ctypes.c_void_p(-1).value:
                raise ctypes.WinError(ctypes.get_last_error())
            blocked = threading.Event()
            closed = threading.Event()
            close_errors = []
            observed_errors = []
            original_replace = Path.replace

            def release() -> None:
                """Release only our native file handle, even if no error occurs."""
                try:
                    blocked.wait(2)
                finally:
                    if not kernel.CloseHandle(handle):
                        close_errors.append(ctypes.get_last_error())
                    closed.set()

            def replace(source: Path, destination: Path) -> Path:
                """Keep the real native replace operation and record its error."""
                try:
                    return original_replace(source, destination)
                except OSError as exc:
                    observed_errors.append(getattr(exc, "winerror", None))
                    blocked.set()
                    raise

            thread = threading.Thread(target=release, daemon=True)
            try:
                thread.start()
            except BaseException:
                kernel.CloseHandle(handle)
                raise
            try:
                with patch.object(Path, "replace", replace):
                    controller.save_json(target, {"status": "after-lock"})
            finally:
                blocked.set()
                thread.join(timeout=3)
            self.assertFalse(thread.is_alive())
            self.assertTrue(closed.is_set())
            self.assertEqual(close_errors, [])
            self.assertTrue(observed_errors)
            self.assertTrue(all(code in (5, 32, 33)
                                for code in observed_errors))
            self.assertEqual(json.loads(target.read_text(encoding="utf-8")),
                             {"status": "after-lock"})
            self.assertEqual(list(Path(directory).glob("*.tmp")), [])
