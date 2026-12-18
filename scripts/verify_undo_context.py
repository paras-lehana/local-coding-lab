"""Audit post-Undo input costs without loading weights or private chats."""
from __future__ import annotations

import json
from collections import Counter

from scripts import verify_undo_recovery as study
from scripts.continue_linked_rules import ROOT, require, sha
from scripts.verify_editor_pair import valid_hash
from scripts.verify_editor_slot_budget import ARTIFACT

REPORT = ROOT / "reports/2026-12-18-undo-context.json"
SEAL = "e117eaf93a3b7096310cbe8e86fbee1117f3d7d2bb322d4110fb139dba4632e9"
BUDGET = "ef7afc99b3a0b9787b2d35e90171e35203501b54f20ab6e778bb23747100e848"


def sources() -> tuple[dict, dict, dict]:
    """Recover ordered request hashes, required markers and reply budgets."""
    raw = study.REPORT.read_bytes()
    require(sha(raw) == study.SEAL, "study seal")
    evidence = json.loads(raw)
    study.check(evidence)
    wires, checks, caps = {}, {}, {}
    for w in evidence["windows"]:
        client = w["client"]
        lane = client + ("-new" if w["fresh"] else "-same")
        caps[lane] = w["output"]
        for n in (9, 10, 11, 12):
            key = f"{lane}-{n}"
            row = w["reads"][(n - 1) // 2]
            wire = row["question" if n % 2 else "result"]
            wires[key] = wire["sha256"]
            # The request includes the prompt and all attached rule bodies.
            # Only the first fresh question lacks a saved index body.
            needed = 1 + sum(v[0] for v in wire["sources"][:3])
            needed += int(n > 9 or not w["fresh"])
            stale = 0 if w["fresh"] else 2
            checks[key] = [needed, stale, wire["tools"], wire["tools"]]
    return wires, checks, caps


def classify(values: list, checks: list) -> tuple[str, int | None]:
    """Report context only when the four renders preserve source markers."""
    require(len(values) == len(checks) == 4, "four requests")
    for v, expected in zip(values, checks, strict=True):
        if v is None:
            continue
        require(len(v) == 5 and type(v[0]) is int and v[0] > 0
                and all(type(n) is int and 0 <= n <= limit
                        for n, limit in zip(v[1:], expected, strict=True)),
                "invalid render count")
    if None in values:
        return "reject", None
    if any(v[1:] != expected for v, expected in zip(values, checks)):
        return "partial", None
    return "ok", max(v[0] for v in values)


def analyze(doc: dict) -> list[dict]:
    """Bind the captures to fixed profile metadata and historical slots."""
    require(sha(ARTIFACT.read_bytes()) == BUDGET == doc["prior"]
            and doc["source"] == study.SEAL and doc["model_requests"] == 0
            and doc["schema"] == 1 and valid_hash(doc["measure"])
            and valid_hash(doc["collector"]), "scope or sources")
    baseline = json.loads(ARTIFACT.read_bytes())
    wires, checks, caps = sources()
    require(list(doc["wires"].items()) == list(wires.items())
            and doc["helper"] == baseline["helpers"], "input order")
    trials = doc["profiles"]
    labels = {r["profile"]["label"] for r in baseline["models"]
              if "profile" in r}
    extras = {r["label"]: r["checkpoint"] for r in baseline["extra_profiles"]}
    require(set(trials) == labels | set(extras) and len(trials) == 60,
            "profile coverage")
    seals = set()
    by_label = {}
    for label, record in trials.items():
        seal = record["seal"]
        require(valid_hash(seal) and seal not in seals, "duplicate receipt")
        seals.add(seal)
        values = record["counts"]
        require(len(values) == len(wires) == 32, "missing render")
        lanes = {}
        for i, lane in enumerate(caps):
            block = slice(i * 4, i * 4 + 4)
            status, peak = classify(values[block], list(checks.values())[block])
            lanes[lane] = peak if status == "ok" else status
        by_label[label] = lanes
    rows = []
    for model in baseline["models"]:
        label = model.get("profile", {}).get("label")
        row = dict(model=model["checkpoint"], slot=model["reference"]["slot"],
                   label=label, peaks=by_label.get(label, {}),
                   isolated=model["status"] == "isolated vocabulary")
        rows.append(row)
    for label, model in extras.items():
        original, = (r for r in rows if r["model"] == model)
        require(original["peaks"] == by_label[label], "extra profile drift")
    return rows


def table(rows: list[dict]) -> str:
    """Reproduce every peak in the published table, with missing data left open."""
    head = ("| Checkpoint | Slot | Continue | Copilot | SSH A | SSH B |\n"
            "|---|---:|---:|---:|---:|---:|")
    lines = [head]
    for row in rows:
        name = row["model"] + (" *" if row["isolated"] else "")
        cells = [name, str(row["slot"] or "—")]
        for client in ("continue", "copilot", "ssh-a", "ssh-b"):
            lanes = row["peaks"]
            cells.append(" → ".join(str(lanes[client + suffix]) for suffix
                                    in ("-same", "-new")) if lanes else "—")
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def summarize(rows: list[dict]) -> dict:
    """Keep only paired, intact profiles with an actual slot reference."""
    counts = {}
    for client, (_, reply) in study.PROFILES.items():
        tally = Counter()
        for row in rows:
            if not row["slot"] or row["isolated"] or not row["peaks"]:
                continue
            old, new = (row["peaks"][client + k] for k in ("-same", "-new"))
            if not isinstance(old, int) or not isinstance(new, int):
                continue
            tally["paired"] += 1
            tally["retained"] += int(old + reply <= row["slot"])
            tally["fresh"] += int(new + reply <= row["slot"])
        counts[client] = dict(tally)
    return counts


if __name__ == "__main__":
    data = REPORT.read_bytes()
    require(sha(data) == SEAL, "context evidence seal")
    result = analyze(json.loads(data))
    require(table(result) in REPORT.with_suffix(".md").read_text("utf8"),
            "published table")
    print(json.dumps(summarize(result)))
