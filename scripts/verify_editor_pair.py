"""Reconcile the matched VS Code runs with source bytes and template evidence."""
from __future__ import annotations

from collections import Counter
import re

from scripts import editor_pair as pair
from scripts import verify_editor_slot_budget as slots
from scripts.continue_linked_rules import ROOT, require, sha

REPORT = ROOT / "reports/2026-12-18-matched-editors.json"
EFFORT = ROOT / "reports/2026-12-18-strata-083-effort.json"
OLDER = ROOT / "reports/2026-12-18-flash-strata-editor.json"
PINS = ROOT / "reports/2026-12-17-strata-233-qwen4-release-pins.json"
CLIENTS = [
    ("continue128", "continue", 131072, 122880),
    ("copilot128", "copilot", 131072, 98304),
    ("continue16", "continue", 16384, 8192),
    ("copilot32", "copilot", 32768, 24576),
    ("omission", "copilot", 16384, 8192),
]
LEVELS = {"default": "high", "off": "off", "low": "low", "medium": "high",
          "high": "high", "xhigh": "xhigh", "max": "xhigh"}


def digest(stage):
    return {k: sha(v) for k, v in pair.files(stage).items()}


def valid_hash(value):
    return bool(re.fullmatch("[a-f0-9]{64}", value))


def checks(stage):
    return dict(sha256=digest(stage)[pair.CODE], signature=True, delays=102,
                rejections=10, attempt3=1800 if stage == 2 else 800)


def verify_sessions(data):
    require(data["schema"] == 1 and data["native"] == data["answers_graded"] == 0, "scope")
    require(data["baseline"] == checks(0), "original code")
    exclusion = data["exclusion"]
    require(exclusion["closed"] and exclusion["events"] > 0 and exclusion["main"] == 1,
            "recorder exclusion")
    totals = Counter()
    for spec, session in zip(CLIENTS, data["sessions"], strict=True):
        key, client, slot, limit = spec
        cont = client == "continue"
        require(tuple(session[k] for k in ("label", "client", "slot", "input_allowance"))
                == spec, "profile")
        require((session["editor"], session["extension"]) ==
                (("1.149.0", "2.0.0") if cont else ("1.151.0", "0.79.0")), "version")
        require(session["closed"] and session["initial"] == digest(0), "lifecycle")
        titles = session["title_requests"]
        require(len(titles) == (2 if cont else 0) and all(
            t["cap"] == 16 and t["tokens"] == 89 and valid_hash(t["body"])
            for t in titles), "utility requests")
        rows = session["requests"]
        require(len(rows) == (3 if key == "omission" else 32), "requests")
        if key == "omission":
            require(session["after"] == digest(0) and "checks" not in session, "negative probe")
        else:
            require(session["before_reset"] == session["after"] == digest(2)
                    and session["after_reset"] == digest(0), "saved and restored trees")
            require(session["checks"] == checks(2), "implementation checks")
        for n, row in enumerate(rows, 1):
            i = (n - 1) % 16
            require(row["n"] == n and valid_hash(row["body"]) and valid_hash(row["token_hash"]),
                    "order or identity")
            require(row["output"] == pair.REPLY and row["tools"] == (2 if cont else 4)
                    and 0 < row["tool_cost"] < row["tokens"] <= limit, "request size")
            if key == "omission":
                require(row["messages"] == 2 and row["initial_files"] == []
                        and row["question_received"] is False and row["filename_mentioned"]
                        and row["displayed"] and not row["skills"] and "tool" not in row,
                        "false success")
                continue
            step = pair.schedule()[i]
            require(row["messages"] == 2 * (i + 1) + int(not cont)
                    and row["skills"] == (0 if cont else 49), "history")
            if not i:
                require(row["initial_files"] == ([pair.MAIN] if cont else pair.RULES), "automatic")
            path = step["received"]
            if path is None:
                require(row["question_received"] and "tool" not in row, "question")
                totals["turns"] += 1
            else:
                require(row["tool"] == pair.call(path, client)[0] and row["received"] == path,
                        "tool sequence")
                if path != pair.EDIT:
                    file = pair.files(step["stage"])[path]
                    require(row["content"] == sha(file if cont else file.rstrip(b"\n")), "file")
                    totals["reads"] += 1
                else:
                    totals["edits"] += 1
            require(row.get("displayed", False) is (step["next"] is None), "display")
            if row.get("displayed"):
                require(row["disk"] == digest(step["stage"]) and valid_hash(row["ui"]), "disk")
                require(row.get("kept", False) is (step["turn"] == 3), "acceptance")
                totals["finals"] += 1
    require(totals == dict(turns=40, reads=80, edits=8, finals=40), "workflow total")
    return totals


def markers(key):
    i = (int(key[1:]) - 1) % 16 + 1
    rules = 3 if key.startswith("P") or i >= 5 else (2 if i == 4 else 1)
    files = sum(i >= j for j in (6, 7, 9, 13))
    history = pair.schedule()[i - 1]["turn"] * 2 + 1
    return rules, files + history, 2 if key.startswith("C") else 4


