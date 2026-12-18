"""Four-cell set difference with equivalent interval list representations."""
from __future__ import annotations

CELLS = range(-2, 2)
LAYOUTS = ("merged", "unit", "reverse_twice")


def encode(mask: int, layout: str) -> list[list[int]]:
    """Represent a four-bit set as merged, split or repeated unsorted ranges."""
    if not 0 <= mask < 16 or layout not in LAYOUTS:
        raise ValueError("unknown cell mask or layout")
    rows = []
    for i, x in enumerate(CELLS):
        if mask & (1 << i):
            if layout == "merged" and rows and rows[-1][1] == x:
                rows[-1][1] = x + 1
            else:
                rows.append([x, x + 1])
    if layout == "reverse_twice":
        return [r[:] for r in reversed(rows) for _ in range(2)]
    return rows


def coverage(rows: list) -> int:
    """Read coverage independently of order and coalescing."""
    if not isinstance(rows, list) or not all(
        isinstance(r, list) and len(r) == 2 and all(type(x) is int for x in r)
        and -2 <= r[0] < r[1] <= 2 for r in rows
    ):
        return -1
    return sum(1 << i for i, x in enumerate(CELLS)
               if any(start <= x < end for start, end in rows))


def run(fn) -> dict:
    """Check all 256 base/cut pairs under each of three input layouts."""
    results = {}
    for layout in LAYOUTS:
        outcomes = []
        for left in range(16):
            for right in range(16):
                base = encode(left, layout)
                cuts = encode(right, layout)
                want = left & ~right
                try:
                    value = fn(base, cuts)
                    mask = coverage(value)
                    exact = mask == want and value == encode(want, "merged")
                except Exception:
                    mask, exact = -2, False
                # Four independent bits identify coverage, shape and each input.
                flag = (int(mask == want) + 2 * int(exact)
                        + 4 * int(base == encode(left, layout))
                        + 8 * int(cuts == encode(right, layout)))
                outcomes.append(format(flag, "x"))
        results[layout] = "".join(outcomes)
    return results
