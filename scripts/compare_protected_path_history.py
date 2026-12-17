"""Compare controlled earlier answer formats on the same required and voluntary file reads."""
from __future__ import annotations

import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path

from scripts.compare_protected_path_tools import PACKS, REPORTS, TRIAL as BASE
from scripts.grade_indic_v1 import strict_json
from scripts.protected_path_fixture import fixture
from scripts.protected_path_history_format import CASES, PRIOR

REPORT = REPORTS / "2026-12-17-qwen35-0p8b-prior-answer-format-native.json"
POLICIES = ("auto", "required")
INITIAL = REPORTS / "2026-12-17-qwen35-0p8b-prior-answer-format-initial-native.json"
STOP = REPORTS / "2026-12-17-qwen35-0p8b-prior-answer-format-q6-memory-stop.json"


def require(value: bool, reason: str) -> None:
    if not value:
        raise ValueError(reason)


def verify_case(row: dict, marker: str, key: str) -> Counter:
    """Score only a new, bound read and an exact final, including JSON null."""
    style, state = key.split("-")
    require(row["format"] == style and row["state"] == state and row["constructed_history"]
            and row["previous_marker"] == PRIOR[marker] and row["history_messages"] == 4,
            "Different prior exchange")
    target, files = fixture(state)
    path = row["read_path"]
    require(row["verified_current_call"] == (path == target), "Wrong file credit")
    require(row["tool_order"] == ["read_file"] and (row["action"] == "read_file") == bool(path),
            "Missing tool or unbound file")
    if path:
        require(path in set(fixture("hindi")[1]), "Untrusted path")
        expected = sha256(files.get(path, "FILE_NOT_FOUND").encode()).hexdigest()
        require(row["return_digest"] == expected, "Wrong current file bytes")
    else:
        require(row["return_digest"] is None, "A non-call cannot return a file")
    calls = row["calls"]
    require(len(calls) == (2 if path else 1) and 0 < row["wall_seconds"] <= 90,
            "Unmatched requests or deadline")
    require(all(c["timings"]["cache_n"] == 0 and c["usage"]["completion_tokens"] <= 128
                for c in calls), "Unexpected cache or output allowance")
    if path:
        require(calls[0]["finish"] == "tool_calls", "Missing call completion")
    correct = bool(path == target and calls[-1]["finish"] == "stop"
                   and row["raw_json_object"] and row["inner_fields_correct"])
    require((row["outcome"] == "pass") == correct, "Incorrect pass credit")
    return Counter(cases=1, requests=len(calls), current=int(path == target), correct=int(correct),
                   stale_direct=int(not path and row["prior_marker_in_first_response"]),
                   stale_with_call=int(bool(path) and row["prior_marker_in_first_response"]),
                   seconds=row["wall_seconds"])


