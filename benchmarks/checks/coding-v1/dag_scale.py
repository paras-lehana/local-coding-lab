"""Supplemental cases for the frozen dependency resolver."""

from __future__ import annotations

from typing import Callable, Iterator


Graph = dict[str, list[str]]
Case = tuple[str, Graph, list[str] | None]


def cases() -> Iterator[Case]:
    """Build cases with a known order or an explicit disconnected cycle."""
    count = 1_250
    chain = [f"task-{index:04d}" for index in range(count)]
    dependencies = {
        name: [successor] for name, successor in zip(chain, chain[1:])
    }
    yield "reverse_dependency_chain", dependencies, list(reversed(chain))

    count = 48
    gates = [f"z-{index:02d}" for index in range(count)]
    released = [f"a-{index:02d}" for index in range(count)]
    pending = [f"b-{index:02d}" for index in range(count)]
    graph = {name: [] for name in reversed(pending)}
    graph.update({
        name: [gate, gate] for name, gate in zip(released, gates, strict=True)
    })
    order = pending + [item for pair in zip(gates, released) for item in pair]
    yield "released_tasks_preempt_old_frontier", graph, order

    yield "unicode_order_and_implied_prerequisites", {
        "बी": ["आ"], "B": [], "A": ["É"], "é": [],
    }, ["B", "É", "A", "é", "आ", "बी"]

    cycle = {
        name: [successor] for name, successor in zip(chain, chain[1:])
    }
    cycle.update({"zz-loop-a": ["zz-loop-b"], "zz-loop-b": ["zz-loop-a"]})
    yield "disconnected_cycle_after_long_chain", cycle, None


def evaluate_case(
    build_order: Callable[[Graph], list[str]],
    graph: Graph,
    expected: list[str] | None,
) -> dict:
    """Check exact output and input order independently of error handling."""
    before = [(name, list(prereqs)) for name, prereqs in graph.items()]
    observed = None
    error = None
    correct = False
    try:
        observed = build_order(graph)
        correct = expected is not None and observed == expected
    except Exception as exc:
        error = type(exc).__name__
        correct = expected is None and isinstance(exc, ValueError)

    ordered = list(graph.items()) == before
    if observed is not None and not correct:
        if isinstance(observed, list):
            actual_count = len(observed)
        else:
            actual_count = None
    else:
        actual_count = len(expected) if expected is not None and correct else None
    return {
        "expected": "ValueError" if expected is None else f"{len(expected)} tasks",
        "order_or_cycle_correct": correct,
        "input_preserved": ordered,
        "observed_task_count": actual_count,
        "exception_type": error,
    }


def evaluate(build_order: Callable[[Graph], list[str]]) -> dict[str, dict]:
    """Grade all four supplemental cases with their independent verdicts."""
    return {
        label: evaluate_case(build_order, graph, expected)
        for label, graph, expected in cases()
    }
