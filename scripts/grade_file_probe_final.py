"""Grade the final reply to the frozen six-file tool fixture from a wire receipt."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.grade_indic_v1 import read_json, strict_json


CHECKS = Path(__file__).resolve().parents[1] / "benchmarks/checks/file-probe-v1.json"
TOOL_MARKUP = re.compile(r"<tool_call>|<function=[^>\r\n]+>|<\|tool_call>|<tool_call\|>")


def grade_final(
    content: str, finish_reason: str | None, tool_call_count: int, delivered_paths: list[str],
) -> dict:
    """Use only displayed content and previously verified file returns."""
    if not isinstance(content, str) or type(tool_call_count) is not int or tool_call_count < 0:
        raise ValueError("Expected displayed text and a nonnegative structured call count")
    if finish_reason is not None and not isinstance(finish_reason, str):
        raise ValueError("Expected a terminal reason string or null")
    rubric, rubric_sha256 = read_json(CHECKS)
    if not isinstance(delivered_paths, list) or any(not isinstance(p, str) for p in delivered_paths):
        raise ValueError("Expected a list of verified fixture paths")
    delivered = set(delivered_paths)
    if not delivered <= set(rubric["required_reads"]):
        raise ValueError("Verified paths must belong to the frozen file fixture")

    result = {
        "finish_reason": finish_reason,
        "structured_tool_calls": tool_call_count,
        "visible_output_bytes": len(content.encode("utf-8")),
        "verified_delivered_paths": sorted(delivered),
        "rubric_sha256": rubric_sha256,
        "grade": None,
    }
    if finish_reason not in {"stop", "tool_calls"}:
        return result | {"status": "incomplete"}
    if tool_call_count or finish_reason == "tool_calls":
        return result | {"status": "structured_tool_call"}
    if not content.strip():
        return result | {"status": "empty_final"}

    try:
        answer = strict_json(content)
    except ValueError:
        status = "visible_tool_markup" if TOOL_MARKUP.search(content) else "invalid_final_json"
        return result | {"status": status}
    if not isinstance(answer, dict):
        return result | {"status": "wrong_final_json_shape"}

    facts = rubric["expected_facts"]
    expected_sources = rubric["expected_sources"]
    citations = answer.get("sources")
    claims = answer.get("read_files")
    fact_matches = {
        key: key in answer and type(answer[key]) is type(expected) and answer[key] == expected
        for key, expected in facts.items()
    }
    citation_types_match = (
        isinstance(citations, dict)
        and set(citations) == set(expected_sources)
        and all(type(citations[k]) is type(v) for k, v in expected_sources.items())
    )
    valid_inventory = (
        isinstance(claims, list) and all(isinstance(p, str) for p in claims)
        and claims == sorted(set(claims))
    )
    schema_matches = (
        set(answer) == set(facts) | {"sources", "read_files"}
        and all(type(answer[k]) is type(v) for k, v in facts.items())
        and citation_types_match and valid_inventory
    )
    citation_map = citations if isinstance(citations, dict) else {}
    positive_sources = {k: v for k, v in expected_sources.items() if v is not None}
    grade = {
        "strict_schema": schema_matches,
        "facts_ok": sum(hit for key, hit in fact_matches.items() if key != "source_mode"),
        "facts_total": len(facts) - 1,
        "reported_source_mode_correct": fact_matches["source_mode"],
        "verified_citations_ok": sum(
            citation_map.get(k) == path and path in delivered and fact_matches[k]
            for k, path in positive_sources.items()
        ),
        "verified_citations_total": len(positive_sources),
        "exact_inventory": claims == sorted(delivered),
        "absence_citation_is_null": "api_key" in citation_map and citation_map["api_key"] is None,
    }
    return result | {"status": "graded_json_object", "grade": grade}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receipt", type=Path)
    args = parser.parse_args()
    try:
        receipt, receipt_sha256 = read_json(args.receipt)
        result = grade_final(
            receipt["content"], receipt["finish_reason"], receipt["structured_tool_calls"],
            receipt["verified_delivered_paths"],
        )
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result | {"receipt_sha256": receipt_sha256}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
