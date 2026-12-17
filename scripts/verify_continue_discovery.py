"""Reconstruct public source, role and budget evidence for Windows Continue controls."""
from __future__ import annotations

import json
import re
from pathlib import Path

from scripts import continue_linked_rules as flow
from scripts import continue_workspace_cases as roots
from scripts import lantern_section_cases as task
from scripts import locate_continue_section as locator
from scripts.continue_linked_rules import require, sha

REPORTS = flow.ROOT / "reports"
SECTIONS = REPORTS / "2026-12-18-continue-locate-policy.json"
ROOTS = REPORTS / "2026-12-18-continue-multi-root.json"
REFERENCE = REPORTS / "2026-12-11-qwen4-continue-native-reasoning-context-cost.json"
EMPTY = b"The search returned no results."


def load(path: Path) -> dict:
    return json.loads(path.read_bytes())


def digests(files: dict[str, bytes]) -> dict[str, str]:
    return {path: sha(body) for path, body in files.items()}


def common(data: dict, schedule: list[tuple[str, int]], controller: str) -> list[dict]:
    """Verify coverage, closure evidence, historical calibration and arithmetic."""
    require(data["schema"] == 1 and data["summary"]["native_attempts"] == 0, "scope")
    sessions = data["sessions"]
    require([(s["case"], s["slot"]) for s in sessions] == schedule, "session list")
    require(len(data["calibration"]) == 3, "calibration")
    archived = load(REFERENCE)["same_user_turns"]
    for i, row in enumerate(data["calibration"], 1):
        ref = archived[str(i)]
        require(row["request_sha256"] == ref["request_body_sha256"]
                and all(row[k] == ref[k] for k in
                        ("input_tokens", "render_sha256", "token_vector_sha256")), "calibration")
    seen = set()
    for session in sessions:
        require(session["controller_sha256"] == controller, "controller")
        require(all(session[k] is True for k in
                    ("clean_close", "history_unchanged", "ui_confirmed")), "closure")
        requests = session["requests"]
        require(len({r["system_sha256"] for r in requests}) == 1, "system changed")
        for row in requests:
            require(row["raw_sha256"] not in seen, "repeated request")
            seen.add(row["raw_sha256"])
            require(all(re.fullmatch("[a-f0-9]{64}", row[k]) for k in
                        ("raw_sha256", "system_sha256", "render_sha256", "token_vector_sha256")),
                    "digest format")
            require(row["output_budget"] == 1024 and row["context"] == session["slot"]
                    and 0 < row["input_tokens"] <= session["slot"] - 1024
                    and row["remaining"] == session["slot"] - 1024 - row["input_tokens"], "budget")
    require(data["summary"]["requests"] == len(seen)
            and data["summary"]["sessions"] == len(sessions)
            and data["summary"]["tool_returns"] == len(seen) - len(sessions), "totals")
    return sessions


def verify_body(row: dict, kind: str, body: bytes) -> None:
    require(row["kind"] == kind and row["received_sha256"] == sha(body)
            and row["bytes"] == len(body), "tool body")


def observed_search(case: str, body: bytes) -> bytes:
    """Rebuild the observed Windows output, including two distinct match groups."""
    if case not in ("examples", "conflict"):
        return EMPTY
    lines = body.splitlines()
    positions = [i for i, line in enumerate(lines) if line == b"# Current retry timing"]
    require(len(positions) == 2, "search fixture")
    groups = []
    for i in positions:
        surrounding = lines[max(0, i - 2):i + 3]
        groups.append(b"\n".join(b"  " + line for line in surrounding if line.strip()))
    return b".\\docs\\rules\\current.md\n" + b"\n--\n".join(groups)


