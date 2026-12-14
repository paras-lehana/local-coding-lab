"""Replay frozen requests through the pinned HotRod HTTP frontend and tokenizer."""

import argparse
from hashlib import sha256
from http.client import HTTPConnection
import json
from pathlib import Path
import sys
import threading
import time


LABELS = ("cold", "repeat", "middle-edit", "omitted-history")


def digest(data: bytes) -> str:
    return sha256(data).hexdigest()


def send(port, request):
    connection = HTTPConnection("127.0.0.1", port, timeout=30)
    start = time.perf_counter()
    try:
        connection.request("POST", "/v1/chat/completions", request,
                           {"Content-Type": "application/json"})
        with connection.getresponse() as response:
            return response.status, response.read(), round(time.perf_counter() - start, 3)
    finally:
        connection.close()


def compare_vector(actual, expected):
    prefix = 0
    for one, two in zip(actual, expected):
        if one != two:
            break
        prefix += 1
    suffix = 0
    limit = min(len(actual), len(expected)) - prefix
    while suffix < limit and actual[-suffix - 1] == expected[-suffix - 1]:
        suffix += 1
    return {"exact": actual == expected, "shared_prefix": prefix, "shared_suffix": suffix,
            "actual_vector_sha256": digest(json.dumps(actual, separators=(",", ":")).encode("ascii"))}


def replay(source, tokenizer_path, packet_path, report_path, slot, verify_channels):
    sys.path.insert(0, str(source))
    from serve import server
    import strata_tokenizer

    tokens = [None] * 248320
    vocab = json.loads((tokenizer_path / "vocab.json").read_bytes())
    for text, index in vocab.items():
        tokens[index] = text
    del vocab
    merges = (tokenizer_path / "merges.txt").read_text(encoding="utf-8").split("\n")
    types = json.loads((tokenizer_path / "token_type.json").read_bytes())
    tokenizer = strata_tokenizer.Tokenizer(tokens, merges, types)
    expected_report = json.loads(report_path.read_bytes())
    slot_rows = expected_report["slots"][str(slot)]["cases"]
    first = json.loads((packet_path / f"{slot}-cold.request.json").read_bytes())
    marker = "READY"
    reasoning_marker = "Transport probe."

    class WireCapture(server.MockEngine):
        def generate(self, ids, max_new, sampling, cancel, embeddings=None):
            if embeddings is not None:
                raise ValueError("The replay accepts only text fixtures")
            self.max_new_seen = max_new
            self.skip_checkpoint_seen = "ckpt=0" in server.StrataEngine.sampling_keys(sampling).split()
            self.calls += 1
            yield from super().generate(ids, max_new, sampling, cancel, embeddings)

    completion = f"{reasoning_marker}</think>\n\n{marker}" if verify_channels else marker
    engine = WireCapture(tokenizer, completion, max_context=slot)
    engine.calls = 0
    template = server.ChatTemplate(tokenizer_path / "chat_template.jinja")
    svc = server.Service(engine, tokenizer, template, model_name=first["model"])
    svc.model_arch = "qwen4exp"
    # Use the production handler on loopback without background hardware telemetry.
    cases = {}
    with server.Server(("127.0.0.1", 0), server.make_handler(svc)) as httpd:
        thread = threading.Thread(target=httpd.serve_forever, daemon=True)
        thread.start()
        try:
            for number, label in enumerate(LABELS, 1):
                request = (packet_path / f"{slot}-{label}.request.json").read_bytes()
                expected = slot_rows[label]
                assert digest(request) == expected["request_sha256"]
                ids = json.loads((packet_path / f"{slot}-{label}-tokenizer.ids").read_bytes())
                assert compare_vector(ids, ids)["actual_vector_sha256"] == expected["token_vector_sha256"]
                status, response, seconds = send(httpd.server_port, request)
                assert status == 200 and engine.calls == number and b"data: [DONE]" in response
                assert engine.max_new_seen == expected_report["output_tokens_reserved"]
                assert not engine.skip_checkpoint_seen
                events = [json.loads(line[6:]) for line in response.splitlines()
                          if line.startswith(b"data: {")]
                chunks = [choice.get("delta", {}) for evt in events for choice in evt.get("choices", [])]
                content = "".join(chunk.get("content") or "" for chunk in chunks)
                reasoning = "".join(chunk.get("reasoning_content") or "" for chunk in chunks)
                if verify_channels:
                    assert content.strip() == marker and reasoning.strip() == reasoning_marker
                else:
                    assert marker in (content + reasoning)
                cases[label] = compare_vector(engine.last_prompt, ids) | {
                    "expected_vector_sha256": expected["token_vector_sha256"],
                    "request_sha256": digest(request), "request_bytes": len(request),
                    "actual_input_tokens": len(engine.last_prompt), "expected_input_tokens": len(ids),
                    "requested_output_seen": engine.max_new_seen, "mock_sse_final_seen": content.strip() == marker,
                    "mock_sse_reasoning_seen": reasoning.strip() == reasoning_marker,
                    "skip_checkpoint_seen": engine.skip_checkpoint_seen,
                    "sse_sha256": digest(response),
                    "http_status": status, "transport_wall_seconds": seconds}

            # Test the normal API error path with the same longest request and
            # only the output budget changed to force it over the declared slot.
            first["max_tokens"] = slot
            boundary = json.dumps(first, ensure_ascii=False).encode("utf-8")
            status, refused, _ = send(httpd.server_port, boundary)
            assert status == 400 and b"context" in refused and engine.calls == len(LABELS)
            checkpoint = json.loads((packet_path / f"{slot}-omitted-history.request.json").read_bytes())
            checkpoint["strata_checkpoint"] = False
            explicit = json.dumps(checkpoint, ensure_ascii=False).encode("utf-8")
            checkpoint_status, _, _ = send(httpd.server_port, explicit)
            assert checkpoint_status == 200 and engine.calls == len(LABELS) + 1
            assert engine.skip_checkpoint_seen
            assert compare_vector(engine.last_prompt, engine.last_prompt)["actual_vector_sha256"] == cases[
                "omitted-history"]["actual_vector_sha256"]
        finally:
            httpd.shutdown()
            thread.join(timeout=3)
    return {"slot_tokens": slot, "cases": cases, "boundary_status": status,
            "explicit_checkpoint_control": {"http_status": checkpoint_status,
                                            "skip_checkpoint_seen": True, "vector_unchanged": True,
                                            "request_sha256": digest(explicit)},
            "oversize_request_reached_engine": False, "mock_requests": engine.calls, "native_generation_requests": 0}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("source", "tokenizer", "packets", "reference", "dependencies", "output"):
        parser.add_argument(name, type=Path)
    parser.add_argument("slot", type=int, choices=(65536, 131072))
    parser.add_argument("--verify-channels", action="store_true")
    args = parser.parse_args()
    sys.path.append(str(args.dependencies))
    result = replay(args.source, args.tokenizer, args.packets, args.reference, args.slot, args.verify_channels)
    with args.output.open("x", encoding="utf-8", newline="\n") as dest:
        json.dump(result, dest, indent=2)
        dest.write("\n")


if __name__ == "__main__":
    main()
