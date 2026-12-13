"""Supplemental cases for the frozen weighted interval scheduling task."""
from itertools import combinations
import sys


LINE_LIMIT = 12_000
CANDIDATE_FILENAME = "<candidate>"


class LineBudgetExceeded(BaseException):
    """Stop an archived function through the trusted trace callback."""


def exhaustive_profit(jobs):
    """Find the optimum for the short mixed cases without using dynamic programming."""
    best = 0
    for count in range(1, len(jobs) + 1):
        for selection in combinations(jobs, count):
            ordered = sorted(selection)
            if all(left[1] <= right[0] for left, right in zip(ordered, ordered[1:])):
                best = max(best, sum(job[2] for job in ordered))
    return best


def overlap(count):
    """All intervals contain count, with distinct endpoints in reverse order."""
    return [(i, 2 * count + i, (7 * i) % 1009 + 1) for i in reversed(range(count))]


def cases():
    mixed = [(2, 3, 7), (0, 2, 5), (0, 2, 5), (1, 3, 20), (3, 4, 11)]
    large = [(2, 4, 2**62 + 20), (0, 2, 2**62), (1, 4, 2**62 + 50), (0, 2, 2**62)]
    adjacent = [(i, i + 1, 1) for i in reversed(range(512))]
    yield "mixed_duplicates_and_touches", mixed, exhaustive_profit(mixed)
    yield "mixed_large_integer_profits", large, exhaustive_profit(large)
    yield "reverse_adjacent_512", adjacent, 512
    for count in (64, 512):
        jobs = overlap(count)
        assert all(start <= count < end for start, end, _ in jobs)
        yield f"reverse_overlap_{count}", jobs, max(job[2] for job in jobs)


def run_case(function, jobs, expected):
    """Grade result and caller input, counting Python source line events."""
    original = tuple(jobs)
    lines = 0
    value = None
    outcome = "returned"

    def trace(frame, event, _argument):
        nonlocal lines
        if frame.f_code.co_filename != CANDIDATE_FILENAME:
            return None
        if event == "line":
            lines += 1
            if lines > LINE_LIMIT:
                raise LineBudgetExceeded
        return trace

    try:
        sys.settrace(trace)
        value = function(jobs)
    except LineBudgetExceeded:
        outcome = "line-budget"
    except Exception as exc:
        outcome = "raised-" + type(exc).__name__
    finally:
        sys.settrace(None)
    preserved = tuple(jobs) == original
    correct = type(value) is int and value == expected if outcome == "returned" else None
    return {
        "jobs": len(original),
        "outcome": outcome,
        "expected": expected,
        "observed": value if type(value) is int else None,
        "profit_correct": correct,
        "input_preserved": preserved,
        "python_line_events": lines,
    }


def grade(function):
    return {name: run_case(function, jobs, expected) for name, jobs, expected in cases()}
