"""Verify the offline editor comparison against the source traces and frozen ledger."""
from __future__ import annotations

import csv
import io
import json
from pathlib import Path
import re

from scripts.continue_linked_rules import ROOT, require, sha
from scripts.editor_slot_budget import fit
from scripts import verify_remote_copilot as remote

ARTIFACT = ROOT / "reports/2026-12-18-editor-slot-budget.json"
LEDGER = ROOT / "reports/2026-12-18-experiment-tables-merge-copy-work-v1"
HISTORY = ROOT / "reports/2026-12-13-archived-long-history-verification.json"
SLOT = "Effective: Context tokens (context_tokens)"
ARMS = ("original", "first_update", "two_tools", "both")
HOSTS = ("A", "B")
ALIASES = {
    "Qwen/Qwen3.5-4B": "Qwen3.5-4B ",
    "ibm-granite/granite-4.0-h-tiny": "Granite4.0-H-Tiny ",
    "LiquidAI/LFM2.5-1.2B-Instruct": "LFM2.5-1.2B-Instruct ",
    "microsoft/Phi-4-mini-instruct": "Phi-4-mini-instruct ",
    "ibm-granite/granite-4.0-h-small": "IBM Granite 4.0 H-Small ",
}
HISTORICAL = {
    "Qwen/Qwen3.6-35B-A3B": "qwen36-q4",
    "google/gemma-4-26B-A4B-it": "gemma4-26b-qat",
    "zai-org/GLM-4.7-Flash": "glm47-udq4",
    "google/gemma-4-31B-it": "gemma4-31b-qat",
    "Qwen/Qwen3-Coder-30B-A3B-Instruct": "qwencoder30-udq4",
    "moonshotai/Kimi-Linear-48B-A3B-Instruct": "kimi-linear-q4",
    "Qwen/Qwen3-Coder-Next": "qwencoder-next-q4",
}


def read(path):
    return json.loads(path.read_bytes())


def ledger():
    """Use completed configurations with effective slots. Reject missing or changed pages."""
    manifest = read(LEDGER / "manifest.json")
    rows = []
    for page in manifest["pages"]:
        csv_file, = [f for f in page["files"] if f["path"].endswith(".csv")]
        require(re.fullmatch(r"page-[0-9]{4}\.csv", csv_file["path"]), "csv path")
        raw = (LEDGER / csv_file["path"]).read_bytes()
        require(len(raw) == csv_file["bytes"] and sha(raw) == csv_file["sha256"], "csv integrity")
        group = list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))
        require([r["Configuration"] for r in group] == page["configuration_ids"], "page order")
        rows.extend({k: r[k] for k in ("Candidate", "Configuration", "Model report", SLOT)}
                    for r in group if r["Recorded outcomes"] == "completed" and r[SLOT].isdigit())
    require(sum(p["rows"] for p in manifest["pages"]) == manifest["rows"] == 2419, "row count")
    return rows


def slot_for(checkpoint, report, rows):
    """A recorded reference for packing, never a claim about maximum supported context."""
    if checkpoint in HISTORICAL:
        records = read(HISTORY)
        history = records["rows"] + records["engine_comparison_rows"]
        ok = [r for r in history if r["model"] == HISTORICAL[checkpoint]
              and r["status"] == "completed" and "--ctx-size" in r["launch_args"]]
        samples = [(int(a[a.index("--ctx-size") + 1]), r["max_completed_prompt_tokens"],
                    r["profile"]) for r in ok if (a := r["launch_args"])]
        slot, occupied, label = max(samples)
        return dict(slot=slot, basis="archived launch", witness=label, occupied=occupied)
    if checkpoint in ("RecursiveSI/flint", "google/gemma-4-12B-it"):
        is_flint = checkpoint == "RecursiveSI/flint"
        source = ("2026-11-10-flint-native72-public-collection.json" if is_flint else
                  "2026-11-10-gemma12-complete-off72.json")
        record = read(ROOT / "reports" / source)
        args = record["effective_profile" if is_flint else "profile"]["args"]
        return dict(slot=int(args[args.index("--ctx-size") + 1]), basis="archived profile",
                    witness=source)
    if checkpoint == "Qwen/Qwen3.8-Flash-Next":
        source = "2026-11-09-flash-q2-static-qualification.json"
        return dict(slot=read(ROOT / "reports" / source)["settings"]["context"],
                    basis="Strata greeting only", witness=source)
    if checkpoint in ("LiquidAI/LFM2.5-24B-A2B", "Qwen/Qwen3.8-27B"):
        marker, size = (("65,536 context", 65536) if checkpoint.startswith("LiquidAI") else
                        ("UD-Q6_K · 16K, 16 layers", 16384))
        require(marker in (ROOT / report).read_text("utf8"), "model report setting")
        return dict(slot=size, basis="recorded profile", witness=marker)
    if checkpoint in ("Qwen/Qwen3-Next-80B-A3B-Instruct", "GrootTeam/Groot-19B-A3B-261023"):
        return dict(slot=None, basis="capacity stop", witness=report)
    def matches(row):
        if checkpoint in ALIASES:
            return row["Candidate"].startswith(ALIASES[checkpoint])
        return row["Model report"] == report
    options = sorted((int(r[SLOT]), r["Configuration"]) for r in rows if matches(r))
    require(options, "Missing effective slot for " + checkpoint)
    size, example = options[-1]
    return dict(slot=size, basis="completed ledger row", witness=example)


def expected_files(n):
    return int(3 <= n <= 11) + int(4 <= n <= 11) + int(6 <= n <= 11 or n >= 18) + int(
        10 <= n <= 11 or n >= 19)