def verify_sections(data: dict) -> dict:
    """Distinguish exact current excerpts from ambiguous, missing and replaced sources."""
    sessions = common(data, task.SCHEDULE,
                      "9644f17309c6e63e27f9cd731e819c48a17f2fdf68748bbb65bb0a021c0ccffe")
    paired = {}
    for s in sessions:
        name = s["case"]
        files = task.workspace(name)
        final = task.workspace(name, name == "race")
        require(s["before"] == digests(files) and s["after"] == digests(final), "source revision")
        plan = locator.locate(files[flow.PRIMARY], task.TITLE)
        require(s["lookup"] == plan, "wrong range")
        calls = s["requests"]
        vector = [row["token_vector_sha256"] for row in calls]
        require(paired.setdefault(name, vector) == vector, "context pair")
        for row, path in zip(calls[1:4], (flow.MAIN, flow.COPILOT, flow.CLAUDE), strict=True):
            require(row["path"] == path, "route")
            verify_body(row, "read_file", files[path])
        result = observed_search(name, files[flow.PRIMARY])
        verify_body(calls[4], "grep_search", result)
        require(s["search"] == {"no_results": result == EMPTY,
                                "title_count": result.count(task.TITLE.encode()),
                                "old_cap": False, "new_cap": False}, "search summary")
        status = plan["status"]
        if status == "ready":
            row = calls[5]
            require((row["path"], row["start"], row["end"]) ==
                    (flow.PRIMARY, plan["start"], plan["end"]), "range arguments")
            source = final[flow.PRIMARY]
            body = b"\n".join(source.split(b"\n")[row["start"] - 1:row["end"]])
            verify_body(row, "read_file_range", body)
            status = locator.verify(source, task.TITLE, plan, body)
        require(s["status"] == status and s["read_implementation"] == (status == "exact"),
                "decision")
        require(len(calls) == {"exact": 7, "changed": 6, "missing": 5, "ambiguous": 5}[status],
                "read after stop")
        if status == "exact":
            require(calls[-1]["path"] == flow.CODE, "implementation")
            verify_body(calls[-1], "read_file", files[flow.CODE])
    require(sum(s["status"] == "exact" for s in sessions) == data["summary"]["exact"] == 5,
            "exact reads")
    return data["summary"]


def verify_roots(data: dict) -> dict:
    """Check all file identities and both forms of explicit lookup error."""
    sessions = common(data, [(c, 131072) for c in roots.SCENARIOS],
                      "2ccce7aab2acb9ee5bf5f848dd0af192f7635f0cdbe2c42f9d58f49a4e6b5a04")
    counts = dict.fromkeys(("relative", "display", "folder", "absolute"), 0)
    for s in sessions:
        name = s["case"]
        files = roots.fixtures(name)
        order = roots.order(name)
        require(s["before"] == s["after"] == digests(files), "workspace mutation")
        require(s["order"] == order and s["active"] == ("south" if name == "active" else None),
                "workspace ordering")
        first_root = next(f"{key}/{flow.MAIN}" for key in order if f"{key}/{flow.MAIN}" in files)
        expected = [path for path in files if path == first_root or path.endswith("/" + roots.RULE)]
        require(s["automatic"] == expected, "automatic rules")
        for (mode, path), row in zip(roots.requests(), s["requests"][1:], strict=True):
            require(row["mode"] == mode and row["path"] == path, "lookup style")
            error = mode in ("display", "folder")
            if error:
                prefix = "SouthApp" if mode == "display" else "south"
                body = (f'read_file failed with the message: File "{prefix}/{path}" does not exist '
                        "or is not accessible. You might want to check the path and try again."
                        "\n\nPlease try something else or request further instructions.").encode()
                project = "unverified"
            else:
                project = ("south" if mode == "absolute" else
                           next(key for key in order if f"{key}/{path}" in files))
                body = files[f"{project}/{path}"]
            verify_body(row, "read_file", body)
            require(row["lookup_error"] is error and
                    row["project"] == project == roots.identity(name, path, body), "file identity")
            counts[mode] += int(project == "south")
    require(counts == data["summary"]["target_hits"] ==
            {"relative": 6, "display": 0, "folder": 0, "absolute": 20}, "target counts")
    return data["summary"]


if __name__ == "__main__":
    print(json.dumps({"sections": verify_sections(load(SECTIONS)),
                      "roots": verify_roots(load(ROOTS))}, indent=2))
