"""Read cumulative speculative-decoding counts from a saved chat stream."""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any, Dict, Iterable, Optional, Tuple


def read_counters(timings: Dict[str, Any]) -> Optional[Tuple[int, int, int]]:
    """Distinguish an absent timing sample from an explicit zero count."""
    if "draft_n" not in timings and "draft_n_accepted" not in timings:
        return None
    values = tuple(timings.get(key) for key in (
        "predicted_n", "draft_n", "draft_n_accepted"))
    if any(type(value) is not int or value < 0 for value in values):
        raise ValueError("Incomplete or invalid cumulative draft counters")
    generated, drafted, accepted = values
    if accepted > drafted:
        raise ValueError("Accepted more draft tokens than were proposed")
    return generated, drafted, accepted


def review_stream(entries: Iterable[Dict[str, Any]]) -> Dict[str, Any]:
    """Review one archived stream without treating a partial reply as final."""
    identity = None
    last_second = -1.0
    last = terminal = None
    fields = ("generated", "drafted", "accepted")
    snapshots = []
    events = 0
    end_seen = False
    finish_reason = None
    for row in entries:
        if end_seen:
            raise ValueError("Extra record after stream end")
        if row.get("terminal") == "[DONE]":
            end_seen = True
            continue
        event = row["event"]
        current = tuple(event.get(key) for key in (
            "id", "model", "system_fingerprint"))
        if not all(isinstance(value, str) and value for value in current):
            raise ValueError("No complete chat stream identity")
        identity = identity or current
        if current != identity:
            raise ValueError("Mixed chat stream identities")
        second = row["seconds"]
        if (type(second) not in (int, float) or not math.isfinite(second)
                or second < 0 or second < last_second):
            raise ValueError("Invalid stream time")
        last_second = float(second)
        events += 1

        if finish_reason is not None and event["choices"]:
            raise ValueError("Choice appeared after the terminal choice")
        for choice in event["choices"]:
            if type(choice["index"]) is not int or choice["index"] != 0:
                raise ValueError("Expected one chat choice")
            reason = choice.get("finish_reason")
            if reason is not None:
                if (finish_reason is not None or not isinstance(reason, str)
                        or not reason):
                    raise ValueError("Invalid terminal choice")
                finish_reason = reason

        timings = event.get("timings", {})
        if not isinstance(timings, dict):
            raise ValueError("Invalid timing object")
        counters = read_counters(timings)
        if counters is not None:
            if last is not None and any(new < old for old, new in
                                       zip(last, counters, strict=True)):
                raise ValueError("Cumulative draft counters went backwards")
            last = counters
            snapshot = dict(zip(fields, counters, strict=True))
            snapshots.append({"seconds": last_second, **snapshot})
            if finish_reason is not None:
                terminal = counters

    if identity is None:
        raise ValueError("No chat events")
    return {
        "chat_events": events,
        "finish_reason": finish_reason,
        "done_marker_seen": end_seen,
        "counter_snapshots": len(snapshots),
        "timeline": snapshots,
        "last_snapshot": (
            dict(zip(fields, last, strict=True)) if last is not None else None),
        "terminal_snapshot": (
            dict(zip(fields, terminal, strict=True))
            if terminal is not None else None),
    }


def main() -> int:
    """Summarize one newline-delimited capture written by the collector."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path)
    args = parser.parse_args()
    try:
        with args.capture.open(encoding="utf-8") as stream:
            result = review_stream(json.loads(line) for line in stream)
    except (ValueError, KeyError, TypeError, AttributeError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
