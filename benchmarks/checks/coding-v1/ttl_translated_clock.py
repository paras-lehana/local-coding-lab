"""Supplemental TTLCache behavior on equivalent event sequences at four clock scales."""
from __future__ import annotations

from typing import Callable, Iterator


SEEDS = (73, 74, 75)
# name, starting tick, unit. All additions and multiplications in the oracle
# use small integer ticks. Only the input to the candidate changes units.
SCALES = (("zero", 0, 1), ("exact_fraction", -32, 0.25),
          ("large_integer", 10**18, 1), ("large_lifetime", -(2**53), 2**53 + 1))
KEYS = ("", "हिंदी", "हिन्दी", "0", "timeout", "é", "e\u0301", "name", "name ")
VALUES = (None, False, True, 0, 1, "", "active", "रुका")
MISS = "absent-default"


def actions(seed: int) -> Iterator[tuple[int, str, str, object]]:
    """Include expiry, replacement and non-LRU expiry before a deterministic mixed tail."""
    prefix = (
        (0, "put", KEYS[0], None), (0, "get", KEYS[0], None),
        (1, "put", KEYS[1], False), (2, "put", KEYS[2], 0),
        (2, "get", KEYS[0], None), (3, "put", KEYS[3], "active"),
        (3, "get", KEYS[1], None), (3, "get", KEYS[0], None),
        (3, "put", KEYS[2], True), (4, "get", KEYS[2], None),
        (5, "get", KEYS[2], None), (6, "get", KEYS[2], None),
    )
    yield from prefix
    state = seed

    def draw(bound: int) -> int:
        nonlocal state
        state = (1664525 * state + 1013904223) & 0xFFFFFFFF
        return (state >> 8) % bound

    tick = 6
    for _ in range(180):
        tick += (0, 0, 0, 0, 1, 1, 2, 3)[draw(8)]
        op = "put" if draw(10) < 5 else "get"
        yield tick, op, KEYS[draw(len(KEYS))], VALUES[draw(len(VALUES))]


def run_trace(cache_type: Callable, seed: int, origin: int, unit: int | float) -> dict:
    """Compare each returned value and exact type against a small independent LRU list."""
    reading = [origin]
    tick = -1
    observations = 0
    live = []
    step = -1
    try:
        cache = cache_type(3, 3 * unit, lambda: reading[0])
        for step, (tick, op, key, value) in enumerate(actions(seed)):
            reading[0] = origin + tick * unit
            live = [row for row in live if row[1] > tick]
            item = next((row for row in live if row[0] == key), None)
            if item is not None:
                live.remove(item)
            if op == "put":
                live.append((key, tick + 3, value))
                live = live[-3:]
                cache.put(key, value)
                continue
            if item is not None:
                live.append(item)
            expected = item[2] if item is not None else MISS
            actual = cache.get(key, MISS)
            observations += 1
            if type(actual) is not type(expected) or actual != expected:
                return dict(passed=False, step=step, tick=tick, observations=observations,
                            reason="absent" if actual == MISS else "unexpected-value")
    except Exception as exc:
        return dict(passed=False, step=step, tick=tick, observations=observations,
                    reason=type(exc).__name__)
    return dict(passed=True, steps=step + 1, observations=observations)


def evaluate(cache_type: Callable) -> dict:
    """Run each seed and clock from a fresh cache. A seed identifies input data only."""
    return {
        name: [run_trace(cache_type, seed, origin, unit) for seed in SEEDS]
        for name, origin, unit in SCALES
    }