def status(row):
    if "counts" not in row:
        return "missing template"
    if any(r[0] is None for r in row["counts"].values()):
        return "render rejection"
    if any(r[1:] != [3, expected_files(int(k[1:])), 52 if k[0] == "A" else 49, 2]
           for k, r in row["counts"].items()):
        return "incomplete delivery"
    if row["profile"].get("original_vocab_sha256"):
        return "isolated vocabulary"
    return "intact"


def sizes(row, arm, host=None):
    index = ARMS.index(arm)
    return [row["counts"][h + str(n)][0][index]
            for h in HOSTS if host is None or host == h for n in range(1, 23)]


def check(data):
    """Validate the public counts, request links, profile evidence and paired controls."""
    for file, expected in data["pins"].items():
        require(file.startswith("reports/") and ".." not in Path(file).parts, "source path")
        require(sha((ROOT / file).read_bytes()) == expected, "changed input " + file)
    trace = read(remote.REPORT)
    previous = read(ROOT / "reports/2026-12-13-ledger-transport-token-budgets.json")["profiles"]
    require([a["profile"] for a in data["ledger_calibration"]] == [
        "glm47-q4-balanced", "kimi-linear-q4-f16", "qwencoder30-balanced"], "calibration")
    for sample in data["ledger_calibration"]:
        require(sample["tokens"] == previous[sample["profile"]]["original_stream_prompt_tokens"],
                "ledger replay")
    require(data["wire"] == [q["raw_sha256"] for s in trace["sessions"] for q in s["requests"]],
            "wire identity")
    require(data["continue_wire"] == [q["request_sha256"] for q in trace["calibration"]],
            "Continue identity")
    records = data["models"]
    identities = {r["trained_checkpoint_id"]: r for r in read(ROOT / "catalog/model-identities.json")["models"]}
    require(len(records) == len({r["checkpoint"] for r in records}) == 58, "model coverage")
    source_rows = ledger()
    for r in records:
        cid = r["checkpoint"]
        report = identities[cid]["model_report"]
        require(report == r["report"] and r["reference"] == slot_for(cid, report, source_rows),
                "slot provenance")
        require(r["status"] == status(r), "classification")
        if "counts" not in r:
            require(cid == "bharatgenai/Param-1-7B", "missing model")
            prefix, length, fields = r["metadata_check"]
            require(prefix == r["retrieval"][0][1] and length == 3539882 and
                    "tokenizer.ggml.tokens" in fields and "tokenizer.chat_template" not in fields,
                    "missing template evidence")
            continue
        for k in ("template_sha256", "metadata_sha256", "vocab_file_sha256", "tokenizer_fields_sha256"):
            require(re.fullmatch("[0-9a-f]{64}", r["profile"][k]), "identity")
        require(set(r["counts"]) == {h + str(i) for h in HOSTS for i in range(1, 23)}, "turns")
        for session in trace["sessions"]:
            for q in session["requests"]:
                key = session["host"] + str(q["n"])
                nums, rules, files, full, narrow = r["counts"][key]
                if nums is None:
                    require(r["status"] == "render rejection", "unavailable")
                    continue
                require(len(nums) == 4 and all(type(n) is int and n > 0 for n in nums), "tokens")
                require(0 <= rules <= 3 and 0 <= files <= expected_files(q["n"])
                        and 0 <= full <= q["tools"] and 0 <= narrow <= 2, "checks")
                if not q["repeats"]:
                    require(nums[0] == nums[1] and nums[2] == nums[3], "unchanged controls")
                if cid == "Qwen/Qwen4-35B-A3B":
                    require(nums[:2] == [q["input_tokens"], q["hypothetical_tokens"]], "Qwen4")
        require(len(r["continue"]) == 3, "Continue control count")
        if cid == "Qwen/Qwen4-35B-A3B":
            require(r["continue"] == [[q["input_tokens"], 2] for q in trace["calibration"]],
                    "Continue calibration")
    require(len(data["extra_profiles"]) == 3, "extra controls")
    for alternate in data["extra_profiles"]:
        original, = [r for r in records if r["checkpoint"] == alternate["checkpoint"]]
        require(alternate["same_counts"] and alternate["metadata_sha256"] !=
                original["profile"]["metadata_sha256"], "matching counts on distinct headers")
    return True


def coverage(row, arm, output, limit=None):
    slot = row["reference"]["slot"]
    if slot is None or row["status"] != "intact":
        return None
    return fit(sizes(row, arm), slot, output, limit)["pass"]


def table(data):
    """One row per observed checkpoint. Blanks never count as successful fits."""
    lines = [
        "| Checkpoint and model report | Header | Delivery | Slot | Original | First update | Two tools | Both | Original 1K | Both 1K | Continue 1K |",
        "|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in data["models"]:
        slot = row["reference"]["slot"]
        name = row["checkpoint"].split("/")[-1]
        label = f"[{name}](../{row['report']})"
        if "profile" in row:
            header = "`" + row["profile"]["metadata_sha256"][:10] + "`"
        else:
            header = "—"
        samples = row.get("continue", [])
        ready = slot and row["status"] == "intact" and all(
            t and schemas == 2 for t, schemas in samples)
        compact = str(fit([t for t, _ in samples], slot, 1024)["pass"]) if ready else "—"
        values = [coverage(row, a, 16384) for a in ARMS]
        values += [coverage(row, a, 1024) for a in ("original", "both")]
        fields = [label, header, row["status"], f"{slot:,}" if slot else "—"]
        fields.extend(str(x) if x is not None else "—" for x in values)
        lines.append("| " + " | ".join(fields + [compact]) + " |")
    return "\n".join(lines)


if __name__ == "__main__":
    report = read(ARTIFACT)
    check(report)
    require(table(report) in ARTIFACT.with_suffix(".md").read_text("utf8"), "published table")
    print("Verified source traces, 58 model rows, paired controls and reference slots.")
