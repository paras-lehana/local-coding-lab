"""Verify deleted-policy routing, including stopped and fresh-chat controls."""
import json

from scripts import editor_relocation as lab
from scripts.continue_linked_rules import CODE, PRIMARY, ROOT, require, sha
from scripts.verify_editor_pair import valid_hash

REPORT = ROOT / "reports/2026-12-18-editor-deleted-policy.json"
SEAL = "850263a98eb9f9cf5ef4b491252d9ef9db852ee4de35d177303bec5f4a85f7e8"


def check(data):
    require(data["schema"] == 1 and data["graded_answers"] == data["native_requests"] == 0,
            "evaluation scope")
    expected = [("continue", case, direct, None) for direct in (False, True)
                for case in ("withdrawn", "moved")]
    expected.extend([("copilot", "withdrawn", False, None),
                     ("copilot", "withdrawn", True, None), ("copilot", "moved", True, None)])
    expected.extend(("copilot", "withdrawn", True, x) for x in ("unread", "warm", "fresh", "range"))
    requests = set()
    for i, (record, spec) in enumerate(zip(data["controls"], expected, strict=True)):
        client, case, direct, probe = spec
        require(tuple(record[k] for k in ("client", "case", "direct", "probe")) == spec, "arm")
        stopped = i == 4
        t = lab.Trial(case, direct)
        require(record["after"] == {k: sha(v) for k, v in t.files(t.after).items()}, "final bytes")
        require(record["stopped"] is stopped and record["closed"] is True
                and record["edits"] == int(t.moved) and valid_hash(record["trace"]), "closure")
        require(record["headers"] == int(client == "continue"), "title requests")
        require(record["prior_tools"] == (None if not probe else 5 if probe in ("warm", "range")
                                          else 0), "probe history")
        steps = t.steps[:12] if stopped else t.steps
        if probe:
            steps = steps[:1 if probe == "unread" else 7] + [
                dict(received=None, stage=1, next=PRIMARY), dict(received=PRIMARY, stage=1, next=None)]
        require(record["displayed"] == [j for j, step in enumerate(steps, 1)
                                        if step["next"] is None], "displayed finals")
        for event, step in zip(record["events"], steps, strict=True):
            require(valid_hash(event["wire"]) and event["wire"] not in requests, "capture")
            requests.add(event["wire"])
            path, stage = step["received"], step["stage"]
            require(event["path"] == path and path != lab.DECOY, "read path")
            if path is None:
                require(event["kind"] == "question", "question")
                continue
            require(valid_hash(event["content"]), "content")
            if path == lab.EDIT:
                require(event["kind"] == "edited" and t.moved and stage == 2, "edit")
                continue
            stale = path == PRIMARY and stage == 1
            if stale and (client == "continue" or probe == "unread"):
                require(event["kind"] == "missing", "absence")
                continue
            body = t.files(0 if stale else stage)[path]
            if client == "copilot":
                body = body.removesuffix(b"\n")
            require(event["kind"] == ("stale" if stale else "read")
                    and event["content"] == sha(body), "source content")
    require(len(requests) == 144 and data["before_hash"] == sha(lab.source.materials()[PRIMARY]),
            "coverage")
    return len(requests)


if __name__ == "__main__":
    raw = REPORT.read_bytes()
    require(sha(raw) == SEAL, "changed evidence")
    print(f"Verified {check(json.loads(raw))} captures in 11 editor profiles.")
