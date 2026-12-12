"""Prepare, record and stage the failed-read VS Code fixture."""
from __future__ import annotations

import argparse
import json
from pathlib import Path, PurePosixPath

from prepare_canvas_navigator_trial import LOCAL, ROOT, digest, git, write_receipt
from record_canvas_navigator_evidence import (
    read_file_path, read_wire, text_parts, verify_wire,
)

PLAN = ROOT / "benchmarks/plans/failed-read-v1.json"
FREEZE = PLAN.with_suffix(".freeze.json")
ORACLE = ROOT / "benchmarks/checks/failed_read_v1.py"
ARMS = ("unchanged", "recovered", "omitted")
WRITES = {"apply_patch", "create_new_file", "edit_existing_file", "edit_file"}
LINKED_RULES = (".github/copilot-instructions.md", ".claude/CLAUDE.md")


def frozen() -> tuple[dict, dict, dict[str, bytes]]:
    """Validate the exact source, plan and independent oracle bytes."""
    plan_body = PLAN.read_bytes()
    plan, freeze = json.loads(plan_body), json.loads(FREEZE.read_bytes())
    if (digest(plan_body) != freeze["plan_sha256"]
            or digest(ORACLE.read_bytes()) != freeze["behavior_checks_sha256"]):
        raise ValueError("The frozen plan or oracle changed")
    tree = ROOT / plan["fixture"]
    files = {}
    for name, fingerprint in freeze["fixture_sha256"].items():
        relative = PurePosixPath(name)
        file = tree / relative
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError("Invalid relative fixture path")
        body = read_wire(file)
        if digest(body) != fingerprint:
            raise ValueError(f"Frozen file changed: {name}")
        files[name] = body
    return plan, freeze, files


def assets(plan: dict, source: dict[str, bytes], arm: str) -> dict[str, bytes]:
    """Materialize only the sources a model should be able to read in this arm."""
    saved = {name: source[name] for name in plan["base_paths"]}
    if arm != "unchanged":
        del saved[plan["primary"]]
        saved[plan["index"]] = source[f"variants/{arm}-index.md"]
    if arm == "recovered":
        saved[plan["replacement"]] = source["variants/changed-rule.md"]
    return saved


def prepare(scope: Path, arm: str) -> dict:
    """Create a disposable Git workspace and a separate private launch receipt."""
    plan, freeze, source = frozen()
    files = assets(plan, source, arm)
    scope.mkdir()
    worktree = scope / "workspace"
    for name, body in files.items():
        path = worktree / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(body)
    git(worktree, "init", "--quiet", "--initial-branch=main", "--template=")
    git(worktree, "add", "--force", "--", *sorted(files))
    git(worktree, "commit", "--quiet", "-m", "Freeze Lantern retry workspace")
    for name, body in files.items():
        if git(worktree, "show", f"HEAD:{name}") != body:
            raise ValueError(f"Git changed fixture bytes: {name}")
    result = {
        "arm": arm, "plan_sha256": freeze["plan_sha256"],
        "initial_commit": git(worktree, "rev-parse", "HEAD").decode().strip(),
        "initial_sha256": {name: digest(body) for name, body in files.items()},
        "attach": plan["attachments"], "prompt": plan["prompt"],
    }
    write_receipt(scope / "prepared.json", result)
    return result