def classify(model, ref, requests):
    counts = model["counts"]
    if not counts:
        require(ref["status"] == "missing template", "missing")
        return "missing template"
    require(counts.keys() == requests.keys(), "packet coverage")
    failures = set()
    for k, fields in counts.items():
        if fields is None:
            failures.add("rejected")
            continue
        tokens, *seen = fields
        require(type(tokens) is int and tokens > 0, "tokens")
        if model["checkpoint"] == "Qwen/Qwen4-35B-A3B":
            require(tokens == requests[k]["tokens"], "independent Qwen4 count")
        expected = [*markers(k), markers(k)[2]]
        require(all(type(x) is int and 0 <= x <= y for x, y in
                    zip(seen, expected, strict=True)), "bounds")
        if seen != expected:
            failures.add("omitted text")
    if failures:
        return "rejected" if "rejected" in failures else "omitted text"
    return "isolated" if ref["profile"].get("original_vocab_sha256") else "intact"


def table(data, prior):
    require(data["reference"] == sha(slots.ARTIFACT.read_bytes()), "slot provenance")
    require(data["equivalent"] == [r["label"] for r in prior["extra_profiles"]], "controls")
    requests = {h + str(q["n"]): q for h, s in zip("CP", data["sessions"][:2], strict=True)
                for q in s["requests"]}
    lines = ["| Model | Delivery | Slot | Continue peak | Copilot peak | Continue 8K | Copilot 8K | Continue 1K | Copilot 1K |",
             "|---|---|---:|---:|---:|---:|---:|---:|---:|"]
    for model, ref in zip(data["models"], prior["models"], strict=True):
        require(model["checkpoint"] == ref["checkpoint"], "checkpoint")
        state = classify(model, ref, requests)
        link = f"[{ref['checkpoint'].split('/')[-1]}](../{ref['report']})"
        slot = ref["reference"]["slot"]
        row = [link, state, f"{slot:,}" if slot else "—"]
        if state == "intact" and slot:
            peaks = [[model["counts"][h + str(n)][0] for n in range(1, 33)] for h in "CP"]
            row.extend(f"{max(a):,}" for a in peaks)
            for reply in [pair.REPLY, 1024]:
                row.extend(str(slots.fit(a, slot, reply)["pass"]) for a in peaks)
        else:
            row.extend(["—"] * 6)
        lines.append("| " + " | ".join(row) + " |")
    require(len(lines) == 60, "model coverage")
    return "\n".join(lines)


def verify_effort(data, evidence):
    sources = [REPORT, OLDER, PINS]
    require(evidence["pins"] == {p.name: sha(p.read_bytes()) for p in sources}, "runtime inputs")
    previous, pins = slots.read(OLDER), slots.read(PINS)
    require(evidence["control"] == pins["control_package"]["sha256"] and
            evidence["commit"] == pins["source_commit"] and evidence["verified_files"] == 751
            and pins["manufacturer_ed25519_verified"] and pins["modified_byte_control_rejected"],
            "control identity")
    require(evidence["calibration"] == previous["calibration"] and
            evidence["matching"] == {k: len(v) for k, v in previous["rows"].items()}
            and sum(evidence["matching"].values()) == 109, "legacy replay")
    require([job["name"] for job in evidence["jobs"]] == ["flash83", "qwen83"] and
            all(job["closed"] and job["exit"] == 0 for job in evidence["jobs"])
            and evidence["generated"] == 0, "jobs")
    models = {r["checkpoint"]: r for r in data["models"]}
    prior = {r["checkpoint"]: r for r in slots.read(slots.ARTIFACT)["models"]}
    for name, cid in (("flash", "Qwen/Qwen3.8-Flash-Next"), ("qwen", "Qwen/Qwen4-35B-A3B")):
        require(evidence[name + "_template"] == prior[cid]["profile"]["template_sha256"]
                and evidence[name + "_vocabulary"] == prior[cid]["profile"]["vocab_file_sha256"],
                "model metadata")
    keys = {h + str(q["n"]): q for h, s in zip("CP", data["sessions"][:2], strict=True)
            for q in s["requests"]}
    require(keys.keys() == evidence["qwen4"].keys() == evidence["flash"].keys(), "effort cases")
    for k, request in keys.items():
        q, f = evidence["qwen4"][k], evidence["flash"][k]
        require(q["body"] == f["body"] == request["body"], "input")
        rules, files, tools = markers(k)
        require(f["checks"] == dict(rules=rules, files=files, schemas=tools) and
                f["tools_count"] == f["names"] == tools and f["functions_equal"]
                and f["params_equal"] and f["output"] == pair.REPLY, "Flash delivery")
        require(models["Qwen/Qwen3.8-Flash-Next"]["counts"][k][0] - f["tokens"]
                == 9 * tools, "Flash sizes")
        controls = q["controls"]
        require(controls.keys() == LEVELS.keys() | {"ultra"} and
                controls["ultra"] == {"rejected": True}, "unknown effort")
        require(len({controls[m]["sha256"] for m in LEVELS}) == 4, "distinct levels")
        for mode, level in LEVELS.items():
            item = controls[mode]
            require(item["requested"] == mode and item["effective"] == level and
                    item["thinking"] is (level != "off") and item["output"] == pair.REPLY,
                    "effort mapping")
            require(item["tokens"] == request["tokens"] + int(level in ("off", "xhigh"))
                    and all(item[x] == controls[level][x] for x in ("sha256", "render")), "IDs")
    return len(keys) * (len(LEVELS) + 1)


if __name__ == "__main__":
    study = slots.read(REPORT)
    previous = slots.read(slots.ARTIFACT)
    slots.check(previous)
    verify_sessions(study)
    require(table(study, previous) in REPORT.with_suffix(".md").read_text("utf8"), "table")
    print("Verified eight workflows, three omission probes, 58 model rows and",
          verify_effort(study, slots.read(EFFORT)), "effort checks.")
