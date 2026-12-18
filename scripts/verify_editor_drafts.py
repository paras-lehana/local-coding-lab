"""Validate the public editor and disk comparison without opening a window."""
from __future__ import annotations

import json

from scripts import editor_buffer as buf
from scripts.continue_linked_rules import INDEX, ROOT, require, sha
from scripts.verify_editor_pair import valid_hash
from scripts.verify_editor_restart import BUILD

REPORT = ROOT / "reports/2026-12-18-editor-drafts.json"
SEAL = "93cce894bfdc1e7a4f752e54bd9aabecc48c221c8be9c01742eb84f6f3745ef3"
CONTINUE = "bf0cfcb86d297237a4afb6440f98ef0aac062ac7cba25c8cd39f9cd4d95d2be0"
BUNDLE = "f3e18267ceb2aef369c6aeb33b2add09c5a89fc6cb1ec3b64488df85cc4ac8a7"


def two_tabs(w: dict, disabled: bool) -> str:
    """Compare both files at dispatch before any manual cleanup save."""
    old = sha(buf.STAGES[0].files()[INDEX])
    current = sha(buf.STAGES[2].files()[INDEX])
    before = sha(b"Unrelated scratch file.\n")
    after = sha(b"Unrelated scratch file DRAFT_FUCHSIA_904.\n")
    require(w["save_before_send"] == ("false" if disabled else "default")
            and w["dirty_before"] == 2 and w["dirty_after"] == (2 if disabled else 0)
            and w["idle_ms"] >= 4800 and w["arrival_ms"] > 0, "save setting or timing")
    require(w["disk_before"] == old and w["unrelated_before"] == before
            and w["file_at_request"] == (old if disabled else current)
            and w["unrelated_at_request"] == (before if disabled else after),
            "file changed at wrong boundary")
    return w["file_at_request"]


def check(doc: dict) -> int:
    """Check clean and dirty reads, the two settings and separate exclusions."""
    require(doc["schema"] == 1 and doc["model_requests"] == 0 and
            doc["workbench"] == BUNDLE and valid_hash(doc["collector"])
            and valid_hash(doc["ui"]) and valid_hash(doc["selection_ui"]), "study provenance")
    traces = set()
    receipts = set()
    for w in doc["windows"] + doc["pilot_exclusions"]:
        require(w["closed"] is True and all(valid_hash(w[k]) for k in
                ("exit", "trace", "start")), "process closure")
        # A successful Continue closure contains only identical boolean flags.
        traces.add(w["trace"])
    require(len(traces) == 9 and
            [(w["payloads"], w["reason"]) for w in doc["pilot_exclusions"]]
            == [(3, "save changed disk"), (8, "incomplete undo"), (8, "incomplete undo")],
            "excluded pilots")
    keys = ("default", "disabled", "copilot", "continue", "copilot-selected", "continue-selected")
    for key, w in zip(keys, doc["windows"], strict=True):
        con = key.startswith("continue")
        expected = ("1.149.0", "2.0.0", CONTINUE) if con else ("1.151.0", "0.79.0", BUILD)
        require(w["key"] == key and valid_hash(w["driver"]) and
                (w["editor"], w["plugin"], w["plugin_pin"]) == expected, "client version")
        paired = key in ("default", "disabled")
        disk = two_tabs(w, key == "disabled") if paired else None
        if key.endswith("-selected"):
            bands = w["selection_regions"]
            require(len(bands) == 3 and min(bands[:2]) > 0 and bands[2] == 0,
                    "selection control")
        history = []
        attached = 0
        stages = (buf.STAGES[1],) if paired else buf.STAGES
        for step, row in zip(stages, w["reads"], strict=True):
            require(row["prior"] == history and step.name == row["stage"] and
                    row["explicit_read"] is True and row["unrelated_marker"] is False,
                    "history or implicit context")
            expected_attachment = ((key == "copilot" and step.name == "restore-undone")
                                   or (key == "copilot-selected" and step.dirty))
            require(row["implicit_revision"] is expected_attachment and
                    row["prior_user_revisions"] == attached, "selection attachment")
            attached += int(expected_attachment)
            require(row["file_at_result"] == (disk or sha(step.files()[INDEX])), "disk state")
            visible = step.visible().encode()
            if not paired:
                require(row["draft"] is step.dirty and row["visible"] == sha(visible)
                        and len(row["samples"]) == 3
                        and all(map(valid_hash, row["samples"])), "editor state")
            require(row["revision"] == step.editor and row["tool_text"] ==
                    sha(visible if con else visible.removesuffix(b"\n")), "returned bytes")
            require(all(valid_hash(row[k]) for k in ("question", "followup", "display")),
                    "message pins")
            receipts.update((row["question"], row["followup"]))
            history.append(row["revision"])
    require(len(receipts) == 44, "request identity")
    return len(receipts) // 2


if __name__ == "__main__":
    payload = REPORT.read_bytes()
    require(sha(payload) == SEAL, "study seal")
    print(f"Verified {check(json.loads(payload))} tool reads across six editor windows.")