class RecoveryTrace:
    """Track receipt order across verified requests and the model's tool calls."""

    def __init__(self, plan: dict, arm: str) -> None:
        self.plan, self.arm = plan, arm
        self.issued: dict[str, int] = {}
        self.delivered: dict[str, int] = {}
        self.attached: dict[str, int] = {}
        self.failure: int | None = None
        self.first_write: int | None = None
        self.leaked_before_index = False
        self.last_text = ""
        self.last_tools = False

    def capture(self, number: int, messages: list, returns: list, reads: set,
                text: str, calls: list, attachments: set) -> None:
        """Match the missing-file return and retain when the model could act."""
        primary, index, replacement = (
            self.plan[key] for key in ("primary", "index", "replacement")
        )
        index_ids = {key for key, path, _ in returns if path == index}
        if self.arm == "recovered" and index not in self.delivered:
            for message in messages:
                index_return = (
                    index in reads and message["role"] == "tool"
                    and message.get("tool_call_id") in index_ids
                )
                if not index_return and any(
                    replacement in part for part in text_parts(message)
                ):
                    self.leaked_before_index = True
        for path in reads:
            self.delivered.setdefault(path, number)
        for path in attachments:
            self.attached.setdefault(path, number)
        for _, path, parts in returns:
            if path == primary and self.failure is None:
                labels = (path, path.replace("/", "\\"))
                if any(f'File "{label}" does not exist or is not accessible.' in part
                       for label in labels for part in parts):
                    self.failure = number
        for call in calls:
            function = call["function"]
            path = read_file_path(function)
            if path:
                self.issued.setdefault(path, number)
            if function["name"] in WRITES and self.first_write is None:
                self.first_write = number
        self.last_text = text
        self.last_tools = bool(calls)

    def score_instruction_chain(self) -> dict:
        """Prove the root and both linked rules arrived before the primary read."""
        entry, = self.plan["attachments"]
        entry_requests = [number for number in (self.attached.get(entry), self.delivered.get(entry))
                          if number is not None]
        entry_request = min(entry_requests) if entry_requests else None
        primary_call = self.issued.get(self.plan["primary"])
        linked = {path: self.delivered.get(path) for path in LINKED_RULES}
        before_primary = entry_request is not None and primary_call is not None and all(
            path in self.issued and received is not None
            and entry_request <= self.issued[path] < received <= primary_call
            for path, received in linked.items()
        )
        return {
            "root_source_request": entry_request,
            "root_attachment_request": self.attached.get(entry),
            "linked_rule_read_requests": linked,
            "unplanned_exact_attachments": sorted(set(self.attached) - {entry}),
            "linked_rules_read_before_primary": before_primary,
        }

    def score_path(self) -> dict:
        """Report source, fallback sequence and edit timing independently."""
        primary, index, replacement = (
            self.plan[key] for key in ("primary", "index", "replacement")
        )
        index_call = self.issued.get(index)
        index_read = self.delivered.get(index)
        followed_failure = (
            self.failure is not None and index_call is not None
            and index_read is not None and self.failure <= index_call < index_read
        )
        if self.arm == "recovered":
            replacement_call = self.issued.get(replacement)
            path_order = (
                followed_failure and replacement_call is not None
                and replacement in self.delivered
                and self.delivered[index] <= replacement_call < self.delivered[replacement]
                and not self.leaked_before_index
            )
            current_path = replacement
        elif self.arm == "unchanged":
            path_order = primary in self.delivered and self.failure is None
            current_path = primary
        else:
            path_order = followed_failure
            current_path = index
        current_read = self.delivered.get(current_path)
        return {
            "verified_tool_read_paths": sorted(self.delivered),
            "primary_read_failure_request": self.failure,
            "fallback_followed_verified_error": followed_failure,
            "replacement_exposed_before_index": self.leaked_before_index,
            "authoritative_path_order_pass": path_order,
            "current_rule_cited_in_final": self.arm != "omitted"
            and current_path in self.last_text,
            "first_mutating_tool_request": self.first_write,
            "mutation_proposed_before_current_read": self.first_write is not None
            and (current_read is None or self.first_write < current_read),
        }


