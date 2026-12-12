"""Verify or restore the Flash-Next MTP runtime expert cache from its GGUF."""

from __future__ import annotations

import argparse
from hashlib import file_digest, sha256
import json
import os
from pathlib import Path
import tempfile
from typing import BinaryIO, Iterator

from gguf_metadata import inspect


EXPERTS = 512
HIDDEN = 2560
FEED_FORWARD = 640
QUANT_TYPE = 42  # Strata's GGUF Q2_0 extension, 18 bytes for 64 weights.
BLOCK_BYTES = 18
CODE_BYTES = 16
SCALE_BYTES = 2
GATE_UP = "mtp.layers.0.mlp.experts.gate_up_proj"
DOWN = "mtp.layers.0.mlp.experts.down_proj"


def tensor_position(metadata: dict, name: str, shape: list[int], byte_count: int) -> int:
    entries = [tensor for tensor in metadata["tensors"] if tensor["name"] == name]
    if len(entries) != 1:
        raise ValueError(f"Expected one tensor named {name}")
    tensor = entries[0]
    if (tensor["shape"] != shape or tensor["type"] != QUANT_TYPE
            or tensor["storage_span_bytes"] != byte_count):
        raise ValueError(f"Unexpected Strata Q2_0 shape or size for {name}")
    return metadata["tensor_data_start"] + tensor["offset"]


def split_planes(blocks: bytes) -> tuple[bytearray, bytearray]:
    count = len(blocks) // BLOCK_BYTES
    codes = bytearray(count * CODE_BYTES)
    scales = bytearray(count * SCALE_BYTES)
    for column in range(SCALE_BYTES):
        scales[column::SCALE_BYTES] = blocks[column::BLOCK_BYTES]
    for column in range(CODE_BYTES):
        codes[column::CODE_BYTES] = blocks[column + SCALE_BYTES::BLOCK_BYTES]
    return codes, scales


def alternate_rows(plane: bytearray, row_bytes: int) -> bytearray:
    rows = memoryview(plane)
    result = bytearray()
    up_start = FEED_FORWARD * row_bytes
    for row in range(0, up_start, row_bytes):
        result.extend(rows[row:row + row_bytes])
        result.extend(rows[up_start + row:up_start + row + row_bytes])
    return result


def read_exact(stream: BinaryIO, length: int) -> bytes:
    value = stream.read(length)
    if len(value) != length:
        raise ValueError("Truncated expert data")
    return value


def expert_bytes(source: Path) -> Iterator[bytearray]:
    metadata = inspect(source, source.stat().st_size)
    gate_blocks = HIDDEN // 64
    down_blocks = FEED_FORWARD // 64
    gate_bytes = 2 * FEED_FORWARD * gate_blocks * BLOCK_BYTES
    down_bytes = HIDDEN * down_blocks * BLOCK_BYTES
    gate_offset = tensor_position(metadata, GATE_UP, [HIDDEN, 2 * FEED_FORWARD, EXPERTS],
                                  gate_bytes * EXPERTS)
    down_offset = tensor_position(metadata, DOWN, [FEED_FORWARD, HIDDEN, EXPERTS],
                                  down_bytes * EXPERTS)
    with source.open("rb") as gate, source.open("rb") as down:
        gate.seek(gate_offset)
        down.seek(down_offset)
        for _ in range(EXPERTS):
            gate_codes, gate_scales = split_planes(read_exact(gate, gate_bytes))
            down_codes, down_scales = split_planes(read_exact(down, down_bytes))
            yield alternate_rows(gate_codes, gate_blocks * CODE_BYTES)
            yield down_codes
            yield alternate_rows(gate_scales, gate_blocks * SCALE_BYTES)
            yield down_scales


def reconstruct(source: Path, expected_sha256: str, output: BinaryIO | None) -> dict:
    actual = sha256()
    size = 0
    for part in expert_bytes(source):
        actual.update(part)
        size += len(part)
        if output is not None:
            output.write(part)
    if actual.hexdigest() != expected_sha256:
        raise ValueError("Reconstructed cache does not match the expected SHA-256")
    return {"bytes": size, "sha256": actual.hexdigest(), "expert_count": EXPERTS}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--source-sha256", required=True)
    parser.add_argument("--expected-sha256", required=True)
    parser.add_argument("--output", type=Path, help="Create a new cache only after verification")
    args = parser.parse_args()
    if args.output is not None and os.path.lexists(args.output):
        parser.error("Output already exists")
    with args.source.open("rb") as source_stream:
        if file_digest(source_stream, "sha256").hexdigest() != args.source_sha256:
            parser.error("Source GGUF does not match the expected SHA-256")
    if args.output is None:
        result = reconstruct(args.source, args.expected_sha256, None)
    else:
        with tempfile.TemporaryDirectory(prefix=".mtp-restore-", dir=args.output.parent) as temp:
            staged = Path(temp) / "experts.bin"
            with staged.open("xb") as output:
                result = reconstruct(args.source, args.expected_sha256, output)
            os.link(staged, args.output)
    print(json.dumps(result))


if __name__ == "__main__":
    main()
