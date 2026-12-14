// Bounded native lookup-table replay for frozen cold, repeat and edit packets.
#include "strata/artifact/gguf_reader.hpp"
#include "strata/kernels/ngram.hpp"

#include "ggml.h"

#include <algorithm>
#include <array>
#include <charconv>
#include <chrono>
#include <cmath>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <string_view>
#include <unordered_map>
#include <vector>

namespace {

namespace kernels = strata::kernels;
using Clock = std::chrono::steady_clock;
constexpr size_t width = 128;
constexpr size_t max_tokens = 131072;
constexpr size_t max_reference_rows = 8192;
using Row = std::array<float, width>;

unsigned number(std::string_view text) {
    unsigned value = 0;
    const auto [end, status] = std::from_chars(text.data(), text.data() + text.size(), value);
    if (status != std::errc{} || end != text.data() + text.size()) {
        throw std::runtime_error("Expected an unsigned integer");
    }
    return value;
}

std::vector<int32_t> read_tokens(const char* path) {
    std::ifstream input(path, std::ios::binary);
    std::vector<int32_t> tokens;
    std::string field;
    while (std::getline(input, field, ',')) {
        const auto token = number(field);
        if (token >= 248320 || tokens.size() >= max_tokens) {
            throw std::runtime_error("Token outside Qwen4 witness bounds");
        }
        tokens.push_back(static_cast<int32_t>(token));
    }
    if (!input.eof() || tokens.empty()) {
        throw std::runtime_error("Could not read a nonempty token vector");
    }
    return tokens;
}

kernels::PleConsts read_constants(const strata::GgufFile& metadata, uint64_t row_count) {
    kernels::PleConsts constants{};
    const auto arch = std::string(strata::model_family_arch(strata::model_family(metadata)));
    const auto load = [&](const char* name, auto& values) {
        const auto* value = metadata.get(arch + ".ple." + name);
        if (!value || value->items.size() != std::size(values)) {
            throw std::runtime_error("Unexpected Qwen4 lookup constants");
        }
        std::transform(value->items.begin(), value->items.end(), std::begin(values),
                       [](const auto& item) { return item.u; });
    };
    load("layer_multipliers", constants.mult);
    load("head_vocab_sizes", constants.vocab);
    load("head_offsets", constants.offset);
    for (size_t i = 0; i < kernels::PLE_N_HEADS; ++i) {
        if (constants.offset[i] >= row_count || !constants.vocab[i] ||
            constants.vocab[i] > row_count - constants.offset[i]) {
            throw std::runtime_error("Lookup head is out of range");
        }
    }
    return constants;
}

class ReferenceRows {
public:
    ReferenceRows(const std::string& path, uint64_t offset)
        : file(path, std::ios::binary), table_offset(offset),
          bytes(ggml_row_size(GGML_TYPE_IQ4_NL, width)),
          traits(ggml_get_type_traits(GGML_TYPE_IQ4_NL)), raw(bytes) {
        if (!file || bytes != 72 || !traits || !traits->to_float) {
            throw std::runtime_error("IQ4_NL reference unavailable");
        }
    }

    const Row& at(uint32_t index) {
        const auto existing = rows.find(index);
        if (existing != rows.end()) {
            return existing->second;
        }
        if (rows.size() >= max_reference_rows) {
            throw std::runtime_error("References exceeded the resident witness limit");
        }
        file.seekg(static_cast<std::streamoff>(table_offset + uint64_t(index) * bytes));
        if (!file.read(raw.data(), static_cast<std::streamsize>(raw.size()))) {
            throw std::runtime_error("Exact reference read failed");
        }
        Row decoded;
        traits->to_float(raw.data(), decoded.data(), width);
        if (!std::all_of(decoded.begin(), decoded.end(), [](float value) { return std::isfinite(value); })) {
            throw std::runtime_error("Nonfinite reference row");
        }
        return rows.emplace(index, decoded).first->second;
    }

    size_t size() const { return rows.size(); }

private:
    std::ifstream file;
    uint64_t table_offset;
    size_t bytes;
    const ggml_type_traits* traits;
    std::vector<char> raw;
    std::unordered_map<uint32_t, Row> rows;
};

struct Verification {
    size_t stride;
    size_t edit_start;
    size_t edit_end;

    bool includes(size_t row, size_t total) const {
        const size_t token = row / kernels::PLE_N_HEADS;
        return row % stride == 0 || row + 1 == total || (token >= edit_start && token < edit_end);
    }
};

void replay(kernels::PleTable& table, const char* label, const std::vector<int32_t>& tokens,
            const kernels::PleConsts& constants, size_t chunk, const Verification& verification,
            ReferenceRows& reference) {
    std::vector<uint32_t> rows(chunk * kernels::PLE_N_HEADS);
    std::vector<float> observed(rows.size() * width);
    std::array<int32_t, kernels::NGRAM_SIZE - 1> previous;
    previous.fill(kernels::TOKEN_NULL);
    Clock::duration gather_time{};
    const auto begin = Clock::now();
    const size_t total_rows = tokens.size() * kernels::PLE_N_HEADS;
    size_t verified = 0;
    for (size_t position = 0; position < tokens.size(); position += chunk) {
        const auto count = std::min(chunk, tokens.size() - position);
        for (size_t i = 0; i < count; ++i) {
            const auto token = tokens[position + i];
            kernels::ngram_rows(&token, previous.data(), 1, constants, rows.data() + i * kernels::PLE_N_HEADS);
            std::rotate(previous.begin(), previous.begin() + 1, previous.end());
            previous.back() = token;
        }
        std::string error;
        const auto start = Clock::now();
        if (!table.gather_batch(rows.data(), count, observed.data(), error)) {
            throw std::runtime_error(error);
        }
        gather_time += Clock::now() - start;
        for (size_t i = 0; i < count * kernels::PLE_N_HEADS; ++i) {
            if (!verification.includes(position * kernels::PLE_N_HEADS + i, total_rows)) {
                continue;
            }
            const auto& expected = reference.at(rows[i]);
            if (!std::equal(expected.begin(), expected.end(), observed.data() + i * width)) {
                throw std::runtime_error("Native lookup row differs from independent ggml reference");
            }
            ++verified;
        }
    }
    using Milliseconds = std::chrono::duration<double, std::milli>;
    std::cout << label << " tokens=" << tokens.size() << " verified_values="
              << verified * width << " reference_rows=" << reference.size()
              << " gather_ms=" << Milliseconds(gather_time).count()
              << " wall_ms=" << Milliseconds(Clock::now() - begin).count() << '\n'
              << label << ' ' << table.io_report() << std::endl;
}

}  // namespace

