// Exercise the pinned Prism model loader with a CPU backend and no allocated weights.
#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <psapi.h>
#include <cstdio>
#include <cstdlib>
#include <cwchar>
#include <malloc.h>
#include <new.h>
#include <string>
#include "llama.h"

char * decimal(char * out, size_t number) {
    char reverse[32];
    size_t count = 0;
    do {
        reverse[count++] = static_cast<char>('0' + number % 10);
        number /= 10;
    } while (number);
    while (count) {
        *out++ = reverse[--count];
    }
    return out;
}

char * literal(char * out, const char * value) {
    while (*value) {
        *out++ = *value++;
    }
    return out;
}

int __cdecl report_failed_allocation(size_t bytes) {
    PROCESS_MEMORY_COUNTERS_EX usage = {};
    const auto sampled = K32GetProcessMemoryInfo(GetCurrentProcess(),
        reinterpret_cast<PROCESS_MEMORY_COUNTERS *>(&usage), sizeof(usage));
    char line[120];
    auto out = literal(line, "ALLOC_FAILURE requested_bytes=");
    out = decimal(out, bytes);
    out = literal(out, " private_commit_bytes=");
    out = decimal(out, sampled ? usage.PrivateUsage : 0);
    *out++ = '\n';
    DWORD written = 0;
    WriteFile(GetStdHandle(STD_ERROR_HANDLE), line, static_cast<DWORD>(out - line), &written, nullptr);
    // Preserve the runtime's original failed-allocation path.
    return 0;
}

template <typename T>
T symbol(HMODULE dll, const char * name) {
    auto proc = GetProcAddress(dll, name);
    if (!proc) {
        std::fprintf(stderr, "missing runtime export %s (%lu)\n", name, GetLastError());
        std::exit(6);
    }
    return reinterpret_cast<T>(proc);
}

HMODULE load(const wchar_t * name) {
    auto dll = LoadLibraryExW(name, nullptr, LOAD_LIBRARY_SEARCH_APPLICATION_DIR | LOAD_LIBRARY_SEARCH_SYSTEM32);
    if (!dll) {
        std::fwprintf(stderr, L"cannot load %ls (%lu)\n", name, GetLastError());
        std::exit(7);
    }
    return dll;
}

llama_context_params probe_context(llama_context_params settings) {
    settings.n_ctx = 4096;
    settings.n_batch = 128;
    settings.n_ubatch = 128;
    settings.n_seq_max = 1;
    settings.n_threads = 2;
    settings.n_threads_batch = 2;
    settings.offload_kqv = false;
    settings.op_offload = false;
    settings.type_k = GGML_TYPE_F16;
    settings.type_v = GGML_TYPE_F16;
    settings.flash_attn_type = LLAMA_FLASH_ATTN_TYPE_ENABLED;
    return settings;
}

