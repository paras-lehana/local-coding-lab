"""Held-out equality cases for the stable-unique fill-in-the-middle fixture."""
from collections.abc import Callable, Iterable
import json

Cases = tuple[tuple[str, list[object], tuple[int, ...]], ...]
Insertion = Callable[[Iterable[object]], list[object]]


def cases() -> Cases:
    """Supply original-object indices as the independent answer key."""
    first_nan = float("nan")
    another_nan = float("nan")
    composed = "logs/\u0958.txt"
    decomposed = "logs/\u0915\u093c.txt"
    return (
        ("numeric_aliases", [True, 1, 1.0, 0, False, -0.0, "1"], (0, 3, 6)),
        ("distinct_equal_hash", [-1, -2, -1, -2, 2], (0, 1, 4)),
        ("tuple_with_list", [(1, [2]), (1, [2]), (1, [3])], (0, 2)),
        ("bytes_before_bytearray", [b"a", bytearray(b"a"), b"b"], (0, 2)),
        ("bytearray_before_bytes", [bytearray(b"a"), b"a", b"b"], (0, 2)),
        ("frozen_before_mutable_set", [frozenset({1}), {1}, {2}], (0, 2)),
        ("mutable_before_frozen_set", [{1}, frozenset({1}), {2}], (0, 2)),
        ("frozen_then_equal_set_only", [frozenset({1}), {1}], (0,)),
        ("same_nan_remains_unequal", [first_nan, first_nan, another_nan],
         (0, 1, 2)),
        ("literal_unicode_paths", [composed, decomposed, composed], (0, 1)),
    )


def grade(function: Insertion) -> dict[str, dict]:
    """Check first-object identity on a one-pass iterator for each case."""
    results = {}
    for name, values, first_indices in cases():
        expected = [values[index] for index in first_indices]
        try:
            answer = function(iter(values))
        except Exception as error:
            results[name] = {
                "pass": False, "error_type": type(error).__name__
            }
            continue
        actual_count = len(answer) if type(answer) is list else None
        passed = actual_count == len(expected) and all(
            returned is original for returned, original in zip(answer, expected)
        )
        results[name] = {
            "pass": passed, "result_length": actual_count,
            "expected_length": len(expected)
        }
    return results


def main() -> int:
    """Run as behavior_checks.py inside the existing isolated grader."""
    from candidate import stable_unique

    results = grade(stable_unique)
    print(json.dumps(results, indent=2))
    return int(not all(row["pass"] for row in results.values()))


if __name__ == "__main__":
    raise SystemExit(main())
