"""Estimate the size of one private Copilot Chat Completions body for Qwen4.

Only aggregate counts are printed. This does not contact a model or VS Code.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Callable

from scripts import measure_qwen4_request as base


def measure(counter: Callable, request: dict, context: int, input_limit: int) -> dict:
    """Preserve the actual request and account for both common output-limit fields."""
    if not isinstance(request, dict):
        raise ValueError("Expected an object")
    if type(input_limit) is not int or type(context) is not int or not 0 < input_limit <= context:
        raise ValueError("Check the context and provider input budget")
    keys = [k for k in ("max_tokens", "max_completion_tokens") if k in request]
    if len(keys) != 1:
        raise ValueError("Expected one explicit output limit")
    tools = request.get("tools", [])
    if not isinstance(tools, list):
        raise ValueError("Expected a list of functions")
    for tool in tools:
        if not (isinstance(tool, dict) and tool.get("type") == "function"
                and isinstance(tool.get("function"), dict)
                and isinstance(tool["function"].get("name"), str)):
            raise ValueError("Expected OpenAI-style function tools")
    packet = request.copy()
    packet["max_tokens"] = packet.pop(keys[0])
    result = base.estimate(counter, packet, context)
    if result["output_budget"] + input_limit > context:
        raise ValueError("Configured input and output exceed the slot")
    # Removing schemas does not remove instructions already in the messages.
    # This counterfactual is only a sizing diagnostic. Do not submit it.
    _, stripped_ids = counter(dict(packet, tools=[]))
    return dict(result, output_field=keys[0], input_limit=input_limit,
                input_margin=input_limit - result["input_tokens"],
                tools=len(tools), without_tools=len(stripped_ids),
                schema_delta=result["input_tokens"] - len(stripped_ids))


def main() -> int:
    """Show aggregate numbers for the supported Qwen4 template and tokenizer."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("request", type=Path, help="Private JSON request body")
    parser.add_argument("--template", type=Path, required=True)
    parser.add_argument("--tokenizer", type=Path, required=True)
    parser.add_argument("--context", type=int, required=True)
    parser.add_argument("--input-limit", type=int, required=True)
    args = parser.parse_args()
    try:
        packet = base.strict_json(base.read_regular(args.request).decode("utf-8"))
        count = base.build_counter(args.template, args.tokenizer)
        result = measure(count, packet, args.context, args.input_limit)
    except (OSError, ValueError, TypeError, KeyError, AttributeError, ImportError):
        parser.error("Check the pinned Qwen4 files, runtime, text request and budgets")
    print(json.dumps({k: v for k, v in result.items() if not k.endswith("sha256")}))
    return 0 if result["input_margin"] >= 0 and result["remaining"] >= 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
