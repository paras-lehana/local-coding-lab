"""Extract the pinned Tandem v0.7.0 sources used by the Windows CPU probe."""

import argparse
from hashlib import sha256
from pathlib import Path
import re


SOURCE_SHA256 = "d71810ccd791eec1b0fd98b3164024c01b6fbb5fcabb9f95fa67d1244a49a5f5"
FRAGMENTS_SHA256 = "67d39141dc4ba83f05ec8395c9e97a48dc5fb51293971514f92f6f2fa122543f"


def extract(source: bytes) -> bytes:
    """Retain the exact bodies and provide only a wrapper for the arena method."""
    if sha256(source).hexdigest() != SOURCE_SHA256:
        raise ValueError("Use the exact source bytes from Tandem v0.7.0 commit e3c76c5b.")
    policy, = re.findall(rb"struct moe_cache_lru \{.*?\n\};\n", source, re.DOTALL)
    arena_init, = re.findall(
        rb"    bool init\(const std::vector<std::vector<ggml_tensor \*>> & experts, int32_t n_exp\)"
        rb" \{.*?\n    \}\n", source, re.DOTALL
    )
    arena_room, = re.findall(
        rb"static size_t arena_auto_room\(size_t & cma, size_t & rsv\) \{.*?\n\}\n", source, re.DOTALL
    )
    fragments = (policy + b"\nstruct ggml_tensor;\nstruct moe_arena_probe {\n"
                 + arena_init + b"};\n" + arena_room)
    if sha256(fragments).hexdigest() != FRAGMENTS_SHA256:
        raise RuntimeError("Unexpected extracted fragment bytes.")
    return fragments


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Exact upstream src/llama-moe-cache.cpp")
    parser.add_argument("output", type=Path, help="New release_fragments.inc path")
    args = parser.parse_args()
    fragments = extract(args.source.read_bytes())
    with args.output.open("xb") as stream:
        stream.write(fragments)


if __name__ == "__main__":
    main()
