"""Rebuild matched Windows search fixtures and verify the archived tool results."""
from __future__ import annotations

import hashlib
import itertools
import json
import re
from pathlib import Path

from scripts.prepare_continue_search_comparison import BUNDLE, CONTROL_SHA256, PINS

REPORT = Path(__file__).resolve().parents[1] / "reports/2026-12-18-continue-search-and-read.json"
STATES = ("once", "separated", "dirty", "names", "visible", "github", "claude",
          "missing", "changed", "noignore", "large")
HIDDEN = {"github", "claude"}
EMPTY = "The search returned no results."
WARNING = ("The above search results were truncated because the number of characters exceeded 7500. "
           "If the results are not satisfactory, try refining your search query.")


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf8")).hexdigest()


def require(value: bool, why: str) -> None:
    if not value:
        raise ValueError(why)


def fixture(state: str) -> tuple[str, dict[str, str], str]:
    """Return relative target path, synthetic project, and the intended editor version."""
    require(state in STATES, "fixture")
    path = {"github": ".github/instructions/rule.md", "claude": ".claude/skills/verify/SKILL.md",
            "visible": "docs/instructions/rule.md", "names": "active/rule.md"}.get(state, "logs/आज.txt")
    header = "otherword" if state == "missing" else "orbitrule"
    value = "buffer-725" if state == "changed" else "header-143"
    lines = [f"{header}={value}", "instruction=सीमा 712"]
    if state in {"separated", "dirty", "large"}:
        lines.extend(["padding-xyz"] * (9 if state == "large" else 8))
        lines.append("ORBITRULE=second-819")
    if state == "large":
        for j in range(48):
            lines.extend(["context-" + "a" * 88] * 7 + [f"orbitrule=entry-{j}"])
    source = "\n".join(lines)
    files = {path: source}
    if state != "noignore":
        files.update({".gitignore": "ignored-dir/\n", ".continueignore": "skip-dir/\n"})
    if state == "names":
        files["archive/rule.md"] = "orbitrule=archive-601\ninstruction=obsolete"
    if state in HIDDEN | {"visible"}:
        files["notes/rule.md"] = "no related instructions"
    return path, files, source.replace("header-143", "buffer-725", 1) if state == "dirty" else source


def matching_groups(source: str) -> list[list[str]]:
    """Compute two lines of neighboring text, merging overlapping windows."""
    lines = source.splitlines()
    groups = []
    end = -1
    for index, line in enumerate(lines):
        if "orbitrule" not in line.lower():
            continue
        start, stop = max(0, index - 2), min(len(lines), index + 3)
        if start > end:
            groups.append([])
        groups[-1].extend(lines[max(start, end):stop])
        end = stop
    return groups


def rebuild(state: str, variant: str) -> list[tuple[str, str, list[str]]]:
    """Both orders of distinct filenames are possible with parallel filesystem search."""
    _, files, _ = fixture(state)
    candidates = []
    for filename, body in files.items():
        if filename.startswith(".") and variant != "synthetic_only_hidden":
            continue
        groups = matching_groups(body)
        if not groups:
            continue
        heading = "./" + filename
        if variant == "stock":
            heading = heading.replace("/", "\\")
        candidates.append((heading, groups))
    answers = []
    for order in itertools.permutations(candidates):
        raw, display, headings = [], [], []
        for heading, groups in order:
            if headings:
                raw.append("")
            headings.append(heading)
            raw.append(heading)
            display.append(heading)
            for index, group in enumerate(groups):
                if index:
                    raw.append("--")
                    display.append("--")
                raw.extend(group)
                display.extend("  " + line for line in group)
        rendered = "\n".join(display)
        if not headings or (variant == "stock" and "--" not in raw):
            rendered = EMPTY
        elif len(rendered) > 7500:
            rendered = rendered[:7500] + "\n\n" + WARNING
        answers.append(("\n".join(raw) + ("\n" if raw else ""), rendered, headings))
    return answers


