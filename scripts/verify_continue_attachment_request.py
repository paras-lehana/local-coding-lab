"""Build or verify the frozen read-only editor request before comparing answers."""

import argparse
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "benchmarks/fixtures/router-v1"
EVIDENCE = ROOT / "reports/2026-12-13-continue-four-attachment-wire-comparison.json"
FILES = (
    "src/config_loader.py",
    ".claude/CLAUDE.md",
    ".github/instructions/v2/python.md",
    "docs/config-contract.md",
)
QUESTION = (
    "Using the four attachments, identify the active and superseded Python rules. "
    "Explain three bugs in merge_config involving False or 0, unknown override keys, "
    "and ownership of nested data. What should tests check under the active rule? "
    "Cite exact paths, list the sources you received, and keep it under 250 words. "
    "Do not edit files."
)
SYSTEM = "Answer the read-only question using the supplied synthetic sources."


def digest(data):
    return hashlib.sha256(data).hexdigest()


def make_request(model):
    evidence = json.loads(EVIDENCE.read_bytes())
    blocks = []
    for name in FILES:
        source = (FIXTURE / name).read_bytes()
        if digest(source) != evidence["common_attachments"][name]["sha256"]:
            raise ValueError(f"The frozen source changed: {name}")
        blocks.append(f"```{name}\n{source.decode('utf-8')}\n```\n\n")
    labels = " ".join(Path(name).name for name in FILES)
    latest = "".join(blocks) + f"{labels}  {QUESTION}"
    if digest(latest.encode("utf-8")) != evidence["profiles"][0]["latest_user_text_sha256"]:
        raise ValueError("The assembled user message differs from the pinned capture")
    return {
        "model": model,
        "messages": [{"role": "system", "content": SYSTEM}, {"role": "user", "content": latest}],
        "max_tokens": 1024,
        "temperature": 0,
        "top_p": 0.95,
        "top_k": 20,
        "min_p": 0,
        "seed": 73,
        "stream": True,
        "stream_options": {"include_usage": True},
        "cache_prompt": False,
    }


def unique_fields(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate JSON request field")
    return result


def mismatched_fields(expected, wire):
    actual = json.loads(wire, object_pairs_hook=unique_fields)
    if not isinstance(actual, dict):
        raise ValueError("Expected a JSON request object")
    differences = []
    for field in sorted(expected.keys() | actual.keys()):
        if field not in expected or field not in actual:
            differences.append(field)
        elif json.dumps(expected[field], sort_keys=True) != json.dumps(actual[field], sort_keys=True):
            differences.append(field)
    return differences


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", help="Exact expected model alias")
    parser.add_argument("--capture", type=Path, help="Actual request body from a wire recorder")
    args = parser.parse_args()
    expected = make_request(args.model)
    if args.capture is None:
        print(json.dumps(expected, indent=2))
        return 0
    raw = args.capture.read_bytes()
    differences = mismatched_fields(expected, raw)
    print(json.dumps({"capture_sha256": digest(raw), "matched": not differences, "differences": differences}))
    return int(bool(differences))


if __name__ == "__main__":
    raise SystemExit(main())
