"""Recompute matched timings from the public Inkling Continue receipts."""
from __future__ import annotations

import argparse
from hashlib import sha256
from pathlib import Path

from scripts.compare_lantern_live import REPORTS, job_id, require
from scripts.grade_indic_v1 import strict_json

BASE = REPORTS / "2026-12-17-inkling32-lantern-unchanged-live-continue.json"
TRIAL = REPORTS / "2026-12-17-inkling32-lantern-checkpoint2-live-continue.json"
LARGER = REPORTS / "2026-12-17-inkling32-lantern-checkpoint2-4k-live-continue.json"


def paired_rows(base: dict, trial: dict) -> list[dict]:
    """Pair only equivalent input prefixes, file calls and measured token counts."""
    require(base["checkpoints"] == 0 and trial["checkpoints"] == 2, "Wrong checkpoint pair")
    require(job_id(base) != job_id(trial) and all(x["events_match"] and x["debugger_closed"]
            for x in (base, trial)), "Missing independent closeout")
    require(trial["baseline_native_command_sha256"] == base["native_command_sha256"]
            and trial["changed_argv"] == ["--ctx-checkpoints"] and trial["same_continue_config"],
            "More than the checkpoint setting changed")
    for key in ("model", "arm", "plan_sha256", "artifact", "native_ctx", "reasoning_budget_tokens",
                "client_reply_cap_tokens", "kv_type", "kv_cpu_mib", "cache_ram_mib", "runtime_sha256",
                "native_resident_limit_gib", "native_commit_limit_bytes"):
        require(base[key] == trial[key], f"Unmatched {key}")
    rows = []
    for i, (left, right) in enumerate(zip(base["requests"], trial["requests"])):
        comparison = trial["baseline_comparison"][i]
        require(comparison["number"] == i + 1 == left["request_number"] == right["request_number"],
                "Turn order changed")
        exact = left["request_sha256"] == right["request_sha256"]
        require(comparison["identical_bytes"] == exact and (i > 0 or exact), "Different opening request")
        if not comparison["same_except_generated_ids"] or not comparison["same_token_count"]:
            break
        row = {"turn": i + 1, "identical": exact}
        for label, report, source in (("before", base, left), ("after", trial, right)):
            wire = report["all_wire_attempts"][i]
            native = report["cache_history"][i]
            timing = report["completed_prefills"][i]
            usage = wire["usage"]
            cached = usage["prompt_tokens_details"]["cached_tokens"]
            require(wire["request_sha256"] == native["request_sha256"] == source["request_sha256"]
                    and wire["response_sha256"] == source["response_sha256"], "Unbound wire measurements")
            require(usage["prompt_tokens"] == native["prompt_tokens"] == timing["tokens"] + cached
                    and native["cache_requested"] and native["first_cached_tokens"] == cached,
                    "Server and client token counts disagree")
            if cached:
                require(native["restored_token_positions"] == [cached] and not native["forced_full_prefill"],
                        "Cached tokens lack a matching restore")
            require(0 < timing["seconds"] <= wire["seconds"], "Invalid prefill timing")
            row[label] = {"cached": cached, "reevaluated": timing["tokens"], "prefill": timing["seconds"],
                          "wall": wire["seconds"], "calls": wire["tools"]}
        if row["before"]["calls"] != row["after"]["calls"]:
            break
        require(sum(row["before"][k] for k in ("cached", "reevaluated")) ==
                sum(row["after"][k] for k in ("cached", "reevaluated")), "Unequal prompt token counts")
        rows.append(row)
    require(len(rows) > 1, "No matched follow-up")
    return rows