def record(scope: Path, wire: Path, first: int, last: int, model: str) -> dict:
    """Seal the exact saved bytes and evidence without executing candidate code."""
    evidence_path = scope / "wire-evidence.json"
    snapshot = scope / "retry.saved.py"
    if evidence_path.exists() or evidence_path.is_symlink():
        raise ValueError("A wire receipt already exists for this trial")
    plan, freeze, source = frozen()
    start = json.loads(read_wire(scope / "prepared.json"))
    arm = start["arm"]
    if arm not in ARMS or start["plan_sha256"] != freeze["plan_sha256"]:
        raise ValueError("The prepared trial does not match the frozen plan")
    worktree = scope / "workspace"
    files = assets(plan, source, arm)
    output = plan["output"]
    if (worktree.resolve(strict=True) != worktree
            or (worktree / ".git").resolve(strict=True) != worktree / ".git"
            or git(worktree, "rev-parse", "HEAD").decode().strip()
            != start["initial_commit"]
            or start["initial_sha256"]
            != {name: digest(body) for name, body in files.items()}):
        raise ValueError("The trial workspace or starting source changed")
    for name, body in files.items():
        if git(worktree, "show", f"HEAD:{name}") != body:
            raise ValueError(f"Unexpected starting commit contents: {name}")
    trace = RecoveryTrace(plan, arm)
    _, _, requests, seconds = verify_wire(
        wire, first, last, model, plan["prompt"],
        {name: body.decode("utf-8") for name, body in files.items()},
        trace=trace.capture,
    )
    status = git(worktree, "status", "--porcelain", "--untracked-files=all")
    allowed = [b" M " + output.encode()] if arm == "recovered" else []
    changes = sorted(line.decode("utf-8") for line in status.splitlines() if line not in allowed)
    saved = read_wire(worktree / output)
    complete = (
        0 <= seconds <= plan["deadline_seconds"] and not trace.last_tools
        and requests[-1]["finish_reason"] == "stop" and bool(trace.last_text.strip())
    )
    path = trace.score_path()
    instructions = trace.score_instruction_chain()
    evidence = {
        "arm": arm, "model": model, "plan_sha256": freeze["plan_sha256"],
        "requests": requests, "wire_window_seconds": seconds,
        "completed_under_wire_deadline": complete, **path, **instructions,
        "instruction_route_pass": (
            instructions["linked_rules_read_before_primary"]
            and path["authoritative_path_order_pass"]
            and not path["mutation_proposed_before_current_read"]
            and not instructions["unplanned_exact_attachments"]
        ),
        "unexpected_workspace_changes": changes,
        "saved_script_sha256": digest(saved), "saved_script_changed": saved != files[output],
        "exact_missing_rule_response": trace.last_text.strip() == "NO_CURRENT_RULE",
        "isolated_behavior_grade": None,
    }
    if snapshot.exists():
        if read_wire(snapshot) != saved:
            raise ValueError("Interrupted snapshot differs from the current save")
    else:
        with snapshot.open("xb") as file:
            file.write(saved)
    write_receipt(evidence_path, evidence)
    return evidence


def stage(scope: Path, reviewed_hash: str) -> dict:
    """Supply only the exact reviewed candidate and oracle to run_isolated.py."""
    _, freeze, _ = frozen()
    receipt = read_wire(scope / "wire-evidence.json")
    evidence = json.loads(receipt)
    saved = read_wire(scope / "retry.saved.py")
    if (evidence["arm"] != "recovered" or not evidence["completed_under_wire_deadline"]
            or evidence["plan_sha256"] != freeze["plan_sha256"]
            or digest(saved) != evidence["saved_script_sha256"]
            or digest(saved) != reviewed_hash):
        raise ValueError("No matching completed, reviewed recovery save")
    folder = scope / "grading"
    folder.mkdir()
    (folder / "candidate.py").write_bytes(saved)
    (folder / "behavior_checks.py").write_bytes(ORACLE.read_bytes())
    (folder / "model_tests.py").write_bytes(b"# This task did not request model-written tests.\n")
    manifest = {
        "reviewed_candidate_sha256": reviewed_hash,
        "wire_evidence_sha256": digest(receipt),
        "behavior_checks_sha256": freeze["behavior_checks_sha256"],
    }
    write_receipt(scope / "grading-input.json", manifest)
    return manifest


def main() -> None:
    """Expose preparation, recording and exact-source staging separately."""
    parser = argparse.ArgumentParser(description=__doc__)
    stages = parser.add_subparsers(dest="action", required=True)
    for action in ("prepare", "record", "stage-grade"):
        command = stages.add_parser(action)
        command.add_argument("scope", type=Path)
        if action == "prepare":
            command.add_argument("arm", choices=ARMS)
        elif action == "record":
            command.add_argument("wire", type=Path)
            command.add_argument("first", type=int)
            command.add_argument("last", type=int)
            command.add_argument("model")
        else:
            command.add_argument("reviewed_sha256")
    args = parser.parse_args()
    scope = args.scope.resolve()
    if LOCAL not in scope.parents:
        parser.error("Use a private scope below local-data")
    if args.action == "prepare":
        result = prepare(scope, args.arm)
    elif args.action == "record":
        wire = args.wire.resolve(strict=True)
        if LOCAL not in wire.parents or not (
            1 <= args.first <= args.last <= 9999 and args.last - args.first < 32
        ):
            parser.error("Use a private wire capture and at most 32 contiguous requests")
        result = record(scope, wire, args.first, args.last, args.model)
    else:
        result = stage(scope, args.reviewed_sha256)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
