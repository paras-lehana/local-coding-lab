"""Verify two opposite orders of changes to a previously read index."""
from __future__ import annotations

import json

from scripts import editor_index as study
from scripts.continue_linked_rules import ROOT, require, sha
from scripts.verify_editor_pair import valid_hash

REPORT = ROOT / "reports/2026-12-18-copilot-index-revisions.json"


def check(data):
    require(data["schema"] == 1 and data["model_requests"] == 0, "scope")
    seen = set()
    stale = 0
    for window, name in zip(data["windows"], study.ORDERS, strict=True):
        require(window["key"] == name and window["closed"] and valid_hash(window["trace"]), "scope")
        earlier = None
        for step, history, row in zip(study.ORDERS[name], (0, 1, 2, 3, 0, 1), window["results"],
                                      strict=True):
            require(row["state"] == step and row["prior_tools"] == history
                    and row["displayed"], "history")
            for field in ("request", "followup"):
                require(valid_hash(row[field]) and row[field] not in seen, "new request")
                seen.add(row[field])
            body = study.sources(step).get(study.INDEX)
            if body is not None:
                require(row["on_disk"] == sha(body) and row["returned"] == step, "revision")
                earlier = step
            else:
                require(row["on_disk"] is None and row["returned"] == earlier, "removed revision")
                stale += 1
            current = study.sources(row["returned"])[study.INDEX]
            require(row["content"] == sha(current.removesuffix(b"\n")), "result bytes")
    require(len(seen) == 24 and stale == 4, "coverage")
    return stale


if __name__ == "__main__":
    require(sha(REPORT.read_bytes()) == "d3b017a743cfefbebc5c7e85dbde180168460dff2311df63eed3128661e09f28", "seal")
    print("Verified", check(json.loads(REPORT.read_bytes())), "obsolete reads among twelve lookups.")
