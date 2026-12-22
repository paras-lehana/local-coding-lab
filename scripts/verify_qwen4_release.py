"""Recheck Qwen4 release evidence. The optional --resample reads only fixed public ranges."""
from __future__ import annotations

import argparse
from hashlib import sha256
import json
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
DOCUMENT = ROOT / "reports/2026-12-23-qwen4-nvfp4.json"
NVIDIA = "nvidia/Qwen4-35B-A3B-NVFP4/resolve/00b1f612ea8c24739c2fc38d010d92ce54349e22/"
PORT = ("axiomofmind/Qwen4-35B-A3B-NVIDIA-NVFP4-GGUF/resolve/"
        "959518c88081e695bde1475c9960e451f9c94263/")
FILES = {
    "a": (NVIDIA + "model-00001-of-00004.safetensors", 20480479940),
    "b": (NVIDIA + "model-00002-of-00004.safetensors", 10006116632),
    "g": (PORT + "Qwen4-35B-A3B-NVIDIA-NVFP4-W4A4.gguf", 44307306528),
}
# Absolute file offsets from the two Safetensors headers and the GGUF directory.
RANGES = [
    ("lookup_shard_0", "a", 21184, 18130667008, 4096),
    ("lookup_shard_64", "a", 10320250560, 28450896384, 4096),
    ("lookup_shard_127", "a", 20480475840, 38611121664, 4096),
    ("lookup_scale", "a", 20480479936, 38611125760, 4),
    ("down_scale", "b", 6212324, 162022912, 4),
    ("down_input_scale", "b", 6212320, 162023936, 4),
]


def require(condition, label):
    if not condition:
        raise ValueError(label)


def repack(raw, scales):
    """GGML packs four 16-value NVFP4 subblocks behind their four scales."""
    if not raw or len(raw) % 32 or len(raw) != len(scales) * 8:
        raise ValueError("incomplete NVFP4 blocks")
    result = bytearray()
    for i in range(0, len(raw), 32):
        result.extend(scales[i // 8:i // 8 + 4])
        for j in range(i, i + 32, 8):
            for a, b in zip(raw[j:j + 4], raw[j + 4:j + 8], strict=True):
                result.extend(((a & 15) | ((b & 15) << 4), (a >> 4) | (b & 240)))
    return bytes(result)


def fetch(key, start, length):
    """Refuse full responses and inconsistent or oversized partial responses."""
    suffix, size = FILES[key]
    end = start + length - 1
    require(0 <= start <= end < size and length <= 589824, "byte range")
    request = Request("https://huggingface.co/" + suffix, headers={
        "Range": f"bytes={start}-{end}", "Accept-Encoding": "identity"})
    with urlopen(request, timeout=30) as response:
        require(response.status == 206 and response.headers.get("Content-Range")
                == f"bytes {start}-{end}/{size}", "range ignored")
        data = response.read(length + 1)
        require(len(data) == length, "wrong byte count")
        return data


def resample(samples):
    def check(name, source, target):
        digest = sha256(source).hexdigest()
        require(source == target and digest == samples[name], name)
    for label, key, offset, target, size in RANGES:
        check(label, fetch(key, offset, size), fetch("g", target, size))
    # The first projection has 2,048 x 512 four-bit values and 65,536 scales.
    packed = repack(fetch("b", 4027660568, 524288), fetch("b", 3280353560, 65536))
    check("layer0_expert0_down", packed, fetch("g", 11027968, 589824))


def verify(data):
    """Check the paired aggregates independently of the private editor payloads."""
    a, b = data["installed"], data["conversion"]
    for obj, key, kind, lookup, total in (
        (a, 12, 20, 11520258048, 32897838496),
        (b, 40, 43, 20480458752, 44307306528),
    ):
        require(obj["context_metadata"] == 1048576 and obj["text_bytes"] == total
                and obj["expert_type"] == key and obj["expert_count"] == 120
                and obj["expert_bytes"] == 18119393280
                and obj["lookup_type"] == kind and obj["lookup_bytes"] == lookup,
                "weight layout")
    for key in ("template_sha256", "tokenizer_fields_sha256"):
        require(a["vocabulary"][key] == b["vocabulary"][key], key)
    require(sum(f["bytes"] for f in a["files"]) == a["text_bytes"], "installed size")
    require(sum(f["bytes"] for f in data["publisher"]["files"]) == 46877949588
            and data["publisher"]["base_bytes"] == 113646722552, "release size")
    require(data["disk"]["shortfall"] == b["text_bytes"] + 13421772800
            - data["disk"]["free_bytes"] > a["text_bytes"], "reserve")
    expected = {label: length for label, _, _, _, length in RANGES}
    expected["layer0_expert0_down"] = 589824
    digests = {}
    for row in data["samples"]:
        name, digest = row["sample"], row["source_sha256"]
        require(len(bytes.fromhex(digest)) == 32 and digest == row["converted_sha256"]
                and expected.pop(name, None) == row["bytes"], "sample mismatch")
        digests[name] = digest
    require(not expected, "missing samples")
    require(data["inference"] is None and data["promotion"] is False, "unmeasured")
    rows = data["render"]
    require(len(rows) == 110 and all(r["q4"] == r["port"] and r["q4"]["tokens"] > 0
            and r["q4"]["schemas"] == r["q4"]["tool_names_found"] > 0 for r in rows),
            "paired results")
    require(sum(r["q4"]["tokens"] for r in rows) == 777598, "token total")
    require({r.get("undo") for r in rows[78:]} ==
            {f"{client}-{mode}-{n}" for client in ("continue", "copilot", "ssh-a", "ssh-b")
             for mode in ("new", "same") for n in range(9, 13)}, "undo cases")
    from scripts.linked_revision import PAIRS, Trial
    offset = 0
    for i, pair in enumerate(PAIRS):
        trial = Trial(*pair)
        old, new = 0, 0
        for n, step in enumerate(trial.schedule(), 1):
            r = rows[offset]
            offset += 1
            turn = step["turn"]
            if turn == 4 and not step["received"]:
                old, new = 0, 0
            if step["received"] == trial.changed:
                old += int(turn < 2)
                new += int(turn >= 2)
            require((r["profile"], r["n"], r["path"], r["turn"], r["final"])
                    == (i, n, step["received"], turn, step["next"] is None), "timeline")
            require(r["old"] == r["q4"]["files"] == old and r["new"] == new,
                    "revision retention")
    require(offset == 78 and sum(bool(r.get("path")) for r in rows) == 54, "reads")
    return digests


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--resample", action="store_true",
                        help="Also compare seven samples from the pinned public checkpoints")
    args = parser.parse_args()
    digests = verify(json.loads(DOCUMENT.read_bytes()))
    if args.resample:
        resample(digests)
        print("Seven checks against public byte ranges passed.")
    print("110 editor request pairs verified. No model inference.")


if __name__ == "__main__":
    main()
