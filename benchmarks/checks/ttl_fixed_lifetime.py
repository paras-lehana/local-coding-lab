"""Reviewer control for a monotonic clock and one fixed lifetime per cache."""
from collections import OrderedDict


class TTLCache:
    """Keep expiration order separate from read recency."""

    def __init__(self, capacity, ttl, clock):
        if type(capacity) is not int or capacity < 1:
            raise ValueError("positive integer capacity required")
        if type(ttl) not in (int, float) or not ttl > 0:
            raise ValueError("positive lifetime required")
        self.capacity, self.ttl, self.clock = capacity, ttl, clock
        self.live = OrderedDict()
        self.expiry = OrderedDict()

    def _remove(self, key):
        del self.expiry[key]
        del self.live[key]

    def put(self, key, value):
        now = self.clock()
        # Every write has the same lifetime. Monotonic insertion time makes
        # the first unexpired write a safe stopping point, even after reads.
        while self.expiry:
            oldest = next(iter(self.expiry))
            if self.expiry[oldest] > now:
                break
            self._remove(oldest)
        if key in self.live:
            self._remove(key)
        elif len(self.live) == self.capacity:
            self._remove(next(iter(self.live)))
        self.live[key] = value
        self.expiry[key] = now + self.ttl

    def get(self, key, default=None):
        if key not in self.live:
            return default
        if self.clock() >= self.expiry[key]:
            self._remove(key)
            return default
        self.live.move_to_end(key)
        return self.live[key]
