"""Additional clock and expiry cases for the frozen TTLCache contract."""
from collections.abc import Callable


def clock_at(initial: int | float):
    """Return a mutable clock and its read-only callable."""
    reading = [initial]
    return reading, lambda: reading[0]


def fractional_clock(cache_type: Callable) -> None:
    reading, clock = clock_at(-0.5)
    cache = cache_type(1, 0.25, clock)
    cache.put("key", False)
    reading[0] = -0.375
    assert cache.get("key") is False, "hit before the fractional deadline"
    reading[0] = -0.25
    assert cache.get("key", "expired") == "expired", "inclusive expiry without refreshing on a hit"


def large_integer_clock(cache_type: Callable) -> None:
    reading, clock = clock_at(10**18)
    cache = cache_type(1, 1, clock)
    cache.put("key", "live")
    assert cache.get("key") == "live", "one integer tick remains at a large clock reading"
    reading[0] += 1
    assert cache.get("key", "expired") == "expired", "expiry at the exact next integer tick"


def large_integer_ttl(cache_type: Callable) -> None:
    origin = 2**53
    reading, clock = clock_at(-origin)
    cache = cache_type(1, origin + 1, clock)
    cache.put("key", "live")
    reading[0] = 0
    assert cache.get("key") == "live", "exact integer TTL leaves one tick at zero"
    reading[0] = 1
    assert cache.get("key", "expired") == "expired", "expiry at one after crossing zero"


def expired_most_recent(cache_type: Callable) -> None:
    reading, clock = clock_at(0)
    cache = cache_type(2, 3, clock)
    cache.put("old", None)
    reading[0] = 1
    cache.put("live", False)
    assert cache.get("old", "expired") is None, "reading the older entry makes it most recent"
    reading[0] = 3
    cache.put("new", "new")
    assert cache.get("old", "expired") == "expired", "the most recent expired entry is purged"
    assert cache.get("live", "wrong eviction") is False, "the least recent live entry is retained"
    assert cache.get("new") == "new", "the new entry is stored"


def replacement_at_capacity(cache_type: Callable) -> None:
    reading, clock = clock_at(0)
    cache = cache_type(2, 3, clock)
    cache.put("old", "original")
    reading[0] = 1
    cache.put("peer", None)
    reading[0] = 2
    cache.put("old", False)
    assert cache.get("peer", "wrong eviction") is None, "replacement does not evict a live peer"
    reading[0] = 3
    assert cache.get("old", "expired") is False, "replacement survives the original deadline"
    reading[0] = 5
    assert cache.get("old", "expired") == "expired", "replacement is expired at its own deadline"


CASES = (
    fractional_clock,
    large_integer_clock,
    large_integer_ttl,
    expired_most_recent,
    replacement_at_capacity,
)


def evaluate(cache_type: Callable) -> dict[str, dict]:
    """Run each case with a new cache and retain its first observed failure."""
    result = {}
    for check in CASES:
        try:
            check(cache_type)
        except Exception as error:
            result[check.__name__] = {
                "passed": False, "exception_type": type(error).__name__, "message": str(error)[:240]
            }
        else:
            result[check.__name__] = {"passed": True}
    return result
