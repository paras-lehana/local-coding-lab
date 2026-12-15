"""Measure retrieval rank changes in a scalar GGML cache-key reference."""
from __future__ import annotations

import json
import math
import random
import struct
from typing import Dict, List, Tuple


WIDTH = 128
ROWS = 384
SEEDS = (73, 97, 123, 131, 167, 191, 233, 281)
GAPS = (0.0005, 0.001, 0.002, 0.004, 0.008, 0.016, 0.032, 0.064)
KINDS = ("f16", "q8_0", "q4_0")
Vector = Tuple[float, ...]
Query = Tuple[Vector, int, int, float]


def half(value: float) -> float:
    """Round an input or stored scale to binary16."""
    return struct.unpack("<e", struct.pack("<e", value))[0]


def fp32(value: float) -> float:
    """Round authored inputs at the native float32 boundary."""
    return struct.unpack("<f", struct.pack("<f", value))[0]


def dequantize(key: Vector, kind: str) -> Vector:
    """Apply the reference block rules from the pinned ggml-quants.c."""
    if kind == "f16":
        return tuple(map(half, key))
    if kind not in ("q8_0", "q4_0") or len(key) % 32:
        raise ValueError("Expected Q8_0/Q4_0 with complete 32-value blocks")
    output: List[float] = []
    for start in range(0, len(key), 32):
        block = key[start:start + 32]
        largest = max(block, key=abs)
        if kind == "q8_0":
            delta = fp32(abs(largest) / 127)
            inverse = fp32(1 / delta) if delta else 0.0
            codes = [math.copysign(math.floor(abs(fp32(x * inverse)) + 0.5), x)
                     for x in block]
        else:
            delta = fp32(largest / -8)
            inverse = fp32(1 / delta) if delta else 0.0
            codes = [min(15, int(fp32(fp32(x * inverse) + 8.5))) - 8
                     for x in block]
        scale = half(delta)
        output.extend(fp32(code * scale) for code in codes)
    return tuple(output)


def dot(left: Vector, right: Vector) -> float:
    """Sum products in scalar reference precision."""
    return math.fsum(a * b for a, b in zip(left, right, strict=True))


def margin_inputs(seed: int, rotation: int) -> Tuple[List[Vector], List[Query]]:
    """Plant eight distinct key pairs with balanced row positions."""
    generator = random.Random(seed)
    keys = [tuple(fp32(generator.uniform(-1, 1)) for _ in range(WIDTH))
            for _ in range(ROWS)]
    queries = []
    for index, gap in enumerate(GAPS):
        slot = (index + rotation) % len(GAPS)
        newer = slot * 37 + 11
        older = ROWS - 1 - newer
        if rotation % 2:
            newer, older = older, newer
        query = keys[newer]
        perturbation = tuple(generator.uniform(-0.08, 0.08)
                             for _ in query)
        projection = dot(perturbation, query) / dot(query, query)
        keys[older] = tuple(
            fp32((1 - gap - projection) * original + noise)
            for original, noise in zip(query, perturbation, strict=True))
        queries.append((query, newer, older, gap))
    return keys, queries


def compare_seed(seed: int, rotation: int) -> List[Dict]:
    """Compare one-head ReLU ranks and preserve every matched margin."""
    keys, queries = margin_inputs(seed, rotation)
    candidates = {kind: [dequantize(key, kind) for key in keys]
                  for kind in KINDS}
    cases = []
    for query, current, previous, requested_gap in queries:
        row = {"seed": seed, "current_row": current, "prior_row": previous,
               "requested_relative_gap": requested_gap, "key_results": {}}
        for kind, representation in candidates.items():
            scores = [max(dot(query, key), 0.0) for key in representation]
            ranked = sorted(range(ROWS), key=lambda i: (-scores[i], i))
            row["key_results"][kind] = {
                "winner": ranked[0], "runner_up": ranked[1],
                "relative_gap": (scores[current] - scores[previous])
                / scores[current],
            }
        baseline = row["key_results"]["f16"]
        if (baseline["winner"], baseline["runner_up"]) != (current, previous):
            raise ValueError("F16 did not preserve the planted ordering")
        cases.append(row)
    return cases


def original_fixture_control() -> Dict:
    """Reproduce the archived two-precision rank counts with its original input."""
    outcomes = {}
    for seed in SEEDS[:3]:
        generator = random.Random(seed)
        keys = [tuple(fp32(generator.uniform(-1, 1)) for _ in range(WIDTH))
                for _ in range(ROWS)]
        key_planes = {kind: [dequantize(key, kind) for key in keys]
                      for kind in KINDS}
        totals = {kind: [0, 0] for kind in KINDS[1:]}
        for token in range(len(GAPS)):
            base = keys[token * 37 + 11]
            signals = [tuple(generator.uniform(-1, 1) for _ in base)
                       for _ in range(4)]
            heads = [tuple(fp32(value + 0.08 * noise) for value, noise
                           in zip(base, signals[0], strict=True)),
                     *(tuple(map(fp32, values)) for values in signals[1:])]
            ranks = {}
            for kind, plane in key_planes.items():
                scores = [math.fsum(max(dot(query, key), 0) * weight
                                    for query, weight in zip(
                                        heads, (1.0, 0.33, 0.33, 0.33),
                                        strict=True))
                          for key in plane]
                ranks[kind] = sorted(range(ROWS),
                                     key=lambda i: (-scores[i], i))[:8]
            for kind, count in totals.items():
                count[0] += ranks[kind][0] == ranks["f16"][0]
                count[1] += len(set(ranks[kind]) & set(ranks["f16"]))
        outcomes[str(seed)] = totals
    return outcomes


def main() -> None:
    """Emit the baseline replay and all 64 authored binned comparisons."""
    cases = [case for rotation, seed in enumerate(SEEDS)
             for case in compare_seed(seed, rotation)]
    output = {"method": "scalar cache-key score with binary16 storage",
              "native_model_requests": 0,
              "original_fixture_counts": original_fixture_control(),
              "cases": cases}
    print(json.dumps(output, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
