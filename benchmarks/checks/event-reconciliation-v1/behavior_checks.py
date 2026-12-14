"""Grade the 12 frozen event-reconciliation groups in the sandbox."""

import random
import unittest
from copy import deepcopy
from itertools import permutations
from typing import Callable


def event(
    event_id: str = "invoice", account: str = "alpha", revision: int = 0,
    cents: int = 25, deleted: bool = False,
) -> dict:
    """Construct one record using only the public contract fields."""
    return dict(event_id=event_id, account=account, revision=revision,
                cents=cents, deleted=deleted)


def total(account: str = "alpha", cents: int = 25, count: int = 1) -> dict:
    """Describe one exact expected output row."""
    return dict(account=account, cents=cents, active_count=count)


class ContractTests(unittest.TestCase):
    """Score each named requirement group once."""

    reconcile: Callable

    def assert_result(self, records: list, expected: list) -> list:
        """Require exact shapes and distinguish boolean values from integers."""
        result = self.reconcile(records)
        self.assertIs(type(result), list)
        for row in result:
            self.assertIs(type(row), dict)
            self.assertEqual(set(row), {"account", "cents", "active_count"})
            self.assertIs(type(row["account"]), str)
            self.assertIs(type(row["cents"]), int)
            self.assertIs(type(row["active_count"]), int)
        self.assertEqual(result, expected)
        return result

    def assert_invalid(self, records: object) -> None:
        """Verify the exception class and input preservation on rejection."""
        before = deepcopy(records)
        with self.assertRaises(ValueError):
            self.reconcile(records)
        self.assertEqual(records, before)

    def test_01_empty(self) -> None:
        """An empty batch returns an empty list."""
        self.assert_result([], [])

    def test_02_one_active_event(self) -> None:
        """Even a single active record uses the exact row shape."""
        self.assert_result([event(cents=-21)], [total(cents=-21)])

    def test_03_duplicate_version_is_idempotent(self) -> None:
        """Extra metadata cannot make equivalent versions conflict."""
        record = event(revision=2)
        self.assert_result([record, record.copy(), record | {"origin": []},
                            record | {"origin": {"batch": 4}}], [total()])

    def test_04_permutations_and_seeded_batches(self) -> None:
        """Vary arrival order and construct known winners before shuffling."""
        records = [event(revision=5, cents=9), event(revision=0, cents=110),
                   event("credit", "alpha", cents=-11),
                   event("fee", "other", cents=0)]
        for arrival in permutations(records):
            self.assert_result(list(arrival), [total("alpha", -2, 2),
                                               total("other", 0, 1)])

        rng = random.Random(1709)
        accounts = ("Alpha", "alpha", "β")
        for batch in range(24):
            records = []
            expected = []
            for index, account in enumerate(accounts):
                # Construct final amounts and their predecessors directly.
                amount = rng.randint(-90, 90)
                revision = rng.randrange(2, 30)
                key = f"{batch}-{index}"
                winner = event(key, account, revision, amount)
                records.extend((winner, winner | {"source": [index]},
                                event(key, "superseded", 0, 1)))
                expected.append(total(account, amount))
            rng.shuffle(records)
            self.assert_result(records, expected)

    def test_05_conflicting_same_revision(self) -> None:
        """A conflict in any defined value is illegal at any revision."""
        old = event(revision=3)
        for changed in ({"account": "other"}, {"cents": 0}, {"deleted": True}):
            other = old | changed
            for pair in ([old, other], [other, old],
                         [event(revision=4), other, old]):
                self.assert_invalid(pair)

    def test_06_winner_moves_account(self) -> None:
        """Only the winning account receives a moved event."""
        old = event(account="previous", revision=2, cents=100)
        new = event(account="current", revision=3, cents=50)
        keep = event("another", "previous", cents=7)
        self.assert_result([new, old, keep],
                           [total("current", 50), total("previous", 7)])

    def test_07_winning_deletion(self) -> None:
        """A tombstone suppresses the older active record and its account."""
        deleted = event(revision=3, cents=70, deleted=True)
        self.assert_result([deleted, event(revision=2), deleted.copy()], [])

    def test_08_later_active_version_restores_event(self) -> None:
        """A newer active version supersedes a tombstone in any order."""
        rows = [event(revision=1), event(revision=4, deleted=True),
                event(account="restored", revision=7, cents=-44)]
        for arrival in permutations(rows):
            self.assert_result(list(arrival), [total("restored", -44)])

    def test_09_signed_cancellation_keeps_active_account(self) -> None:
        """Signed totals and active counts are independent of cancellation."""
        self.assert_result([event("sale", cents=32),
                            event("refund", cents=-32),
                            event("other", "negative", cents=-20)],
                           [total("alpha", 0, 2), total("negative", -20)])

    def test_10_sorting_identity_and_omission(self) -> None:
        """Case and Unicode spellings remain distinct in lexical order."""
        accounts = ("é", "e\u0301", "a", "A", " ")
        rows = [event(f"id-{i}", account, cents=i) for i, account in
                enumerate(accounts)]
        rows += [event("deleted-only", "ghost", deleted=True),
                 event("ID-2", "A", cents=31)]
        self.assert_result(rows, [total(" ", 4), total("A", 34, 2),
                                  total("a", 2), total("e\u0301", 1),
                                  total("é", 0)])

    def test_11_validate_all_records_and_exact_field_types(self) -> None:
        """Reject invalid containers, fields and superseded records."""
        for container in (None, 7, "", {}, (), [None], [[]]):
            self.assert_invalid(container)
        valid = event(revision=3)
        for key in valid:
            missing = valid.copy()
            del missing[key]
            self.assert_invalid([missing])
        corruptions = ({"event_id": ""}, {"event_id": 1}, {"account": ""},
                       {"account": []}, {"revision": -1}, {"revision": 1.0},
                       {"revision": True}, {"cents": False}, {"cents": "5"},
                       {"cents": 3.0}, {"deleted": 0}, {"deleted": None})
        for changes in corruptions:
            obsolete = event(revision=1, deleted=True) | changes
            self.assert_invalid([valid.copy(), obsolete])

    def test_12_does_not_mutate_or_reuse_results(self) -> None:
        """Preserve the nested input and keep output calls independent."""
        metadata = {"tags": ["original"]}
        rows = [event(revision=2) | {"metadata": metadata},
                event(revision=0, cents=-1)]
        before = deepcopy(rows)
        first = self.assert_result(rows, [total()])
        second = self.assert_result(rows, [total()])
        first[0]["cents"] = 900
        first.clear()
        self.assertEqual(second, [total()])
        self.assertEqual(rows, before)
        self.assertIs(rows[0]["metadata"], metadata)
        self.assert_result(rows, [total()])
        self.assert_result([], [])


def suite(reconcile: Callable) -> unittest.TestSuite:
    """Bind the reviewed candidate or a maintainer-authored control."""
    class BoundContractTests(ContractTests):
        pass

    BoundContractTests.reconcile = staticmethod(reconcile)
    return unittest.defaultTestLoader.loadTestsFromTestCase(BoundContractTests)


if __name__ == "__main__":
    from candidate import reconcile_events

    result = unittest.TextTestRunner(verbosity=2).run(suite(reconcile_events))
    raise SystemExit(0 if result.wasSuccessful() else 1)
