"""Check Strata answer room before generation in a pinned, model-free worker.

Only use with a verified Strata Control bundle and its MockEngine.
Never write user text, rendered prompts, or reasoning into the receipt.
"""

from __future__ import annotations

import inspect
import sys
from threading import Event


def planned_budget(service, request, tools, thinking, output):
    """Read the local threshold after merging settings, then stop before parsing."""
    if type(service.engine).__name__ != "MockEngine":
        raise ValueError("requires MockEngine")
    if sys.gettrace() is not None:
        raise RuntimeError("use an isolated worker without a debugger")
    run = service._run
    lines, first = inspect.getsourcelines(run)
    stops = [first + i for i, line in enumerate(lines)
             if line.strip().startswith("parser = self.parser_cls(thinking=thinking,")]
    if len(stops) != 1:
        raise ValueError("unknown service version")
    target = run.__code__

    class BeforeParser(Exception):
        pass

    def hook(frame, event, arg):
        if frame.f_code is not target:
            return None
        if event == "line" and frame.f_lineno == stops[0]:
            loc = frame.f_locals
            if loc["max_new"] != output or loc["thinking"] != thinking:
                raise RuntimeError("sampling input changed")
            raise BeforeParser(loc["budget"])
        return hook

    # This version only inspects sampling fields before the parser is created.
    # A model-free engine is still mandatory if that path ever changes.
    stream = run([], thinking, tools, output, request, Event())
    try:
        sys.settrace(hook)
        next(stream, None)
    except BeforeParser as stopped:
        return stopped.args[0]
    finally:
        sys.settrace(None)
        stream.close()
    raise RuntimeError("missed stop before parser")


def history_copy(messages):
    """Use distinct harmless labels for past messages and current tool calls."""
    last = max(i for i, m in enumerate(messages) if m["role"] == "user")
    result, older, current = [], [], []
    for index, item in enumerate(messages):
        item = item.copy()
        if item["role"] == "assistant":
            marker = f"LAB_SYNTHETIC_LABEL_{index:03d}_END"
            (older if index < last else current).append(marker)
            item["reasoning_content"] = marker
        result.append(item)
    return result, older, current


def budget_cases():
    """Cross the reply limit with a reasoning threshold, including edge cases."""
    for cap in (512, 1023, 1024, 2048, 8192, 16384):
        for threshold in (None, 0, 128, 512, 2048, 8192):
            yield cap, threshold