int main(int argc, char** argv) {
    if (argc < 6) {
        std::cerr << "usage: hotrod_qwen4_ple_stream FIRST_SHARD COLD_TOKENS EDIT_TOKENS CHUNK CACHE_ROWS "
                     "[--sample-reference] [--mmap | --mmap-no-prefetch]\n";
        return 2;
    }
    try {
        bool sampled = false;
        auto mode = kernels::PleIo::Direct;
        bool prefetch = true;
        for (int i = 6; i < argc; ++i) {
            const std::string_view option(argv[i]);
            if (option == "--sample-reference" && !sampled) {
                sampled = true;
            } else if ((option == "--mmap" || option == "--mmap-no-prefetch") && mode == kernels::PleIo::Direct) {
                mode = kernels::PleIo::Mmap;
                prefetch = option == "--mmap";
            } else {
                throw std::runtime_error("Unknown or repeated lookup option");
            }
        }
        const size_t chunk = number(argv[4]);
        const auto cache = number(argv[5]);
        if ((chunk != 128 && chunk != 512) || (cache != 0 && cache != 32768 && cache != 131072 && cache != 262144)) {
            throw std::runtime_error("Chunk or cache outside tested bounds");
        }
        if (mode == kernels::PleIo::Mmap && cache != 0) {
            throw std::runtime_error("Mapped lookup uses the OS cache and requires CACHE_ROWS=0");
        }
        const auto cold = read_tokens(argv[2]);
        const auto edited = read_tokens(argv[3]);
        if (edited.size() != cold.size() || cold == edited) {
            throw std::runtime_error("Expected a size-matched edit");
        }
        const auto edit_start = static_cast<size_t>(std::mismatch(cold.begin(), cold.end(), edited.begin()).first - cold.begin());
        const auto suffix = static_cast<size_t>(std::mismatch(cold.rbegin(), cold.rend(), edited.rbegin()).first - cold.rbegin());
        const auto edit_end = std::min(cold.size(), cold.size() - suffix + kernels::NGRAM_SIZE - 1);
        if (sampled && edit_end - edit_start > 64) {
            throw std::runtime_error("The edited window exceeds the sampled reference budget");
        }
        const Verification verification{sampled ? size_t{127} : size_t{1}, edit_start, edit_end};
        const auto model = strata::GgufModel::open(argv[1]);
        size_t shard = 0;
        const auto* tensor = model.find("per_layer_token_embd.weight", &shard);
        if (!tensor || !model.in_bounds(*tensor, shard) || tensor->shape.size() != 2 ||
            tensor->shape[0] != width || std::string(tensor->type_name()) != "IQ4_NL") {
            throw std::runtime_error("Unexpected Qwen4 lookup tensor");
        }
        const auto path = strata::gguf_split_paths(argv[1]).at(shard);
        const auto constants = read_constants(model.meta(), tensor->shape[1]);
        const auto base = model.shard(shard).data_start() + tensor->offset;
        kernels::PleIoOptions options;
        options.mode = mode;
        options.max_inflight = 64;
        options.cache_rows = cache;
        kernels::ple_prefetch_enable(prefetch);
        kernels::PleTable table;
        std::string error;
        if (!table.open(path, error, options)) {
            throw std::runtime_error(error);
        }
        if (table.mode() != mode || table.locked() || table.rows() != tensor->shape[1] ||
            table.dim() != width || std::string(table.format()) != "IQ4_NL") {
            throw std::runtime_error("Native table differs from the intended lookup mode");
        }
        std::cout << "table shard=" << shard + 1 << " offset=" << base << " rows=" << table.rows()
                  << " chunk=" << chunk << " cache=" << cache << '\n';
        if (mode == kernels::PleIo::Mmap) {
            std::cout << "mapped prefetch=" << kernels::ple_prefetch_enabled() << " locked=" << table.locked() << '\n';
        }
        if (sampled) {
            std::cout << "reference stride=" << verification.stride << " edit_start=" << edit_start
                      << " edit_end=" << edit_end << '\n';
        }
        ReferenceRows reference(path, base);
        replay(table, "cold", cold, constants, chunk, verification, reference);
        if (cache != 0 || mode == kernels::PleIo::Mmap) {
            replay(table, "repeat", cold, constants, chunk, verification, reference);
            replay(table, "edited", edited, constants, chunk, verification, reference);
        }
        return 0;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
