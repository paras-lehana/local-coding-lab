// Compare CPU indexer rankings and attention outputs on authored inputs.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <limits>
#include <numeric>
#include <random>
#include <vector>

#include "ggml.h"
#include "ggml-backend.h"

constexpr int width = 128;
constexpr int rows = 384;
constexpr int heads = 4;
constexpr int queries = 8;
constexpr int top_count = 8;

struct Inputs {
    std::vector<float> keys;
    std::vector<float> values;
    std::vector<float> query;
};

Inputs authored_inputs(unsigned seed) {
    std::minstd_rand random(seed);
    auto noise = [&] { return (static_cast<int>(random() % 4096) - 2048) / 2048.0f; };
    Inputs inputs;
    inputs.keys.resize(width * rows);
    inputs.values.resize(width * rows);
    inputs.query.resize(width * heads * queries);
    std::generate(inputs.keys.begin(), inputs.keys.end(), noise);
    std::generate(inputs.values.begin(), inputs.values.end(), noise);
    for (int query = 0; query < queries; ++query) {
        const auto planted = width * (query * 37 + 11);
        for (int head = 0; head < heads; ++head) {
            for (int dim = 0; dim < width; ++dim) {
                const int position = (query * heads + head) * width + dim;
                inputs.query[position] = head == 0 ? inputs.keys[planted + dim] + 0.08f * noise() : noise();
            }
        }
    }
    return inputs;
}

bool write_quantized(ggml_tensor * tensor, const std::vector<float> & values) {
    std::vector<unsigned char> bytes(ggml_nbytes(tensor));
    if (ggml_quantize_chunk(tensor->type, values.data(), bytes.data(), 0, rows, width, nullptr) != bytes.size()) {
        return false;
    }
    ggml_backend_tensor_set(tensor, bytes.data(), 0, bytes.size());
    return true;
}

bool evaluate(ggml_backend_sched_t scheduler, const Inputs & inputs, bool indexer,
              ggml_type key_type, ggml_type value_type, std::vector<float> & result) {
    auto context = ggml_init({1024 * 1024, nullptr, true});
    if (!context) {
        return false;
    }
    auto query = ggml_new_tensor_4d(context, GGML_TYPE_F32, width, indexer ? heads : queries,
                                   indexer ? queries : heads, 1);
    auto keys = ggml_new_tensor_4d(context, key_type, width, indexer ? 1 : rows, indexer ? rows : 1, 1);
    auto mask = ggml_new_tensor_2d(context, GGML_TYPE_F16, rows, queries);
    auto auxiliary = indexer ? ggml_new_tensor_2d(context, GGML_TYPE_F32, heads, queries)
                             : ggml_new_tensor_3d(context, value_type, width, rows, 1);
    auto output = indexer ? ggml_lightning_indexer(context, query, keys, auxiliary, mask)
                          : ggml_flash_attn_ext(context, query, keys, auxiliary, mask,
                                               1.0f / std::sqrt(static_cast<float>(width)), 0, 0);
    for (auto tensor : {query, keys, auxiliary, mask}) {
        ggml_set_input(tensor);
    }
    ggml_set_output(output);
    auto graph = ggml_new_graph_custom(context, 128, false);
    ggml_build_forward_expand(graph, output);
    bool valid = ggml_backend_sched_alloc_graph(scheduler, graph);
    if (valid) {
        std::vector<float> query_values(inputs.query);
        if (!indexer) {
            for (int token = 0; token < queries; ++token) {
                for (int head = 0; head < heads; ++head) {
                    std::copy_n(inputs.query.data() + (token * heads + head) * width, width,
                                query_values.data() + (head * queries + token) * width);
                }
            }
        }
        ggml_backend_tensor_set(query, query_values.data(), 0, query_values.size() * sizeof(float));
        std::array<ggml_fp16_t, rows * queries> mask_values{};
        ggml_backend_tensor_set(mask, mask_values.data(), 0, sizeof(mask_values));
        valid = write_quantized(keys, inputs.keys);
        if (indexer) {
            std::array<float, heads * queries> weights{};
            for (int i = 0; i < static_cast<int>(weights.size()); ++i) {
                weights[i] = i % heads == 0 ? 1.0f : 0.33f;
            }
            ggml_backend_tensor_set(auxiliary, weights.data(), 0, sizeof(weights));
        } else {
            valid = valid && write_quantized(auxiliary, inputs.values);
        }
        valid = valid && ggml_backend_sched_graph_compute(scheduler, graph) == GGML_STATUS_SUCCESS;
    }
    if (valid) {
        result.resize(ggml_nelements(output));
        ggml_backend_tensor_get(output, result.data(), 0, ggml_nbytes(output));
        valid = std::all_of(result.begin(), result.end(), [](float score) { return std::isfinite(score); });
    }
    ggml_backend_sched_reset(scheduler);
    ggml_free(context);
    return valid;
}

