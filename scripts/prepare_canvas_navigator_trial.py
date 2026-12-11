"""Prepare the frozen browser fixture in a disposable repository for a live editor trial."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path, PurePosixPath
import subprocess

ROOT = Path(__file__).resolve().parents[1]
PLAN = ROOT / "benchmarks/plans/canvas-navigator-v1.json"
FREEZE = PLAN.with_suffix(".freeze.json")
LOCAL = ROOT / "local-data"


def digest(data):
    return sha256(data).hexdigest()


def git(workspace, *args):
    env = os.environ.copy()
    for name in tuple(env):
        if name.upper().startswith("GIT_"):
            del env[name]
    env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
               GIT_AUTHOR_NAME="Benchmark Fixture", GIT_AUTHOR_EMAIL="fixture@example.invalid",
               GIT_COMMITTER_NAME="Benchmark Fixture", GIT_COMMITTER_EMAIL="fixture@example.invalid",
               GIT_AUTHOR_DATE="2026-12-11T00:00:00Z", GIT_COMMITTER_DATE="2026-12-11T00:00:00Z")
    result = subprocess.run(
        ["git", "-c", "core.autocrlf=false", "-C", str(workspace), *args],
        env=env, check=True, capture_output=True, timeout=15,
    )
    return result.stdout


def read_frozen():
    raw = PLAN.read_bytes()
    plan, freeze = json.loads(raw), json.loads(FREEZE.read_bytes())
    if digest(raw) != freeze["plan_sha256"]:
        raise ValueError("Plan hash changed")
    tree = ROOT / plan["fixture"]
    blobs = {}
    for name, expected in freeze["fixture_sha256"].items():
        posix = PurePosixPath(name)
        candidate = tree / posix
        if posix.is_absolute() or ".." in posix.parts or candidate.resolve(strict=True) != candidate:
            raise ValueError(f"Unexpected fixture path {name}")
        body = candidate.read_bytes()
        if digest(body) != expected:
            raise ValueError(f"Frozen file changed: {name}")
        blobs[name] = body
    return plan, freeze, blobs


def write_receipt(path, value):
    with path.open("x", encoding="utf-8", newline="\n") as output:
        output.write(json.dumps(value, indent=2) + "\n")


def first_turn(scope, route, plan, freeze, blobs):
    scope.mkdir()
    workspace = scope / "workspace"
    workspace.mkdir()
    for name, body in blobs.items():
        file = workspace / name
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_bytes(body)
    git(workspace, "init", "--quiet", "--initial-branch=main", "--template=")
    git(workspace, "add", "--force", "--", *sorted(blobs))
    git(workspace, "commit", "--quiet", "-m", "Freeze Canvas navigator starting files")
    for name, body in blobs.items():
        if git(workspace, "show", f"HEAD:{name}") != body:
            raise ValueError(f"Git stored bytes differ for {name}")
    if git(workspace, "status", "--porcelain", "--untracked-files=all"):
        raise ValueError("Prepared workspace is not clean")
    receipt = {
        "phase": "initial",
        "commit": git(workspace, "rev-parse", "HEAD").decode().strip(),
        "route": route,
        "prompt": plan["initial_request"],
        "files_to_attach": plan["delivery_routes"][route],
        "plan_sha256": freeze["plan_sha256"],
        "workspace": str(workspace),
        "native_requests_sent": 0,
    }
    write_receipt(scope / "initial.json", receipt)
    return receipt


def second_turn(scope, plan, freeze, blobs):
    receipt = json.loads((scope / "initial.json").read_bytes())
    workspace = scope / "workspace"
    if (scope / "changed-rule.json").exists() or receipt["workspace"] != str(workspace):
        raise ValueError("Missing exact initial workspace or existing changed-rule receipt")
    if workspace.resolve(strict=True) != workspace or (workspace / ".git").resolve(strict=True) != workspace / ".git":
        raise ValueError("Unexpected workspace or Git-directory redirection")
    if receipt["plan_sha256"] != freeze["plan_sha256"] or git(workspace, "rev-parse", "HEAD").decode().strip() != receipt["commit"]:
        raise ValueError("Initial plan or commit changed")
    output_name = plan["output_file"]
    edit = plan["followup_operator_edit"]
    rule_name = edit["path"]
    old = blobs[rule_name]
    old_text = old.decode()
    if old_text.count(edit["before"]) != edit["required_occurrences"]:
        raise ValueError("Expected exactly one frozen keyboard-rule line")
    new = old_text.replace(edit["before"], edit["after"], 1).encode()
    if digest(new) != freeze["changed_keyboard_sha256"]:
        raise ValueError("Changed keyboard rule differs from its freeze")
    for name, body in blobs.items():
        file = workspace / name
        if file.resolve(strict=True) != file or (name not in {output_name, rule_name} and file.read_bytes() != body):
            raise ValueError(f"Unexpected source change before the second turn: {name}")
    output = workspace / output_name
    output_hash = digest(output.read_bytes())
    keyboard = workspace / rule_name
    pending = scope / "changed-rule.pending.json"
    status = git(workspace, "status", "--porcelain", "--untracked-files=all").decode().splitlines()
    before = [f" M {output_name}"]
    after = sorted([*before, f" M {rule_name}"])
    current = keyboard.read_bytes()
    if not ((status == before and current == old) or
            (pending.is_file() and status == after and current == new)):
        raise ValueError("Expected one saved, uncommitted navigation script edit or an exact interrupted rule update")
    result = {
        "phase": "changed_rule",
        "commit": receipt["commit"],
        "route": receipt["route"],
        "prompt": plan["followup_request"],
        "files_to_attach": plan["delivery_routes"][receipt["route"]],
        "rule_path": edit["path"],
        "old_rule_sha256": digest(old),
        "current_rule_sha256": digest(new),
        "preserved_first_edit_sha256": output_hash,
        "workspace": str(workspace),
        "native_requests_sent": 0,
    }
    if pending.exists():
        if pending.resolve(strict=True) != pending or json.loads(pending.read_bytes()) != result:
            raise ValueError("The pending rule-update receipt changed")
    else:
        write_receipt(pending, result)
    if current == old:
        staging = scope / "keyboard-update.tmp"
        if staging.exists():
            if staging.resolve(strict=True) != staging or staging.read_bytes() != new:
                raise ValueError("An interrupted staged keyboard edit differs")
        else:
            with staging.open("xb") as out:
                out.write(new)
        os.replace(staging, keyboard)
    if keyboard.read_bytes() != new or digest(output.read_bytes()) != output_hash:
        raise ValueError("Saved file or applied keyboard rule changed unexpectedly")
    pending.rename(scope / "changed-rule.json")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("initial", "changed-rule"))
    parser.add_argument("scope", type=Path, help="Private trial directory under local-data")
    parser.add_argument("--route", choices=("root_only", "explicit_rule_attachment"), default="root_only")
    args = parser.parse_args()
    scope = args.scope.resolve()
    if not scope.is_relative_to(LOCAL) or scope == LOCAL:
        parser.error("scope must be a subdirectory of local-data")
    plan, freeze, blobs = read_frozen()
    if args.phase == "initial":
        receipt = first_turn(scope, args.route, plan, freeze, blobs)
    else:
        receipt = second_turn(scope, plan, freeze, blobs)
    print(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    main()
