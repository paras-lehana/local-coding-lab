#include "strata/artifact/gguf_reader.hpp"
#include "strata/kernels/ngram.hpp"

#include "ggml.h"

#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <fstream>
#include <iostream>
#include <iterator>
#include <span>
#include <stdexcept>
#include <string>
#include <vector>

namespace {

using strata::kernels::NGRAM_SIZE;
using strata::kernels::PLE_N_HEADS;
using strata::kernels::PleConsts;
using strata::kernels::PleIo;
using strata::kernels::PleIoOptions;
using strata::kernels::PleTable;
using Clock = std::chrono::steady_clock;

PleConsts read_constants(const strata::GgufFile& metadata, uint64_t rows) {
    const std::string prefix = std::string(strata::model_family_arch(strata::model_family(metadata))) + ".ple.";
    const auto load = [&](const char* key, auto& target) {
        const auto* value = metadata.get(prefix + key);
        if (!value || value->items.size() != std::size(target)) {
            throw std::runtime_error("missing or invalid model PLE constants");
        }
        std::transform(value->items.begin(), value->items.end(), std::begin(target),
                       [](const auto& item) { return item.u; });
    };
    PleConsts constants{};
    load("layer_multipliers", constants.mult);
    load("head_vocab_sizes", constants.vocab);
    load("head_offsets", constants.offset);
    for (size_t head = 0; head < PLE_N_HEADS; ++head) {
        if (constants.offset[head] >= rows || constants.vocab[head] == 0 ||
            constants.vocab[head] > rows - constants.offset[head]) {
            throw std::runtime_error("PLE head outside the model table");
        }
    }
    return constants;
}

std::vector<int32_t> prompt_tokens(std::istream& input, bool instruction_prompt) {
    std::vector<int32_t> tokens;
    std::string field;
    while (std::getline(input, field, ',')) {
        const int token = std::stoi(field);
        if (token < 0 || token >= 248320 || tokens.size() == 2048) {
            throw std::runtime_error("token ID or prompt length outside the Qwen4 witness bounds");
        }
        tokens.push_back(static_cast<int32_t>(token));
    }
    if (instruction_prompt ? tokens.size() < 128 : tokens.size() != 28) {
        throw std::runtime_error("unexpected prompt length for the selected witness");
    }
    return tokens;
}

std::vector<uint32_t> prompt_rows(const std::vector<int32_t>& tokens, const PleConsts& constants) {
    std::vector<uint32_t> rows;
    std::array<int32_t, NGRAM_SIZE - 1> prior;
    prior.fill(strata::kernels::TOKEN_NULL);
    for (const auto token : tokens) {
        const auto start = rows.size();
        rows.resize(start + PLE_N_HEADS);
        strata::kernels::ngram_rows(&token, prior.data(), 1, constants, rows.data() + start);
        std::rotate(prior.begin(), prior.begin() + 1, prior.end());
        prior.back() = token;
    }
    return rows;
}

std::vector<float> ggml_reference(const std::string& shard, uint64_t base,
                                  const std::vector<uint32_t>& rows, size_t width) {
    const auto* traits = ggml_get_type_traits(GGML_TYPE_IQ4_NL);
    if (!traits || !traits->to_float) {
        throw std::runtime_error("ggml IQ4_NL reference unavailable");
    }
    const auto row_bytes = ggml_row_size(GGML_TYPE_IQ4_NL, static_cast<int64_t>(width));
    std::vector<char> raw(row_bytes);
    std::vector<float> values(rows.size() * width);
    std::ifstream file(shard, std::ios::binary);
    for (size_t i = 0; i < rows.size(); ++i) {
        const uint64_t offset = base + uint64_t(rows[i]) * row_bytes;
        file.seekg(static_cast<std::streamoff>(offset));
        if (!file.read(raw.data(), static_cast<std::streamsize>(row_bytes))) {
            throw std::runtime_error("bounded reference read failed");
        }
        traits->to_float(raw.data(), values.data() + i * width, static_cast<int64_t>(width));
    }
    return values;
}

void check_gather(PleTable& table, const char* arm, const std::vector<uint32_t>& rows,
                  const std::vector<float>& expected) {
    std::vector<float> observed(expected.size());
    std::string error;
    const auto start = Clock::now();
    if (!table.gather_batch(rows.data(), rows.size() / PLE_N_HEADS, observed.data(), error)) {
        throw std::runtime_error(error);
    }
    const auto elapsed = std::chrono::duration<double, std::milli>(Clock::now() - start).count();
    if (!std::equal(observed.begin(), observed.end(), expected.begin(),
                    [](float actual, float reference) { return std::isfinite(actual) && actual == reference; })) {
        throw std::runtime_error(std::string(arm) + " differs from ggml IQ4_NL reference");
    }
    std::cout << arm << " rows=" << rows.size() << " values=" << observed.size()
              << " gather_ms=" << elapsed << '\n';
    const auto io = table.io_report();
    if (!io.empty()) {
        std::cout << arm << " " << io << '\n';
    }
}

void compare(const std::string& shard, const char* first, const char* second,
             const PleIoOptions& options, const std::vector<uint32_t>& rows,
             const std::vector<float>& expected, uint64_t count, uint64_t width) {
    PleTable table;
    std::string error;
    if (!table.open(shard, error, options)) {
        throw std::runtime_error(error);
    }
    if (table.mode() != options.mode || table.rows() != count ||
        table.dim() != width || table.locked() || std::string(table.format()) != "IQ4_NL") {
        throw std::runtime_error("table settings differ from the intended arm");
    }
    check_gather(table, first, rows, expected);
    check_gather(table, second, rows, expected);
}

void tune(const std::string& shard, const std::vector<uint32_t>& rows,
          const std::vector<float>& expected, const std::vector<uint32_t>& changed_rows,
          const std::vector<float>& changed_expected, std::span<const int> depths,
          std::span<const int> cache_sizes) {
    for (const int depth : depths) {
        for (const int cache_size : cache_sizes) {
            PleIoOptions options;
            options.max_inflight = depth;
            options.cache_rows = cache_size;
            PleTable table;
            std::string error;
            if (!table.open(shard, error, options) || table.mode() != PleIo::Direct) {
                throw std::runtime_error(error);
            }
            const auto prefix = "d" + std::to_string(depth) + "-c" + std::to_string(cache_size);
            check_gather(table, (prefix + "-first").c_str(), rows, expected);
            check_gather(table, (prefix + "-repeat").c_str(), rows, expected);
            check_gather(table, (prefix + "-middle").c_str(), changed_rows, changed_expected);
        }
    }
}

}  // namespace

