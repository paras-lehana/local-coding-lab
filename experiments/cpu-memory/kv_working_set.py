"""Query Windows residency for known, owned CPU buffer ranges without reading them."""
from ctypes import POINTER, Structure, WinDLL, WinError, byref, c_size_t, c_ubyte, c_void_p, sizeof
from ctypes import wintypes as win
from hashlib import sha256
import json
from pathlib import Path


class PageInformation(Structure):
    """Windows PSAPI_WORKING_SET_EX_INFORMATION with an unparsed flags word."""

    _fields_ = [("address", c_void_p), ("flags", c_size_t)]


class SystemInformation(Structure):
    """Windows SYSTEM_INFO structure used to obtain the host page size."""

    _fields_ = [("processor_info", win.DWORD), ("page_size", win.DWORD), ("minimum_address", c_void_p),
                ("maximum_address", c_void_p), ("active_processor_mask", c_size_t), ("processor_count", win.DWORD),
                ("processor_type", win.DWORD), ("allocation_granularity", win.DWORD),
                ("processor_level", win.WORD), ("processor_revision", win.WORD)]


def query_pages(process, ranges: list[tuple[int, int]]) -> dict:
    """Measure pages overlapping already verified allocation ranges in an owned process."""
    kernel = WinDLL("kernel32", use_last_error=True)
    kernel.GetSystemInfo.argtypes = [POINTER(SystemInformation)]
    kernel.GetSystemInfo.restype = None
    kernel.K32QueryWorkingSetEx.argtypes = [win.HANDLE, c_void_p, win.DWORD]
    kernel.K32QueryWorkingSetEx.restype = win.BOOL
    info = SystemInformation()
    kernel.GetSystemInfo(byref(info))
    page_size = info.page_size
    bounds = []
    for base, size in sorted(ranges):
        if (base < info.minimum_address or size <= 0 or base + size - 1 > info.maximum_address
                or not page_size or page_size & (page_size - 1)):
            raise ValueError("A named CPU allocation is outside the verified address range")
        start = base // page_size * page_size
        end = (base + size + page_size - 1) // page_size * page_size
        if bounds and start <= bounds[-1][1]:
            bounds[-1] = (bounds[-1][0], max(bounds[-1][1], end))
        else:
            bounds.append((start, end))
    if not bounds:
        raise ValueError("No named CPU allocation supplied")
    visited = sum((end - start) // page_size for start, end in bounds)
    if visited > 2**20:
        raise ValueError("This bounded sampler covers at most 1048576 pages")

    resident = 0
    batch_size = 4096
    for start, end in bounds:
        for chunk in range(start, end, batch_size * page_size):
            count = min(batch_size, (end - chunk) // page_size)
            pages = (PageInformation * count)()
            for i, page in enumerate(pages):
                page.address = chunk + i * page_size
            if not kernel.K32QueryWorkingSetEx(process, byref(pages), sizeof(pages)):
                raise WinError()
            resident += sum(page.flags & 1 for page in pages)
    return {"page_bytes": page_size, "unique_virtual_pages_in_ranges": visited, "resident_pages": resident,
            "resident_page_bytes": resident * page_size}


def self_test() -> dict:
    """Verify demand-zero, partial touch and full touch using two owned MiB."""
    kernel = WinDLL("kernel32", use_last_error=True)
    kernel.GetCurrentProcess.argtypes, kernel.GetCurrentProcess.restype = [], win.HANDLE
    kernel.VirtualAlloc.argtypes = [c_void_p, c_size_t, win.DWORD, win.DWORD]
    kernel.VirtualAlloc.restype = c_void_p
    kernel.VirtualFree.argtypes = [c_void_p, c_size_t, win.DWORD]
    kernel.VirtualFree.restype = win.BOOL
    process = kernel.GetCurrentProcess()
    size = 2 * 1024**2
    base = kernel.VirtualAlloc(None, size, 0x3000, 0x04)
    if not base:
        raise WinError()
    address_range = [(base, size), (base + 32, 64)]
    try:
        initial = query_pages(process, address_range)
        pages = initial["page_bytes"]
        for offset in range(0, size // 2, pages):
            c_ubyte.from_address(base + offset).value = 1
        half = query_pages(process, address_range)
        for offset in range(size // 2, size, pages):
            c_ubyte.from_address(base + offset).value = 1
        all_touched = query_pages(process, address_range)
    finally:
        if not kernel.VirtualFree(base, 0, 0x8000):
            raise WinError()
    if [entry["resident_page_bytes"] for entry in (initial, half, all_touched)] != [0, size // 2, size]:
        raise ValueError("Owned demand-zero, half and full working-set control differs")
    return {"demand_zero": initial, "half_touched": half, "all_touched": all_touched}


if __name__ == "__main__":
    from argparse import ArgumentParser

    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    observed = self_test()
    print(json.dumps(observed, sort_keys=True))
    if args.report:
        evidence = {"schema": "windows-virtual-page-residency-control-v1", "api": "K32QueryWorkingSetEx",
                    "owned_anonymous_demand_zero_bytes": 2 * 1024**2, "target": "same-process test allocation",
                    "overlapping_input_ranges_deduplicated": True, "native_model_started": False,
                    "memory_contents_copied_by_sampler": False, "observed": observed,
                    "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest()}
        with args.report.open("x", newline="\n", encoding="utf-8") as stream:
            json.dump(evidence, stream, indent=2)
            stream.write("\n")
        print(sha256(args.report.read_bytes()).hexdigest())
