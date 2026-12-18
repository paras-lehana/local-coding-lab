"""Verify paired Remote SSH buffer reads against the local Copilot controls."""
import json

from scripts import editor_buffer as buf
from scripts import verify_editor_drafts as local
from scripts.continue_linked_rules import INDEX, ROOT, require, sha
from scripts.verify_editor_pair import valid_hash

REPORT = ROOT / "reports/2026-12-18-remote-editor-drafts.json"
SEAL = "8b48a5d6a3dc263e6bc066f4efdbcb3dbaf3ca8205769e781137a59edbe2fe1d"
CLIENT = "39ed7e2a1dd2b0fe610b7880c2f8a642c2a0f170c4acc0a5b8d6d2144d3b6d9c"
REMOTE_SSH = "5473059612feb1b9d6adf40df2d3d489ced99fd188b880ec1f6d4d198ec0ec03"


def check(doc: dict) -> tuple[int, int, int]:
    """Validate two hosts, both selection controls and every copied revision."""
    prior = local.REPORT.read_bytes()
    require(sha(prior) == local.SEAL, "local baseline")
    baseline = json.loads(prior)
    local.check(baseline)
    require(doc["schema"] == 1 and doc["model_requests"] == 0
            and all(valid_hash(doc[k]) for k in ("collector", "fixture"))
            and all(doc[k] == baseline[k] for k in ("ui", "selection_ui")), "collector")
    traces = set()
    for item in doc["windows"] + doc["pilot_exclusions"]:
        require(item["closed"] is True and item["temporary_removed"] is True
                and all(valid_hash(item[k]) for k in ("driver", "trace", "exit", "start"))
                and item["trace"] not in traces, "cleanup or repeated window")
        traces.add(item["trace"])
    require(len(doc["pilot_exclusions"]) == 2 and all(
        w["host"] == "A" and w["accepted"] == 0 and w["unchanged"] is True
        for w in doc["pilot_exclusions"]), "pilot exclusion")
    pairs = [(host, selected) for host in ("A", "B") for selected in (False, True)]
    require([(w["host"], w["selected"]) for w in doc["windows"]] == pairs, "pairing")
    require(len({w["driver"] for w in doc["windows"]}) == 1, "controller changed")
    receipts = set()
    draft_reads = 0
    old_restore = 0
    for w in doc["windows"]:
        require(w["extension"] == REMOTE_SSH and w["controller_client"] == CLIENT
                and w["via_ssh"] == 10 and w["save_before_send"] is False
                and (w["input"], w["output"]) == (98304, 16384)
                and 1 <= w["management_checks"] <= 4, "SSH session")
        if w["selected"]:
            left, right, last = w["selection_regions"]
            require(left > 0 and right > 0 and last == 0, "selection control")
        control = baseline["windows"][4 if w["selected"] else 2]
        history = []
        times = [r["check_to_request_ms"] for r in w["reads"]]
        require(len(times) == len(buf.STAGES) and min(times) > 0
                and times[0] > max(times[1:])
                and all(r["request_to_followup_ms"] > 0 for r in w["reads"]),
                "client timing")
        for stage, read, ref in zip(buf.STAGES, w["reads"], control["reads"], strict=True):
            require(read["stage"] == stage.name and read["draft"] is stage.dirty
                    and read["explicit_read"] is True, "buffer step")
            require(read["file_at_result"] == sha(stage.files()[INDEX]), "remote disk")
            require(read["visible"] == sha(stage.visible().encode())
                    and read["revision"] == stage.editor
                    and read["tool_text"] == sha(stage.visible().removesuffix("\n").encode()),
                    "draft or tool text")
            for key in ("prior", "implicit_revision", "prior_user_revisions", "tool_text"):
                require(read[key] == ref[key], "local and remote mismatch")
            if read["implicit_revision"]:
                history.append(["user", stage.editor])
            history.append(["tool", stage.editor])
            require(read["revisions"] == history, "revision history")
            require(len(read["samples"]) == 3 and all(map(valid_hash, read["samples"]))
                    and all(valid_hash(read[k]) for k in ("question", "followup", "display")),
                    "missing evidence")
            receipts.update((read["question"], read["followup"]))
            draft_reads += stage.dirty
        old_restore += history.count(["tool", "recreate"]) + history.count(["user", "recreate"])
    require(len(receipts) == 40, "request reuse")
    return len(receipts) // 2, draft_reads, old_restore


if __name__ == "__main__":
    raw = REPORT.read_bytes()
    require(sha(raw) == SEAL, "remote report seal")
    total, drafts, old = check(json.loads(raw))
    print(f"{total} verified SSH reads, {drafts} draft reads, {old} restored-rule copies after undo.")
