"""Source-motivated follow-up isolating CSV separators and terminators."""
from __future__ import annotations

import itertools
from collections.abc import Iterator

from benchmarks.checks.csv_factorial import Case, Parser, layouts, oracle

PRIOR = ("", "x\n", "x\r\n", '"x"\n', '"x"\r\n')
FIELDS = (("z", "z"), ('"z"', "z"), ('""', ""),
          ('"z,y"', "z,y"), ('"z""y"', 'z"y'))
END = ("", "\n", "\r\n")
WITNESSES = ("0000", "0001", "0002", "1000", "2000", "3000",
             "4000", "0200", "0210", "0300", "0310", "1310")


def boundaries() -> Iterator[Case]:
    """Hold the field content constant when quoting the prior row."""
    for i, j, k, m in itertools.product(range(5), range(5), range(2),
                                         range(3)):
        text, field = FIELDS[j]
        value = PRIOR[i] + text + "," * k + END[m]
        before = [["x"]] if i else []
        row = [field, ""] if k else [field]
        yield f"{i}{j}{k}{m}", value, before + [row]


def grade(parse: Parser) -> dict:
    """Check three fresh iterators and retain small synthetic examples."""
    checks, examples, errors = {}, {}, {}
    for key, value, rows in boundaries():
        if oracle(value) != rows or key in checks:
            raise ValueError(key)
        verdict = ""
        for index, chunks in enumerate(layouts(value)):
            try:
                result = parse(chunks)
                verdict += "1" if result == rows else "0"
                if index == 0 and key in WITNESSES:
                    examples[key] = result
            except Exception as exc:
                verdict += "E"
                errors[f"{key}/{index}"] = type(exc).__name__
        checks[key] = verdict
    return dict(checks=checks, errors=errors, examples=examples)


def summarize(checks: dict[str, str]) -> dict:
    """Break down full successes by the previous and final endings."""
    if set(checks) != {k for k, _, _ in boundaries()} or any(
        type(v) is not str or len(v) != 3 or set(v) - set("01E")
        for v in checks.values()
    ):
        raise ValueError("incomplete CSV boundary results")
    wins = [k for k, v in checks.items() if v == "111"]
    matrix = [[sum(key[0] == str(i) and key[3] == str(j) for key in wins)
               for j in range(3)] for i in range(5)]
    return dict(complete=len(wins), matrix=matrix,
                checks=sum(v.count("1") for v in checks.values()),
                exceptions=sum(v.count("E") for v in checks.values()))
