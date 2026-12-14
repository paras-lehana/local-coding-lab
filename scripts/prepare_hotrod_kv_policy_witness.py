"""Extract the pinned HotRod Qwen4 KV policy for a no-allocation replay."""

import argparse
from hashlib import sha256
from pathlib import Path


PINS = {
    "src/program/generate.cpp": "f64b73cddcb68349ad3d24745818e89cf9df90af0a8204ee0006f3c53c506812",
    "src/core/layer.cpp": "903c5b18c6cd6dc75c92ec671ceedb4fbe3ee203755f36810e32aeed884f55f7",
    "src/kernels/cuda/kv_stream.cu": "cf871df1a78a7bf5aad9e5007ea52369919d7739c36b2304cefffaf0f5b2108b",
    "include/strata/core/layout.hpp": "f0cb5d231b376f01eef62b28b33a7d8c073eb24667f18355f79b6998741d6524",
    "include/strata/core/geometry.hpp": "82c8ea2a845a556e4df15ec3eb0400fb6b0cbf8d0b80844bb1522c15d8e6034a",
    "include/strata/kernels/kv_stream.hpp": "cd9a38b45a1c283c538439f90a7e3886a8f3591cbc5b32b2da2b0fa629dcc67f",
    "include/strata/kernels/kv_q8.hpp": "7c70db0cbc1726e244b7085a319e1f0be5c8a3a415a6b0de7db7d0cdbe70e26e",
    "include/strata/kernels/kv_q4.hpp": "f6e35e2764934c0c4949f2651513dc9a90c5b4cf764c92916de4b0ea9a80a22d",
    "include/strata/kernels/qsa.hpp": "87c02222284f842fcecb46a422b119af769c72c3914edc8da5b2ee782456dc74",
}


def extract(text, start, end):
    first = text.index(start)
    return text[first:text.index(end, first + len(start))]


def make_witness(source):
    pinned = {}
    for name, expected in PINS.items():
        raw = (source / name).read_bytes()
        if sha256(raw).hexdigest() != expected:
            raise ValueError(f"Unexpected HotRod source bytes for {name}")
        pinned[name] = raw.decode("utf-8").replace("\r\n", "\n")
    generate = pinned["src/program/generate.cpp"]
    layer = pinned["src/core/layer.cpp"]
    stream = pinned["src/kernels/cuda/kv_stream.cu"]
    policy = extract(generate, "    o.kv_resident_asked = o.kv_resident;",
                     "    // latent-experts branch: with K/V streaming on")
    block_bytes = extract(stream, "uint64_t kv_block_bytes(", "void kv_stream_reset(")
    plan = extract(layer, "struct KvPlan {", "}  // namespace\n\nvoid qsa_set_kv_resident")
    setters = extract(layer, "void qsa_set_kv_resident(int64_t cells)", "uint64_t qsa_kv_host_bytes()")
    grow = extract(layer, "void qsa_set_kv_host_grow(bool enabled)", "bool qsa_kv_host_grow()")
    state_size = extract(layer, "uint64_t qsa_state_bytes(", "uint64_t qsa_state_init(")
    alignment = extract(layer, "uint64_t align_up16(", "struct Cursor")
    # Derive the byte count from the production host carve without allocating it.
    host_begin = "        const uint64_t bytes = (uint64_t) pages * strata::kernels::kv_block_bytes"
    host_size = extract(layer, host_begin, "        // the arrays of the carve")
    host_size = host_size.replace("qsa_kv_format(st)", "fmt")
    prelude = r'''#include "strata/core/layout.hpp"
#include "strata/kernels/kv_q4.hpp"
#include "strata/kernels/kv_q8.hpp"
#include "strata/kernels/kv_stream.hpp"
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <filesystem>
#include <fstream>
#include <optional>
#include <string>

// Replay the measured host and device counters without calling a CUDA library.
namespace {
int64_t free_ram = -1;
size_t device_free = 0, device_total = 0;
constexpr int cudaSuccess = 0;
int cudaMemGetInfo(size_t* free, size_t* total) {
    *free = device_free;
    *total = device_total;
    return device_total == 0 ? 1 : cudaSuccess;
}
int cudaGetLastError() { return cudaSuccess; }
}
'''
    core = r'''
struct HostSample { uint64_t available; };
std::optional<HostSample> sample_host_memory() {
    if (free_ram < 0) return std::nullopt;
    return HostSample{static_cast<uint64_t>(free_ram)};
}
int64_t g_kv_resident = 0;
bool g_kv_elastic = false;
bool g_kv_int8 = false, g_kv_q4 = false, g_kv_hybrid = false, g_kv_host_grow = false;
bool qsa_kv_int8() { return g_kv_int8; }
bool qsa_kv_q4() { return g_kv_q4; }
bool qsa_kv_hybrid() { return g_kv_hybrid; }
using strata::kernels::QsaShapes;
'''
    main = r'''
int main(int argc, char** argv) {
    if (argc != 2) return 2;
    if (std::setvbuf(stdout, nullptr, _IONBF, 0) != 0) return 2;
    using namespace strata;
    const auto g = core::kQwen4Geometry;
    const auto s = core::qsa_shapes(g);
    std::printf("GEOMETRY %lld %lld %lld %lld %lld %lld %lld %lld %lld %lld\n",
        (long long)g.n_layers, (long long)g.n_qsa_layers(), (long long)s.n_head,
        (long long)s.n_head_kv, (long long)s.head_dim, (long long)s.n_rot,
        (long long)s.idx_n_head, (long long)s.idx_dim, (long long)s.idx_block, (long long)s.page_size);
    struct Options {
        int64_t max_context, kv_resident, kv_resident_asked;
        int64_t conversation_cache_min_free_mib = 2560;
    } o{};
    int fmt;
    std::string id;
    std::ifstream input(argv[1]);
    if (!input) return 2;
    while (input >> id >> o.max_context >> fmt >> o.kv_resident >> free_ram >> device_free >> device_total) {
        core::g_kv_int8 = fmt == kernels::kKvInt8;
        core::g_kv_q4 = fmt == kernels::kKvQ4;
        core::g_kv_hybrid = fmt == kernels::kKvHybrid;
        core::qsa_set_kv_host_grow(true);
'''
    after = r'''
        const auto p = core::kv_plan(s, o.max_context, 0);
        const auto pages = p.pages;
'''
    output = r'''
        const uint64_t n = g.n_qsa_layers();
        const auto vram = core::qsa_state_bytes(g, o.max_context, true, 0) +
            (n - 1) * core::qsa_state_bytes(g, o.max_context, false, 0);
        std::printf("KVCASE %s %lld %d %lld %lld %llu %llu %llu %d\n", id.c_str(),
            (long long)o.kv_resident, p.mode, (long long)p.pages, (long long)p.slots,
            (unsigned long long)(n * p.slots * kernels::kv_block_bytes(s, fmt)),
            (unsigned long long)vram, (unsigned long long)(p.mode ? n * bytes : 0),
            (int)core::g_kv_host_grow);
    }
    return input.eof() ? 0 : 2;
}
'''
    return (prelude + "namespace strata::kernels {\n" + block_bytes + "}\n" +
            "namespace strata::core {\n" + core + setters + grow + alignment + plan +
            state_size + "}\n" + main + policy + after + host_size + output).encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    witness = make_witness(args.source)
    with args.output.open("xb") as stream:
        stream.write(witness)


if __name__ == "__main__":
    main()
