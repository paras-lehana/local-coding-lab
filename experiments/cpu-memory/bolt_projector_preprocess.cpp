// Exercise the pinned MTMD image preprocessor with projector metadata only.
#include "gguf.h"
#include "mtmd-image.h"

#define STB_IMAGE_IMPLEMENTATION
#define STBI_ONLY_PNG
#include "stb_image.h"

#include <algorithm>
#include <array>
#include <cmath>
#include <iostream>
#include <memory>
#include <stdexcept>
#include <string>

mtmd_logger_state g_logger_state = {[](ggml_log_level, const char *, void *) {}, nullptr};

namespace {

void require(bool valid, const char * description) {
    if (!valid) {
        throw std::runtime_error(description);
    }
}

int64_t key(const gguf_context * metadata, const char * name, gguf_type type) {
    const auto id = gguf_find_key(metadata, name);
    require(id >= 0 && gguf_get_kv_type(metadata, id) == type, name);
    return id;
}

int image_value(const gguf_context * metadata, const char * name) {
    const auto value = gguf_get_val_u32(metadata, key(metadata, name, GGUF_TYPE_UINT32));
    require(value > 0 && value <= 4194304, name);
    return static_cast<int>(value);
}

void read_channels(const gguf_context * metadata, const char * name, float (&channels)[3]) {
    const auto id = key(metadata, name, GGUF_TYPE_ARRAY);
    require(gguf_get_arr_type(metadata, id) == GGUF_TYPE_FLOAT32 && gguf_get_arr_n(metadata, id) == 3, name);
    const auto values = static_cast<const float *>(gguf_get_arr_data(metadata, id));
    require(values, name);
    std::copy_n(values, 3, channels);
}

mtmd_image_u8 read_png(const char * filename) {
    int width = 0;
    int height = 0;
    int color = 0;
    const std::unique_ptr<stbi_uc, decltype(&stbi_image_free)> pixels(
        stbi_load(filename, &width, &height, &color, 3), stbi_image_free);
    require(pixels && width > 0 && height > 0 && width <= 2048 && height <= 2048, "Invalid frozen PNG");
    mtmd_image_u8 result;
    result.set_size({width, height}, false);
    const auto begin = pixels.get();
    result.cpy_buf({begin, begin + size_t(width) * height * 3});
    return result;
}

mtmd_image_u8 tile_canvas(const mtmd_image_u8 & canvas) {
    mtmd_image_u8 larger;
    const auto source = canvas.get_size();
    const mtmd_image_size test = {1824, 1248};
    larger.set_size(test, false);
    for (int y = 0; y < test.height; ++y) {
        for (int x = 0; x < test.width; ++x) {
            larger.set_pixel(x, y, canvas.get_pixel(x % source.width, y % source.height));
        }
    }
    return larger;
}

void run_case(const char * label, const mtmd_image_u8 & input, const mtmd_hparams & original, int max_tokens) {
    auto params = original;
    params.custom_image_max_tokens = max_tokens;
    params.set_default_max_patches();
    const mtmd_image_preprocessor_dyn_size processor(params);
    const auto output = processor.preprocess(input);
    require(output.entries.size() == 1 && !output.has_overview(), "Expected one normalized image");
    const auto & image = output.entries.front();
    const auto & rgb = image.get_ro_buf();
    const auto patch = params.patch_size * params.n_merge;
    require(image.nx() > 0 && image.ny() > 0 && image.nx() % patch == 0 && image.ny() % patch == 0,
            "Preprocessed image is not aligned to the merged patches");
    require(rgb.size() == size_t(image.nx()) * image.ny() * 3, "Unexpected normalized RGB length");
    require(std::all_of(rgb.begin(), rgb.end(), [](float value) { return std::isfinite(value); }),
            "Preprocessor returned non-finite values");
    const auto [low, high] = std::minmax_element(rgb.begin(), rgb.end());
    require(*low < *high, "Preprocessor returned constant pixels");
    // Bolt's still-image token count divides the patch grid by n_merge squared.
    const auto positions = (image.nx() / patch) * (image.ny() / patch);
    const auto size = input.get_size();
    std::cout << "{\"case\":\"" << label << "\",\"actual_input_width\":" << size.width
              << ",\"actual_input_height\":" << size.height << ",\"requested_max_image_tokens\":" << max_tokens
              << ",\"effective_max_image_tokens\":" << params.image_max_pixels / (patch * patch)
              << ",\"resized_width\":" << image.nx() << ",\"resized_height\":" << image.ny()
              << ",\"merged_grid_positions\":" << positions << ",\"normalized_rgb_values\":" << rgb.size()
              << "}\n";
}

} // namespace

int main(int argc, char * argv[]) {
    if (argc != 4) {
        std::cerr << "Expected projector GGUF, frozen canvas PNG, and frozen diagnostics PNG\n";
        return 2;
    }
    try {
        const std::unique_ptr<gguf_context, decltype(&gguf_free)> metadata(
            gguf_init_from_file(argv[1], {true, nullptr}), gguf_free);
        require(metadata != nullptr, "Could not read projector metadata");
        const auto projector = gguf_get_val_str(metadata.get(), key(metadata.get(), KEY_PROJ_TYPE, GGUF_TYPE_STRING));
        require(std::string(projector) == "nemotron_omni", "Expected a Nemotron Omni projector");
        mtmd_hparams params{};
        params.patch_size = image_value(metadata.get(), KEY_PATCH_SIZE);
        params.n_merge = image_value(metadata.get(), KEY_PROJ_SCALE_FACTOR);
        require(params.patch_size == 16 && params.n_merge == 2, "Unexpected Nemotron Omni patch or merge size");
        params.image_min_pixels = image_value(metadata.get(), KEY_IMAGE_MIN_PIXELS);
        params.image_max_pixels = image_value(metadata.get(), KEY_IMAGE_MAX_PIXELS);
        params.image_resize_pad = PAD_NONE;
        read_channels(metadata.get(), KEY_IMAGE_MEAN, params.image_mean);
        read_channels(metadata.get(), KEY_IMAGE_STD, params.image_std);
        const auto canvas = read_png(argv[2]);
        const auto diagnostics = read_png(argv[3]);
        const auto stress = tile_canvas(canvas);
        for (const int image_limit : {-1, 1024}) {
            run_case("canvas-replacement", canvas, params, image_limit);
            run_case("diagnostics", diagnostics, params, image_limit);
            run_case("tiled-canvas", stress, params, image_limit);
        }
    } catch (const std::exception & error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
