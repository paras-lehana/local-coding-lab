"""Equivalent representations of every loop-free graph on three task names."""
from __future__ import annotations

from itertools import permutations
from typing import Callable

ARMS = ("plain", "repeated", "implied", "both", "reverse_keys", "hindi")
NAMES = ("app", "build", "check")
HINDI = ("काम", "जाँच", "पाठ")
EDGES = tuple(permutations(range(3), 2))


def graph(mask: int, arm: str) -> dict[str, list[str]]:
    """Remove only referenced roots, keeping even unrelated isolated tasks."""
    if arm not in ARMS or not 0 <= mask < 64:
        raise ValueError("unknown graph")
    labels = HINDI if arm == "hindi" else NAMES
    deps = {name: [] for name in labels}
    referenced = set()
    for bit, (task, pre) in enumerate(EDGES):
        if mask & (1 << bit):
            deps[labels[task]].append(labels[pre])
            referenced.add(labels[pre])
    if arm in ("repeated", "both"):
        deps = {k: v * 2 for k, v in deps.items()}
    if arm in ("implied", "both"):
        deps = {k: v for k, v in deps.items() if v or k not in referenced}
    if arm == "reverse_keys":
        return dict(reversed(list(deps.items())))
    return deps


def oracle(deps: dict[str, list[str]]) -> list[str] | None:
    """Try every permutation in lexical order, independently of queue logic."""
    names = set(deps).union(*deps.values())
    for order in permutations(sorted(names)):
        if all(order.index(pre) < order.index(task)
               for task, required in deps.items() for pre in required):
            return list(order)
    return None


def verdict(function: Callable, deps: dict[str, list[str]]) -> str:
    """Use lowercase if a result or exception left the input changed."""
    original = [(name, values[:]) for name, values in deps.items()]
    want = oracle(deps)
    try:
        result = function(deps)
    except ValueError:
        status = "C" if want is None else "F"
    except Exception:
        status = "E"
    else:
        if want is None:
            status = "A"
        elif result == want:
            status = "O"
        else:
            status = "W"
    return status if list(deps.items()) == original else status.lower()


def run(function: Callable) -> dict[str, str]:
    """One letter per mask, keyed by each equivalent representation."""
    return {arm: "".join(verdict(function, graph(i, arm)) for i in range(64))
            for arm in ARMS}
