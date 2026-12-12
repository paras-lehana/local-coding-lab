"""Prepared Linux-only four-case grader; review first, no model collection.

Uses existing frozen checks and bubblewrap bounds. Not yet executed/tested.
All output is ignored evidence; a separate reviewed export is required.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import sys
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
TASKS = ("intervals", "ttl_lru", "js_pool", "js_merge")
EXPECTED = {"intervals": 105, "ttl_lru": 34, "js_pool": 11, "js_merge": 8}
PINS = {
    "suite": "d69a90527dc9939d32c7a7751bb080064fcc24acfeeef97ab8c1fada84bceea5",
    "python": "bf64b9d20732ba3dba8caf4a48012fad0d77719d5b44058790077b1738dd217c",
    "javascript": "8d82f5384f037ead61b9f3dd69db3ac07622059146905480ca83f49a019e19c2",
    "isolation": "a018e24f6143348c9e7e0d8f3abd0ef52b51d85643f59dd81a7feb7a2a5f0fe2",
}


def digest(path: Path) -> str:
    """Hash a reviewed local artifact without loading executable content."""
    h = hashlib.sha256()
    with path.open("rb") as handle:
        while block := handle.read(1024 * 1024):
            h.update(block)
    return h.hexdigest()


def read(path: Path) -> Any:
    """Read only bounded JSON as data."""
    if not path.is_file() or path.is_symlink() or path.stat().st_size > 4 * 1024**2:
        raise ValueError("Expected bounded regular JSON evidence")
    return json.loads(path.read_text(encoding="utf-8"))


def save(path: Path, body: Any) -> None:
    """Never overwrite earlier grading or extraction evidence."""
    with path.open("x", encoding="utf-8", newline="\n") as handle:
        json.dump(body, handle, ensure_ascii=False, allow_nan=False, indent=2)
        handle.write("\n")


def selected_source(content: str, selection: dict) -> str:
    """Select reviewed visible code by location; never repair an implementation."""
    if selection == {"kind": "whole-answer"}:
        if chr(96) * 3 in content:
            raise ValueError("Fenced source requires explicit fence selection")
        return content.strip()
    if (set(selection) != {"kind", "index"} or selection["kind"] != "fence"
            or type(selection["index"]) is not int or selection["index"] < 0):
        raise ValueError("Explicit reviewed source selection required")
    fence = chr(96) * 3
    pattern = fence + r"(?:python|py|javascript|js)?\s*\n(.*?)" + fence
    blocks = re.findall(pattern, content, re.S | re.I)
    if selection["index"] >= len(blocks):
        raise ValueError("Reviewed fence does not exist")
    return blocks[selection["index"]].strip()


def review_plan(run: Path, review: dict) -> tuple[dict, list[dict]]:
    """Admit only reviewed completed output; leave every partial task unscored."""
    state_path = run / "owned-coding.json"
    state = read(state_path)
    stop = state.get("owned_stop") or {}
    if (review.get("fixture_id") != "frozen-coding-v1-four"
            or not isinstance(review.get("reviewer"), str)
            or not review["reviewer"].strip()
            or review.get("controller_sha256") != digest(state_path)
            or not state.get("finished_utc")
            or stop.get("receipt", {}).get("status") != "requested_stop"
            or stop.get("launcher_returncode") != 0
            or state.get("new_hardware_event") is not False
            or state.get("requested_tasks") != list(TASKS)):
        raise ValueError("Finished owned run and matching explicit review required")
    path = run / "coding/collect.json"
    collected = read(path)
    collection_hash = digest(path)
    if (review.get("collector_sha256") != collection_hash
            or state.get("collection", {}).get("receipt_sha256") != collection_hash
            or collected.get("suite_sha256") != PINS["suite"]
            or state.get("suite_sha256") != PINS["suite"]):
        raise ValueError("Frozen collection provenance differs")
    deadline = collected.get("deadline")
    if type(deadline) not in (int, float) or not math.isfinite(deadline) or deadline <= 0:
        raise ValueError("Invalid recorded deadline")
    raw_rows = collected.get("tasks", [])
    if [r.get("task") for r in raw_rows] != list(TASKS[:len(raw_rows)]):
        raise ValueError("Unexpected collected task order")
    by_id = {row["task"]: row for row in raw_rows}
    rows = []
    for task in TASKS:
        row = {"task": task, "status": "unscored", "task_pass": None,
               "checks_passed": None, "checks_run": None,
               "expected_frozen_checks": EXPECTED[task]}
        rows.append(row)
        entry = by_id.get(task)
        if entry is None:
            row["reason"] = "not-run"
            continue
        response_path = run / "coding/responses" / (task + ".json")
        request_path = run / "coding/requests" / (task + ".json")
        response = read(response_path)
        choice = (response.get("choices") or [{}])[0]
        message = choice.get("message") or {}
        wall = entry.get("wall_seconds")
        if (entry.get("finish_reason") != "stop" or entry.get("error")
                or type(wall) not in (int, float) or not math.isfinite(wall)
                or not 0 <= wall <= deadline
                or choice.get("finish_reason") != "stop"
                or (response.get("benchmark") or {}).get("error")
                or not isinstance(message.get("content"), str)
                or not message["content"].strip() or message.get("tool_calls")):
            row["reason"] = "incomplete-or-failed-transport"
            continue
        approval = review.get("tasks", {}).get(task, {})
        if approval.get("approved_for_isolated_grading") is not True:
            row["reason"] = "source-review-pending"
            continue
        if (approval.get("response_sha256") != digest(response_path)
                or approval.get("request_sha256") != digest(request_path)):
            raise ValueError("Reviewed request/response changed")
        source = selected_source(message["content"], approval["selection"])
        source_hash = hashlib.sha256(source.encode("utf-8")).hexdigest()
        if not source or source_hash != approval.get("source_sha256"):
            raise ValueError("Selected source hash differs")
        row.update(status="reviewed-ready", source=source,
                   source_sha256=source_hash,
                   response_sha256=approval["response_sha256"],
                   request_sha256=approval["request_sha256"],
                   selection=approval["selection"])
    return state, rows


def classify(outcome: dict, task: str) -> dict:
    """Separate infrastructure/screening from an observed code failure."""
    blank = dict(task_pass=None, checks_passed=None, checks_run=None)
    if outcome.get("status") == "timeout" or outcome.get("returncode") in {-9, -24}:
        return blank | {"status": "unscored-isolated-execution-limit"}
    if outcome.get("status") != "exited" or outcome.get("returncode") != 0:
        return blank | {"status": "unscored-infrastructure"}
    try:
        checks = json.loads(outcome["stdout"].strip().splitlines()[-1])
    except (ValueError, KeyError, IndexError):
        return blank | {"status": "unscored-grader-output"}
    entries = checks.get("checks")
    if (not isinstance(entries, list) or not entries
            or any(type(item.get("passed")) is not bool for item in entries)
            or checks.get("total") != len(entries)
            or checks.get("passed") != sum(item["passed"] for item in entries)):
        return blank | {"status": "unscored-grader-output"}
    screening = ("disallowed import", "disallowed from-import",
                 "introspection is not allowed", "disallowed built-in",
                 "Pure code task attempted an external or dynamic capability")
    if any(any(text in str(item.get("error", "")) for text in screening)
           for item in entries):
        return blank | {"status": "screening-review-required"}
    all_pass = checks["passed"] == checks["total"]
    if all_pass and checks["total"] != EXPECTED[task]:
        return blank | {"status": "unscored-unexpected-check-count"}
    return {"status": "graded", "task_pass": all_pass,
            "checks_passed": checks["passed"], "checks_run": checks["total"],
            "all_frozen_checks_reached": checks["total"] == EXPECTED[task]}


def validate_grader_names(sources: dict) -> None:
    """Keep the frozen imports and mount destinations unambiguous."""
    if (sources["python"].name != "evaluate.py"
            or sources["javascript"].name != "evaluate_js.cjs"
            or sources["suite"].name != "suite.py"):
        raise ValueError("Frozen evaluator basenames must not collide with inputs")


def execute(args: argparse.Namespace) -> bool:
    """Use only the existing Linux namespace runner after review verification."""
    if sys.platform != "linux" or not shutil.which("bwrap"):
        raise ValueError("Requires existing Linux/WSL bubblewrap; no host fallback")
    run, output = args.run.resolve(), args.output.resolve()
    if not output.is_relative_to(run) or output == run or output.exists():
        raise ValueError("Fresh grading subdirectory inside selected run required")
    review = read(args.review)
    state, rows = review_plan(run, review)
    suite = ROOT / "benchmarks/checks/coding-v1/suite.py"
    isolation = ROOT / "scripts/run_isolated.py"
    sources = {"suite": suite, "python": args.python_evaluator.resolve(),
               "javascript": args.js_evaluator.resolve(), "isolation": isolation}
    validate_grader_names(sources)
    for name, path in sources.items():
        if not path.is_file() or path.is_symlink() or digest(path) != PINS[name]:
            raise ValueError("Frozen grading artifact differs: " + name)
    node = args.node.resolve()
    if (not re.fullmatch(r"[a-f0-9]{64}", args.node_sha256)
            or review.get("runtime_pins", {}).get("node_sha256") != args.node_sha256
            or not node.is_file() or node.is_symlink()
            or digest(node) != args.node_sha256):
        raise ValueError("Reviewed Linux Node pin differs")
    sys.path.insert(0, str(isolation.parent))
    from run_isolated import base_command, bounded
    output.mkdir()
    record = {
        "status": "grading", "review_sha256": digest(args.review),
        "controller_sha256": digest(run / "owned-coding.json"),
        "adapter_sha256": digest(Path(__file__)), "grader_pins": PINS,
        "node_sha256": args.node_sha256, "cohort": state["cohort"],
        "overall_twelve_task_score": None,
        "tasks": [{k: v for k, v in row.items() if k != "source"} for row in rows],
    }
    for item in record["tasks"]:
        if item["status"] == "reviewed-ready":
            item.update(status="unscored-isolation-pending")
    current_item = None
    try:
        for row, item in zip(rows, record["tasks"]):
            current_item = item
            if row["status"] != "reviewed-ready":
                continue
            task_dir = output / row["task"]
            task_dir.mkdir()
            selected = task_dir / "selected-response.json"
            save(selected, {"choices": [{"message": {"content": row["source"]}}]})
            js = row["task"].startswith("js_")
            files = [sources["javascript"], selected] if js else [
                suite, sources["python"], selected]
            base = base_command(files)
            if js:
                base += ["--ro-bind", str(node), "/node"]
            outside_net = os.readlink("/proc/self/ns/net")
            names = sorted(p.name for p in files)
            probe = (
                "import json,os,pathlib; "
                "assert all(not pathlib.Path(p).exists() for p in ['/home','/mnt','/root']); "
                f"assert os.readlink('/proc/self/ns/net') != {outside_net!r}; "
                "assert set(os.environ) <= {'HOME','PATH','LC_CTYPE','PWD'}; "
                f"assert sorted(p.name for p in pathlib.Path('/work').iterdir()) == {names!r}; "
                "assert all(os.statvfs(p).f_flag & os.ST_RDONLY for p in pathlib.Path('/work').iterdir()); "
                "print(json.dumps({'namespace_probe': True}))"
            )
            result = bounded(base + ["/usr/bin/python3", "-B", "-c", probe])
            save(task_dir / "probe.json", result)
            if result["status"] != "exited" or result["returncode"] != 0:
                item.update(status="unscored-isolation-preflight")
                record["status"] = "stopped-isolation-preflight"
                break
            if js:
                command = base + ["/node", "--max-old-space-size=384",
                                  "/work/" + sources["javascript"].name, row["task"],
                                  "/work/selected-response.json"]
                limits = dict(address_space_mib=8192, cpu_seconds=60, wall_seconds=90)
            else:
                command = base + ["/usr/bin/python3", "-B",
                                  "/work/" + sources["python"].name, row["task"],
                                  "/work/selected-response.json"]
                limits = dict(address_space_mib=768, cpu_seconds=20, wall_seconds=40)
            outcome = bounded(command, **limits)
            save(task_dir / "outcome.json", outcome | {"limits": limits})
            item.update(classify(outcome, row["task"]),
                        isolated_status=outcome["status"],
                        isolated_returncode=outcome["returncode"],
                        outcome_sha256=digest(task_dir / "outcome.json"),
                        probe_sha256=digest(task_dir / "probe.json"))
    except BaseException as exc:
        if current_item is not None and current_item["status"] != "graded":
            current_item.update(status="unscored-infrastructure-exception")
        record.update(status="stopped-infrastructure-exception",
                      exception_type=type(exc).__name__, reason=str(exc))
        raise
    finally:
        if record["status"] == "grading":
            record["status"] = "finished-reviewed-subset"
        save(output / "reviewed-grades.json", record)
    return record["status"] == "finished-reviewed-subset"

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("run", "review", "output", "python-evaluator", "js-evaluator", "node"):
        parser.add_argument("--" + name, type=Path, required=True)
    parser.add_argument("--node-sha256", required=True)
    try:
        complete = execute(parser.parse_args())
    except (OSError, ValueError, KeyError, TypeError, IndexError) as exc:
        parser.exit(2, "Cannot grade reviewed coding: " + str(exc) + "\n")
    return 0 if complete else 2


if __name__ == "__main__":
    raise SystemExit(main())
