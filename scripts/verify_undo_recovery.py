"""Reconstruct the six-turn revision history for each editor profile."""
from __future__ import annotations

import json

from scripts import editor_buffer as buf
from scripts import editor_index as index
from scripts import verify_remote_drafts as remote
from scripts.continue_linked_rules import INDEX, ROOT, require, sha
from scripts.verify_editor_pair import valid_hash

REPORT = ROOT / "reports/2026-12-18-undo-recovery.json"
SEAL = "a8ce96e98ee0445a73c08c9a7f8c24b9ccc235943a221122ad03ce5707972d65"
STEPS = (*buf.STAGES, buf.Stage("followup", "overwrite", "overwrite"))
QUESTIONS = (index.QUESTION,) * 4 + (
    index.QUESTION + " Discard the earlier draft. Verify the saved"
    " revision LANTERN_OVERWRITE from a new read before answering.",
    "Read docs/rules/index.md from the workspace once more. State whether"
    " it points to a current policy. Do not edit any file.",
)
PROFILES = {
    "copilot": (32768, 8192),
    "continue": (16384, 8192),
    "ssh-a": (131072, 16384),
    "ssh-b": (131072, 16384),
}
# Each pair counts complete body occurrences and messages naming the path.
# AGENTS, Copilot, Claude, Python source, current policy, release decoy.
COPILOT = [[1, 1], [1, 1], [1, 1], [0, 1], [0, 1], [0, 0]]
CONTINUE = [[1, 0], [0, 1], [0, 1], [0, 1], [0, 0], [0, 0]]


def verify_profile(window: dict) -> None:
    """Bind the intervention to the correct client, disk and history."""
    client = window["client"]
    if client == "ssh-b" and not window["fresh"]:
        require(window["closure"] == "independent"
                and window["postflight"] == "below-ram-floor"
                and 0 < window["later_free_mib"] < 5120, "supplemental")
    else:
        require(window["closure"] == "normal"
                and window["postflight"] == "passed", "postflight")
    expected = (remote.local.CONTINUE if client == "continue"
                else remote.local.BUILD)
    require((window["context"], window["output"]) == PROFILES[client]
            and window["extension"] == expected, "client profile")
    if client.startswith("ssh-"):
        require(window["remote_removed"] is True
                and window["ssh_extension"] == remote.REMOTE_SSH,
                "remote cleanup")
    regions = window["regions"]
    require(len(regions) == 3 and min(regions[:2]) > 0
            and regions[-1] == 0, "draft selections")
    require(window["had_marker"] is True and valid_hash(window["reset"])
            and window["after_requests"] == 8
            and window["kept_marker"] is (not window["fresh"]),
            "session change")


def verify_reads(window: dict, seen: set[str]) -> tuple[int, int]:
    """Replay selections, the revision hint and all read results in order."""
    con = window["client"] == "continue"
    times = [v["dispatch_ms"] for v in window["reads"]]
    require(all(type(n) is int and n > 0 for n in times)
            and times[0] > max(times[1:]), "first request timing")
    count = stale = 0
    history = []
    for turn, (stage, row) in enumerate(zip(
            STEPS, window["reads"], strict=True)):
        if turn == 4 and window["fresh"]:
            history.clear()
            count = 0
        text = stage.visible()
        if not con:
            text = text.removesuffix("\n")
        require(row["stage"] == stage.name and row["dirty"] is stage.dirty
                and row["disk"] == sha(stage.files()[INDEX]), "disk")
        require(row["revision"] == stage.editor
                and row["tool"] == sha(text.encode()), "wrong read")
        require(row["prompt"] == sha(QUESTIONS[turn].encode())
                and valid_hash(row["display"])
                and len(row["samples"]) == 3
                and all(map(valid_hash, row["samples"])), "editor evidence")
        if stage.dirty and not con:
            history.append(["user", stage.editor])
        if turn == 4:
            history.append(["hint", "overwrite"])
        for field in ("question", "result"):
            wire = row[field]
            if field == "result":
                history.append(["tool", stage.editor])
            require(wire["tags"] == history, "revision history")
            expected = [pair[:] for pair in (CONTINUE if con else COPILOT)]
            if window["client"].startswith("ssh-"):
                expected[0][1] = 2
            require(wire["sources"] == expected,
                    "instruction bodies and paths")
            require(valid_hash(wire["sha256"]) and wire["sha256"] not in seen
                    and wire["size"] > 0, "request reuse or size")
            require(wire["tools"] == window["reads"][0]["question"]["tools"]
                    and wire["tools"] > 0, "tool catalog")
            seen.add(wire["sha256"])
            require(wire["messages"] == count * 2 + (2 if con else 3),
                    "message count")
            count += 1
            if turn >= 4:
                stale += sum(key == "recreate" for _, key in history)
    return len(window["reads"]), stale


def check(doc: dict) -> tuple[int, int, int]:
    """Check matched trials and keep excluded controls out of the totals."""
    prior = remote.REPORT.read_bytes()
    require(sha(prior) == remote.SEAL, "baseline seal")
    baseline = json.loads(prior)
    remote.check(baseline)
    require(doc["schema"] == 1 and doc["model_requests"] == 0
            and all(valid_hash(doc[k]) for k in ("design", "collector"))
            and all(doc[k] == baseline[k]
                    for k in ("fixture", "ui", "selection_ui")), "provenance")
    seen = set()
    for window in doc["windows"] + doc["exclusions"]:
        require(window["closed"] is True and window["trace"] not in seen
                and all(valid_hash(window[k]) for k in
                        ("entry", "trace", "exit", "driver")),
                "closure or duplicated trace")
        seen.add(window["trace"])
    require([(w["client"], w["fresh"], w["accepted"], w["reason"])
             for w in doc["exclusions"]] ==
            [("copilot", True, 8, "whole-window-marker"),
             ("ssh-b", True, 2, "no-confirmed-display"),
             ("ssh-b", False, 8, "desktop-unavailable"),
             ("ssh-b", False, 0, "no-request-resource-stop")], "exclusion")
    pilot, delayed, stopped, low = doc["exclusions"]
    require(low["remote_removed"] is True and low["later_check"] is True,
            "resource stop")
    require(stopped["remote_removed"] is True and valid_hash(stopped["witness"]),
            "partial undo")
    require(valid_hash(pilot["reset"]) and valid_hash(delayed["witness"])
            and delayed["remote_removed"] is True
            and delayed["elapsed_ms"] >= 32000, "early display stop")
    expected = {(client, new) for client in PROFILES for new in (False, True)}
    actual = [(w["client"], w["fresh"]) for w in doc["windows"]]
    require(set(actual) == expected and len(actual) == len(expected), "pairs")
    seen.clear()
    reads = 0
    discarded = [0, 0]
    for window in doc["windows"]:
        verify_profile(window)
        n, old = verify_reads(window, seen)
        reads += n
        discarded[window["fresh"]] += old
    return reads, *discarded


if __name__ == "__main__":
    raw = REPORT.read_bytes()
    require(sha(raw) == SEAL, "recovery seal")
    total, same, fresh = check(json.loads(raw))
    print(f"{total} reads, {total * 2} requests. Discarded bodies in the"
          f" last four requests per profile: {same} retained, {fresh} fresh.")
