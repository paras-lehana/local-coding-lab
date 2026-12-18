"""Measure the context required by saved editor packets without loading weights."""
from __future__ import annotations

import hashlib
import io
import json
from pathlib import Path
import re
import struct

from scripts import gguf_metadata as gguf
from scripts import measure_copilot_repetition as repetition


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def vocabulary(path: Path) -> tuple[bytes, dict]:
    """Preserve tokenizer fields exactly. Discard tensor descriptors and split routing."""
    with path.open("rb") as source:
        raw = source.read(32 * 1024**2)
    stream = io.BytesIO(raw)
    if stream.read(4) != b"GGUF" or gguf.read_number(stream, "I") != 3:
        raise ValueError("Expected a GGUF v3 prefix")
    tensors = gguf.read_number(stream, "Q")
    count = gguf.read_number(stream, "Q")
    if tensors > 100_000 or not 0 < count <= 10_000:
        raise ValueError("Invalid GGUF header")
    kept, seen = [], set()
    alignment = 32
    for _ in range(count):
        pos = stream.tell()
        key = gguf.read_value(stream, 8, True)
        if key in seen:
            raise ValueError("Duplicate key")
        seen.add(key)
        kind = gguf.read_number(stream, "I")
        value = gguf.read_value(stream, kind, key == "general.alignment")
        if key == "general.alignment":
            alignment = value
        if stream.tell() > len(raw):
            raise ValueError("Incomplete metadata")
        if not key.startswith("split."):
            kept.append(raw[pos:stream.tell()])
    if alignment not in (16, 32, 64, 128, 256):
        raise ValueError("Unexpected alignment")
    if not {"tokenizer.chat_template", "tokenizer.ggml.tokens"} <= seen:
        raise ValueError("Missing tokenizer or template")
    doc = raw[:8] + struct.pack("<QQ", 0, len(kept)) + b"".join(kept)
    doc += bytes(-len(doc) % alignment)
    info = gguf.inspect_stream(io.BytesIO(doc), len(doc), include_tokenizer_fingerprints=True)
    if info["tensor_count"] or info["tensor_data_start"] != len(doc):
        raise ValueError("Unexpected tensor data")
    template = info["tokenizer.chat_template"].encode()
    if not template:
        raise ValueError("Empty chat template")
    fields = info["tokenizer_field_sha256"]
    return doc, {
        "metadata_sha256": digest(raw[:stream.tell()]),
        "vocab_file_sha256": digest(doc),
        "template_sha256": digest(template),
        "tokenizer_fields_sha256": digest(json.dumps(fields, sort_keys=True).encode()),
        "architecture": info["general.architecture"],
    }


def isolate_tokenizer(target: bytes, carrier: bytes | None = None) -> bytes:
    """Only for zero-tensor metadata probes. Verify all target tokenizer bytes again."""
    def fields(doc):
        file = io.BytesIO(doc)
        if file.read(8) != b"GGUF\x03\x00\x00\x00" or gguf.read_number(file, "Q"):
            raise ValueError("Expected a GGUF v3 with no tensors")
        for _ in range(gguf.read_number(file, "Q")):
            start = file.tell()
            key = gguf.read_value(file, 8, True)
            gguf.read_value(file, gguf.read_number(file, "I"), False)
            yield key, doc[start:file.tell()]

    def metadata(doc):
        return gguf.inspect_stream(io.BytesIO(doc), len(doc), include_tokenizer_fingerprints=True,
                                   include_tokenizer_scalars=True)

    original = metadata(target)
    base = metadata(carrier or target)
    for key in ("tokenizer.ggml.model", "tokenizer.ggml.pre"):
        if original.get(key) != base.get(key):
            raise ValueError("Incompatible tokenizer kind")
    rows = [v for k, v in fields(carrier or target)
            if not k.startswith(("tokenizer.", "prism.hadamard."))]
    rows.extend(v for k, v in fields(target) if k.startswith("tokenizer."))
    doc = target[:8] + struct.pack("<QQ", 0, len(rows)) + b"".join(rows)
    doc += bytes(-len(doc) % base.get("general.alignment", 32))
    after = metadata(doc)
    if original["tokenizer_field_sha256"] != after["tokenizer_field_sha256"]:
        raise ValueError("Changed tokenizer metadata")
    return doc


def project(packet: dict) -> dict:
    """Keep the original text messages and schema order for the sizing helper."""
    if not isinstance(packet, dict) or set(packet) - {
        "messages", "tools", "model", "stream", "stream_options", "n",
        "max_completion_tokens", "max_tokens", "temperature", "top_p", "stop",
        "frequency_penalty", "presence_penalty", "parallel_tool_calls",
        "reasoning_budget_tokens", "top_k", "min_p", "seed",
    }:
        raise ValueError("Unexpected request options")
    if any(msg.get("role") not in {"system", "user", "tool", "assistant"}
           or not isinstance(msg.get("content"), (str, type(None)))
           for msg in packet["messages"]):
        raise ValueError("Expected text")
    return {k: packet[k] for k in ("messages", "tools", "parallel_tool_calls") if k in packet}


