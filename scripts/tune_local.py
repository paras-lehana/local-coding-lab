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


def main() -> None:
    """Emit JSON to standard output without changing a running server."""
    cli = argparse.ArgumentParser(description=__doc__)
    action = cli.add_mutually_exclusive_group(required=True)
    action.add_argument("--plan", choices=EFFORTS)
    action.add_argument("--compare", type=Path)
    cli.add_argument("--gpus", type=int, default=1)
    args = cli.parse_args()
    result = (plan(args.plan, args.gpus) if args.plan else
              summarize(json.loads(args.compare.read_bytes())))
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
