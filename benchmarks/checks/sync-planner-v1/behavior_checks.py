"""Select the frozen behaviors for one phase of the pure sync planner."""

import argparse
import unittest
from copy import deepcopy
from typing import Callable


def entry(path: str = "docs/a", digest: str = "v1", size: int = 1) -> dict:
    """Construct one valid synthetic inventory entry."""
    return {"path": path, "digest": digest, "size": size}


def operation(op: str, path: str) -> dict:
    """Describe a single exact expected planner operation."""
    return {"op": op, "path": path}


class PlannerChecks(unittest.TestCase):
    """Compare exact outputs and enforce input preservation."""

    planner: Callable
    validator: Callable

    def assert_plan(self, local: list, remote: list, expected: list) -> list:
        """Require the exact operation shape, order and values."""
        before = deepcopy((local, remote))
        result = self.planner(local, remote)
        self.assertIs(type(result), list)
        for row in result:
            self.assertIs(type(row), dict)
            self.assertEqual(set(row), {"op", "path"})
            self.assertIs(type(row["op"]), str)
            self.assertIs(type(row["path"]), str)
        self.assertEqual(result, expected)
        self.assertEqual((local, remote), before)
        return result

    def assert_invalid(self, bad: object, other: list | None = None) -> None:
        """Validate both inventories and preserve even rejected data."""
        if other is None:
            other = [entry("baseline")]
        before = deepcopy((bad, other))
        with self.assertRaises(ValueError):
            self.validator(bad)
        with self.assertRaises(ValueError):
            self.planner(bad, other)
        with self.assertRaises(ValueError):
            self.planner(other, bad)
        self.assertEqual((bad, other), before)


class RevisionOne(PlannerChecks):
    """Score eleven groups against the initial deletion policy."""

    def test_01_empty(self) -> None:
        """Both public functions handle an empty inventory."""
        self.assert_plan([], [], [])
        self.assertEqual(self.validator([]), {})

    def test_02_local_only_and_exact_path_spelling(self) -> None:
        """Local entries become sorted uploads without path normalization."""
        local = [entry("docs/é"), entry("docs/e\u0301"),
                 entry("Docs/e", "other"), entry(" docs /a")]
        paths = [" docs /a", "Docs/e", "docs/e\u0301", "docs/é"]
        before = deepcopy(local)
        index = self.validator(local)
        self.assertIs(type(index), dict)
        self.assertEqual(index, {e["path"]: e["digest"] for e in local})
        self.assertEqual(local, before)
        self.assert_plan(local, [], [operation("upload", path) for path in paths])

    def test_03_remote_only_is_deleted(self) -> None:
        """The initial policy emits remote-only deletes in lexical order."""
        self.assert_plan([], [entry("z"), entry("a")],
                         [operation("delete", "a"), operation("delete", "z")])

    def test_04_equal_digest_ignores_sizes(self) -> None:
        """Equal digests are the no-op criterion despite unequal sizes."""
        self.assert_plan([entry(size=0)], [entry(size=900)], [])

    def test_05_changed_digest_replaces(self) -> None:
        """A shared path with different digests yields a replace."""
        self.assert_plan([entry(digest="ABC")], [entry(digest="abc")],
                         [operation("replace", "docs/a")])

    def test_06_operation_then_path_order(self) -> None:
        """Operation order outranks global lexical order."""
        local = [entry("a-new"), entry("z-replace", "new"), entry("A-new"),
                 entry("b-replace", "new"), entry("same", size=0)]
        remote = [entry("z-delete"), entry("m-delete"), entry("b-replace"),
                  entry("same", size=90), entry("z-replace")]
        self.assert_plan(local, remote,
                         [operation("delete", "m-delete"),
                          operation("delete", "z-delete"),
                          operation("replace", "b-replace"),
                          operation("replace", "z-replace"),
                          operation("upload", "A-new"),
                          operation("upload", "a-new")])

    def test_07_duplicate_paths_rejected(self) -> None:
        """Both identical and conflicting same-side path duplicates fail."""
        for duplicate in (entry(), entry(digest="different", size=3)):
            with self.subTest(duplicate=duplicate):
                self.assert_invalid([entry(), duplicate])

    def test_08_noncanonical_and_unsafe_paths(self) -> None:
        """Reject invalid components and never repair path text."""
        paths = ("", ".", "..", "/etc/a", "a/", "a//b", "a/./b", "a/../b",
                 "C:/foo", "https://host/foo", "a:b", "a\\b", "a\x00b",
                 "a\nb", "a\x7fb", "a\u0085b", None, 1, [])
        for path in paths:
            with self.subTest(path=path):
                self.assert_invalid([entry() | {"path": path}])

    def test_09_sizes_containers_and_missing_fields(self) -> None:
        """Reject boolean and non-integer sizes, including on possible no-ops."""
        for size in (True, False, -1, 1.0, "1", None):
            with self.subTest(size=size):
                self.assert_invalid([entry() | {"size": size}], [entry()])
        for invalid in (None, {}, (), "abc", [None], [("a", "d", 0)]):
            with self.subTest(invalid=invalid):
                self.assert_invalid(invalid)
        for field in ("path", "digest", "size"):
            incomplete = entry()
            del incomplete[field]
            self.assert_invalid([incomplete])

    def test_10_digest_requires_nonempty_string(self) -> None:
        """Reject empty and non-string digests while preserving valid text."""
        for digest in ("", None, 1, False, [], {}):
            with self.subTest(digest=digest):
                self.assert_invalid([entry() | {"digest": digest}])
        self.assert_plan([entry(digest=" ")], [entry(digest=" ")], [])

    def test_11_input_preservation_and_repeated_calls(self) -> None:
        """Preserve nested input and return fresh operation lists and rows."""
        nested = {"tags": ["keep"], "origin": {"id": "root"}}
        local = [entry("b") | {"meta": nested}, entry("a", "local")]
        remote = [entry("a", "remote") | {"meta": nested}]
        before = deepcopy((local, remote))
        expected = [operation("replace", "a"), operation("upload", "b")]
        first = self.assert_plan(local, remote, expected)
        second = self.assert_plan(local, remote, expected)
        first[0]["path"] = "changed"
        first.clear()
        self.assertEqual(second, expected)
        self.assertEqual((local, remote), before)
        self.assertIs(local[0]["meta"], nested)
        self.assertIs(remote[0]["meta"], nested)
        self.assert_plan(local, remote, expected)
        self.assert_plan([], [], [])


