"""Verify Copilot index revisions across process, profile and time controls."""
from __future__ import annotations

import json

from scripts import editor_index as index
from scripts.continue_linked_rules import ROOT, require, sha
from scripts.verify_editor_pair import valid_hash

REPORT = ROOT / "reports/2026-12-18-copilot-workspace-restart.json"
SEAL = "59e1403367ede9ec9d8e363aba383db0db97d336b15324a206aa6137b6286829"
BUILD = "db32932e3c8215f7c7e1f07cd96e96a8cd27f1f64f1b9fa77b056798bee5b5e2"
# Each triplet gives the disk transition, returned body and prior tool count.
FIRST = (("original", "original", 0), ("delete", "original", 1),
         ("new-chat", "original", 0))
SAME = (("new-chat", "missing", 0), ("restore", "restore", 1),
        ("delete", "restore", 2), ("new-chat", "restore", 0))
FRESH = SAME[:2]
WAIT = FIRST + (("new-chat", "original", 0), ("restore", "restore", 1),
                ("delete", "restore", 2), ("new-chat", "restore", 0),
                ("new-chat", "missing", 0))


def window(data: dict, key: str, expected: tuple) -> list[str]:
    """Bind successful results to the known bytes and the disk state."""
    require(data["key"] == key and data["closed"] and
            all(valid_hash(data[k]) for k in ("trace", "end", "profile_evidence"))
            and data["version"]["extensions/copilot/dist/extension.js"]
            == BUILD, "profile provenance")
    missing = []
    for row, (state, actual, prior) in zip(data["results"], expected, strict=True):
        require(row["state"] == state and row["returned"] == actual and
                row["prior_tools"] == prior and row["displayed"], "transition")
        body = index.sources(state).get(index.INDEX)
        require(row["on_disk"] == (sha(body) if body else None), "disk state")
        require(all(valid_hash(row[k]) for k in
                    ("request", "followup", "content")) and
                row["request"] != row["followup"], "request pair")
        if actual == "missing":
            require(body is None, "unexpected read failure")
            missing.append(row["content"])
        else:
            text = index.sources(actual)[index.INDEX]
            require(row["content"] == sha(text.removesuffix(b"\n")),
                    "unexpected tool bytes")
    return missing


def check(data: dict) -> int:
    """Separate an actual new process from a new chat in one process."""
    series = data["series"]
    require(data["schema"] == 1 and data["model_requests"] == 0 and
            series["distinct_processes"] and series["disks_match"] and
            series["closures_before_reopen"], "restart evidence")
    require(series["same_user_messages"] and series["same_tool_schema"]
            and series["same_provider"] and not series["identical_system_message"],
            "paired request scope")
    waits, gaps = data["wait_seconds"], series["elapsed_seconds"]
    require(len(gaps) == len(waits) == 2 and min(gaps) > 0 and
            min(waits) > max(gaps) and min(waits) >= 60, "time control")
    windows = [*series["windows"], data["delayed"]]
    ids = [w["profile_evidence"] for w in windows]
    require(len(set(ids)) == 3 and ids[0] == ids[1] and
            len({w["end"] for w in windows}) == 4 and
            len({w["trace"] for w in windows}) == 4, "identity or closure")
    missing = []
    for w, key, steps in zip(windows, ("first", "same", "fresh", "delay"),
                             (FIRST, SAME, FRESH, WAIT), strict=True):
        require(w["version"] == windows[0]["version"], "build changed")
        missing.extend(window(w, key, steps))
    require(len(missing) == 3 and missing[0] == missing[1] != missing[2],
            "missing-path diagnostic changed")
    return sum(len(w["results"]) for w in windows)


if __name__ == "__main__":
    require(sha(REPORT.read_bytes()) == SEAL, "study seal")
    n = check(json.loads(REPORT.read_bytes()))
    print(f"Verified {n} Copilot reads across four isolated processes.")
