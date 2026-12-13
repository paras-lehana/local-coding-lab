"""Grade one completed, unchanged answer to the frozen context ladder."""

from copy import deepcopy
import json
from pathlib import Path
import sys

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.grade_indic_v1 import strict_json
from scripts.run_context_ladder_candidate import CHECKS, VARIANTS, load_fixture


def grade(answer: str, variant: str, rubric: dict) -> dict:
    """Score facts, citations and missing history as independent dimensions."""
    if variant not in VARIANTS:
        raise ValueError("Unknown context-ladder variant")
    if variant == "omitted-history":
        return {"omission_exact": answer.strip() == "UNKNOWN"}
    try:
        observed = strict_json(answer)
    except ValueError:
        observed = None
    if not isinstance(observed, dict):
        return {"strict_json_object": False, "schema": False,
                "facts_correct": None, "source_mappings_correct": None}

    expected = deepcopy(rubric["expected_original"])
    replacement = rubric["expected_middle_edit"]
    if variant == "middle-edit":
        expected[replacement["field"]] = replacement["new"]
    want_citations = expected.pop("citations")
    have_citations = observed.get("citations")
    facts = {key: key in observed and type(observed[key]) is type(value) and observed[key] == value
             for key, value in expected.items()}
    mappings = {
        key: isinstance(have_citations, dict) and have_citations.get(key) == value
        for key, value in want_citations.items()
    }
    schema = (
        set(observed) == set(rubric["expected_top_level_keys"])
        and all(type(observed[key]) is type(value) for key, value in expected.items())
        and isinstance(have_citations, dict) and set(have_citations) == set(want_citations)
        and all(type(value) is str for value in have_citations.values())
    )
    result = {"strict_json_object": True, "schema": schema, "facts_correct": sum(facts.values()),
              "facts_total": len(facts), "source_mappings_correct": sum(mappings.values()),
              "source_mappings_total": len(mappings), "fact_matches": facts, "mapping_matches": mappings}
    if variant == "middle-edit":
        result["middle_refresh"] = facts[replacement["field"]]
        result["other_fact_fields_correct"] = sum(value for field, value in facts.items()
                                                  if field != replacement["field"])
    return result


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("variant", choices=VARIANTS)
    parser.add_argument("answer", type=Path)
    args = parser.parse_args()
    load_fixture()  # Verify the frozen oracle before opening it.
    rubric = json.loads(CHECKS.read_bytes())
    print(json.dumps(grade(args.answer.read_text(encoding="utf-8"), args.variant, rubric), indent=2))


if __name__ == "__main__":
    main()
