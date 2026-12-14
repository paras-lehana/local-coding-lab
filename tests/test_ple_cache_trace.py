import unittest
from array import array

from experiments.strata.ple_cache_trace import LookupGeometry, set_pressure


def geometry(multipliers, head_size=64, offset=0, row_bytes=72):
    return LookupGeometry(multipliers, (head_size,) * 16, tuple(range(0, 16 * head_size, head_size)),
                          7, offset, 16 * head_size, row_bytes)


class PleCacheTraceTests(unittest.TestCase):
    def test_eos_cut_drops_older_token_without_cutting_own_context(self):
        rows = geometry((1, 2, 3)).rows([2, 3, 7, 4])
        self.assertEqual(list(rows[0::16]), [12, 7, 1, 10])
        self.assertEqual([row - 512 for row in rows[8::16]], [25, 18, 7, 31])

    def test_hash_wraps_before_non_power_of_two_modulo(self):
        table = geometry(((1 << 64) - 1, 0, 0), head_size=19)
        self.assertEqual(table.rows([2])[0], 15)

    def test_straddling_read_is_shared_only_within_one_issue(self):
        table = geometry((1, 2, 3), offset=4095, row_bytes=2)
        rows = array("I", [0, 1] * 16)
        self.assertEqual(table.issue_reads(rows, 1),
                         {"read_requests": 4, "submitted_aligned_bytes": 24576})
        self.assertEqual(table.issue_reads(rows, 2),
                         {"read_requests": 2, "submitted_aligned_bytes": 12288})
        self.assertEqual(table.issue_reads(rows, 1, set()),
                         {"read_requests": 2, "submitted_aligned_bytes": 12288})
        self.assertEqual(table.issue_reads(rows, 1, {0, 1}),
                         {"read_requests": 0, "submitted_aligned_bytes": 0})

    def test_nine_rows_in_one_set_cannot_all_coexist(self):
        pressure = set_pressure(set(range(9)), 8, 72)
        self.assertEqual(pressure, {"cache_bytes": 609, "sets_over_capacity": 1,
                                    "distinct_rows_that_cannot_coexist": 1})
