"""Build a CPU-only witness source from HotRod's pinned request reader."""

import argparse
from hashlib import sha256
from pathlib import Path


SOURCE_SHA256 = "f64b73cddcb68349ad3d24745818e89cf9df90af0a8204ee0006f3c53c506812"


def extract(source, start, end):
    first = source.index(start)
    return source[first:source.index(end, first + len(start))]


def make_witness(input_source: bytes) -> bytes:
    if sha256(input_source).hexdigest() != SOURCE_SHA256:
        raise ValueError("HotRod generate.cpp differs from the pinned source")
    source = input_source.decode("utf-8").replace("\r\n", "\n")
    ids = extract(source, "bool parse_i64_list(", "/// The pool's adapter")
    reader = extract(source, "        struct StdinShared {", "        sp.should_stop =")
    request = extract(source, '            const bool geni = line.rfind("GENI ",',
                      "            req_imgs.clear();")
    guards = extract(source, "            if (max_new < 0 || max_new > o.max_context",
                     "            std::array<int64_t, 3> remote_before")
    # GPU, image, logit bias and optional tail-skip behavior are outside this
    # witness. Fail if a request reaches an unimplemented optional path.
    wrapper = r'''#include <algorithm>
#include <atomic>
#include <charconv>
#include <cmath>
#include <condition_variable>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <deque>
#include <io.h>
#include <memory>
#include <mutex>
#include <sstream>
#include <string>
#include <thread>
#include <vector>

namespace strata {
namespace aux_cpus { void pin_current_thread() {} }
namespace prefill { struct Prefill { static void set_pipe_request(double) {} }; }
namespace core {
int model_last_rank(int) { std::abort(); }
bool parse_logit_bias(const std::string&, int, std::vector<float>&, std::string&) {
    std::abort();
}
}
}
'''
    main = r'''
int main(int argc, char** argv) {
    if (argc != 3) return 2;
    struct {
        long long max_context;
        double pcie_frac = 0.0, spec_min_p = 0.0;
        int batch = 0;
    } o{std::strtoll(argv[1], nullptr, 10)};
    const auto n_vocab = std::strtoll(argv[2], nullptr, 10);
    const bool tuner_on = false;
    const double tuner_minp = -1;
'''
    replay = r'''
    std::string line;
    while (next_line(line)) {
        if (line.rfind("GENI ", 0) == 0) return 2;
'''
    output = r'''
        std::printf("OK %zu %lld %d %lld", line.size(), max_new, req_ckpt, (long long) req_pin);
        for (const auto id : ids) std::printf(" %lld", (long long) id);
        std::printf("\n");
    }
    return std::ferror(stdout) ? 3 : 0;
}
'''
    return (wrapper + ids + main + reader + replay + request + guards + output).encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    witness = make_witness(args.source.read_bytes())
    with args.output.open("xb") as stream:
        stream.write(witness)


if __name__ == "__main__":
    main()