def check_program(state: str, variant: str, entry: dict) -> None:
    matches = [raw for raw, _, heads in rebuild(state, variant)
               if heads == entry["source_headings"] and sha(raw) == entry["stdout_sha256"]]
    require(len(matches) == 1, "ripgrep output")
    text = matches[0]
    require(entry["exit"] == (0 if text else 1)
            and entry["raw_occurrences"] == text.lower().count("orbitrule=")
            and entry["recognized_headings"] == sum(h.startswith("./") for h in entry["source_headings"])
            and entry["groups"] == text.splitlines().count("--")
            and (entry["stderr_bytes"] > 0) == (state == "noignore"), "ripgrep counts")


def verify(data: dict) -> dict:
    require(data["schema"] == 1 and data["scope"] == "local-continue-windows-paired-grep"
            and data["native_attempts"] == data["model_scores"] == 0
            and data["session_count"] == 22 and data["version"] == "2.0.0"
            and data["context_tokens"] == 131072 and data["query"] == "orbitrule"
            and data["excluded_before_launch"] == data["excluded_incomplete"] == 1, "scope")
    require(data["bundle_sha256"] == PINS[BUNDLE] and data["control_sha256"] == CONTROL_SHA256
            and data["rg_sha256"] == PINS["out/node_modules/@vscode/ripgrep/bin/rg.exe"]
            and data["files_checked"] == 398, "version")
    require(set(data["observations"]) == set(STATES), "cases")
    calls, receipts, controllers, builds = set(), set(), set(), set()
    hit = {"stock": 0, "control": 0}
    for state, pair in data["observations"].items():
        target, files, view = fixture(state)
        requested = "\n".join(view.splitlines()[:2])
        expected = {"stock", "control"} | ({"synthetic_only_hidden"} if state in HIDDEN else set())
        require(set(pair["program"]) == expected, "program controls")
        for variant, obs in pair["program"].items():
            check_program(state, variant, obs)
        for version in ("stock", "control"):
            row = pair[version]
            possibilities = [text for _, text, _ in rebuild(state, version) if sha(text) == row["search_sha256"]]
            require(bool(possibilities), "client search")
            text = possibilities[0]
            require(row["target"] == target and row["source_sha256"] == sha(files[target])
                    and row["view_sha256"] == sha(view) and row["unsaved"] is (state == "dirty"),
                    "source revision")
            require(row["read_exact"] is True and row["read_sha256"] == sha(requested)
                    and row["read_bytes"] == len(requested.encode("utf8")), "explicit read")
            require(row["search_bytes"] == len(text.encode("utf8")) and row["search_none"] is (text == EMPTY)
                    and row["search_saved"] is ("header-143" in text)
                    and row["search_edited"] is ("buffer-725" in text)
                    and row["search_archive"] is ("archive-601" in text)
                    and row["search_later_hit"] is ("second-819" in text)
                    and row["warning"] is (WARNING in text)
                    and row["returned_occurrences"] == text.lower().count("orbitrule="), "search classification")
            require(row["source_at_start"] is False and row["clean_close"] is True
                    and row["tool_pair_confirmed"] is True and row["unchanged_history"] is True
                    and len(row["request_sha256"]) == 3, "recording")
            calls.update(row["request_sha256"])
            receipts.add(row["client_receipt_sha256"])
            controllers.add(row["controller_sha256"])
            builds.add(row["editor_exe_sha256"])
            hit[version] += int(text != EMPTY)
    require(len(calls) == 66 and len(receipts) == 22 and len(controllers) == 3 and len(builds) == 1
            and all(re.fullmatch("[a-f0-9]{64}", h) for h in calls | receipts | controllers | builds),
            "session identities")
    return {"known_positive_fixtures": len(STATES) - 1, "search_hits": hit, "exact_direct_reads": 22,
            "sessions": 22, "direct_program_checks": 24, "new_model_requests": 0}


if __name__ == "__main__":
    print(json.dumps(verify(json.loads(REPORT.read_bytes())), indent=2))
