"""Check the frozen event grader with maintainer-authored controls only."""

import importlib.util
import io
import unittest
from itertools import groupby
from operator import itemgetter
from pathlib import Path
from typing import Callable


GRADER_PATH = (Path(__file__).resolve().parents[1] /
               "benchmarks/checks/event-reconciliation-v1/behavior_checks.py")
SPEC = importlib.util.spec_from_file_location("event_contract_v1", GRADER_PATH)
CONTRACT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CONTRACT)
FIELDS = ("event_id", "revision", "account", "cents", "deleted")


def validated(events: object) -> list:
    """Validate and project public fields before reconciliation."""
    if not isinstance(events, list):
        raise ValueError("expected list")
    projected = []
    for event in events:
        if not isinstance(event, dict) or any(key not in event for key in FIELDS):
            raise ValueError("expected complete record")
        row = tuple(event[key] for key in FIELDS)
        event_id, revision, account, cents, deleted = row
        if not isinstance(event_id, str) or not event_id:
            raise ValueError("invalid event ID")
        if not isinstance(account, str) or not account:
            raise ValueError("invalid account")
        if type(revision) is not int or revision < 0:
            raise ValueError("invalid revision")
        if type(cents) is not int or type(deleted) is not bool:
            raise ValueError("invalid event payload")
        projected.append(row)
    return projected


def reference(events: object) -> list:
    """Use sorted version groups and a separate sorted account reduction."""
    versions = []
    key = itemgetter(0, 1)
    for _, group in groupby(sorted(validated(events), key=key), key=key):
        first = next(group)
        if any(row != first for row in group):
            raise ValueError("conflicting event version")
        versions.append(first)

    active = []
    for _, group in groupby(reversed(versions), key=itemgetter(0)):
        _, _, account, cents, deleted = next(group)
        if not deleted:
            active.append((account, cents))

    result = []
    account_key = itemgetter(0)
    for account, entries in groupby(sorted(active), key=account_key):
        amounts = [amount for _, amount in entries]
        result.append(dict(account=account, cents=sum(amounts),
                           active_count=len(amounts)))
    return result


def score(solution: Callable) -> unittest.TestResult:
    """Run only authored candidate controls through the frozen group suite."""
    return unittest.TextTestRunner(stream=io.StringIO()).run(
        CONTRACT.suite(solution))


class EventReconciliationFixtureTests(unittest.TestCase):
    """Exercise both successful and intentionally wrong implementations."""

    def assert_failed_group(self, solution: Callable, group: str) -> None:
        """Require the mutant to fail the named check without crashing it."""
        result = score(solution)
        self.assertIn(group, {case._testMethodName for case, _ in result.failures})

    def test_reference_passes_all_groups(self) -> None:
        """The independently authored reduction satisfies every group."""
        result = score(reference)
        self.assertEqual(result.testsRun, 12)
        self.assertTrue(result.wasSuccessful(), result.failures + result.errors)

    def test_last_arrival_is_not_latest_revision(self) -> None:
        """A last-write-wins shortcut fails order independence."""
        def last_arrival(events: object) -> list:
            valid = [dict(zip(FIELDS, row)) for row in validated(events)]
            latest = {row["event_id"]: row for row in valid}
            return reference(list(latest.values()))

        self.assert_failed_group(last_arrival, "test_04_permutations_and_seeded_batches")

    def test_tombstones_are_not_permanent(self) -> None:
        """Removing every historically deleted event fails restoration."""
        def permanent_deletion(events: object) -> list:
            valid = validated(events)
            deleted = {row[0] for row in valid if row[4]}
            return reference([dict(zip(FIELDS, row)) for row in valid
                              if row[0] not in deleted])

        self.assert_failed_group(permanent_deletion, "test_08_later_active_version_restores_event")

    def test_older_conflicts_still_require_an_error(self) -> None:
        """Checking only conflicts at the maximum revision misses old ones."""
        def winning_versions_only(events: object) -> list:
            valid = validated(events)
            revision = {}
            for event_id, version, *_ in valid:
                revision[event_id] = max(version, revision.get(event_id, -1))
            return reference([dict(zip(FIELDS, row)) for row in valid
                              if row[1] == revision[row[0]]])

        self.assert_failed_group(winning_versions_only, "test_05_conflicting_same_revision")

    def test_booleans_cannot_replace_integer_totals(self) -> None:
        """Equal-looking boolean results fail the shape contract."""
        def boolean_count(events: object) -> list:
            return [row | {"active_count": bool(row["active_count"])}
                    for row in reference(events)]

        self.assert_failed_group(boolean_count, "test_02_one_active_event")

    def test_container_and_nested_mutation_fail(self) -> None:
        """Returning the right values cannot cover mutation after processing."""
        def mutates_input(events: object) -> list:
            result = reference(events)
            for event in events:
                if "metadata" in event:
                    event["metadata"]["tags"].clear()
            return result

        self.assert_failed_group(mutates_input, "test_12_does_not_mutate_or_reuse_results")


if __name__ == "__main__":
    unittest.main()
