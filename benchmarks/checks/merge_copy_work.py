"""Post-review work comparison for the router-v1 JSON merge contract.

Use the candidate only inside the existing isolated guest. Counts refer
to Python function entries in the candidate file, never elapsed time.
"""
from __future__ import annotations

import json
import sys
from collections.abc import Callable
from typing import Any

DEPTHS = (8, 16, 32, 48, 64, 96)
WIDTHS = (8, 32, 96)
CASES = {"overlap": DEPTHS, "wide": WIDTHS, "discard": WIDTHS}


def make_inputs(case: str, n: int) -> tuple[dict, dict, dict]:
    """Construct two plain JSON trees and the expected result directly."""
    if case not in CASES or n not in CASES[case]:
        raise ValueError("Unknown workload")
    left, right, want = {"value": [False]}, {"value": [0]}, {"value": [0]}
    if case == "overlap":
        for i in range(n):
            left = {"child": left, "keep": [i]}
            right = {"child": right}
            want = {"child": want, "keep": [i]}
        return left, right, want
    if case == "wide":
        for i in range(n):
            key = f"row-{i}"
            left[key] = {"keep": [i], "change": [True]}
            right[key] = {"change": [False], "add": [{"n": i}]}
            want[key] = {"keep": [i], "change": [False], "add": [{"n": i}]}
        return left, right, want
    return (
        {"obsolete": [{"items": [i, {}]} for i in range(n)], "keep": [None]},
        {"obsolete": None, "extra": {"enabled": False}},
        {"obsolete": None, "keep": [None], "extra": {"enabled": False}},
    )


def encode(value: Any) -> str:
    """Use JSON to distinguish False from zero and ignore key order."""
    return json.dumps(value, sort_keys=True, allow_nan=False, separators=(",", ":"))


def mutable_ids(value: Any) -> set[int]:
    """Find every dictionary and list reachable through JSON values."""
    found: set[int] = set()
    stack = [value]
    while stack:
        node = stack.pop()
        if isinstance(node, (list, dict)) and id(node) not in found:
            found.add(id(node))
            stack.extend(node if isinstance(node, list) else node.values())
    return found


def measure(function: Callable, case: str, size: int) -> int:
    """Count candidate function calls on one merge and verify a second merge."""
    left, right, expected = make_inputs(case, size)
    before = encode([left, right])
    filename = function.__code__.co_filename
    calls = 0

    def observe(frame: Any, event: str, arg: Any) -> None:
        """Ignore the grader and standard library."""
        nonlocal calls
        if event == "call" and frame.f_code.co_filename == filename:
            calls += 1

    previous = sys.getprofile()
    sys.setprofile(observe)
    try:
        first = function(left, right)
    finally:
        sys.setprofile(previous)
    if encode([left, right]) != before or encode(first) != encode(expected):
        raise ValueError("First merge changed an input or returned an incorrect value")
    second = function(left, right)
    if encode([left, right]) != before or any(
        encode(result) != encode(expected) for result in (first, second)
    ):
        raise ValueError("Repeated merge changed values")
    original = mutable_ids(left) | mutable_ids(right)
    a, b = mutable_ids(first), mutable_ids(second)
    if original & (a | b) or a & b:
        raise ValueError("Mutable object shared by a result and an input or another result")
    if calls < 1:
        raise ValueError("No candidate calls observed")
    return calls


def evaluate(function: Callable) -> dict[str, dict[str, int]]:
    """Evaluate each registered size on an independent pair of input trees."""
    return {
        case: {str(size): measure(function, case, size) for size in sizes}
        for case, sizes in CASES.items()
    }
