"""Prepare matched citation-format requests from the pinned context fixture."""

from argparse import ArgumentParser
import json
from pathlib import Path
import sys

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.run_context_ladder_candidate import load_fixture


FACT_TYPES = {
    "service": "string",
    "healthPath": "string",
    "region": "string",
    "retryLimit": "integer",
    "enabled": "boolean",
    "archiveTag": "string",
    "apiKey": ["string", "null"],
}


def object_schema(properties):
    return {
        "type": "object",
        "properties": properties,
        "required": list(properties),
        "additionalProperties": False,
    }


def response_format(facts, path_choices=False):
    """Every citation has the same options, with no expected field mapping."""
    paths = sorted(block["path"] for block in facts["blocks"].values())
    citations = {
        key: {"type": "string", "enum": paths} if path_choices else {"type": "string"}
        for key in FACT_TYPES if key != "apiKey"
    }
    properties = {key: {"type": spec} for key, spec in FACT_TYPES.items()}
    properties["citations"] = object_schema(citations)
    return {
        "type": "json_schema",
        "json_schema": {"name": "source_citations", "schema": object_schema(properties)},
    }


def prepare(cold, changed, omission):
    facts, _, pins = load_fixture()
    if any("response_format" in request for request in (cold, changed, omission)):
        raise ValueError("Expected original requests without an output constraint")
    if (cold.get("cache_prompt") is not False or omission.get("cache_prompt") is not False
            or type(changed.get("cache_prompt")) is not bool):
        raise ValueError("Expected cold and omitted controls with caching disabled")
    changed = changed | {"cache_prompt": False}
    cold_text = cold["messages"][-1]["content"]
    for block in facts["blocks"].values():
        if cold_text.count(block["text"]) != 1 or cold_text.count(block["path"]) != 1:
            raise ValueError("Expected each exact supplied source once")
    edit = facts["middle_edit"]
    edited_message = cold["messages"][-1] | {"content": cold_text.replace(edit["old"], edit["new"], 1)}
    expected_edit = cold | {"messages": [*cold["messages"][:-1], edited_message]}
    if cold_text.count(edit["old"]) != 1 or edit["new"] in cold_text or changed != expected_edit:
        raise ValueError("Expected one exact edit at fixed sampling and cache settings")
    if omission["messages"] != [{"role": "user", "content": facts["omitted_prompt"]}]:
        raise ValueError("Expected a source-free omission request")
    shape = response_format(facts)
    choices = response_format(facts, path_choices=True)
    return {
        "fixture": pins,
        "requests": {
            "omitted-history": omission,
            "cold": cold,
            "shape": cold | {"response_format": shape},
            "paths": cold | {"response_format": choices},
            "middle-edit": changed | {"response_format": choices},
        },
    }


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("cold", "changed", "omission"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    inputs = (json.loads(path.read_bytes()) for path in (args.cold, args.changed, args.omission))
    print(json.dumps(prepare(*inputs), indent=2))


if __name__ == "__main__":
    main()
