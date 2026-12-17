"""Recount the published Flash-Next FP8 loop comparison without running any model code."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from urllib.request import urlopen

REV = "9e1acb67fc6909cb568a539173da19e24df133e8"
BASE = "https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next/resolve/" + REV + "/"
REPORT = Path(__file__).resolve().parents[1] / "reports/2026-12-18-flash-loop-output-limits.json"
SUITES = {"livecodebench_v6": 175, "gpqa_diamond": 198, "aime_2025": 30,
          "humaneval_plus_think": 164, "humaneval_plus_direct": 164}
LIMIT = 65536
FILES = ["README.md", "scoreboard.json"] + [
    f"eval_flash_full/{s}_T{p}.jsonl" for s in SUITES for p in (1, 2)]


def require(condition: bool, error: str) -> None:
    if not condition:
        raise ValueError(error)


def checked(data: bytes, record: dict) -> bytes:
    require(len(data) == record["bytes"]
            and hashlib.sha256(data).hexdigest() == record["sha256"], "Source pin mismatch")
    return data


def index(rows: list, suite: str, arm: int, n: int) -> dict:
    require(len(rows) == n + 1, "Missing rows or summary")
    items, footer = rows[:-1], rows[-1]
    for row in rows:
        require(row["arm"] == f"T{arm}" and row["T"] == arm and row["omega"] == 0, "Arm mismatch")
    require(footer["summary"] is True and footer["suite"] == suite and footer["n"] == n, "Wrong suite")
    by_id = {}
    for row in items:
        i = row["i"]
        require(type(i) is int and 0 <= i < n and i not in by_id, "Invalid pair ID")
        require(type(row["passed"]) is bool and type(row["tokens"]) is int
                and 0 <= row["think_tokens"] <= row["tokens"] <= LIMIT and row["tokens"] > 0,
                "Invalid item fields")
        require(row["finish"] in {"stop", "length"}
                and (row["finish"] == "length") == (row["tokens"] == LIMIT), "Finish mismatch")
        by_id[i] = row
    require(sum(row["passed"] for row in items) == footer["passed"]
            and sum(row["finish"] == "length" for row in items) == footer["cap_hits"]
            and round(sum(row["tokens"] for row in items) / n, 1) == footer["avg_tokens"],
            "Footer mismatch")
    return by_id


def tally(pairs: list) -> dict:
    out = {"n": len(pairs), "wins": sum(b["passed"] and not a["passed"] for a, b in pairs),
           "losses": sum(a["passed"] and not b["passed"] for a, b in pairs)}
    for i in range(2):
        side = [p[i] for p in pairs]
        prefix = f"t{i+1}_"
        out[prefix + "passed"] = sum(x["passed"] for x in side)
        out[prefix + "tokens"] = sum(x["tokens"] for x in side)
        out[prefix + "cap_hits"] = sum(x["finish"] == "length" for x in side)
    return out


def split(pairs: list) -> dict:
    return {f"{x}_{y}": tally([(a, b) for a, b in pairs if a["finish"] == x and b["finish"] == y])
            for x in ("stop", "length") for y in ("stop", "length")}


def analyze(read) -> dict:
    card = read("README.md").decode("utf8")
    published = json.loads(read("scoreboard.json"))
    require("temperature=1.0" in card and "greedy for EvalPlus Direct" in card
            and "paired greedy" in published["eval_config"], "Sampling descriptions changed")
    headers = {row["suite"]: row for row in published["suites"]}
    require(set(headers) == set(SUITES) and len(headers) == len(published["suites"]), "Suite list")
    items, all_pairs = {}, []
    for suite, n in SUITES.items():
        head = headers[suite]
        arms = []
        for count in (1, 2):
            raw = read(f"eval_flash_full/{suite}_T{count}.jsonl")
            rows = [json.loads(line) for line in raw.splitlines()]
            arms.append(index(rows, suite, count, n))
            for suffix in ("passed", "wall_sec", "cap_hits", "avg_tokens"):
                require(rows[-1][suffix] == head[f"t{count}_{suffix}"], "Scoreboard arm")
        pairs = [(arms[0][i], arms[1][i]) for i in range(n)]
        totals = tally(pairs)
        require(all(totals[k] == head["paired_" + k] for k in ("wins", "losses"))
                and head["n"] == n, "Scoreboard pair counts")
        items[suite] = {"all": totals, "by_finish": split(pairs),
                        "seconds": [head["t1_wall_sec"], head["t2_wall_sec"]]}
        all_pairs.extend(pairs)
    pooled = tally(all_pairs)
    totals = published["totals"]
    for key, value in pooled.items():
        field = "paired_" + key if key in ("wins", "losses") else key.replace("_tokens", "_total_tokens")
        require(value == totals[field], "Pooled " + field)
    elapsed = [round(sum(d["seconds"][i] for d in items.values()), 2) for i in (0, 1)]
    require(all(abs(totals[f"t{i+1}_wall_sec"] - seconds) < 0.06 for i, seconds in enumerate(elapsed)),
            "Suite time sum")
    return {"all": pooled, "by_finish": split(all_pairs), "seconds": elapsed, "suites": items}


def verify(data: dict, source=None) -> None:
    require(data["schema"] == 1 and data["revision"] == REV and data["native_attempts"] == 0
            and set(data["pins"]) == set(FILES) and data["source"] == BASE, "Evidence identity")
    for pin in data["pins"].values():
        require(0 < pin["bytes"] <= 17_000_000 and len(bytes.fromhex(pin["sha256"])) == 32, "Invalid pin")
    result = data["results"]
    require(set(result["suites"]) == set(SUITES), "Suite count")
    for name, group in list(result["suites"].items()) + [("all", result)]:
        buckets = group["by_finish"]
        require(set(buckets) == set(split([])), "Finish groups")
        for key, value in group["all"].items():
            require(sum(bucket[key] for bucket in buckets.values()) == value, "Bucket total")
        for key, bucket in buckets.items():
            require(bucket["t2_passed"] - bucket["t1_passed"] == bucket["wins"] - bucket["losses"],
                    "Pair arithmetic")
            for i, finish in enumerate(key.split("_"), 1):
                require(bucket[f"t{i}_cap_hits"] == (bucket["n"] if finish == "length" else 0), "Caps")
        require(group["all"]["n"] == SUITES.get(name, sum(SUITES.values())), "Item count")
    for label, bucket in result["by_finish"].items():
        for key, value in bucket.items():
            require(sum(x["by_finish"][label][key] for x in result["suites"].values()) == value,
                    "Pooled buckets")
    if source is not None:
        require(analyze(lambda name: checked(source(name), data["pins"][name])) == result, "Recount differs")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--fetch", action="store_true", help="Recount pinned public data in memory")
    mode.add_argument("--directory", type=Path, help="Read a local copy using the published basenames")
    args = parser.parse_args()
    data = json.loads(REPORT.read_bytes())
    source = None
    if args.fetch:
        def source(name):
            with urlopen(BASE + name, timeout=45) as response:
                return response.read(data["pins"][name]["bytes"] + 1)
    elif args.directory:
        def source(name):
            return (args.directory / Path(name).name).read_bytes()
    verify(data, source)
    print(json.dumps({"source_recounted": source is not None, **data["results"]["all"]}))


if __name__ == "__main__":
    main()
