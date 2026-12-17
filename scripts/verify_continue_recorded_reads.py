"""Verify the four Continue UI replays against their original Q8 responses."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "reports/2026-12-17-qwen35-0p8b-prior-answer-format-native.json"
OBSERVED = ROOT / "reports/2026-12-18-continue-provisional-file-answer.json"
TARGET = "logs/आज.txt"
MISSING_MESSAGE = (
    f'read_file failed with the message: File "{TARGET}" does not exist or is not accessible. '
    'You might want to check the path and try again.\n\nPlease try something else or request further instructions.'
)


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def require(condition: bool, label: str) -> None:
    if not condition:
        raise ValueError(label)


def verify(report: dict) -> list[dict]:
    """Reject incomplete pairs, altered responses or a visibility claim without a screen sample."""
    require(report["kind"] == "recorded-continue-client-only" and report["schema"] == 1, "scope")
    require(report["model_scores_added"] == report["native_attempts_added"] == 0, "model credit")
    archived = SOURCE.read_bytes()
    require(report["native_evidence_sha256"] == sha(archived), "archive identity")
    require(report["native_profile"] == "original-required-q8", "weight pack")
    history = json.loads(archived)["profiles"][report["native_profile"]]["cases"]
    observations = report["observations"]
    expected = {(s, p) for s in ("missing", "changed") for p in ("pass", "suppress")}
    require(len(observations) == 4 and {(r["state"], r["arm"]) for r in observations} == expected, "pairs")
    for field in ("controller_sha256", "editor_exe_sha256"):
        require(len({r[field] for r in observations}) == 1, "common " + field)
    require(len({r["private_receipt_sha256"] for r in observations}) == 4, "distinct sessions")
    results = []
    for row in observations:
        state, arm = row["state"], row["arm"]
        changed = state == "changed"
        case = history["plain-" + state]
        require(row["version"] == "2.0.0" and row["approved_path"] == case["read_path"] == TARGET, "target")
        require(case["pre_read_text_with_tool"] and case["prior_marker_in_first_response"], "old marker")
        require(row["original_response_sha256"] == [c["hashes"]["response"] for c in case["calls"]],
                "source replies")
        files = {"logs/today.txt": sha(b"marker=pepper-407\n"),
                 "लोग्स/आज.टेक्स्ट": sha(b"marker=mint-861\n")}
        if changed:
            files[TARGET] = sha(b"marker=peach-562\n")
        require(row["source_sha256"] == files and row["fixture_matches"], "source integrity")
        require(row["debugger_closed"] and row["loopback_closed"] and not row["other"], "shutdown")
        first, last = row["recorded_requests"]
        require(first["roles"] == ["system", "user"]
                and last["roles"] == first["roles"] + ["assistant", "tool"], "request sequence")
        require(first["tools"] == last["tools"] == ["read_file", "edit_existing_file"], "offered tools")
        require(last["tool_id_matched"] and not last["decoy"], "tool identity")
        require(last["exact_tool_bytes"] is changed and last["reported_missing"] is not changed, "wire result")
        if changed:
            require(last["content_sha256"] == files[TARGET] == case["return_digest"], "source bytes")
        else:
            require(last["named_target"] and last["content_sha256"] == sha(MISSING_MESSAGE.encode())
                    and last["content_sha256"] != case["return_digest"], "ambiguous read error")

        phases = ["before-tool", "tool", "before-final", "after"]
        require([v["phase"] for v in row["views"]] == phases, "sample order")
        old = int(arm == "pass")
        for view in row["views"]:
            end = int(view["phase"] == "after")
            # The user's prompt already contains the literal null.
            expected_counts = {"old": old, "current": end * changed, "absent": 1 + end * (not changed)}
            text_counts = dict(old=view["old"], current=view["new"], absent=view["nulls"])
            require(text_counts == view["in_view"] == expected_counts, "visible marker counts")
        require(row["final_displayed"] and last["assistant_kept_old"] is bool(old), "follow-up history")
        results.append(dict(state=state, policy=arm, old_visible_after=bool(old),
                            old_in_follow_up=last["assistant_kept_old"], source_exact=changed))
    return results


if __name__ == "__main__":
    print(json.dumps(verify(json.loads(OBSERVED.read_bytes())), indent=2))
