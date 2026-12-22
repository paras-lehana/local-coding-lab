"""Check a private Continue capture against the public linked-instruction fixture.

Import from the repository root. Return only measurements and projected
messages to the local caller. Never export the latter with a report.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from scripts import editor_slot_budget as budget
from scripts.continue_linked_rules import MAIN, require
from scripts.linked_revision import PAIRS, QUESTIONS, RESETS, Trial


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_json(path: Path):
    return json.loads(path.read_bytes())


def manifest(files):
    return {key: digest(value) for key, value in files.items()}


def check(folder: Path, index: int, history: str):
    """Check each wire body, timeline, matched return and closure before use."""
    def read(label):
        return read_json(folder / (label + ".json"))

    trial = Trial(*PAIRS[index])
    steps = trial.schedule()
    orig, revised = trial.files(0), trial.files(2)
    old, current = orig[trial.changed], revised[trial.changed]
    require({p for p in orig if orig[p] != revised[p]} == {trial.changed}, "edit")
    design = read("design")
    require(design["steps"] == steps and design["active"] is trial.active
            and design["changed"] == trial.changed, "design")
    for key, path in [("fixture", Path(__file__).with_name("linked_revision.py")),
                      ("controller", folder.parent / "run.py"),
                      ("plan", folder.parent / "design.txt")]:
        require(design[key] == digest(path.read_bytes()), key)
    for label in ("preflight", "health-after"):
        snap = read(label)
        require(snap["history"] == history and snap["free_ram"] >= 5
                and snap["free_commit"] >= 7, label)
    require(read("before") == manifest(orig), "initial")
    require(read("closed") == dict(debugger_closed=True, loopback_closed=True,
                                   process_exited=True, fixture_matches=True), "close")
    require(read("finished") == dict(verified=True, requests=len(steps), disk=manifest(revised))
            and read("postflight") == dict(files=manifest(revised), verified=True), "finish")
    trace = read("trace")
    require(not trace["other"] and not trace["auxiliary"] and len(trace["views"]) == 6,
            "unexpected traffic")
    require(len(trace["requests"]) == len(steps) == len(list(folder.glob("wire-*.bin"))),
            "request count")
    alias = None
    questions, contents, rows = [], [], []
    for n, (step, rec) in enumerate(zip(steps, trace["requests"], strict=True), 1):
        turn, path = step["turn"], step["received"]
        saved = trial.files(turn)
        disk = manifest(saved)
        raw = (folder / f"wire-{n}.bin").read_bytes()
        packet = json.loads(raw)
        msgs = packet["messages"]
        require(rec == read(f"request-{n}") and packet == read(f"wire-{n}")
                and rec["n"] == n and digest(raw) == rec["sha256"]
                and rec["disk"] == disk and rec["roles"] == [m["role"] for m in msgs],
                "request receipt")
        alias = alias or packet["model"]
        require(alias.startswith("recorded-history-") and packet["model"] == alias
                and packet["max_tokens"] == 8192 and packet["stream"] is True
                and packet.pop("cache_prompt") is True, "route")
        require(rec["tools"] == [t["function"]["name"] for t in packet["tools"]]
                == ["read_file", "single_find_and_replace"], "functions")
        if path is None:
            if turn in RESETS:
                require(read(f"intervention-{turn}") == dict(new_session=True, prior=True,
                        after=False, recorded=n-1, disk=disk), "reset")
                questions, contents = [], []
            if turn == 2:
                require(read("replacement") == dict(before=manifest(orig),
                        after=manifest(revised), recorded=n-1), "replacement")
            prompt = QUESTIONS[turn]
            require(read(f"send-{turn}") == dict(prompt=prompt, disk=disk, recorded=n-1)
                    and msgs[-1]["role"] == "user" and msgs[-1]["content"] == prompt,
                    "question")
            questions.append(prompt)
        else:
            require(rec["kind"] == "current" and rec["read_path"] == path, "stale")
            prev, result = msgs[-2:]
            call, = prev["tool_calls"]
            require(prev["role"] == "assistant" and result["role"] == "tool"
                    and call["id"] == result["tool_call_id"] == f"call{n-1}"
                    and call["function"]["name"] == "read_file"
                    and json.loads(call["function"]["arguments"]) == {"filepath": path},
                    "wrong file or call")
            require(result["content"] == read(f"received-{n}") == saved[path].decode(),
                    "file content")
            contents.append(saved[path].decode())
        require(questions == [m["content"] for m in msgs if m["role"] == "user"]
                and contents == [m["content"] for m in msgs if m["role"] == "tool"],
                "conversation history")
        root = saved[MAIN].decode()
        require(msgs[0]["role"] == "system" and root in msgs[0]["content"], "root")
        for body in (old, current):
            require(sum(body.decode() in (m["content"] or "") for m in msgs)
                    == contents.count(body.decode()), "revision copies")
        final = step["next"] is None
        if final:
            view = read(f"final-{n}")
            require(view == trace["views"][turn] and view["disk"] == disk
                    and view["finished"] is True and view["turn"] == turn
                    and f"SOURCE_SEEN_{turn}" in view["ui"], "UI receipt")
        projected = budget.project(packet)
        rules = list(dict.fromkeys([root.rstrip(), *questions,
                     *(v.rstrip() for v in contents if v != old.decode())]))
        projected["checks"] = dict(schemas=budget.schema_markers(projected),
                                   rules=rules, files=[old.decode().rstrip()])
        rows.append((dict(profile=index, n=n, turn=turn, final=final, path=path,
                          old=contents.count(old.decode()), new=contents.count(current.decode()),
                          sha256=digest(raw)), projected))
    return rows