class RevisionTwo(PlannerChecks):
    """Score the changed policy as one phase-two group."""

    def test_12_remote_only_is_preserved(self) -> None:
        """Retain remote-only entries and preserve unaffected behavior."""
        self.assert_plan([], [entry("remote", size=0)], [])
        local = [entry("A", "new"), entry("b"), entry("same", size=0)]
        remote = [entry("remote"), entry("A", "old"), entry("same", size=4)]
        self.assert_plan(local, remote, [operation("replace", "A"),
                                        operation("upload", "b")])
        for check in (
            RevisionOne.test_01_empty,
            RevisionOne.test_02_local_only_and_exact_path_spelling,
            RevisionOne.test_04_equal_digest_ignores_sizes,
            RevisionOne.test_05_changed_digest_replaces,
            RevisionOne.test_07_duplicate_paths_rejected,
            RevisionOne.test_08_noncanonical_and_unsafe_paths,
            RevisionOne.test_09_sizes_containers_and_missing_fields,
            RevisionOne.test_10_digest_requires_nonempty_string,
            RevisionOne.test_11_input_preservation_and_repeated_calls,
        ):
            with self.subTest(unchanged=check.__name__):
                check(self)


def suite(phase: int, validator: Callable, planner: Callable) -> unittest.TestSuite:
    """Bind only the implementation produced for the selected phase."""
    if phase not in (1, 2):
        raise ValueError("expected phase 1 or 2")
    group = RevisionOne if phase == 1 else RevisionTwo
    bound = type("BoundPlannerChecks", (group,), {
        "validator": staticmethod(validator), "planner": staticmethod(planner),
    })
    return unittest.defaultTestLoader.loadTestsFromTestCase(bound)


def main() -> int:
    """Run the designated phase inside the grading sandbox."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase", type=int, choices=(1, 2), required=True)
    phase = parser.parse_args().phase
    from planner import plan_sync
    from validation import validate_entries

    result = unittest.TextTestRunner(verbosity=2).run(
        suite(phase, validate_entries, plan_sync))
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    raise SystemExit(main())
