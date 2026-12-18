"""Check the archived Strata renderer comparison against both captured traces."""
from __future__ import annotations

from collections import Counter
import re

from scripts import verify_copilot_picker as picker
from scripts.continue_linked_rules import ROOT, require, sha
from scripts.verify_editor_slot_budget import read, ARTIFACT

REPORT = ROOT / "reports/2026-12-18-flash-strata-editor.json"
HISTORY = REPORT.with_name("2026-12-13-flash-long-history-close-retry-controls.json")
RELEASE = REPORT.with_name("2026-12-15-flash-loop-frontend-replay.json")
FLASH = "Qwen/Qwen3.8-Flash-Next"


def flash(artifact):
    row, = [r for r in artifact["models"] if r["checkpoint"] == FLASH]
    return row


def verify(data):
    pins = [ARTIFACT, picker.COUNTS, picker.TRACE, picker.remote.REPORT, RELEASE, HISTORY]
    require(data["pins"] == {p.name: sha(p.read_bytes()) for p in pins}, "input identity")
    old = flash(read(ARTIFACT))
    current = flash(read(picker.COUNTS))
    guest = read(RELEASE)
    arch = read(HISTORY)["original"]
    require(data["source_files"] == guest["signed_bundle_member_count"] == 777 and
            data["commit"] == guest["guest"]["commit"] and
            data["signed_control"] == guest["guest"]["control_archive_sha256"], "release")
    require(data["template"] == old["profile"]["template_sha256"] and
            data["vocabulary"] == old["profile"]["vocab_file_sha256"], "metadata")
    require(data["calibration"]["tokens"] == arch["prompt_tokens"] == 51534 and
            data["archive"] == arch["original_request_sha256"], "calibration")
    require(data["answers"] == data["native_attempts"] == 0 and data["rerun_matches"] == 109,
            "scope")
    require([job["job"] for job in data["reference_jobs"]] ==
            ["flash_trial", "flash_all", "flash_schema"] and all(
                job["closed"] is True and job["exit"] == 0 for job in data["reference_jobs"]),
            "job closure")
    groups = data["rows"]
    trace = read(picker.TRACE)
    keys = {}
    for label, report in [("original", read(picker.remote.REPORT)), ("picker", trace)]:
        for session in report["sessions"]:
            for q in session["requests"]:
                key = session["host"] + str(q["n"])
                tokens = (old["counts"][key][0][0] if label == "original"
                          else current["counts"][key][0])
                keys[label, key] = tokens, q["tools"], q["raw_sha256"]
                if label == "picker" and q["repeats"]:
                    keys["first", key] = current["counts"][key][1], q["tools"], None
    for i, pin in enumerate(trace["calibration"]):
        keys["continue", f"C{i + 1}"] = (*old["continue"][i], pin["request_sha256"])
    require({(g, k) for g, rows in groups.items() for k in rows} == keys.keys()
            and len(keys) == 109, "packet coverage")
    diff = Counter()
    for (group, key), (expected, tools, identity) in keys.items():
        row = groups[group][key]
        require(identity is None or row["body"] == identity, "packet")
        require(all(re.fullmatch("[0-9a-f]{64}", row[k]) for k in
                    ["body", "bare_hash", "render", "sha256"]), "hash")
        require(row["gguf"] == expected and row["gguf_bare"] == row["bare"]
                and 0 < row["bare"] < row["tokens"] < expected, "paired counts")
        require(row["functions_equal"] is True and row["params_equal"] is True and
                row["full_equal"] is False, "function definition")
        checks = {"schemas": tools}
        if group != "continue":
            checks.update(rules=3, files=picker.expected_files(int(key[1:])))
        require(row["checks"] == checks and row["names"] == row["tools_count"] == tools,
                "delivered content")
        require(row["thinking"] is True and row["output"] ==
                (1024 if group == "continue" else 16384), "response allocation")
        diff[tools, expected - row["tokens"]] += 1
    require(diff == Counter({(52, 473): 23, (49, 445): 23, (4, 36): 28, (5, 45): 24,
                             (2, 18): 7, (3, 27): 4}), "tool deltas")
    return groups


def coverage(groups):
    lines = ["| Traffic | Formatter | Peak | 32K + 1K | 32K + 16K | 64K + 16K | 64K + 8K | 128K + 16K |",
             "|---|---|---:|---:|---:|---:|---:|---:|"]
    for group in ("original", "picker", "first"):
        for tag, renderer in (("gguf", "llama.cpp"), ("tokens", "Strata")):
            values = [groups[group].get(key, groups["picker"][key])[tag] for key in picker.WORK]
            cells = [group, renderer, f"{max(values):,}"]
            for slot, out in ((32, 1), (32, 16), (64, 16), (64, 8), (128, 16)):
                cells.append(str(picker.fit(values, slot * 1024, out * 1024)["pass"]))
            lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


if __name__ == "__main__":
    records = verify(read(REPORT))
    require(coverage(records) in REPORT.with_suffix(".md").read_text("utf8"), "table")
    print("Verified 109 paired Flash-Next renders, source delivery, schema checks and slot table.")
