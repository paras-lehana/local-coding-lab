"""Compare Bolt's published BF16 projector head with installed Q8_0 weights."""
from __future__ import annotations

import argparse
from array import array
from contextlib import contextmanager
import ctypes as C
from hashlib import sha256
import json
import math
import os
from pathlib import Path
from random import Random
from urllib.request import Request, urlopen

from gguf_metadata import inspect
from probe_ggml_cpu_matmul import InitParams, bind

MIB = 2**20
WIDTH, HIDDEN, OUTPUT = 5120, 20480, 4096
LABELS = ("sine", "seeded-uniform", "sparse")
NAMES = tuple(f"mm.model.mlp.{index}.weight" for index in (0, 1, 3))


class NativeCpu:
    """Evaluate the actual GGML CPU kernels with small, bounded contexts."""

    def __init__(self, runtime: Path) -> None:
        with os.add_dll_directory(str(runtime)):
            base = C.CDLL(str(runtime / "ggml-base.dll"), winmode=0x900)
            cpu = C.CDLL(str(runtime / "ggml-cpu-haswell.dll"), winmode=0x900)
        ptr, i64 = C.c_void_p, C.c_int64
        self.init = bind(base, "ggml_init", ptr, InitParams)
        self.free = bind(base, "ggml_free", None, ptr)
        self.tensor = bind(base, "ggml_new_tensor_2d", ptr, ptr, C.c_int, i64, i64)
        self.data = bind(base, "ggml_get_data", ptr, ptr)
        self.nbytes = bind(base, "ggml_nbytes", C.c_size_t, ptr)
        self.mm = bind(base, "ggml_mul_mat", ptr, ptr, ptr, ptr)
        self.rms = bind(base, "ggml_rms_norm", ptr, ptr, ptr, C.c_float)
        self.mul = bind(base, "ggml_mul", ptr, ptr, ptr, ptr)
        self.relu = bind(base, "ggml_relu", ptr, ptr, ptr)
        self.sqr = bind(base, "ggml_sqr", ptr, ptr, ptr)
        self.graph = bind(base, "ggml_new_graph_custom", ptr, ptr, C.c_size_t, C.c_bool)
        self.expand = bind(base, "ggml_build_forward_expand", None, ptr, ptr)
        self.compute = bind(cpu, "ggml_graph_compute_with_ctx", C.c_int, ptr, ptr, C.c_int)
        bind(cpu, "ggml_cpu_init", None)()

    @contextmanager
    def context(self):
        """Release each row group's graph and weight storage before the next."""
        context = self.init(InitParams(32 * MIB, None, False))
        if not context:
            raise MemoryError("Could not initialize the native GGML workspace")
        try:
            yield context
        finally:
            self.free(context)

    def copy_tensor(self, context: int, kind: int, shape: tuple[int, int], raw: bytes) -> int:
        """Validate the native layout before supplying weight or activation bytes."""
        tensor = self.tensor(context, kind, *shape)
        if not tensor or self.nbytes(tensor) != len(raw):
            raise ValueError(f"Unexpected native tensor size for type {kind} at {shape}")
        C.memmove(self.data(tensor), raw, len(raw))
        return tensor

    def evaluate(self, context: int, tensor: int, width: int) -> list[tuple[float, ...]]:
        """Copy the three native output vectors before releasing the context."""
        graph = self.graph(context, 64, False)
        self.expand(graph, tensor)
        if self.compute(context, graph, 1) != 0:
            raise RuntimeError("The native GGML graph failed")
        assert self.nbytes(tensor) == width * len(LABELS) * 4
        values = C.cast(self.data(tensor), C.POINTER(C.c_float))
        return [tuple(values[index * width : (index + 1) * width]) for index in range(len(LABELS))]

    def normalize(self, inputs: bytes, rms_weight: bytes) -> list[tuple[float, ...]]:
        """Use Bolt's native RMS normalization and learned scale."""
        with self.context() as context:
            features = self.copy_tensor(context, 0, (WIDTH, len(LABELS)), inputs)
            scale = self.copy_tensor(context, 0, (WIDTH, 1), rms_weight)
            return self.evaluate(context, self.mul(context, self.rms(context, features, 1e-5), scale), WIDTH)

    def row_group(self, width: int, count: int, kind: int, raw: bytes,
                  inputs: bytes, relu_squared: bool) -> list[tuple[float, ...]]:
        """Evaluate one matrix slice with the same dtype and activation as MTMD."""
        with self.context() as context:
            weight = self.copy_tensor(context, kind, (width, count), raw)
            vector = self.copy_tensor(context, 0, (width, len(LABELS)), inputs)
            value = self.mm(context, weight, vector)
            if relu_squared:
                value = self.sqr(context, self.relu(context, value))
            return self.evaluate(context, value, count)


