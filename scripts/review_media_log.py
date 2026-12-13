"""Check completed llama.cpp media decode batches in an isolated request log."""

import argparse
import json
from pathlib import Path
import re


ENCODE = re.compile(r"\bencoding (?:(image|audio) slice|mtmd batch from idx = \d+, n_chunks = \d+)")
START = re.compile(r"\bdecoding (image|audio) batch (\d+)/(\d+), n_tokens_batch = (\d+)")
END = re.compile(r"\b(image|audio) decoded \(batch (\d+)/(\d+)\) in \d+ ms")
INFO = re.compile(r"^(?:[\d.]+ )?I (?:slot\s+encode_mtmd_:\s+id\s+\d+ \| task \d+ \| )?")


def review(log: str, *, modality: str, media_supplied: bool) -> dict:
    """Count successful embedding decodes, excluding warmup and failed batches."""
    if modality not in {"image", "audio"}:
        raise ValueError("modality must be image or audio")
    active = None
    next_index, chunk_size = 1, None
    batches, tokens, chunks, encodes = 0, 0, 0, 0
    attempted = False
    consistent = True
    for line in log.splitlines():
        # Debug logs may contain serialized prompts or replies quoting log text.
        prefix = INFO.match(line)
        if prefix is None:
            continue
        message = line[prefix.end():]
        if match := ENCODE.match(message):
            encodes += 1
            consistent &= match[1] in {None, modality}
        elif match := START.match(message):
            attempted = True
            kind, index, total, count = match.groups()
            index, total, count = int(index), int(total), int(count)
            consistent &= (
                active is None and kind == modality and index == next_index
                and (chunk_size is None or chunk_size == total)
                and 1 <= index <= total and count > 0
            )
            active = (kind, index, total, count)
        elif match := END.match(message):
            kind, index, total = match.groups()
            if active is None or active[:3] != (kind, int(index), int(total)):
                consistent = False
                continue
            _, index, total, count = active
            active = None
            if kind == modality:
                batches += 1
                tokens += count
            if index == total:
                chunks += 1
                next_index, chunk_size = 1, None
            else:
                next_index, chunk_size = index + 1, total
    complete = consistent and active is None and chunk_size is None
    matches_packet = bool(log.strip()) and complete and (
        tokens > 0 if media_supplied else not (attempted or encodes)
    )
    return {
        "media_matches_packet": matches_packet,
        "decode_sequence_complete": complete,
        "completed_media_chunks": chunks,
        "decoded_media_batches": batches,
        "decoded_media_tokens": tokens,
        "request_encoder_trace_lines": encodes,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", type=Path, help="Exact native log slice for one request")
    parser.add_argument("expected", choices=["image", "audio", "omitted"])
    args = parser.parse_args()
    result = review(args.log.read_text(encoding="utf-8", errors="replace"),
                    modality="audio" if args.expected == "audio" else "image",
                    media_supplied=args.expected != "omitted")
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["media_matches_packet"] else 1)


if __name__ == "__main__":
    main()
