"""Validate archived Python graph and scheduler receipt interpretation."""
import json
import unittest

from scripts.review_python_graph_checks import cyclic, groups, review


def receipt(task: str, failures: dict[str, str]) -> dict:
    labels, _ = groups(task)
    rows = [{"label": label, "passed": label not in failures} for label in labels]
    for row in rows:
        if row["label"] in failures:
            row["error"] = failures[row["label"]]
    return {"status": "exited", "returncode": 0, "stdout": json.dumps({
        "passed": sum(row["passed"] for row in rows), "total": len(rows), "checks": rows,
    })}


class PythonGraphReceiptTests(unittest.TestCase):
    def test_implicit_prerequisite_is_not_a_cycle(self):
        self.assertFalse(cyclic({"build": ["fetch", "fetch"]}))
        self.assertTrue(cyclic({"ready": [], "a": ["b"], "b": ["a"]}))

    def test_explicit_edge_case_is_in_acyclic_breakdown(self):
        result = review("dag", receipt("dag", {"edge 1": "ValueError: false cycle"}))
        self.assertEqual(result["group_scores"]["acyclic"], {"passed": 15, "total": 16})
        self.assertEqual(result["group_scores"]["cyclic"], {"passed": 48, "total": 48})

    def test_schedule_separates_mutation_from_incorrect_profit(self):
        result = review("schedule", receipt("schedule", {
            "brute-force oracle 0": "AssertionError: expected [(1, 2, 3)], got []",
            "brute-force oracle 1": "AssertionError: expected 3, got 2",
        }))
        self.assertEqual(result["checks_passed"], 59)
        detail = result["schedule_detail"]
        self.assertEqual(detail["small_profit_confirmed"], 59)
        self.assertEqual(detail["small_wrong_profit"], 1)
        self.assertEqual(detail["small_input_mutation_after_correct_profit"], 1)
