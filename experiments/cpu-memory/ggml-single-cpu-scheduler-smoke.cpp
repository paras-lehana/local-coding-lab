// Compare arithmetic and graph resets on stock and opt-in CPU schedulers.
#include <array>
#include <cstdio>

#include "ggml.h"
#include "ggml-backend.h"

bool evaluate(ggml_backend_sched_t scheduler, size_t length, int pass) {
    auto context = ggml_init({1024 * 1024, nullptr, true});
    if (!context) {
        return false;
    }
    auto left = ggml_new_tensor_1d(context, GGML_TYPE_F32, length + 1);
    auto right = ggml_new_tensor_1d(context, GGML_TYPE_F32, length);
    auto view = ggml_view_1d(context, left, length, sizeof(float));
    auto output = ggml_add(context, ggml_scale(context, view, 2.0f), right);
    ggml_set_input(left);
    ggml_set_input(right);
    ggml_set_output(output);
    auto graph = ggml_new_graph_custom(context, 128, false);
    ggml_build_forward_expand(graph, output);

    std::array<float, 129> left_values{};
    std::array<float, 128> right_values{}, actual{};
    for (size_t i = 0; i <= length; ++i) {
        left_values[i] = static_cast<float>(i) - pass;
    }
    for (size_t i = 0; i < length; ++i) {
        right_values[i] = static_cast<float>(i % 7) + pass;
    }

    bool valid = ggml_backend_sched_alloc_graph(scheduler, graph);
    if (valid) {
        ggml_backend_tensor_set(left, left_values.data(), 0, (length + 1) * sizeof(float));
        ggml_backend_tensor_set(right, right_values.data(), 0, length * sizeof(float));
        valid = ggml_backend_sched_graph_compute(scheduler, graph) == GGML_STATUS_SUCCESS;
    }
    if (valid) {
        ggml_backend_tensor_get(output, actual.data(), 0, length * sizeof(float));
        for (size_t i = 0; i < length; ++i) {
            if (actual[i] != 2.0f * left_values[i + 1] + right_values[i]) {
                valid = false;
                break;
            }
        }
    }

    ggml_backend_sched_reset(scheduler);
    ggml_free(context);
    return valid;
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
    std::array<ggml_backend_t, 1> backends{backend};
    const std::array<size_t, 4> widths{17, 64, 31, 97};
    for (bool parallel : {false, true}) {
        auto scheduler = ggml_backend_sched_new(backends.data(), nullptr, 1, 128, parallel, false);
        if (!scheduler) {
            ggml_backend_free(backend);
            return 4;
        }
        for (size_t pass = 0; pass < widths.size(); ++pass) {
            if (!evaluate(scheduler, widths[pass], static_cast<int>(pass))) {
                ggml_backend_sched_free(scheduler);
                ggml_backend_free(backend);
                return 5;
            }
        }
        ggml_backend_sched_free(scheduler);
        std::printf("GRAPH_OK parallel=%d passes=%zu\n", parallel, widths.size());
    }
    ggml_backend_free(backend);
    return 0;
}
