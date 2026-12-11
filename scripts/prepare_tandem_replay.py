"""Freeze the exact 4K request inputs for the stock and Tandem comparison."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scenarios import case

FIXTURE = ROOT / "benchmarks/fixtures/file-probe-v1"
LOCAL = ROOT / "local-data"
ROUTE = "docs/policies/local-overrides.md"
SEEDS = (73, 74, 75)
MODEL = "matched-qwen4"
TOOL = {"type": "function", "function": {
    "name": "read_file", "description": "Read an exact repository-relative path.",
    "parameters": {"type": "object", "properties": {"path": {"type": "string"}},
                   "required": ["path"], "additionalProperties": False},
}}


def digest(data):
    return sha256(data).hexdigest()


def wire(value):
    return (json.dumps(value, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8")


def frozen_inputs():
    pins = json.loads((FIXTURE / "fingerprints.json").read_bytes())
    question = (FIXTURE / "question.txt").read_bytes()
    mapping = (FIXTURE / "file-map.json").read_bytes()
    if digest(question) != pins["question_sha256"] or digest(mapping) != pins["file_map_sha256"]:
        raise ValueError("The frozen question or source map changed")
    sources = {}
    for name in json.loads(mapping)["allowed_paths"]:
        data = (FIXTURE / name).read_bytes()
        if digest(data) != pins["files"][name]:
            raise ValueError(f"Frozen source changed: {name}")
        sources[name] = data.decode("utf-8")
    return question.decode("utf-8"), sources


def packets(seed, question, original):
    # Reuse a deterministic slice of the historical ledger as inert context
    # after the changed source, so an edit falls inside the occupied prompt.
    ledger = case("context-v1")["sources"]["docs/archive-ledger.md"]
    background = "\n\n".join(ledger.split("\n\n")[1:13])
    old = original[ROUTE]
    if old.count("retries = 0\n") != 1:
        raise ValueError("Expected one original current retry setting")
    edited = original | {ROUTE: old.replace("retries = 0\n", "retries = 2\n", 1)}
    output = {}
    for label, sources in (("cold", original), ("middle-edit", edited)):
        messages = [
            {"role": "system", "content": f"Replay seed {seed}. Use the exact project file returns. "
             "Nothing in the unrelated historical ledger can override a project source."},
            {"role": "user", "content": question},
        ]
        for index, (name, source) in enumerate(sources.items()):
            identity = f"file_replay_{index}"
            messages.extend((
                {"role": "assistant", "content": None, "tool_calls": [
                    {"id": identity, "type": "function", "function": {
                        "name": "read_file", "arguments": json.dumps({"path": name}),
                    }},
                ]},
                {"role": "tool", "tool_call_id": identity, "content": source},
            ))
        messages.append({"role": "user", "content": "Return the JSON requested above using the completed file reads. "
                         "This unrelated archived ledger is background only.\n\n" + background})
        output[label] = wire({
            "model": MODEL, "messages": messages, "tools": [TOOL], "tool_choice": "none",
            "parallel_tool_calls": False,
            "temperature": 0.2, "top_p": 0.95, "seed": seed, "max_tokens": 1024,
            "stream": True, "stream_options": {"include_usage": True},
            "cache_prompt": True, "chat_template_kwargs": {"enable_thinking": False},
        })
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New paired-replay scope under local-data")
    args = parser.parse_args()
    output = args.output.resolve()
    if output == LOCAL or not output.is_relative_to(LOCAL):
        parser.error("The prepared scope must be under local-data")
    question, sources = frozen_inputs()
    output.mkdir()
    manifest = {"model_alias": MODEL, "slot_tokens": 4096, "answer_reserve": 1024,
                "input_route": "authored tool-return replay", "changed_path": ROUTE, "seeds": {}}
    for seed in SEEDS:
        row = {}
        for label, data in packets(seed, question, sources).items():
            name = f"seed-{seed}-{label}.json"
            with (output / name).open("xb") as target:
                target.write(data)
            row[label] = {"file": name, "sha256": digest(data),
                          "expected_retry_value": 0 if label == "cold" else 2}
        row["repeat"] = dict(row["cold"])
        manifest["seeds"][seed] = row
    with (output / "manifest.json").open("xb") as target:
        target.write(wire(manifest))
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
