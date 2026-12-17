"""Estimate the token budget of a local Continue request without inference.

Use the tested Qwen4 Q4_K_M GGUF's first shard or its literal Jinja
template and the pinned Qwen4 compatibility tokenizer. Nothing is sent
to a service. The tool prints aggregate counts only.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
import hashlib
import json
import os
from pathlib import Path
from typing import Callable

from scripts.check_continue_span import read_regular
from scripts.grade_indic_v1 import strict_json

TEMPLATE_SHA = "fa5c7fb06ab489f810663114f507c0473460162d89721c3b6b85081a1b65da4f"
TOKENIZER_SHA = "acfb8b5f1aefe5b6705cb33f4bd82e0525efcd6c26658f26a15397696983262e"
REVISION = "c93e56b88723044caa5fb44d752795e41f7a0cc8"
MODEL_HEADER = "3541f3a49fa532033534566924d059f408365636fb0bb7e43743e3a1868e972c"


def sha(data: bytes) -> str:
    """Hash exact bytes for reproducibility."""
    return hashlib.sha256(data).hexdigest()


def read_template(path: Path) -> bytes:
    """Extract the known chat template without opening any tensor shards."""
    if path.stat().st_size > 12_000_000:
        raise ValueError("Expected the small first header shard or template")
    content = read_regular(path)
    if sha(content) == MODEL_HEADER:
        from scripts import gguf_metadata

        content = gguf_metadata.inspect(path)["tokenizer.chat_template"].encode()
    if sha(content) != TEMPLATE_SHA:
        raise ValueError("Unsupported Qwen4 template or first shard")
    return content


def normalize(packet: dict) -> list[dict]:
    """Decode function argument JSON for the specific compatibility template."""
    if not isinstance(packet, dict) or not isinstance(packet.get("messages"), list):
        raise ValueError("Expected a chat completion request")
    if not packet["messages"]:
        raise ValueError("Missing messages")
    if any(key in packet for key in (
        "reasoning_effort", "enable_thinking", "chat_template_kwargs",
        "response_format", "grammar", "tool_choice", "chat_template",
    )):
        raise ValueError("Only the tested default template settings are supported")
    messages = deepcopy(packet["messages"])
    for msg in messages:
        if msg.get("role") not in {"system", "user", "assistant", "tool"}:
            raise ValueError("Unsupported role")
        if not isinstance(msg.get("content"), (str, type(None))):
            raise ValueError("Only text messages are supported")
        for call in msg.get("tool_calls", []):
            fn = call["function"]
            if isinstance(fn["arguments"], str):
                fn["arguments"] = strict_json(fn["arguments"])
            if not isinstance(fn["arguments"], dict):
                raise ValueError("Expected a JSON object for each function")
    return messages


def build_counter(template_path: Path, tokenizer_path: Path) -> Callable:
    """Use pinned data with a restricted template and no remote Python code."""
    source = read_template(template_path).decode("utf8")
    if tokenizer_path.stat().st_size != 13_305_274:
        raise ValueError("Unexpected tokenizer size")
    tokenizer_data = read_regular(tokenizer_path)
    if sha(tokenizer_data) != TOKENIZER_SHA:
        raise ValueError("Unsupported compatibility tokenizer")
    os.environ["TOKENIZERS_PARALLELISM"] = "false"
    import jinja2
    import tokenizers
    from jinja2.sandbox import ImmutableSandboxedEnvironment

    if (jinja2.__version__, tokenizers.__version__) != ("3.1.6", "0.22.2"):
        raise ValueError("Use the calibrated Jinja2 and tokenizers versions")
    tokenizer = tokenizers.Tokenizer.from_str(tokenizer_data.decode("utf8"))
    engine = ImmutableSandboxedEnvironment(trim_blocks=True, lstrip_blocks=True)

    def reject(_: str) -> None:
        raise ValueError("The pinned template rejected this request")

    engine.globals["raise_exception"] = reject
    engine.filters["tojson"] = lambda x, **kw: json.dumps(
        x, ensure_ascii=False, **kw
    )
    # Generation masks are unused. Retain both whitespace boundaries.
    source = source.replace("{%- generation -%}", "{%- if true -%}")
    source = source.replace("{%- endgeneration -%}", "{%- endif -%}")
    template = engine.from_string(source)

    def count(packet: dict) -> tuple[bytes, list[int]]:
        text = template.render(
            messages=normalize(packet), tools=packet.get("tools"),
            add_generation_prompt=True,
        )
        return text.encode(), tokenizer.encode(text, add_special_tokens=False).ids

    return count


def estimate(counter: Callable, packet: dict, context: int) -> dict:
    """Return counts and private audit digests for a single rendered request."""
    reserve = packet.get("max_tokens")
    if type(context) is not int or context <= 0:
        raise ValueError("Context must be a positive token count")
    if type(reserve) is not int or reserve <= 0:
        raise ValueError("Supply a request with a positive max_tokens")
    prompt, ids = counter(packet)
    return {
        "context": context, "input_tokens": len(ids), "output_budget": reserve,
        "remaining": context - len(ids) - reserve,
        "render_sha256": sha(prompt),
        "token_vector_sha256": sha(json.dumps(ids, separators=(",", ":")).encode()),
    }


def main() -> int:
    """Inspect a saved JSON request locally and print no source content."""
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("request", type=Path)
    cli.add_argument("--context", required=True, type=int)
    cli.add_argument("--template", type=Path, required=True)
    cli.add_argument("--tokenizer", type=Path, required=True)
    args = cli.parse_args()
    try:
        packet = strict_json(read_regular(args.request).decode("utf8"))
        counter = build_counter(args.template, args.tokenizer)
        result = estimate(counter, packet, args.context)
    except ImportError:
        cli.error("Requires Jinja2 3.1.6 and tokenizers 0.22.2")
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        cli.error("Check the pinned template, tokenizer and text request settings")
    print(json.dumps({k: v for k, v in result.items() if not k.endswith("sha256")}))
    return 0 if result["remaining"] >= 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
