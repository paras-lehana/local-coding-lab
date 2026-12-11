"""Stage the exact reviewed Canvas save for grading in an isolated browser."""
import argparse
import json
import math
from pathlib import Path
from tempfile import mkdtemp

from prepare_canvas_navigator_trial import LOCAL, ROOT, digest, read_frozen, write_receipt
from record_canvas_navigator_evidence import read_wire

MAX_SCRIPT_BYTES = 100_000
ORACLE = ROOT / "benchmarks/checks/verify_canvas_navigator_fixture.py"


def grade_source(scope, phase, reviewed_sha256, plan, freeze, blobs):
    evidence_path = scope / f"{phase}-wire-evidence.json"
    capture = read_wire(evidence_path)
    evidence = json.loads(capture)
    snapshot = scope / f"{phase}-navigator.saved.js"
    if snapshot.stat().st_size > MAX_SCRIPT_BYTES:
        raise ValueError("Canvas script exceeds the grading input limit")
    source = read_wire(snapshot)
    source_hash = digest(source)
    if source_hash != reviewed_sha256 or source_hash != evidence["saved_script_sha256"]:
        raise ValueError("Saved script differs from the reviewed and recorded bytes")
    if not source:
        raise ValueError("The saved script is empty")
    source.decode("utf-8")

    rule = plan["followup_operator_edit"]["path"]
    expected_rule = freeze["fixture_sha256"][rule] if phase == "initial" else freeze["changed_keyboard_sha256"]
    if (evidence["phase"] != phase or evidence["current_rule_sha256"] != expected_rule
            or evidence["delivery_route"] not in plan["delivery_routes"]):
        raise ValueError("The phase, rule revision or delivery route differs from the frozen trial")
    window = evidence["recorded_wire_window_seconds"]
    if (not evidence["visible_final_observed"] or not math.isfinite(window)
            or not 0 <= window <= plan["per_turn_deadline_seconds"]):
        raise ValueError("Only a completed capture within the wire deadline can proceed")

    earlier_hash = None
    if phase == "changed-rule":
        earlier_capture = read_wire(scope / "initial-wire-evidence.json")
        earlier = json.loads(earlier_capture)
        earlier_script = read_wire(scope / "initial-navigator.saved.js")
        transition = json.loads(read_wire(scope / "changed-rule.json"))
        if (earlier["phase"] != "initial" or earlier["model"] != evidence["model"]
                or earlier["delivery_route"] != evidence["delivery_route"]
                or earlier["wire_scope"] != evidence["wire_scope"]
                or earlier["wire_requests"][-1]["request_number"] + 1
                != evidence["wire_requests"][0]["request_number"]
                or earlier["current_rule_sha256"] != freeze["fixture_sha256"][rule]
                or earlier["saved_script_sha256"] != digest(earlier_script)
                or transition["preserved_first_edit_sha256"] != earlier["saved_script_sha256"]
                or transition["current_rule_sha256"] != expected_rule):
            raise ValueError("The follow-up does not match the first capture and operator transition")
        earlier_hash = digest(earlier_capture)

    html = blobs["index.html"]
    return {
        "schema_version": 1,
        "phase": phase,
        "model": evidence["model"],
        "delivery_route": evidence["delivery_route"],
        "plan_sha256": freeze["plan_sha256"],
        "browser_oracle_sha256": digest(ORACLE.read_bytes()),
        "assets_sha256": {"index.html": digest(html), "navigator.js": source_hash},
        "wire_evidence_sha256": digest(capture),
        "earlier_wire_evidence_sha256": earlier_hash,
        "wire_window_seconds": window,
        "current_rule_sha256": expected_rule,
        "active_east_key": "ArrowRight" if phase == "initial" else "d",
        "fresh_rule_read_verified": evidence["current_rule_verified_fresh_read"],
        "rule_attached": evidence["current_rule_seen_via_attachment"],
        "changed_expected_file": evidence["saved_script_changed_from_turn_start"],
        "unexpected_workspace_changes": evidence["unexpected_workspace_changes"],
        "browser_execution": "pending",
    }, html, source


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("initial", "changed-rule"))
    parser.add_argument("scope", type=Path, help="Existing private trial with sealed editor evidence")
    parser.add_argument("--reviewed-script-sha256", required=True, help="Digest of the exact script after source review")
    args = parser.parse_args()
    scope = args.scope.resolve(strict=True)
    if scope == LOCAL or not scope.is_relative_to(LOCAL):
        parser.error("The trial scope must be under local-data")
    plan, freeze, blobs = read_frozen()
    try:
        receipt, html, source = grade_source(scope, args.phase, args.reviewed_script_sha256, plan, freeze, blobs)
    except (OSError, ValueError, KeyError) as exc:
        parser.error(str(exc))
    output = scope / f"browser-grade-{args.phase}"
    if output.exists() or output.is_symlink():
        parser.error("The prepared grade input already exists")
    staging = Path(mkdtemp(prefix=f".browser-grade-{args.phase}-", dir=scope))
    for name, data in (("index.html", html), ("navigator.js", source)):
        with (staging / name).open("xb") as target:
            target.write(data)
    write_receipt(staging / "manifest.json", receipt)
    staging.rename(output)
    print(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    main()