def as_f32(rows) -> bytes:
    """Serialize vectors in GGML's contiguous feature order."""
    return array("f", (value for row in rows for value in row)).tobytes()


def features() -> bytes:
    """Use deterministic dense and sparse inputs at the merged-feature interface."""
    random = Random(20261215)
    return as_f32((
        [math.sin(index * 0.32) for index in range(WIDTH)],
        [random.uniform(-1.0, 1.0) for _ in range(WIDTH)],
        [(-1.0 if index % 2 else 1.0) if index % 79 == 0 else 0.0 for index in range(WIDTH)],
    ))


def descriptors(prefix: Path, publisher: dict, kind: int) -> list[dict]:
    """Resolve exact tensor ranges, sizes, and packed types from the pinned prefix."""
    assert sha256(prefix.read_bytes()).hexdigest() == publisher["prefix_sha256"]
    metadata = inspect(prefix, publisher["file_bytes"])
    assert metadata["clip.projector_type"] == "nemotron_omni"
    tensors = {tensor["name"]: tensor for tensor in metadata["tensors"]}
    assert [tensors[name]["shape"] for name in NAMES] == [[WIDTH], [WIDTH, HIDDEN], [HIDDEN, OUTPUT]]
    assert [tensors[name]["type"] for name in NAMES] == [0, kind, kind]
    result = []
    for name in NAMES:
        tensor = tensors[name]
        width = tensor["shape"][0]
        count = math.prod(tensor["shape"][1:])
        row_bytes = {0: width * 4, 8: width * 34 // 32, 30: width * 2}[tensor["type"]]
        assert row_bytes * count == tensor["storage_span_bytes"]
        result.append(tensor | {"width": width, "count": count, "row_bytes": row_bytes,
                                "start": metadata["tensor_data_start"] + tensor["offset"]})
    return result


@contextmanager
def official_range(publisher: dict, tensor: dict):
    """Stream only the requested tensor interval from the pinned publisher revision."""
    start, size = tensor["start"], tensor["storage_span_bytes"]
    url = publisher["url"] + f"?download=true&bolt-head-range={start}-{size}"
    expected = f"bytes {start}-{start + size - 1}/{publisher['file_bytes']}"
    request = Request(url, headers={"Range": expected.split("/")[0].replace("bytes ", "bytes="),
                                    "Accept-Encoding": "identity"})
    with urlopen(request, timeout=35) as response:
        if (response.status != 206 or response.headers.get("Content-Range") != expected
                or response.headers.get("Content-Encoding", "identity") != "identity"):
            raise RuntimeError("The publisher response did not match the exact tensor interval")
        yield response
        if response.read(1):
            raise RuntimeError("The publisher returned bytes beyond the requested interval")


def layer(native: NativeCpu, tensor: dict, stream, vectors, activate: bool) -> tuple[list[list[float]], dict]:
    """Run the whole matrix in row groups without retaining all its weights."""
    output = [[] for _ in LABELS]
    inputs = as_f32(vectors)
    remaining = tensor["count"]
    witness = sha256()
    while remaining:
        count = min(remaining, 4 * MIB // tensor["row_bytes"])
        group = stream.read(count * tensor["row_bytes"])
        if len(group) != count * tensor["row_bytes"]:
            raise RuntimeError("A projector tensor ended before its verified length")
        witness.update(group)
        partial = native.row_group(tensor["width"], count, tensor["type"], group, inputs, activate)
        for destination, row in zip(output, partial):
            destination.extend(row)
        remaining -= count
    return output, {"name": tensor["name"], "rows": tensor["count"], "type": tensor["type"],
                    "offset": tensor["start"], "bytes": tensor["storage_span_bytes"],
                    "tensor_bytes_sha256": witness.hexdigest()}


def metrics(reference, candidate) -> dict:
    """Report magnitude, direction and rank agreement for the same full output."""
    assert len(reference) == len(candidate) and all(map(math.isfinite, reference + candidate))
    moves = [left - right for left, right in zip(reference, candidate)]
    rr = math.fsum(item * item for item in reference)
    cc = math.fsum(item * item for item in candidate)
    error = math.fsum(item * item for item in moves)
    ref_top = set(sorted(range(len(reference)), key=lambda index: abs(reference[index]), reverse=True)[:16])
    opt_top = set(sorted(range(len(candidate)), key=lambda index: abs(candidate[index]), reverse=True)[:16])
    return {
        "relative_l2": math.sqrt(error / rr),
        "cosine": math.fsum(a * b for a, b in zip(reference, candidate)) / math.sqrt(rr * cc),
        "max_absolute_error": max(map(abs, moves)),
        "negative_sign_agreement": sum((a < 0) == (b < 0) for a, b in zip(reference, candidate)) / len(reference),
        "top16_absolute_overlap": len(ref_top & opt_top),
    }


def main() -> None:
    """Run the entire learned projector MLP on three shared feature vectors."""
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("runtime", "registry", "official-prefix", "q8-prefix", "q8-model"):
        parser.add_argument(f"--{name}", type=Path, required=True)
    options = parser.parse_args()
    artifact = json.loads(options.registry.read_bytes())["artifacts"]
    official, quant = artifact["official"], artifact["atomicchat-q8"]
    bf16 = descriptors(options.official_prefix, official, 30)
    q8 = descriptors(options.q8_prefix, quant, 8)
    assert options.q8_model.stat().st_size == quant["file_bytes"]
    with options.q8_model.open("rb") as file, official_range(official, bf16[0]) as remote:
        assert file.read(quant["prefix_bytes"]) == options.q8_prefix.read_bytes()
        file.seek(q8[0]["start"])
        scale = file.read(q8[0]["storage_span_bytes"])
        assert scale == remote.read(bf16[0]["storage_span_bytes"])
    native = NativeCpu(options.runtime)
    inputs = features()
    seed = native.normalize(inputs, scale)
    ref, candidate = seed, seed
    record = {"inputs_f32_sha256": sha256(inputs).hexdigest(), "normalization_sha256": sha256(scale).hexdigest(),
              "labels": list(LABELS), "layers": []}
    with options.q8_model.open("rb") as file:
        for index in (1, 2):
            with official_range(official, bf16[index]) as remote:
                ref, ref_proof = layer(native, bf16[index], remote, ref, index == 1)
            file.seek(q8[index]["start"])
            candidate, opt_proof = layer(native, q8[index], file, candidate, index == 1)
            summary = {label: metrics(a, b) for label, a, b in zip(LABELS, ref, candidate)}
            record["layers"].append({"official": ref_proof, "q8": opt_proof, "results": summary})
            print(json.dumps({"completed": ref_proof["name"], "metrics": summary}), flush=True)
    record["official_output_sha256"] = sha256(as_f32(ref)).hexdigest()
    record["q8_output_sha256"] = sha256(as_f32(candidate)).hexdigest()
    record["native_generation_requests"] = 0
    print(json.dumps({"result": record}), flush=True)


if __name__ == "__main__":
    main()
