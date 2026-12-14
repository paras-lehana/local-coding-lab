"""Check the HotRod HTTP route against the frozen Qwen4 tool-history packets."""

import argparse
import json
from pathlib import Path
import sys
import threading

from .verify_hotrod_http_prompt import compare_vector, digest, send


CASES = ("cold-auto", "cold-none", "cold-none-no-catalog", "cold-none-final-cue",
         "warm-auto", "warm-none", "warm-none-no-catalog", "warm-none-final-cue")
CALL_PATHS = ("AGENTS.md", ".github/copilot-instructions.md")


def sse(response):
    content, calls, reasons = [], {}, []
    for line in response.splitlines():
        if not line.startswith(b"data: {"):
            continue
        for choice in json.loads(line[6:]).get("choices", []):
            if choice.get("finish_reason"):
                reasons.append(choice["finish_reason"])
            delta = choice.get("delta", {})
            content.append(delta.get("content") or "")
            for call in delta.get("tool_calls", []):
                record = calls.setdefault(call["index"], {"id": "", "name": "", "arguments": ""})
                record["id"] += call.get("id") or ""
                for key, value in call.get("function", {}).items():
                    record[key] += value or ""
    return "".join(content), [calls[index] for index in sorted(calls)], reasons


def replay(args):
    sys.path.append(str(args.dependencies))
    sys.path.insert(0, str(args.source))
    from serve import server
    import strata_tokenizer

    def load(path):
        return json.loads(path.read_bytes())

    vocab = load(args.tokenizer / "vocab.json")
    tokens = [None] * len(vocab)
    for text, index in vocab.items():
        tokens[index] = text
    del vocab
    merges = (args.tokenizer / "merges.txt").read_text(encoding="utf-8").split("\n")
    types = load(args.tokenizer / "token_type.json")
    tok = strata_tokenizer.Tokenizer(tokens, merges, types)
    source_report = load(args.reference)
    saved = args.answer.read_bytes()

    class Capture(server.Service):
        def render_prompt(self, messages, tools, kwargs):
            render = super().render_prompt(messages, tools, kwargs)
            self.last_text = render
            self.last_tools = [tool["name"] for tool in tools or []]
            return render

    archive_first = args.first_request.read_bytes()
    model = json.loads(archive_first)["model"]
    draft = "Replay fixture.</think>\n\n" + saved.decode("utf-8")
    engine = server.MockEngine(tok, draft, max_context=4096)
    svc = Capture(engine, tok, server.ChatTemplate(args.tokenizer / "chat_template.jinja"), model_name=model)
    svc.model_arch = "qwen4exp"
    result = {"archive_final_sha256": digest(saved), "native_generation_requests": 0,
              "file_tools_executed": 0, "cases": {}, "tool_stream_probes": {}}
    vectors = {}
    with server.Server(("127.0.0.1", 0), server.make_handler(svc)) as httpd:
        thread = threading.Thread(target=httpd.serve_forever, daemon=True)
        thread.start()
        try:
            for key in ("warm-primer", *CASES):
                request = (args.requests / f"{key}.json").read_bytes()
                if key == "warm-primer":
                    expected_sha = source_report["warm_primer_request_sha256"]
                    stock_name = "warm-primer"
                else:
                    condition, stock_name = key.split("-", 1)
                    expected_sha = source_report["staged_request_pins"][condition][stock_name]["request_sha256"]
                assert digest(request) == expected_sha
                status, response, seconds = send(httpd.server_port, request)
                assert status == 200 and b"data: [DONE]" in response
                final, calls, reasons = sse(response)
                assert not calls
                before = json.loads(request)
                fixture_bodies = [msg["content"] for msg in before["messages"] if msg["role"] == "tool"]
                body_checks = [{"path": json.loads(body)["path"], "sha256": digest(body.encode("utf-8")),
                                "exact_body_delivered_in_render": body in svc.last_text}
                               for body in fixture_bodies]
                if key != "warm-primer":
                    assert final.strip() == saved.decode("utf-8").strip() and reasons == ["stop"]
                ids = engine.last_prompt
                vectors[key] = ids
                stock = load(args.packets / f"{stock_name}.ids")
                assert len(stock) == source_report["rows"][stock_name]["input_tokens"]
                assert compare_vector(stock, stock)["actual_vector_sha256"] == source_report["rows"][stock_name]["token_vector_sha256"]
                result["cases"][key] = compare_vector(ids, stock) | {
                    "request_sha256": digest(request), "hotrod_render_sha256": digest(svc.last_text.encode("utf-8")),
                    "source_bodies": body_checks, "tools_in_render": svc.last_tools,
                    "input_tokens": len(ids), "stock_input_tokens": len(stock),
                    "shared_prefix_with_hotrod_primer": compare_vector(ids, vectors["warm-primer"])["shared_prefix"],
                    "mock_stop": reasons, "sse_final_sha256": digest(final.encode("utf-8")),
                    "sse_final_matches_original_bytes": final.encode("utf-8") == saved,
                    "transport_wall_seconds": seconds}

            primer = load(args.requests / "warm-primer.json")
            primer["tool_choice"] = "none"
            prepared = json.dumps(primer, ensure_ascii=False).encode("utf-8")
            status, response, _ = send(httpd.server_port, prepared)
            assert status == 200 and b"data: [DONE]" in response and not svc.last_tools
            prefix = compare_vector(vectors["warm-none"], engine.last_prompt)["shared_prefix"]
            result["matched_disabled_catalog_primer"] = {
                "request_sha256": digest(prepared), "input_tokens": len(engine.last_prompt),
                "shared_prefix_with_hotrod_warm_none": prefix,
                "source_bodies_present": sum(msg["content"] in svc.last_text for msg in primer["messages"]
                                             if msg["role"] == "tool")}

            # Author a transport-only completion using the fixture's real read_file schema.
            line = "Probe.</think>\n\n" + "\n".join(
                f"<tool_call>\n<function=read_file>\n<parameter=path>\n{path}\n</parameter>\n</function>\n</tool_call>"
                for path in CALL_PATHS)
            engine.script = tok.encode(line, parse_special=True) + tok.encode(server.IM_END, parse_special=True)
            engine.scripts = [engine.script]
            for key, choice, allow in (("parallel", "auto", True), ("serial", "auto", False),
                                       ("none", "none", False)):
                changed = json.loads(archive_first)
                changed["tool_choice"] = choice
                changed["parallel_tool_calls"] = allow
                request = json.dumps(changed, ensure_ascii=False).encode("utf-8")
                status, response, _ = send(httpd.server_port, request)
                assert status == 200 and b"data: [DONE]" in response
                _, calls, reasons = sse(response)
                assert len(reasons) == 1 and all(call["id"] for call in calls)
                assert len({call["id"] for call in calls}) == len(calls)
                parsed = [json.loads(call["arguments"])["path"] for call in calls]
                assert all(call["name"] == "read_file" for call in calls)
                assert parsed == list(CALL_PATHS[:len(parsed)])
                if choice == "auto":
                    assert parsed and reasons == ["tool_calls"]
                result["tool_stream_probes"][key] = {
                    "request_sha256": digest(request), "tool_paths_returned": parsed,
                    "model_reply_authored": True, "stream_sha256": digest(response), "finish_reason": reasons[0]}
        finally:
            httpd.shutdown()
            thread.join(timeout=3)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for path in ("source", "tokenizer", "requests", "packets", "reference", "first_request", "answer", "dependencies", "output"):
        parser.add_argument(path, type=Path)
    args = parser.parse_args()
    result = replay(args)
    with args.output.open("x", encoding="utf-8", newline="\n") as handle:
        json.dump(result, handle, indent=2)
        handle.write("\n")


if __name__ == "__main__":
    main()