std::array<int, top_count> top_rows(const float * scores) {
    std::array<int, rows> order{};
    std::iota(order.begin(), order.end(), 0);
    std::partial_sort(order.begin(), order.begin() + top_count, order.end(), [&](int a, int b) {
        return scores[a] == scores[b] ? a < b : scores[a] > scores[b];
    });
    std::array<int, top_count> selected{};
    std::copy_n(order.cbegin(), top_count, selected.begin());
    return selected;
}

double relative_l2(const std::vector<float> & reference, const std::vector<float> & actual) {
    double error = 0, norm = 0;
    for (size_t i = 0; i < reference.size(); ++i) {
        const double delta = static_cast<double>(reference[i]) - actual[i];
        error += delta * delta;
        norm += static_cast<double>(reference[i]) * reference[i];
    }
    return norm > 0 ? std::sqrt(error / norm) : std::numeric_limits<double>::infinity();
}

bool test_seed(ggml_backend_sched_t scheduler, unsigned seed) {
    const auto inputs = authored_inputs(seed);
    std::vector<float> index_reference, flash_reference, actual;
    if (!evaluate(scheduler, inputs, true, GGML_TYPE_F16, GGML_TYPE_F16, index_reference) ||
        !evaluate(scheduler, inputs, false, GGML_TYPE_F16, GGML_TYPE_F16, flash_reference)) {
        return false;
    }
    for (auto type : {GGML_TYPE_Q8_0, GGML_TYPE_Q4_0}) {
        if (!evaluate(scheduler, inputs, true, type, GGML_TYPE_F16, actual)) {
            return false;
        }
        int same_top = 0, overlap = 0;
        for (int token = 0; token < queries; ++token) {
            const auto reference = top_rows(index_reference.data() + token * rows);
            const auto tested = top_rows(actual.data() + token * rows);
            same_top += reference.front() == tested.front();
            for (int id : reference) {
                overlap += std::find(tested.cbegin(), tested.cend(), id) != tested.cend();
            }
        }
        std::printf("INDEX seed=%u k=%s top1=%d/%d top8=%d/%d relative_l2=%.9f\n", seed,
                    ggml_type_name(type), same_top, queries, overlap, queries * top_count, relative_l2(index_reference, actual));
    }
    const std::array<std::array<ggml_type, 2>, 4> pairs{{
        {GGML_TYPE_Q8_0, GGML_TYPE_Q8_0}, {GGML_TYPE_Q8_0, GGML_TYPE_F16},
        {GGML_TYPE_Q8_0, GGML_TYPE_Q4_0}, {GGML_TYPE_Q4_0, GGML_TYPE_Q4_0},
    }};
    for (const auto & pair : pairs) {
        if (!evaluate(scheduler, inputs, false, pair[0], pair[1], actual)) {
            return false;
        }
        std::printf("FLASH seed=%u k=%s v=%s relative_l2=%.9f\n", seed,
                    ggml_type_name(pair[0]), ggml_type_name(pair[1]), relative_l2(flash_reference, actual));
    }
    return true;
}

int main(int argc, char **argv) {
    if (argc != 2 || !ggml_backend_load(argv[1]) || ggml_backend_dev_count() != 1) {
        return 2;
    }
    const auto device = ggml_backend_dev_by_type(GGML_BACKEND_DEVICE_TYPE_CPU);
    auto backend = device ? ggml_backend_dev_init(device, nullptr) : nullptr;
    if (!backend) {
        return 3;
    }
    auto scheduler = ggml_backend_sched_new(&backend, nullptr, 1, 128, false, false);
    if (!scheduler) {
        ggml_backend_free(backend);
        return 4;
    }
    const bool valid = test_seed(scheduler, 73) && test_seed(scheduler, 97) && test_seed(scheduler, 123);
    ggml_backend_sched_free(scheduler);
    ggml_backend_free(backend);
    return valid ? 0 : 5;
}
