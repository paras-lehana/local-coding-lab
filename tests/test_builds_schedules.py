"""Exercise the graph oracle, controlled failures and evidence checks."""
from __future__ import annotations

import unittest
from collections import Counter

from benchmarks.checks import dependency_variants as cases
from scripts import compare_five_tasks as five
from scripts import verify_builds_schedules as audit
from scripts.review_python_graph_checks import cyclic


class DependencyTests(unittest.TestCase):
    """Check graph identity independently of archived programs."""

    def test_graph_space(self):
        self.assertEqual(Counter(audit.MASK), {"C": 39, "O": 25})
        self.assertEqual(len({repr(cases.graph(i, "plain")) for i in range(64)}), 64)
        for i in range(64):
            expected = cases.oracle(cases.graph(i, "plain"))
            for arm in cases.ARMS:
                graph = cases.graph(i, arm)
                self.assertEqual(cyclic(graph), expected is None)
                actual = cases.oracle(graph)
                if arm == "hindi" and actual is not None:
                    labels = dict(zip(cases.HINDI, cases.NAMES, strict=True))
                    actual = [labels[s] for s in actual]
                self.assertEqual(actual, expected)

    def test_implied_keeps_unreferenced_names(self):
        self.assertEqual(cases.graph(1, "both"), {"app": ["build", "build"], "check": []})
        self.assertEqual(cases.oracle(cases.graph(1, "both")), ["build", "app", "check"])

    def test_invalid_mask(self):
        with self.assertRaises(ValueError):
            cases.graph(64, "plain")

    def test_reject_all(self):
        def reject(_):
            raise ValueError

        result = cases.run(reject)
        stats = audit.paired(result, result)
        self.assertEqual(stats["build_three_cycles_v1"], 234)
        self.assertEqual(stats["build_three_valid_v1"], 0)
        self.assertEqual(stats["build_three_stable_v1"], 384)
        self.assertEqual(stats["build_three_both_pass_v1"], 234)

    def test_mutation_after_success(self):
        def mutates(graph):
            order = cases.oracle(graph)
            graph.clear()
            if order is None:
                raise ValueError
            return order

        result = cases.run(mutates)
        stats = audit.paired(result, result)
        self.assertEqual(stats["build_three_both_pass_v1"], 0)
        self.assertEqual(stats["build_three_kept_v1"], 0)

    def test_invalid_cycle_verdict(self):
        with self.assertRaisesRegex(ValueError, "dependency verdict"):
            audit.signatures(dict.fromkeys(cases.ARMS, "O"*64))


class BuildEvidenceTests(unittest.TestCase):
    """Detect changes in guest evidence and original report attribution."""

    def setUp(self):
        self.data = audit.read(audit.REPORT)
        self.key = self.data["profiles"][0]["request"]

    def test_selection(self):
        self.assertEqual(audit.sha(audit.REPORT.read_bytes()), audit.SEAL)
        evidence = audit.check(self.data, audit.read(audit.PROOF))
        self.assertEqual(sum(map(len, evidence.values())), 427)

    def test_changed_replica(self):
        k = "repeat-" + self.key
        self.data["confirmation"]["packets"][k] = "f"*64
        self.data["receipts"][k]["packet_sha256"] = "f"*64
        with self.assertRaisesRegex(ValueError, "repeat input"):
            audit.scores(self.data)

    def test_job_mutation(self):
        sched = self.data["profiles"][1]["request"]
        cases_ = self.data["results"][sched]["supplement"]
        cases_["reverse_overlap_512"]["input_preserved"] = False
        with self.assertRaisesRegex(ValueError, "scheduling"):
            audit.jobs(cases_)

    def test_wrong_error_after_deep_chain(self):
        rows = self.data["results"]["depth-" + self.key]
        rows["disconnected_cycle_after_long_chain"]["exception_type"] = "RecursionError"
        with self.assertRaisesRegex(ValueError, "depth behavior"):
            audit.depth(rows)

    def test_shared_response_summary(self):
        data = five.derive()
        self.assertEqual(data, five.read(five.REPORT))
        rows = [data["configurations"][cfg] for cfg in audit.CONFIGS]
        self.assertEqual([r["behavior"] for r in rows], [5, 3, 4, 5, 5, 4])
        self.assertEqual([r["raw_behavior_within_1200"] for r in rows], [4, 0, 1, 0, 3, 0])
        self.assertEqual(rows[4]["raw_behavior"], 5)
        self.assertEqual(rows[4]["deadline"], 21600)

    def test_forbid_mixing_sources(self):
        rows = five.read(five.REPORT)["configurations"][audit.CONFIGS[0]]["tasks"]
        rows["dag"]["report"] = "different"
        with self.assertRaisesRegex(ValueError, "mixed requests"):
            five.summarize(rows)


if __name__ == "__main__":
    unittest.main()