int main(int argc, char** argv) {
    const std::string mode = argc == 4 ? argv[3] : "";
    if (argc != 3 && (argc != 4 || (mode != "--tune" && mode != "--prefill"))) {
        std::cerr << "usage: hotrod_qwen4_ple_check FIRST_GGUF_SHARD TOKENS_FILE [--tune|--prefill]\n";
        return 2;
    }
    const bool instruction_prompt = mode == "--prefill";
    try {
        const auto model = strata::GgufModel::open(argv[1]);
        size_t shard = 0;
        const auto* tensor = model.find("per_layer_token_embd.weight", &shard);
        if (!tensor || !model.in_bounds(*tensor, shard) || tensor->shape.size() != 2 ||
            tensor->shape[0] != 128 || std::string(tensor->type_name()) != "IQ4_NL") {
            throw std::runtime_error("unexpected Qwen4 lookup tensor");
        }
        const auto path = strata::gguf_split_paths(argv[1]).at(shard);
        const auto base = model.shard(shard).data_start() + tensor->offset;
        const auto count = tensor->shape[1];
        std::ifstream prompt(argv[2]);
        auto tokens = prompt_tokens(prompt, instruction_prompt);
        const auto constants = read_constants(model.meta(), count);
        const auto rows = prompt_rows(tokens, constants);
        const auto expected = ggml_reference(path, base, rows, 128);
        std::cout << "table shard=" << shard + 1 << " offset=" << base << " rows=" << count << '\n';
        if (argc == 4) {
            const size_t middle = instruction_prompt ? tokens.size() / 2 : 16;
            const auto replacement = std::find_if(tokens.begin() + middle + 1, tokens.end(),
                                                  [&](int32_t token) { return token != tokens[middle]; });
            if (replacement == tokens.end()) {
                throw std::runtime_error("missing distinct replacement token");
            }
            tokens[middle] = *replacement;
            const auto changed_rows = prompt_rows(tokens, constants);
            size_t different = 0;
            for (size_t i = 0; i < rows.size(); ++i) {
                different += rows[i] != changed_rows[i];
            }
            if (different == 0) {
                throw std::runtime_error("the middle-token replacement changed no lookup rows");
            }
            std::cout << "middle-edit token_index=" << middle << " changed_rows=" << different << '\n';
            const auto edited = ggml_reference(path, base, changed_rows, 128);
            if (instruction_prompt) {
                constexpr std::array depths{64};
                constexpr std::array cache_sizes{0, 8192, 32768, 131072};
                tune(path, rows, expected, changed_rows, edited, depths, cache_sizes);
            } else {
                constexpr std::array depths{64, 256, 16};
                constexpr std::array cache_sizes{131072, 0, 512, 128};
                tune(path, rows, expected, changed_rows, edited, depths, cache_sizes);
            }
            return 0;
        }
        PleIoOptions options;
        options.max_inflight = 64;
        options.cache_rows = 131072;
        compare(path, "direct-first", "direct-repeat", options, rows, expected, count, 128);
        options.cache_rows = 0;
        compare(path, "zero-cache-first", "zero-cache-repeat", options, rows, expected, count, 128);
        options.mode = PleIo::Mmap;
        compare(path, "mmap-first", "mmap-repeat", options, rows, expected, count, 128);
        return 0;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