int main(int argc, char ** argv) {
    _set_new_handler(report_failed_allocation);
    _set_new_mode(1);
    if (argc == 2 && std::string(argv[1]) == "allocator-control") {
        // This request exceeds the independent hard Job ceiling. Never touch the buffer.
        constexpr size_t bytes = 320 * 1024 * 1024;
        auto value = _aligned_malloc(bytes, 64);
        if (value) {
            _aligned_free(value);
            return 25;
        }
        std::printf("ALLOC_CONTROL_EXPECTED_NULL payload_bytes=%zu\n", bytes);
        return 0;
    }
    if (argc < 4 || argc > 5 || (!SetDefaultDllDirectories(LOAD_LIBRARY_SEARCH_APPLICATION_DIR | LOAD_LIBRARY_SEARCH_SYSTEM32))) {
        return 2;
    }
    const auto backends = load(L"ggml.dll");
    const auto base = load(L"ggml-base.dll");
    const auto llama = load(L"llama.dll");
    auto init = symbol<decltype(&llama_backend_init)>(llama, "llama_backend_init");
    auto close = symbol<decltype(&llama_backend_free)>(llama, "llama_backend_free");
    auto register_cpu = symbol<decltype(&ggml_backend_load)>(backends, "ggml_backend_load");
    auto count = symbol<decltype(&ggml_backend_dev_count)>(backends, "ggml_backend_dev_count");
    auto get_device = symbol<decltype(&ggml_backend_dev_get)>(backends, "ggml_backend_dev_get");
    auto type = symbol<decltype(&ggml_backend_dev_type)>(base, "ggml_backend_dev_type");
    auto defaults = symbol<decltype(&llama_model_default_params)>(llama, "llama_model_default_params");
    auto load_model = symbol<decltype(&llama_model_load_from_file)>(llama, "llama_model_load_from_file");
    auto free_model = symbol<decltype(&llama_model_free)>(llama, "llama_model_free");
    auto model_size = symbol<decltype(&llama_model_size)>(llama, "llama_model_size");
    auto layers_nextn = symbol<decltype(&llama_model_n_layer_nextn)>(llama, "llama_model_n_layer_nextn");
    auto param_count = symbol<decltype(&llama_model_n_params)>(llama, "llama_model_n_params");

    init();
    if (!register_cpu(argv[3]) || count() != 1 || type(get_device(0)) != GGML_BACKEND_DEVICE_TYPE_CPU ||
        GetModuleHandleW(L"ggml-cuda.dll")) {
        close();
        return 3;
    }
    auto options = defaults();
    ggml_backend_dev_t no_offload[] = { nullptr };
    options.devices = no_offload;
    options.n_gpu_layers = 0;
    options.load_mode = LLAMA_LOAD_MODE_NONE;
    options.vocab_only = false;
    options.no_alloc = true;
    options.load_mtp = true;
    const auto mode = std::string(argv[2]);
    const bool separate_context = mode == "target-context" || mode == "target-small-context" || mode == "external-context";
    if (!(mode == "paired" ? argc == 5 : (mode == "target" || mode == "external" || separate_context) && argc == 4)) {
        close();
        return 4;
    }
    auto model = load_model(argv[1], options);
    if (!model) {
        close();
        return 20;
    }
    if (separate_context) {
        auto defaults_ctx = symbol<decltype(&llama_context_default_params)>(llama, "llama_context_default_params");
        auto create = symbol<decltype(&llama_init_from_model)>(llama, "llama_init_from_model");
        auto n_ctx = symbol<decltype(&llama_n_ctx)>(llama, "llama_n_ctx");
        auto free_ctx = symbol<decltype(&llama_free)>(llama, "llama_free");
        auto settings = probe_context(defaults_ctx());
        if (mode == "target-small-context") {
            settings.n_ctx = 512;
        }
        if (mode == "external-context") {
            settings.n_ctx = 1024;
            settings.ctx_type = LLAMA_CONTEXT_TYPE_MTP;
        }
        auto ctx = create(model, settings);
        const auto ok = ctx && n_ctx(ctx) == settings.n_ctx && !GetModuleHandleW(L"ggml-cuda.dll");
        if (ok) {
            std::printf("NOALLOC_CONTEXT_OK mode=%s ctx=%u ubatch=%u cpu_devices=%zu\n",
                argv[2], n_ctx(ctx), settings.n_ubatch, count());
        }
        if (ctx) {
            free_ctx(ctx);
        }
        free_model(model);
        close();
        return ok ? 0 : 24;
    }
    if (mode == "paired") {
        auto draft = load_model(argv[4], options);
        if (!draft) {
            free_model(model);
            close();
            return 21;
        }
        auto defaults_ctx = symbol<decltype(&llama_context_default_params)>(llama, "llama_context_default_params");
        auto create = symbol<decltype(&llama_init_from_model)>(llama, "llama_init_from_model");
        auto n_ctx = symbol<decltype(&llama_n_ctx)>(llama, "llama_n_ctx");
        auto free_ctx = symbol<decltype(&llama_free)>(llama, "llama_free");
        auto ctx_options = probe_context(defaults_ctx());
        auto target_ctx = create(model, ctx_options);
        auto draft_options = ctx_options;
        draft_options.n_ctx = 1024;
        draft_options.ctx_type = LLAMA_CONTEXT_TYPE_MTP;
        draft_options.ctx_other = target_ctx;
        auto draft_ctx = target_ctx ? create(draft, draft_options) : nullptr;
        const auto ok = draft_ctx && n_ctx(target_ctx) == 4096 && n_ctx(draft_ctx) == 1024 &&
                        layers_nextn(draft) == 1 && !GetModuleHandleW(L"ggml-cuda.dll");
        if (ok) {
            std::printf("NOALLOC_PAIR_OK target_ctx=%u draft_ctx=%u ubatch=%u cpu_devices=%zu\n",
                n_ctx(target_ctx), n_ctx(draft_ctx), ctx_options.n_ubatch, count());
        }
        if (draft_ctx) {
            free_ctx(draft_ctx);
        }
        if (target_ctx) {
            free_ctx(target_ctx);
        }
        free_model(draft);
        free_model(model);
        close();
        return ok ? 0 : 23;
    }
    const auto size = model_size(model);
    const auto nextn = layers_nextn(model);
    const auto parameters = param_count(model);
    const auto ok = nextn == (mode == "external" ? 1 : 0) && parameters > 0 &&
                    !GetModuleHandleW(L"ggml-cuda.dll");
    std::printf("NOALLOC_OK mode=%s nextn=%d declared_bytes=%llu declared_params=%llu cpu_devices=%zu\n",
        argv[2], nextn, static_cast<unsigned long long>(size),
        static_cast<unsigned long long>(parameters), count());
    free_model(model);
    close();
    return ok ? 0 : 22;
}
