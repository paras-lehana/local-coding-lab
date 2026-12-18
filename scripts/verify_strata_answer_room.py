"""Cross-check the Windows Strata mock replay against the real editor inputs."""
from __future__ import annotations

import json

from scripts.continue_linked_rules import ROOT, require, sha
from scripts.editor_pair import schedule
from scripts.strata_answer_room import budget_cases
from scripts.verify_editor_pair import EFFORT, valid_hash

REPORT = ROOT / "reports/2026-12-18-strata-answer-room.json"
RECEIPT = "88b9cd551fa7133c13b5aa78d6ce418bdace760e3921ce0aaa0c17e5577a1d5a"
STREAM_CASES = (
    (512, None), (512, 128), (1023, 0), (1024, None), (2048, 512),
    (8192, None), (8192, 0), (8192, 512), (8192, 2048), (8192, 8192),
)


def expected(level, cap, requested):
    """Independent expectation for Control 0.1.83 with answer_room enabled."""
    if level == "off" or (not requested and cap < 1024):
        return None
    reserve = min(cap // 2, max(cap // 4, 512))
    return min(requested or cap, cap - reserve)


def stream_row(level, cap, requested, repeating=False):
    prefix = [level, cap, requested, repeating]
    threshold = expected(level, cap, requested)
    if repeating or threshold is None:
        stop = 256 if repeating else cap
        return prefix + [1, "length", stop, stop, 0, False]
    # Observed Qwen4 wrap-up and one fixed reply with the verified tokenizer.
    return prefix + [2, "stop", threshold + 21, threshold + 17, threshold + 18, True]


def check(data):
    earlier = json.loads(EFFORT.read_bytes())
    require(data["source"] == sha(EFFORT.read_bytes()) and data["schema"] == 1
            and data["control"] == earlier["control"], "source")
    roles = ["setup-name", "setup-probe", "measure", "repetition-pilot", "streams"]
    for job, name, code in zip(data["jobs"], roles, [1, 1, 0, 0, 0], strict=True):
        require(job["role"] == name and job["exit"] == code and job["closed"] is True
                and all(valid_hash(job[k]) for k in ("receipt", "controller")), "job")
    require(set(data["rows"]) == set(earlier["qwen4"]) and len(data["rows"]) == 64, "rows")
    steps = schedule()
    for name, row in data["rows"].items():
        prev = earlier["qwen4"][name]
        base = prev["controls"]["default"]
        field = "max_tokens" if name.startswith("C") else "max_completion_tokens"
        require(row["request"] == prev["body"] and row["input"] == base["tokens"]
                and row["field"] == field and row["output"] == base["output"] == 8192
                and row["threshold"] == 6144 and row["alias_removed"] is True, "input")
        n = (int(name[1:]) - 1) % len(steps)
        past = sum(s["turn"] < steps[n]["turn"] for s in steps)
        require(row["older"] == past and row["active"] == n - past, "history")
        full, short = row["default_marked"], row["direct_false"]
        require(full == row["api_false"] and full["tokens"] == base["tokens"] + 11 * n
                and short["tokens"] == base["tokens"] + 11 * (n - past)
                and valid_hash(full["digest"]) and valid_hash(short["digest"])
                and ((full == short) == (past == 0)), "markers")
        if n == past:
            require(short["digest"] == base["sha256"], "clean older history")
    aliases = dict(reasoning_budget_tokens=512, thinking_token_budget=512,
                   thinking_budget=512, thinking_budget_tokens=512,
                   reasoning_budget=6144, max_thinking_tokens=6144,
                   reasoning_tokens=6144, preferred=128, nested=6144)
    for key in ("matrix", "aliases", "streams"):
        require(set(data[key]) == {"C16", "P16"}, "endpoints")
    for name in ("C16", "P16"):
        require(data["aliases"][name] == aliases, "field mapping")
        require(data["matrix"][name] == [
            [level, cap, b, expected(level, cap, b)]
            for level in ("off", "low", "high", "xhigh") for cap, b in budget_cases()
        ], "matrix")
        rows = []
        for level in ("high", "xhigh"):
            rows.extend(stream_row(level, cap, b) for cap, b in STREAM_CASES)
            rows.append(stream_row(level, 8192, 512, True))
        require(data["streams"][name] == rows, "replay")
    return sum(row[-1] for rows in data["streams"].values() for row in rows)


if __name__ == "__main__":
    raw = REPORT.read_bytes()
    require(sha(raw) == RECEIPT, "report seal")
    total = check(json.loads(raw))
    print(f"Verified 64 histories, 288 thresholds, 18 field controls and {total}/44 scripted finals.")
