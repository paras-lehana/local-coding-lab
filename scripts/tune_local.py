"""Plan matched tuning trials or audit completed Qwen-style paired receipts offline."""
from __future__ import annotations

import argparse
from collections import defaultdict
import json
import math
from pathlib import Path

# These are experiment factors, not interchangeable server flags.
EFFORTS = {
    "muse": ("high", "xhigh", "medium", "low"),
    "qwen4": ("high", "xhigh", "low"),
    "mellum-instruct": ("native",),
    "mellum-thinking": ("native",),
    "bonsai2": ("medium", "xhigh", "low"),
}


def plan(model: str, gpu_count: int = 1) -> list[dict]:
    """Return single-factor comparisons, with separate references for GPU-only tests."""
    if gpu_count < 0:
        raise ValueError("Negative GPU count")
    base = dict(context=8192, effort=EFFORTS[model][0], kv="cpu-f16",
                tools="minimal", draft=0, placement="cpu", expert_cache_mib=0,
                parallelism="single", threads=4)
    rows = []

    def add(name, params, reference=None, requires=None):
        rows.append(dict(model=model, id=name, reference=reference, settings=params,
                         requires=requires, status="not-tried"))

    def vary(name, key, values, parent="baseline", requires=None):
        controls = next(r["settings"] for r in rows if r["id"] == parent)
        for value in values:
            add(f"{name}-{value}", dict(controls, **{key: value}), parent, requires)

    add("baseline", base)
    vary("effort", "effort", EFFORTS[model][1:])
    vary("threads", "threads", [6, 8])
    vary("schemas", "tools", ["absent", "full"], requires="same tool-free task")
    vary("kv", "kv", ["cpu-q8_0", "cpu-q4_0"], requires="backend support")
    vary("context", "context", [16384, 32768, 65536, 131072], "kv-cpu-q8_0",
         "occupied input plus reply fits, preceding size passed")
    if gpu_count:
        add("gpu", dict(base, placement="partial-layers"), "baseline", "qualified GPU placement")
        vary("kv", "kv", ["gpu-f16"], "gpu", "VRAM reserve")
        if model in ("qwen4", "mellum-instruct", "mellum-thinking"):
            add("experts", dict(base, placement="cpu-experts"), "gpu", "MoE split verified")
            vary("cache", "expert_cache_mib", [512, 1024, 2048], "experts",
                 "GPU supports cache and measured space remains")
        if model != "bonsai2":
            depths = [3, 7, 15] if model == "muse" else [1, 2, 4]
            vary("draft", "draft", depths, "gpu", "verified draft, matching tokens and backend")
    if gpu_count >= 2:
        add("layer", dict(base, parallelism="layer", placement="two-gpu"),
            requires="two devices and model support")
        add("tensor", dict(base, parallelism="tensor", placement="two-gpu"),
            "layer", "supported model and precision, internal reductions")
        add("nccl", dict(base, parallelism="tensor-nccl", placement="two-gpu"),
            "tensor", "NCCL detected, all other build options matched")
    return rows


def summarize(data: dict) -> dict:
    """Pair identical requests. Count only closed visible replies as timing data.

    Quality labels remain a separate manual review. A completed stream alone
    cannot establish that emitted text correctly answers a coding question.
    """
    groups = defaultdict(dict)
    for arm in data["arms"]:
        if arm["job_closed"] is not True:
            raise ValueError("Missing clean closure")
        for turn in arm["turns"]:
            key = arm["case"], turn.get("name", "")
            if arm["model"] in groups[key]:
                raise ValueError("Duplicate arm")
            groups[key][arm["model"]] = turn
    models = sorted({a["model"] for a in data["arms"]})
    if len(models) < 2 or not groups:
        raise ValueError("Need paired runs")
    comparison = []
    for (case, name), pair in groups.items():
        hashes = {t["input_sha256"] for t in pair.values()}
        if sorted(pair) != models or len(hashes) != 1 or not all(hashes):
            raise ValueError("Unpaired or different requests")
        row = dict(case=case, name=name, arms={})
        for label, turn in pair.items():
            result = dict(review=turn["review"], seconds=None)
            if (turn["terminal"] is True and turn.get("finish_reason") == "stop"
                    and turn.get("answer_bytes", 0) > 0):
                time = turn["wall_seconds"]
                if not math.isfinite(time) or time <= 0:
                    raise ValueError("Invalid duration")
                numbers = turn["timings"]
                result.update(seconds=round(time, 3), first_visible=turn["first_final_seconds"],
                              prompt_tokens=numbers["prompt_n"], cached=numbers["cache_n"],
                              prefill_seconds=numbers["prompt_ms"] / 1000,
                              output_tokens=numbers["predicted_n"],
                              decode_tps=numbers["predicted_per_second"])
            row["arms"][label] = result
        comparison.append(row)
    return {"paired_trials": comparison}


def memory_plan(document: dict) -> dict:
    """Check ordered tuning scopes against one live snapshot.

    Budget estimates and backend qualification come from the experiment
    receipts. The planner never changes machine settings or starts a model.
    """
    scopes = document["scopes"]
    if not isinstance(scopes, list) or not scopes:
        raise ValueError("Need an ordered list of scopes")

    def quantity(record, key):
        value = record.get(key)
        if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
            raise ValueError(f"Invalid {key}")
        return value

    dimensions = {
        "ram_free_gib": ("ram_floor_gib", "resident_limit_gib", "startup_margin_gib"),
        "commit_available_gib": ("commit_floor_gib", "job_commit_limit_gib", "commit_margin_gib"),
        "vram_free_mib": ("vram_floor_mib", "gpu_allocation_mib"),
    }
    available = {key: quantity(document["snapshot"], key) for key in dimensions}
    rows = []
    seen = set()
    for scope in scopes:
        name = scope["id"]
        qualified = scope["qualified"]
        if not isinstance(name, str) or not name.strip() or name in seen:
            raise ValueError("Scope IDs must be nonempty and unique")
        if type(qualified) is not bool:
            raise ValueError("Scope must have explicit qualification status")
        seen.add(name)
        required = {key: sum(quantity(scope, term) for term in terms)
                    for key, terms in dimensions.items()}
        shortfall = {key: round(limit - available[key], 6)
                     for key, limit in required.items() if available[key] < limit}
        status = "eligible" if not shortfall else "capacity-hold"
        if not qualified:
            status = "unqualified"
        rows.append(dict(id=name, status=status, required=required, shortfall=shortfall))
    return {"scopes": rows, "next_scope": next(
        (row["id"] for row in rows if row["status"] == "eligible"), None)}


def main() -> None:
    """Emit JSON to standard output without changing a running server."""
    cli = argparse.ArgumentParser(description=__doc__)
    action = cli.add_mutually_exclusive_group(required=True)
    action.add_argument("--plan", choices=EFFORTS)
    action.add_argument("--compare", type=Path)
    action.add_argument("--memory-plan", type=Path)
    cli.add_argument("--gpus", type=int, default=1)
    args = cli.parse_args()
    if args.plan:
        result = plan(args.plan, args.gpus)
    elif args.compare:
        result = summarize(json.loads(args.compare.read_bytes()))
    else:
        result = memory_plan(json.loads(args.memory_plan.read_bytes()))
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
