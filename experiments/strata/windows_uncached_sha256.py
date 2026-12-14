"""Hash an installed Windows model or runtime file with bounded unbuffered reads."""

from collections.abc import Callable
from contextlib import contextmanager
import ctypes as C
from ctypes import wintypes as W
from hashlib import sha256
from pathlib import Path


GENERIC_READ = 0x80000000
FILE_SHARE_READ = 0x00000001
OPEN_EXISTING = 3
FILE_FLAG_NO_BUFFERING = 0x20000000
FILE_STORAGE_INFO = 16
INVALID_HANDLE = C.c_void_p(-1).value
CHUNK_BYTES = 4 * 1024 * 1024


class StorageInfo(C.Structure):
    _fields_ = [
        ("logical", W.DWORD), ("atomic", W.DWORD), ("performance", W.DWORD),
        ("effective_atomic", W.DWORD), ("flags", W.DWORD),
        ("sector_offset", W.DWORD), ("partition_offset", W.DWORD),
    ]


def _kernel():
    api = C.WinDLL("kernel32", use_last_error=True)
    api.CreateFileW.argtypes = (W.LPCWSTR, W.DWORD, W.DWORD, C.c_void_p, W.DWORD, W.DWORD, W.HANDLE)
    api.CreateFileW.restype = W.HANDLE
    api.GetFileInformationByHandleEx.argtypes = (W.HANDLE, C.c_int, C.c_void_p, W.DWORD)
    api.GetFileInformationByHandleEx.restype = W.BOOL
    api.GetFileSizeEx.argtypes = (W.HANDLE, C.POINTER(C.c_longlong))
    api.GetFileSizeEx.restype = W.BOOL
    api.SetFilePointerEx.argtypes = (W.HANDLE, C.c_longlong, C.c_void_p, W.DWORD)
    api.SetFilePointerEx.restype = W.BOOL
    api.ReadFile.argtypes = (W.HANDLE, C.c_void_p, W.DWORD, C.POINTER(W.DWORD), C.c_void_p)
    api.ReadFile.restype = W.BOOL
    api.VirtualAlloc.argtypes = (C.c_void_p, C.c_size_t, W.DWORD, W.DWORD)
    api.VirtualAlloc.restype = C.c_void_p
    api.VirtualFree.argtypes = (C.c_void_p, C.c_size_t, W.DWORD)
    api.VirtualFree.restype = W.BOOL
    api.CloseHandle.argtypes = (W.HANDLE,)
    api.CloseHandle.restype = W.BOOL
    return api


def _checked(success):
    if not success:
        raise C.WinError(C.get_last_error())


@contextmanager
def _reader(api, file: Path, flags: int):
    handle = api.CreateFileW(str(file), GENERIC_READ, FILE_SHARE_READ, None, OPEN_EXISTING, flags, None)
    if handle == INVALID_HANDLE:
        raise C.WinError(C.get_last_error())
    try:
        yield handle
    finally:
        _checked(api.CloseHandle(handle))


def _read(api, handle, address, count: int):
    observed = W.DWORD()
    _checked(api.ReadFile(handle, address, count, C.byref(observed), None))
    if observed.value != count:
        raise OSError(f"short read while hashing: requested {count}, read {observed.value}")


def hash_installed_file(
    file: Path, *, consume: Callable[[int, memoryview], None] | None = None
) -> dict:
    """Hash aligned sectors and pass their offsets to an optional consumer.

    The consumer receives a read-only view of the current chunk, including
    any final partial sector. The view is valid only until it returns.
    """
    api = _kernel()
    file = file.resolve(strict=True)
    with _reader(api, file, FILE_FLAG_NO_BUFFERING) as handle:
        actual_size = C.c_longlong()
        _checked(api.GetFileSizeEx(handle, C.byref(actual_size)))
        storage = StorageInfo()
        _checked(api.GetFileInformationByHandleEx(handle, FILE_STORAGE_INFO,
                                                  C.byref(storage), C.sizeof(storage)))
        if storage.logical == 0 or CHUNK_BYTES % storage.logical:
            raise OSError("unsupported file sector size")
        direct = actual_size.value - actual_size.value % storage.logical
        tail = actual_size.value - direct
        alignment = max(storage.logical, storage.atomic, storage.performance)
        address = api.VirtualAlloc(None, CHUNK_BYTES, 0x3000, 0x04)
        _checked(address)
        try:
            if address % alignment:
                raise OSError("read buffer failed the file sector alignment")
            data = memoryview((C.c_ubyte * CHUNK_BYTES).from_address(address)).cast("B").toreadonly()
            digest = sha256()
            for offset in range(0, direct, CHUNK_BYTES):
                count = min(CHUNK_BYTES, direct - offset)
                _read(api, handle, address, count)
                digest.update(data[:count])
                if consume is not None:
                    consume(offset, data[:count])
            if tail:
                with _reader(api, file, 0) as buffered:
                    _checked(api.SetFilePointerEx(buffered, direct, None, 0))
                    _read(api, buffered, address, tail)
                    digest.update(data[:tail])
                    if consume is not None:
                        consume(direct, data[:tail])
        finally:
            _checked(api.VirtualFree(address, 0, 0x8000))
    return {"sha256": digest.hexdigest(), "bytes": actual_size.value,
            "unbuffered_bytes": direct, "buffered_tail_bytes": tail,
            "logical_sector_bytes": storage.logical, "buffer_alignment_bytes": alignment}