def schema_markers(packet: dict) -> list[str]:
    """Find a distinctive description fragment for every tool, absent from chat history."""
    history = json.dumps(packet["messages"], ensure_ascii=False)
    functions = [tool["function"] for tool in packet["tools"]]
    selected = []
    for index, fn in enumerate(functions):
        others = functions[:index] + functions[index + 1:]
        haystack = history + " " + json.dumps(others, ensure_ascii=False)
        parts = re.findall(r"[A-Za-z0-9][a-zA-Z0-9 ()_.,;:/+-]{8,}[A-Za-z0-9]",
                           fn.get("description", ""))
        marker = next((s for s in sorted(parts, key=len, reverse=True) if s not in haystack), None)
        if not marker:
            raise ValueError("No distinctive description fragment")
        selected.append(marker)
    return selected


def arms(packet: dict) -> tuple[dict, int]:
    """A two by two diagnostic on exact catalog repeats and tool declarations."""
    original = project(packet)
    selected = {"read_file", "replace_string_in_file"}
    names = [tool["function"]["name"] for tool in packet["tools"]]
    used = {call["function"]["name"] for msg in packet["messages"]
            for call in msg.get("tool_calls", [])}
    if not used <= selected or not selected <= set(names) or len(names) != len(set(names)):
        raise ValueError("This trace cannot use the two-tool control")
    tools = [t for t in packet["tools"] if t["function"]["name"] in selected]
    after = []

    def capture(body):
        after.append(body)
        return None, []

    details = repetition.inspect(original, capture)
    clean = after[1]
    return {"original": original, "first_update": clean,
            "two_tools": dict(original, tools=tools), "both": dict(clean, tools=tools)}, details["repeats"]


def fit(tokens: list[int], slot: int, output: int, input_cap: int | None = None) -> dict:
    """Require per-request space for the entire reply, optionally enforcing a client limit."""
    if not tokens or not all(type(n) is int and n > 0 for n in [*tokens, slot, output]):
        raise ValueError("Missing or invalid counts")
    if input_cap is not None and (type(input_cap) is not int or input_cap <= 0):
        raise ValueError("Bad input ceiling")
    limit = min(slot - output, input_cap if input_cap is not None else slot)
    return {"pass": sum(n <= limit for n in tokens), "requests": len(tokens),
            "worst_margin": limit - max(tokens),
            "first_miss": next((i for i, n in enumerate(tokens, 1) if n > limit), None)}


def main() -> int:
    """Size one saved request without putting prompt text in the shell or output."""
    import argparse
    import subprocess
    import tempfile
    from scripts.grade_indic_v1 import strict_json
    from scripts.check_continue_span import read_regular

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gguf", required=True, type=Path)
    parser.add_argument("--helper", required=True, type=Path, help="Your trusted count executable")
    parser.add_argument("--request", required=True, type=Path)
    parser.add_argument("--scratch", required=True, type=Path)
    parser.add_argument("--slot", required=True, type=int)
    parser.add_argument("--input-cap", type=int)
    parser.add_argument("--compare", action="store_true", help="Compare read/replace Copilot controls")
    args = parser.parse_args()
    try:
        if args.request.stat().st_size > 2**21:
            raise ValueError("Request too large")
        packet = strict_json(read_regular(args.request).decode("utf8"))
        fields = [k for k in ("max_tokens", "max_completion_tokens") if k in packet]
        if len(fields) != 1:
            raise ValueError("Give the output limit exactly once")
        output = packet[fields[0]]
        controls = arms(packet)[0] if args.compare else {"original": project(packet)}
        data = []
        for variant in controls.values():
            markers = schema_markers(variant)
            checked = dict(variant, checks={"schemas": markers})
            data.append(json.dumps(checked, ensure_ascii=False).encode() + b"\n")
        doc, pin = vocabulary(args.gguf)
        with tempfile.TemporaryDirectory(dir=args.scratch.resolve(strict=True)) as tmp:
            target = Path(tmp) / "vocab.gguf"
            target.write_bytes(doc)
            result = subprocess.run([str(args.helper.resolve(strict=True)), str(target)],
                                    input=b"".join(data), capture_output=True, check=True, timeout=60)
        summary = {}
        for label, raw in zip(controls, result.stdout.splitlines(), strict=True):
            row = strict_json(raw.decode())
            expected = len(controls[label]["tools"])
            if row.get("schemas") != expected or row.get("tool_names_found") != expected:
                raise ValueError("Tool delivery could not be confirmed")
            summary[label] = dict(tokens=row["tokens"], tools=expected,
                                  **fit([row["tokens"]], args.slot, output, args.input_cap))
        print(json.dumps(dict(profile=pin, output=output, results=summary)))
        return 0 if summary["original"]["pass"] else 1
    except (OSError, ValueError, subprocess.SubprocessError, KeyError, TypeError, AttributeError):
        parser.error("Check your files, supported text template, tool descriptions and budgets")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
