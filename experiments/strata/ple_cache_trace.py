"""Analyze Qwen4's lookup keys and direct-read geometry without weight I/O.

Counts describe per-layer embedding reads. They do not describe attention KV,
system file caching, or measured physical drive activity.
"""

from array import array
from collections import Counter
from dataclasses import dataclass


MASK64 = (1 << 64) - 1
PAGE_BYTES = 4096
CACHE_WAYS = 8
ROW_HASH_MULTIPLIER = 0x9E3779B97F4A7C15
ROWS_PER_TOKEN = 16


@dataclass(frozen=True)
class LookupGeometry:
    """Read constants from the exact GGUF used by the engine."""

    multipliers: tuple[int, ...]
    head_sizes: tuple[int, ...]
    head_offsets: tuple[int, ...]
    eos_token: int
    table_offset: int
    table_rows: int
    row_bytes: int

    def __post_init__(self):
        if len(self.multipliers) != 3 or len(self.head_sizes) != ROWS_PER_TOKEN or len(self.head_offsets) != ROWS_PER_TOKEN:
            raise ValueError("Expected a three-token hash with sixteen lookup heads")
        if self.table_offset < 0 or not 0 < self.row_bytes <= PAGE_BYTES:
            raise ValueError("Invalid table byte geometry")
        if any(base < 0 or size <= 0 or base + size > self.table_rows
               for base, size in zip(self.head_offsets, self.head_sizes)):
            raise ValueError("Lookup head exceeds the table")

    def rows(self, tokens: list[int]) -> array:
        """Match the production hash including unsigned wraparound and EOS cuts."""
        if array("I").itemsize != 4 or self.table_rows > 2**32:
            raise ValueError("Expected 32-bit lookup row indices")
        result = array("I")
        older = newer = self.eos_token
        m0, m1, m2 = self.multipliers
        heads = list(zip(self.head_sizes, self.head_offsets))
        for token in tokens:
            older_context = self.eos_token if newer == self.eos_token else older
            bigram = ((token * m0) ^ (newer * m1)) & MASK64
            trigram = (bigram ^ (older_context * m2)) & MASK64
            result.extend(bigram % count + offset for count, offset in heads[:8])
            result.extend(trigram % count + offset for count, offset in heads[8:])
            older, newer = newer, token
        return result

    def issue_reads(self, rows: array, chunk_tokens: int, retained_rows: set[int] | None = None) -> dict:
        """Count issue requests, optionally keeping every completed row in a serialized replay.

        An empty set starts a cold, conflict-free cache. Omit it for no cache.
        Check `set_pressure` before interpreting a retained run at any finite capacity.
        """
        if chunk_tokens <= 0:
            raise ValueError("Ask for a positive prefill chunk")
        seen = None if retained_rows is None else set(retained_rows)
        issue_rows = chunk_tokens * ROWS_PER_TOKEN
        requests = pages = 0
        for start in range(0, len(rows), issue_rows):
            jobs = {}
            issued = rows[start:start + issue_rows]
            for row in issued:
                if seen is not None and row in seen:
                    continue
                at = self.table_offset + row * self.row_bytes
                first, within_page = divmod(at, PAGE_BYTES)
                length = 1 + (within_page + self.row_bytes > PAGE_BYTES)
                jobs[first] = max(jobs.get(first, 0), length)
            if seen is not None:
                seen.update(issued)
            requests += len(jobs)
            pages += sum(jobs.values())
        return {"read_requests": requests, "submitted_aligned_bytes": pages * PAGE_BYTES}


def set_pressure(keys: set[int], capacity: int, row_bytes: int) -> dict:
    """Find exactly how many distinct rows exceed the eight-way cache geometry."""
    if capacity <= 0 or capacity % CACHE_WAYS:
        raise ValueError("Cache capacity must be a positive multiple of eight rows")
    sets = capacity // CACHE_WAYS
    occupancy = Counter()
    for row in keys:
        mixed = row * ROW_HASH_MULTIPLIER & MASK64
        occupancy[(mixed ^ (mixed >> 29)) % sets] += 1
    excess = [count - CACHE_WAYS for count in occupancy.values() if count > CACHE_WAYS]
    return {"cache_bytes": capacity * (row_bytes + 4) + sets,
            "sets_over_capacity": len(excess), "distinct_rows_that_cannot_coexist": sum(excess)}