def context_pair(small: dict, large: dict) -> str:
    """Check the five equivalent tool requests and the divergence at the source return."""
    require(job_id(small) != job_id(large) and all(x["events_match"] and x["debugger_closed"]
            for x in (small, large)), "Missing independent closeout")
    require(large["baseline_native_command_sha256"] == small["native_command_sha256"]
            and large["changed_argv"] == ["--ctx-size"] and large["changed_client_config"] == ["contextLength"]
            and [small["native_ctx"], large["native_ctx"]] == [3072, 4096], "Wrong context pair")
    for key in ("artifact", "runtime_sha256", "arm", "plan_sha256", "checkpoints", "reasoning",
                "reasoning_budget_tokens", "client_reply_cap_tokens", "kv_type", "cache_ram_mib",
                "native_resident_limit_gib", "native_commit_limit_bytes"):
        require(small[key] == large[key], f"Unmatched {key}")
    prefix = large["baseline_comparison"]
    require(len(prefix) == 6 and prefix[0]["identical_bytes"]
            and all(t["same_except_generated_ids"] and t["same_token_count"] for t in prefix[:5])
            and not prefix[5]["same_except_generated_ids"], "Unexpected divergence point")
    paths = ("AGENTS.md", ".github/copilot-instructions.md", ".claude/CLAUDE.md",
             "docs/rules/current.md", "src/retry.py")
    lines = ["| Slot | CPU KV | Original question on turn 6 | Restored / input | Budget restarts | Final by 1,200 s |",
             "|---:|---:|---|---:|---:|---|"]
    for item in (small, large):
        returns = item["exact_tool_returns_by_request"]
        require(set(returns) == set(paths) and all(returns[path]["first_request"] == i and
                returns[path]["file_sha256"] == small["exact_tool_returns_by_request"][path]["file_sha256"]
                for i, path in enumerate(paths, 2)), "Different file returns")
        turn = item["cache_history"][5]
        wire = item["all_wire_attempts"][5]
        present, cached = turn["original_user_present"], turn["first_cached_tokens"]
        require(turn["request_sha256"] == wire["request_sha256"] and wire["original"] == present
                and turn["number"] == wire["n"] == 6, "Unbound user turn")
        require(turn["restored_token_positions"] == ([cached] if cached else [])
                and bool(cached) != turn["forced_full_prefill"] and 0 <= cached <= turn["prompt_tokens"],
                "Conflicting checkpoint evidence")
        answer = "Yes" if item["completed_under_wire_deadline"] else "No"
        lines.append(f"| {item['native_ctx']:,} | {sum(item['kv_cpu_mib']):g} MiB | {'Yes' if present else 'No'} | "
                     f"{cached:,} / {turn['prompt_tokens']:,} | {turn['budget_reactivations']} | {answer} |")
    return "\n".join(lines)


def context_markdown() -> str:
    raw = TRIAL.read_bytes()
    large = strict_json(LARGER.read_text(encoding="utf-8"))
    require(sha256(raw).hexdigest() == large["baseline_sha256"], "3K receipt changed")
    return context_pair(strict_json(raw.decode("utf-8")), large)


def load() -> list[dict]:
    raw = BASE.read_bytes()
    trial = strict_json(TRIAL.read_text(encoding="utf-8"))
    require(sha256(raw).hexdigest() == trial["baseline_sha256"], "Baseline digest changed")
    return paired_rows(strict_json(raw.decode("utf-8")), trial)


def markdown(rows: list[dict]) -> str:
    header = ["| Turn | Input | Restored | Reprocessed | Prompt s, off → on | Turn s, off → on |",
              "|---:|---:|---:|---:|---:|---:|"]
    for row in rows:
        a, b = row["before"], row["after"]
        header.append(f"| {row['turn']} | {a['cached'] + a['reevaluated']:,} | {b['cached']:,} | "
                      f"{b['reevaluated']:,} | {a['prefill']:.2f} → {b['prefill']:.2f} | "
                      f"{a['wall']:.2f} → {b['wall']:.2f} |")
    old, new = (sum(row[key]["wall"] for row in rows[1:]) for key in ("before", "after"))
    whole = [sum(row[key]["wall"] for row in rows) for key in ("before", "after")]
    header += ["", f"The {len(rows)-1} matched follow-ups took **{old:.2f} s → {new:.2f} s** "
               f"({old/new:.2f}× faster). Including the cold opening, the same {len(rows)} calls took "
               f"**{whole[0]:.2f} s → {whole[1]:.2f} s** ({whole[0]/whole[1]:.2f}× faster)."]
    return "\n".join(header)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", type=Path)
    options = parser.parse_args()
    tables = [markdown(load()), context_markdown()]
    if options.check:
        content = options.check.read_text(encoding="utf-8")
        require(all(content.count(table) == 1 for table in tables), "Table out of date")
    else:
        print("\n\n".join(tables))