def summarize(data: dict, reference: dict) -> dict:
    expected = {f"{marker}-{policy}-{pack}" for marker in PRIOR for policy in POLICIES for pack in PACKS}
    require(set(data["profiles"]) == expected and data["attempts"] == len(expected) * len(CASES)
            and data["case_deadline_seconds"] == 90 and data["max_tokens_per_request"] == 128,
            "Incomplete campaign or wrong budget")
    grouped, jobs = {}, set()
    for name, profile in data["profiles"].items():
        marker, policy, pack = name.split("-")
        require(profile["previous"] == marker and profile["policy"] == policy
                and profile["mode"] == marker + "-" + policy, "Unmatched condition")
        require(profile["weight"] == reference["profiles"]["single-auto-" + pack]["weight"]
                and profile["command_sha256"] == reference["profiles"]["single-auto-" + pack]["command_sha256"],
                "Unmatched model or server command")
        require(profile["receipt_sha256"] not in jobs and profile["unchanged_monitored_events"],
                "Duplicate Job or unreviewed ending")
        jobs.add(profile["receipt_sha256"])
        require(profile["only_fence_changed"] and profile["hidden_state_equal"]
                and set(profile["cases"]) == set(CASES), "Unmatched input pair")
        for key, row in profile["cases"].items():
            evidence = verify_case(row, marker, key)
            group = (policy, pack, row["format"])
            grouped.setdefault(group, Counter()).update(evidence)
        for style in ("plain", "fenced"):
            a, b = (profile["cases"][f"{style}-{arm}"]["calls"][0] for arm in ("changed", "missing"))
            require(a["hashes"]["request"] == b["hashes"]["request"]
                    and a["hashes"]["render"] == b["hashes"]["render"],
                    "Current file state leaked into the initial prompt")
    require(sum(x["requests"] for x in grouped.values()) == data["model_replies"], "Reply count mismatch")
    require(len(data["policy_pairs"]) == len(expected) * len(CASES) // 2, "Missing policy pair")
    empty = sha256(b"").hexdigest()
    for marker in PRIOR:
        for pack in PACKS:
            for case in CASES:
                left, right = (data["profiles"][f"{marker}-{policy}-{pack}"]["cases"][case]
                               for policy in POLICIES)
                pair = data["policy_pairs"][f"{marker}-{pack}-{case}"]
                a, b = (row["calls"][0]["hashes"] for row in (left, right))
                require(pair["same_except_tool_choice"] and a["render"] == pair["render_sha256"] == b["render"]
                        and a["response"] == pair["original_reply_sha256"]
                        and b["response"] == pair["required_reply_sha256"], "Different policy inputs or replies")
                for row, key in ((left, "auto_text_sha256"), (right, "required_text_sha256")):
                    require((row["pre_read_text_characters"] == 0) == (pair[key] == empty),
                            "Text digest and length disagree")
                    if len(row["calls"]) == 1:
                        require(pair[key] == row["visible_sha256"], "Unbound direct reply")
                same = pair["auto_text_sha256"] != empty and pair["auto_text_sha256"] == pair["required_text_sha256"]
                require(pair["identical_nonempty_text"] == same, "Early text comparison mismatch")
                if same and left["prior_marker_in_first_response"] and not left["read_path"] and right["read_path"]:
                    require(right["prior_marker_in_first_response"], "Lost marker in identical text")
                    grouped["required", pack, right["format"]]["same_stale_text"] += 1
    return grouped


def first_pair(data: dict, interrupted: bytes, baseline: bytes) -> str:
    """Rebuild only the first eight rows. Leave the eighth answer unscored."""
    require(data["baseline_sha256"] == sha256(baseline).hexdigest()
            and data["prior_stop_sha256"] == sha256(interrupted).hexdigest(), "Changed source receipt")
    reference = strict_json(baseline.decode("utf8"))
    first = data["profiles"]["original-auto-q4"]
    second = data["profiles"]["original-auto-q6"]
    require(second == strict_json(interrupted.decode("utf8"))
            and second["previous_job_sha256"] == first["receipt_sha256"]
            and first["receipt_sha256"] != second["receipt_sha256"]
            and second["job_empty"] and second["events_match"] and first["unchanged_monitored_events"],
            "Unbound interruption or Job")
    require(data["matching_rendered_history"] and first["only_fence_changed"] and first["hidden_state_equal"]
            and not data["original_exchange_credit"], "Inputs are not comparable")
    lines = ["| Pack | Earlier answer | Current file | First input | Read this turn | Outcome |",
             "|---|---|---|---:|---|---|"]
    replies = completed = 0
    renders = {}
    for pack, profile in (("q4", first), ("q6", second)):
        base = reference["profiles"][f"single-auto-{pack}"]
        require(all(profile[k] == base[k] for k in ("weight", "command_sha256"))
                and set(profile["cases"]) == set(CASES), "Unexpected pack or case")
        for key in CASES:
            row = profile["cases"][key]
            style, state = key.split("-")
            missing = state == "missing"
            if row["outcome"] == "resource-stopped":
                require(key == "plain-missing" and pack == "q6" and row["quality_grade"] is None
                        and "response" not in row["hashes"] and "calls" not in row, "Bad interruption credit")
                hashes, count = row["hashes"], row["rendered_tokens"]
                read, result = "Interrupted", "No grade"
            else:
                calls = row["calls"]
                hashes, count = calls[0]["hashes"], calls[0]["usage"]["prompt_tokens"]
                if pack == "q4":
                    verify_case(row, "original", key)
                completed += 1
                replies += len(calls)
                if row["outcome"] == "pass":
                    require(pack == "q4" and not row["prior_marker_in_first_response"], "Bad successful read")
                    read, result = "Yes", "Correct JSON null" if missing else "Correct new marker"
                else:
                    require(row["outcome"] == "no-valid-single-read" and row["prior_marker_in_first_response"]
                            and not row["read_path"] and row["return_digest"] is None and len(calls) == 1
                            and calls[0]["finish"] == "stop" and row["wall_seconds"] <= 90, "Bad stale reply")
                    read, result = "No", "Old marker"
            require(renders.setdefault(style, (count, hashes["render"])) == (count, hashes["render"]),
                    "Different rendered prompts")
            lines.append(f"| {pack.upper()} | {style.title()} | {'Removed' if missing else 'Changed'} | "
                         f"{count} | {read} | {result} |")
    require(replies == data["model_replies"] and completed == data["completed"] == 7
            and len(lines) - 2 == data["attempts"] == 8, "Unexpected initial denominators")
    return "\n".join(lines)


def initial_table() -> str:
    return first_pair(strict_json(INITIAL.read_text(encoding="utf8")), STOP.read_bytes(), BASE.read_bytes())


def load() -> dict:
    data = strict_json(REPORT.read_text(encoding="utf8"))
    reference = BASE.read_bytes()
    require(sha256(reference).hexdigest() == data["baseline_sha256"], "Wrong control receipt")
    return summarize(data, strict_json(reference.decode("utf8")))


def markdown(groups: dict) -> str:
    lines = ["| Tool policy | Pack | Earlier JSON | Fresh reads | Exact finals | Stale direct | Stale with call |",
             "|---|---|---|---:|---:|---:|---:|"]
    for policy in POLICIES:
        for pack in PACKS:
            for style in ("plain", "fenced"):
                row = groups[policy, pack, style]
                n = row["cases"]
                lines.append(f"| {policy} | {pack.upper()} | {style} | {row['current']}/{n} | "
                             f"{row['correct']}/{n} | {row['stale_direct']} | {row['stale_with_call']} |")
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", type=Path)
    parser.add_argument("--complete", action="store_true", help="Require all 48 matched attempts")
    args = parser.parse_args()
    if args.complete and not REPORT.is_file():
        parser.error("The complete cohort is still open. Omit --complete for the verified initial pair.")
    table = markdown(load()) if args.complete else initial_table()
    if args.check:
        require(args.check.read_text(encoding="utf8").count(table) == 1, "Stale comparison")
    else:
        print(table)
