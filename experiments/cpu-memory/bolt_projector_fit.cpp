// Report the pinned mtmd CPU fit calculation without opening the text model.
#define WIN32_LEAN_AND_MEAN
#include <windows.h>

#include "ggml-backend.h"
#include "mtmd.h"

#include <filesystem>
#include <iostream>
#include <stdexcept>
#include <string>

namespace {

template <typename Fn>
Fn export_function(HMODULE module, const char * name) {
    if (const auto symbol = GetProcAddress(module, name)) {
        return reinterpret_cast<Fn>(symbol);
    }
    throw std::runtime_error(std::string("Missing pinned export: ") + name);
}

HMODULE open_library(const std::filesystem::path & file) {
    if (const auto module = LoadLibraryExW(
            file.c_str(), nullptr,
            LOAD_LIBRARY_SEARCH_DLL_LOAD_DIR | LOAD_LIBRARY_SEARCH_SYSTEM32 | LOAD_LIBRARY_SEARCH_USER_DIRS)) {
        return module;
    }
    throw std::runtime_error("Pinned DLL load failed with error " + std::to_string(GetLastError()));
}

} // namespace

int main(int argc, const char * argv[]) {
    if (argc != 4) {
        std::cerr << "Expected runtime directory, projector path, and pinned fit export\n";
        return 2;
    }
    try {
        const auto runtime = std::filesystem::path(argv[1]);
        if (!runtime.is_absolute() || !std::filesystem::path(argv[2]).is_absolute()) {
            throw std::runtime_error("Expected absolute runtime and projector paths");
        }
        if (!SetDefaultDllDirectories(LOAD_LIBRARY_SEARCH_SYSTEM32 | LOAD_LIBRARY_SEARCH_USER_DIRS) ||
            !AddDllDirectory(runtime.c_str())) {
            throw std::runtime_error("Could not pin the DLL search directories");
        }

        const auto ggml = open_library(runtime / "ggml.dll");
        const auto ggml_base = open_library(runtime / "ggml-base.dll");
        const auto mtmd = open_library(runtime / "mtmd.dll");
        const auto load_backends = export_function<decltype(&ggml_backend_load_all_from_path)>(
            ggml, "ggml_backend_load_all_from_path");
        const auto device_type = export_function<decltype(&ggml_backend_dev_type)>(
            ggml_base, "ggml_backend_dev_type");
        const auto defaults = export_function<decltype(&mtmd_context_params_default)>(
            mtmd, "mtmd_context_params_default");
        const auto fit = export_function<decltype(&mtmd_get_memory_usage)>(mtmd, argv[3]);

        load_backends(argv[1]);
        for (const int image_limit : {-1, 1024}) {
            auto params = defaults();
            params.use_gpu = false;
            params.print_timings = false;
            params.n_threads = 1;
            params.image_max_tokens = image_limit;
            const auto memory = fit(argv[2], params);
            if (memory.backend_mem_usage.empty() || memory.image_max_tokens <= 0) {
                throw std::runtime_error("The projector did not produce a fit estimate");
            }
            size_t cpu_reservation = 0;
            size_t host_reservation = 0;
            size_t cpu_devices = 0;
            for (const auto & [device, reservation] : memory.backend_mem_usage) {
                // The pinned ggml CPU buffer type has a null device pointer.
                if (!device) {
                    host_reservation += reservation;
                    continue;
                }
                if (device_type(device) != GGML_BACKEND_DEVICE_TYPE_CPU) {
                    throw std::runtime_error("The projector reported a non-CPU reservation");
                }
                cpu_reservation += reservation;
                ++cpu_devices;
            }
            std::cout << "{\"requested_max_image_tokens\":" << image_limit
                      << ",\"effective_max_image_tokens\":" << memory.image_max_tokens
                      << ",\"vision_reservation_bytes\":" << cpu_reservation + host_reservation
                      << ",\"explicit_cpu_reservation_bytes\":" << cpu_reservation
                      << ",\"host_reservation_without_device_bytes\":" << host_reservation
                      << ",\"cpu_devices\":" << cpu_devices
                      << ",\"uses_non_causal_attention\":"
                      << (memory.use_non_causal ? "true" : "false") << "}\n";
        }
    } catch (const std::exception & error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
    return 0;
}
