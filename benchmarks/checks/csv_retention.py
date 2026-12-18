"""CSV edge probes and an exact, return-time screen for retained input."""
from __future__ import annotations

import csv
import io
import sys


CASES = (
    ("empty-quoted-final", '""', [[""]]),
    ("empty-after-key", 'a,""', [["a", ""]]),
    ("empty-after-newline", 'a\n""', [["a"], [""]]),
    ("empty-terminated", 'a,""\r\n', [["a", ""]]),
    ("escaped-final", '"a""b",x\n"c""d"', [['a"b', "x"], ['c"d']]),
    ("embedded-crlf", 'a,"हिन्दी\r\n☕",🎨\r\nb,c,', [["a", "हिन्दी\r\n☕", "🎨"], ["b", "c", ""]]),
    ("blank-record", 'क,9\r\n\r\nz,0\r\n', [["क", "9"], [""], ["z", "0"]]),
    ("trailing-comma", '"a,b",', [["a,b", ""]]),
)
PARTITIONS = ("whole", "characters", "empty-gaps")
TRACE = 'alpha,17,"a,b"\r\nbeta,18,z\r\ngamma,19,"c""d"\r\n'


def parts(text):
    yield [text]
    yield list(text)
    yield [""] + [x for char in text for x in (char, "")]


def grade(parse):
    checks = {}
    for label, text, expected in CASES:
        oracle = [r or [""] for r in csv.reader(io.StringIO(text, newline=""), strict=True)]
        if oracle != expected:
            raise ValueError("bad fixture")
        row = {}
        for pattern, chunks in zip(PARTITIONS, parts(text), strict=True):
            try:
                actual = parse(iter(chunks))
                row[pattern] = "pass" if actual == expected else "different"
            except Exception as exc:
                row[pattern] = type(exc).__name__
        checks[label] = row
    return checks


def retention(parse):
    """Look at the entry point only, at return, without retaining its locals."""
    observed = set()
    chunks = [TRACE[:3], TRACE[3:14], "", TRACE[14:21], TRACE[21:29], TRACE[29:]]

    def trace(frame, event, arg):
        if frame.f_code is not parse.__code__:
            return None
        frame.f_trace_lines = False
        if event == "return":
            for value in frame.f_locals.values():
                if type(value) is str and value == TRACE:
                    observed.add("string")
                if type(value) in (list, tuple) and all(type(s) is str for s in value):
                    if list(value) == list(TRACE):
                        observed.add("characters")
                    if list(value) == chunks:
                        observed.add("chunks")
        return trace

    if sys.gettrace() is not None:
        raise RuntimeError("use an isolated untraced process")
    outcome = "completed"
    try:
        sys.settrace(trace)
        parse(iter(chunks))
    except Exception as exc:
        outcome = type(exc).__name__
    finally:
        sys.settrace(None)
    return dict(outcome=outcome, exact_copies=sorted(observed))
