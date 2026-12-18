"""Controlled comparisons for code submitted to the CSV stream task.

Use only inside the approved isolated guest for generated implementations.
These are post-review checks. They do not change the frozen 120 tests.
"""
from __future__ import annotations

import csv
import io
import itertools
import sys
from collections.abc import Callable, Iterable, Iterator

Parser = Callable[[Iterable[str]], list[list[str]]]
Case = tuple[str, str, list[list[str]]]
AXES = ("hindi", "coffee", "palette", "embedded", "crlf", "trailing")
GROUPS = {"mix": 64, "blank": 8, "quote": 32, "literal": 16}
LAYOUTS = ("whole", "characters", "empty-gaps")
POINTS = (16, 128, 512)


def _bits(count: int) -> Iterator[str]:
    """Enumerate every corner once, including the unchanged baseline."""
    for bits in itertools.product("01", repeat=count):
        yield "".join(bits)


def cases() -> Iterator[Case]:
    """Change one axis at a time within each complete cross-product."""
    for key in _bits(6):
        hindi, coffee, palette, embedded, crlf, trailing = map(int, key)
        left = ("ascii", "हिन्दी")[hindi]
        right = ("c", "☕")[coffee]
        icon = ("p", "🎨")[palette]
        field = left + ("", "\r\n")[embedded] + right
        sep = ("\n", "\r\n")[crlf]
        value = f'a,"{field}",{icon}{sep}b,c' + ("", ",")[trailing]
        tail = ["b", "c"] + ([""] if trailing else [])
        yield "mix-" + key, value, [["a", field, icon], tail]

    for key in _bits(3):
        hindi, crlf, blank = map(int, key)
        letter = ("k", "क")[hindi]
        sep = ("\n", "\r\n")[crlf]
        value = letter + ",9" + sep * (1 + blank) + "z,0" + sep
        middle = [[""]] if blank else []
        yield "blank-" + key, value, [[letter, "9"], *middle, ["z", "0"]]

    for label, field in (("empty", ""), ("plain", "x"),
                         ("double", 'x"y'), ("comma", "x,y")):
        quoted = '"' + field.replace('"', '""') + '"'
        for key in _bits(3):
            earlier, second, lf = map(int, key)
            before = ["a"] if second else []
            value = ("z\n" * earlier + "a," * second + quoted + "\n" * lf)
            expected = [["z"]] * earlier + [before + [field]]
            yield f"quote-{label}-{key}", value, expected

    for index, text in enumerate(("x", "हिन्दी", "é", "e\u0301")):
        for ending, sep in enumerate(("", "\r", "\n", "\r\n")):
            field = text + sep + "z"
            yield f"literal-{index}{ending}", f'a,"{field}",b\n', [
                ["a", field, "b"]
            ]


def oracle(text: str) -> list[list[str]]:
    """Apply the prompt's explicit blank-record rule to Python CSV."""
    stream = io.StringIO(text, newline="")
    return [row or [""] for row in csv.reader(stream, strict=True)]


def layouts(text: str) -> Iterator[Iterator[str]]:
    """Never reuse a consumed input or pass an indexable sequence."""
    yield iter([text])
    yield iter(list(text))
    yield iter([""] + [x for char in text for x in (char, "")])


def grade(parse: Parser) -> dict:
    """Keep representative observations for eight diagnostic inputs."""
    checks, errors, examples = {}, {}, {}
    for name, value, expected in cases():
        if oracle(value) != expected or name in checks:
            raise ValueError(name)
        row = ""
        for i, chunks in enumerate(layouts(value)):
            try:
                result = parse(chunks)
                row += "1" if result == expected else "0"
                if name in {"mix-111111", "mix-000001", "mix-000100",
                            "blank-111", "quote-empty-000", "quote-empty-100",
                            "quote-double-100", "quote-comma-100"} and i == 0:
                    examples[name] = result
            except Exception as exc:
                row += "E"
                errors[f"{name}/{i}"] = type(exc).__name__
        checks[name] = row
    return dict(checks=checks, errors=errors, examples=examples)


def summarize(checks: dict[str, str]) -> dict:
    """Count matched wins and losses among the 32 pairs for each axis."""
    ids = [name for name, _, _ in cases()]
    if set(checks) != set(ids) or any(
        type(v) is not str or len(v) != 3 or set(v) - set("01E")
        for v in checks.values()
    ):
        raise ValueError("incomplete or malformed CSV results")
    ok = {name: checks[name] == "111" for name in ids}
    full = {group: sum(ok[k] for k in ids if k.startswith(group + "-"))
            for group in GROUPS}
    flips = {}
    for i, axis in enumerate(AXES):
        transitions = dict.fromkeys(("00", "01", "10", "11"), 0)
        for key in _bits(6):
            if key[i] == "0":
                off = ok["mix-" + key]
                on = ok["mix-" + key[:i] + "1" + key[i + 1:]]
                transitions[f"{int(off)}{int(on)}"] += 1
        flips[axis] = transitions
    return dict(groups=full, flips=flips,
                checks=sum(v.count("1") for v in checks.values()),
                exceptions=sum(v.count("E") for v in checks.values()),
                complete=sum(ok.values()))


def _copies(values: Iterable, pieces: list[str]) -> list[str]:
    """Count only exact, complete, flat representations in this frame."""
    text = "".join(pieces)
    kinds = set()
    for obj in values:
        if type(obj) is str and obj == text:
            kinds.add("string")
        elif type(obj) in (list, tuple):
            if len(obj) == len(text) and list(obj) == list(text):
                kinds.add("characters")
            if len(obj) == len(pieces) and list(obj) == pieces:
                kinds.add("chunks")
    return sorted(kinds)


def growth(parse: Parser, single: bool) -> dict:
    """Inspect the parser between chunks and at return for two shapes.

    No object sizes are estimated. Feed both shapes in 512 chunks of 16
    characters. A single record contains a long quoted field. In the other
    shape every chunk ends a different, complete CRLF record.
    """
    if sys.gettrace() is not None:
        raise RuntimeError("requires an untraced guest")
    pieces = [f'{i:04d},"row{i:04d}"\r\n' for i in range(POINTS[-1])]
    if single:
        pieces = [f"item{i:04d}line{i:04d}" for i in range(POINTS[-1])]
        pieces[0] = '"' + pieces[0][1:]
        pieces[-1] = pieces[-1][:-3] + '"\r\n'
    if any(len(piece) != 16 for piece in pieces):
        raise ValueError("unequal input lengths")
    expected = oracle("".join(pieces))
    points = {}
    consumed = 0

    def feed() -> Iterator[str]:
        nonlocal consumed
        for piece in pieces:
            consumed += 1
            yield piece
            if consumed in POINTS:
                frame = sys._getframe(1)
                while frame and frame.f_code is not parse.__code__:
                    frame = frame.f_back
                if frame:
                    points[str(consumed)] = _copies(
                        frame.f_locals.values(), pieces[:consumed]
                    )
                del frame

    def trace(frame, event: str, arg):
        if frame.f_code is not parse.__code__:
            return None
        frame.f_trace_lines = False
        if event == "return" and consumed == len(pieces):
            points["return"] = _copies(frame.f_locals.values(), pieces)
        return trace

    try:
        sys.settrace(trace)
        outcome = "exact" if parse(feed()) == expected else "different"
    except Exception as exc:
        outcome = type(exc).__name__
    finally:
        sys.settrace(None)
    return dict(consumed=consumed, outcome=outcome, points=points)
