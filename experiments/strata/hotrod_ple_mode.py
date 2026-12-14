"""Verify the effective lookup path before a HotRod comparison sends input."""

import re
from pathlib import Path


PLE_ROWS = 160_003_584
READY = re.compile(r"^strata generate: PLE on, table (\d+) rows of (.+)$", re.MULTILINE)
KEEP_ALIVE = "strata generate: the SSD is kept awake while rows are read:"
DIRECT_ONLY = (
    KEEP_ALIVE,
    "strata generate: PLE direct read probe:",
    "strata generate: SSD keep-alive off:",
    "strata generate: WARNING: --ple-io direct measures slow",
)
FALLBACK = "using --ple-io mmap instead"
LOCK_MODE = " (--ple-io ram) in "


def verify_lookup_startup(log: str, mode: str, expected_shard: Path) -> dict:
    """Match the exact shard, explicit route and route-specific startup evidence.

    The pinned Windows build emits an affirmative direct marker. Both mapped
    variants use the common PLE readiness marker and the absence of direct
    markers. The caller also binds the exact command and sanitized environment.
    """
    if mode not in {"direct", "mmap"}:
        raise ValueError("Unexpected lookup mode")
    matches = READY.findall(log)
    if len(matches) != 1 or int(matches[0][0]) != PLE_ROWS:
        raise ValueError("Missing or ambiguous Qwen4 lookup readiness")
    if FALLBACK in log or LOCK_MODE in log:
        raise ValueError("HotRod changed the requested lookup placement")
    reported = Path(matches[0][1].strip())
    if not reported.is_absolute() or not reported.is_file() or not reported.samefile(expected_shard):
        raise ValueError("HotRod loaded a different lookup shard")
    active = [marker for marker in DIRECT_ONLY if marker in log]
    if mode == "direct" and KEEP_ALIVE not in active:
        raise ValueError("Missing the expected direct lookup diagnostic")
    if mode == "mmap" and active:
        raise ValueError("Mapped lookup emitted a direct lookup diagnostic")
    return {"mode": mode, "row_count": PLE_ROWS, "table_filename": reported.name,
            "same_shard_identity": True, "direct_keepalive_marker": KEEP_ALIVE in active}
