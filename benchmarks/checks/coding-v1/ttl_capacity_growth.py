"""Check TTL/LRU behavior and count candidate work at three live capacities."""

from collections.abc import Callable
import sys
from types import FrameType
from typing import Any


CAPACITIES = (32, 128, 512)
TRACE_BUDGET = 100_000


class LineBudgetExceeded(Exception):
    """The measured candidate phase exceeded its Python line budget."""


def _measure(operation: Callable[[], bool]) -> dict[str, Any]:
    """Count only candidate frames and restore the caller's trace hook."""
    count = 0

    def trace(frame: FrameType, event: str, arg: Any) -> Callable | None:
        nonlocal count
        if frame.f_code.co_filename != "<candidate>":
            return None
        if event == "line":
            count += 1
            if count > TRACE_BUDGET:
                raise LineBudgetExceeded
        return trace

    previous_trace = sys.gettrace()
    sys.settrace(trace)
    try:
        result = operation()
    except LineBudgetExceeded:
        return {"status": "line-budget", "line_events": count}
    except Exception as error:
        return {"status": "raised", "error_type": type(error).__name__,
                "line_events": count}
    finally:
        sys.settrace(previous_trace)
    return {"status": "returned", "line_events": count, "observed": result}


def _correct_integer(value: Any, expected: int) -> bool:
    """Compare exact integer values without accepting equivalent Booleans."""
    return type(value) is int and value == expected


def _full_cache(cache_type: Callable, capacity: int) -> tuple[dict, dict]:
    """Measure steady inserts and hits after filling a cache with live keys."""
    reading = [0]
    cache = cache_type(capacity, 100, lambda: reading[0])
    for index in range(capacity):
        cache.put(str(index), index)

    def insert() -> bool:
        for index in range(capacity, capacity + 16):
            cache.put(str(index), index)
        return True

    inserted = _measure(insert)
    if inserted["status"] == "returned":
        inserted["passed"] = (
            all(cache.get(str(i), "MISSING") == "MISSING" for i in range(16))
            and all(_correct_integer(cache.get(str(i), "MISSING"), i)
                    for i in range(16, capacity + 16))
        )

    def hits() -> bool:
        return all(_correct_integer(cache.get(str(i), "MISSING"), i)
                   for i in range(capacity - 16, capacity + 16))

    if not inserted.get("passed"):
        return inserted, {"status": "depends-on-correct-inserts"}
    return inserted, _measure(hits)


def _purge_after_reads(cache_type: Callable, capacity: int) -> dict[str, Any]:
    """Expire the most recently read half and check the live half survives."""
    half = capacity // 2
    reading = [0]
    cache = cache_type(capacity, 100, lambda: reading[0])
    for index in range(half):
        cache.put(str(index), index)
    reading[0] = 1
    for index in range(half, capacity):
        cache.put(str(index), index)
    reading[0] = 99
    for index in range(half):
        if not _correct_integer(cache.get(str(index), "MISSING"), index):
            return {"status": "setup-wrong-value", "passed": False}
    reading[0] = 100

    def insert_one() -> bool:
        cache.put("new", -1)
        return True

    inserted = _measure(insert_one)
    if inserted["status"] == "returned":
        live = sum(_correct_integer(cache.get(str(i), "MISSING"), i)
                   for i in range(half, capacity))
        expired = sum(cache.get(str(i), "MISSING") == "MISSING"
                      for i in range(half))
        passed = (
            live == expired == half
            and _correct_integer(cache.get("new", "MISSING"), -1)
        )
        inserted.update(live_preserved=live, expired_missing=expired,
                        passed=passed)
    return inserted


def evaluate(cache_type: Callable) -> dict[int, dict]:
    """Evaluate three capacities inside the same isolated Python grader."""
    cases = {}
    for capacity in CAPACITIES:
        try:
            inserted, hits = _full_cache(cache_type, capacity)
            cases[capacity] = {
                "full-live-insert": inserted, "live-hits": hits,
                "purge-after-reads": _purge_after_reads(cache_type, capacity),
            }
        except Exception as error:
            cases[capacity] = {"status": "case-raised",
                               "error_type": type(error).__name__}
    return cases
