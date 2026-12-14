// Verify actual image positions and embeddings with a vocabulary-only GGUF.
#define WIN32_LEAN_AND_MEAN
#include <windows.h>

#include "ggml-backend.h"
#include "llama.h"
#include "mtmd-helper.h"

#include <algorithm>
#include <cmath>
#include <filesystem>
#include <iostream>
#include <memory>
#include <stdexcept>
#include <string>

namespace {

template <typename Function>
Function get_export(HMODULE module, const char * name) {
    if (const auto address = GetProcAddress(module, name)) {
        return reinterpret_cast<Function>(address);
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

template <typename T>
auto owned(T * resource, void (* release)(T *), const char * description) {
    if (!resource) {
        throw std::runtime_error(description);
    }
    return std::unique_ptr<T, decltype(release)>(resource, release);
}

void require(bool condition, const char * description) {
    if (!condition) {
        throw std::runtime_error(description);
    }
}

void check_image(HMODULE mtmd, mtmd_context * projector, const char * path, int32_t embedding_width) {
    const auto bitmap_defaults = get_export<decltype(&mtmd_helper_init_opt_default)>(
        mtmd, "mtmd_helper_init_opt_default");
    const auto read_bitmap = get_export<decltype(&mtmd_helper_bitmap_init_from_file)>(
        mtmd, "mtmd_helper_bitmap_init_from_file");
    const auto release_video = get_export<decltype(&mtmd_helper_video_free)>(mtmd, "mtmd_helper_video_free");
    const auto release_bitmap = get_export<decltype(&mtmd_bitmap_free)>(mtmd, "mtmd_bitmap_free");
    const auto width = get_export<decltype(&mtmd_bitmap_get_nx)>(mtmd, "mtmd_bitmap_get_nx");
    const auto height = get_export<decltype(&mtmd_bitmap_get_ny)>(mtmd, "mtmd_bitmap_get_ny");
    const auto new_chunks = get_export<decltype(&mtmd_input_chunks_init)>(mtmd, "mtmd_input_chunks_init");
    const auto free_chunks = get_export<decltype(&mtmd_input_chunks_free)>(mtmd, "mtmd_input_chunks_free");
    const auto chunk_count = get_export<decltype(&mtmd_input_chunks_size)>(mtmd, "mtmd_input_chunks_size");
    const auto get_chunk = get_export<decltype(&mtmd_input_chunks_get)>(mtmd, "mtmd_input_chunks_get");
    const auto chunk_type = get_export<decltype(&mtmd_input_chunk_get_type)>(mtmd, "mtmd_input_chunk_get_type");
    const auto chunk_tokens = get_export<decltype(&mtmd_input_chunk_get_n_tokens)>(
        mtmd, "mtmd_input_chunk_get_n_tokens");
    const auto tokenize = get_export<decltype(&mtmd_tokenize_from_parts)>(mtmd, "mtmd_tokenize_from_parts");
    const auto encode = get_export<decltype(&mtmd_encode_chunk)>(mtmd, "mtmd_encode_chunk");
    const auto embeddings = get_export<decltype(&mtmd_get_output_embd)>(mtmd, "mtmd_get_output_embd");

    const auto read = read_bitmap(projector, path, false, bitmap_defaults());
    const std::unique_ptr<mtmd_helper_video, decltype(release_video)> video(read.video_ctx, release_video);
    const auto bitmap = owned(read.bitmap, release_bitmap, "Could not decode the frozen PNG");
    require(!video, "Expected a still image");
    const auto chunks = owned(new_chunks(), free_chunks, "Could not create input chunks");
    const mtmd_input_part part = {nullptr, bitmap.get()};
    const mtmd_input_part * parts[] = {&part};
    require(tokenize(projector, chunks.get(), parts, 1, false) == 0, "Could not tokenize the frozen PNG");

    const mtmd_input_chunk * image = nullptr;
    size_t text_tokens = 0;
    for (size_t index = 0; index < chunk_count(chunks.get()); ++index) {
        const auto chunk = get_chunk(chunks.get(), index);
        if (chunk_type(chunk) == MTMD_INPUT_CHUNK_TYPE_IMAGE) {
            require(!image, "Expected a single image chunk");
            image = chunk;
        } else {
            require(chunk_type(chunk) == MTMD_INPUT_CHUNK_TYPE_TEXT, "Unexpected chunk type");
            text_tokens += chunk_tokens(chunk);
        }
    }
    require(image, "Could not find an image chunk");
    const auto positions = chunk_tokens(image);
    require(positions > 0 && positions <= 4096, "Unexpected number of image positions");
    std::cout << "{\"stage\":\"preprocessed\",\"width\":" << width(bitmap.get())
              << ",\"height\":" << height(bitmap.get()) << ",\"image_positions\":" << positions
              << ",\"boundary_text_tokens\":" << text_tokens << "}" << std::endl;

    require(encode(projector, image) == 0, "Projector encoding failed");
    const auto output = embeddings(projector);
    require(output, "Projector returned no embeddings");
    const auto count = positions * size_t(embedding_width);
    require(std::all_of(output, output + count, [](float value) { return std::isfinite(value); }),
            "Projector returned non-finite values");
    require(std::any_of(output, output + count, [](float value) { return value != 0.0f; }),
            "Projector returned only zeros");
    std::cout << "{\"stage\":\"encoded\",\"embedding_width\":" << embedding_width
              << ",\"embedding_values\":" << count << "}" << std::endl;
}

} // namespace

int main(int argc, const char * argv[]) {
    if (argc != 5) {
        std::cerr << "Expected runtime directory, vocabulary GGUF, projector GGUF, and frozen PNG\n";
        return 2;
    }
    try {
        for (int index = 1; index < argc; ++index) {
            require(std::filesystem::path(argv[index]).is_absolute(), "Expected absolute input paths");
        }
        const auto runtime = std::filesystem::path(argv[1]);
        require(SetDefaultDllDirectories(LOAD_LIBRARY_SEARCH_SYSTEM32 | LOAD_LIBRARY_SEARCH_USER_DIRS) != 0,
                "Could not pin default DLL directories");
        require(AddDllDirectory(runtime.c_str()) != nullptr, "Could not add the verified DLL directory");
        const auto ggml = open_library(runtime / "ggml.dll");
        const auto llama = open_library(runtime / "llama.dll");
        const auto mtmd = open_library(runtime / "mtmd.dll");
        const auto load_backends = get_export<decltype(&ggml_backend_load_all_from_path)>(
            ggml, "ggml_backend_load_all_from_path");
        const auto model_defaults = get_export<decltype(&llama_model_default_params)>(
            llama, "llama_model_default_params");
        const auto load_model = get_export<decltype(&llama_model_load_from_file)>(
            llama, "llama_model_load_from_file");
        const auto free_model = get_export<decltype(&llama_model_free)>(llama, "llama_model_free");
        const auto embedding_width = get_export<decltype(&llama_model_n_embd_inp)>(llama, "llama_model_n_embd_inp");
        const auto projector_defaults = get_export<decltype(&mtmd_context_params_default)>(
            mtmd, "mtmd_context_params_default");
        const auto load_projector = get_export<decltype(&mtmd_init_from_file)>(mtmd, "mtmd_init_from_file");
        const auto free_projector = get_export<decltype(&mtmd_free)>(mtmd, "mtmd_free");

        load_backends(argv[1]);
        auto model_params = model_defaults();
        model_params.vocab_only = true;
        model_params.n_gpu_layers = 0;
        const auto model = owned(load_model(argv[2], model_params), free_model, "Could not load the vocabulary");
        const auto width = embedding_width(model.get());
        require(width > 0 && width <= 16384, "Unexpected input embedding width");
        auto projector_params = projector_defaults();
        projector_params.use_gpu = false;
        projector_params.n_threads = 1;
        projector_params.warmup = false;
        const auto projector = owned(load_projector(argv[3], model.get(), projector_params), free_projector,
                                     "Could not start the CPU projector");
        check_image(mtmd, projector.get(), argv[4], width);
    } catch (const std::exception & error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
    return 0;
}
