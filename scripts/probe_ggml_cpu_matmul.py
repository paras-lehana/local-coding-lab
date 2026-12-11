"""Check CPU tensor operations with small authored inputs on Windows.

Use an existing trusted llama.cpp CPU runtime. No checkpoint or server is used.
The numeric comparison is a fixture sanity check, not a model accuracy score.
"""
from __future__ import annotations

import argparse
import ctypes
from hashlib import sha256
import json
import math
import os
from pathlib import Path


WIDTH = 256
CONTEXT_BYTES = 4 * 1024**2
F32 = 0
KINDS = (
    ("F32", F32, "f32"),
    ("Q8_0", 8, "q8_0"),
    ("IQ2_XXS", 16, "iq2_xxs"),
    ("NVFP4-unit", 40, "nvfp4"),
    ("NVFP4-nonunit", 40, "nvfp4"),
)


class InitParams(ctypes.Structure):
    _fields_ = [
        ("mem_size", ctypes.c_size_t),
        ("mem_buffer", ctypes.c_void_p),
        ("no_alloc", ctypes.c_bool),
    ]


def bind(library, name, result_type, *arg_types):
    function = getattr(library, name)
    function.restype = result_type
    function.argtypes = arg_types
    return function


def check(runtime: Path, backend: str) -> dict:
    names = ("ggml-base.dll", f"ggml-cpu-{backend}.dll", "libomp.dll")
    pins = {name: sha256((runtime / name).read_bytes()).hexdigest() for name in names}
    with os.add_dll_directory(str(runtime)):
        base = ctypes.CDLL(str(runtime / names[0]), winmode=0x900)
        cpu = ctypes.CDLL(str(runtime / names[1]), winmode=0x900)

    pointer = ctypes.c_void_p
    i64 = ctypes.c_int64
    int_type = ctypes.c_int
    size = ctypes.c_size_t
    bool_type = ctypes.c_bool
    float_pointer = ctypes.POINTER(ctypes.c_float)
    create = bind(base, "ggml_init", pointer, InitParams)
    destroy = bind(base, "ggml_free", None, pointer)
    type_name = bind(base, "ggml_type_name", ctypes.c_char_p, int_type)
    new_tensor = bind(base, "ggml_new_tensor_2d", pointer, pointer, int_type, i64, i64)
    data = bind(base, "ggml_get_data", pointer, pointer)
    nbytes = bind(base, "ggml_nbytes", size, pointer)
    multiply = bind(base, "ggml_mul_mat_ext", pointer, pointer, pointer, pointer, pointer, pointer)
    graph_for_context = bind(base, "ggml_new_graph_custom", pointer, pointer, size, bool_type)
    build = bind(base, "ggml_build_forward_expand", None, pointer, pointer)
    pack = bind(base, "ggml_quantize_chunk", size, int_type, float_pointer, pointer, i64, i64, i64, float_pointer)
    compute = bind(cpu, "ggml_graph_compute_with_ctx", int_type, pointer, pointer, int_type)
    bind(cpu, "ggml_cpu_init", None)()

    floats = ctypes.c_float * (2 * WIDTH)
    weights = floats(*([1.0] * WIDTH + [-0.5] * WIDTH))
    activations = floats(*([0.25] * WIDTH + [0.0] * WIDTH))
    importance = (ctypes.c_float * WIDTH)(*([1.0] * WIDTH))
    expected = [64.0, -32.0, 0.0, 0.0]
    results = {}

    for name, kind, label in KINDS:
        if type_name(kind).decode("ascii") != label:
            raise ValueError(f"The installed runtime uses a different type for {label}")
        context = create(InitParams(CONTEXT_BYTES, None, False))
        if not context:
            raise RuntimeError("The CPU fixture memory pool could not be allocated")
        try:
            lhs = new_tensor(context, kind, WIDTH, 2)
            rhs = new_tensor(context, F32, WIDTH, 2)
            weight_bytes = nbytes(lhs)
            if kind == F32:
                ctypes.memmove(data(lhs), weights, weight_bytes)
            else:
                matrix = importance if name == "IQ2_XXS" else None
                if pack(kind, weights, data(lhs), 0, 2, WIDTH, matrix) != weight_bytes:
                    raise RuntimeError(f"Unexpected packed byte count for {name}")
            ctypes.memmove(data(rhs), activations, nbytes(rhs))

            scale = None
            target = expected
            if label == "nvfp4":
                factors = (2.0, 0.5) if name == "NVFP4-nonunit" else (1.0, 1.0)
                weights_scale = (ctypes.c_float * 2)(*factors)
                scale = new_tensor(context, F32, 2, 1)
                ctypes.memmove(data(scale), weights_scale, nbytes(scale))
                target = [expected[0] * factors[0], expected[1] * factors[1], 0.0, 0.0]

            tensor = multiply(context, lhs, rhs, scale, None)
            graph = graph_for_context(context, 16, False)
            build(graph, tensor)
            if compute(context, graph, 1) != 0:
                raise RuntimeError(f"CPU graph compute failed for {name}")
            values = list(ctypes.cast(data(tensor), ctypes.POINTER(ctypes.c_float * 4)).contents)
            if not all(math.isfinite(value) for value in values):
                raise RuntimeError(f"CPU graph returned a non-finite result for {name}")
            if not (values[0] > 0 and values[1] < 0 and values[2:] == [0.0, 0.0]):
                raise RuntimeError(f"CPU graph changed a fixture sign or zero for {name}")
            results[name] = {
                "result": values,
                "expected": target,
                "max_error": max(abs(value - target_value) for value, target_value in zip(values, target)),
                "packed_weight_bytes": weight_bytes,
            }
        finally:
            destroy(context)

    if results["F32"]["result"] != expected or results["Q8_0"]["max_error"] >= 0.1:
        raise RuntimeError("The F32 or Q8_0 control did not reproduce")
    unit = results["NVFP4-unit"]["result"]
    scaled = results["NVFP4-nonunit"]["result"]
    expect_scale = [unit[0] * 2, unit[1] * 0.5, 0.0, 0.0]
    if any(not math.isclose(a, b, rel_tol=1e-6, abs_tol=1e-6) for a, b in zip(scaled, expect_scale)):
        raise RuntimeError("The NVFP4 operator did not apply the two known weight scales")
    return {
        "cpu_libraries_sha256": pins,
        "synthetic_inner_dimension": WIDTH,
        "threads": 1,
        "expected_unquantized_output": expected,
        "cpu_dot_controls": results,
        "nvfp4_nonunit_scale_ratios_verified": [2.0, 0.5],
        "full_model_loaded": False,
        "model_weight_bytes_used": 0,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runtime", required=True, type=Path, help="Directory of an existing trusted CPU runtime")
    parser.add_argument("--backend", choices=("haswell", "x64"), default="haswell")
    args = parser.parse_args()
    if os.name != "nt":
        parser.error("This DLL probe requires Windows")
    try:
        result = check(args.runtime.resolve(strict=True), args.backend)
    except (OSError, AttributeError, RuntimeError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
