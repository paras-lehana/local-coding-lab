#include "strata/core/family_layout.hpp"
#include "strata/kernels/cpu/expert_layout.hpp"

#include <array>
#include <filesystem>
#include <iostream>
#include <stdexcept>
#include <string>

int main(int argc, char** argv) {
    if (argc != 3) {
        std::cerr << "usage: hotrod_native_layout_check PACK_DIR FIRST_GGUF_SHARD\n";
        return 2;
    }
    try {
        const auto model = strata::GgufModel::open(argv[2]);
        strata::core::ModelGeometry geometry;
        int64_t top_k = 0;
        std::string error;
        if (!strata::core::geometry_from_gguf(model.meta(), geometry, top_k, error)) {
            throw std::runtime_error(error);
        }

        using strata::kernels::cpu::expert_layout;
        using strata::kernels::cpu::expert_layout_load;
        if (!expert_layout_load(argv[1], geometry.n_layers, geometry.n_expert, error,
                                geometry.n_embd, geometry.n_ff)) {
            throw std::runtime_error(error);
        }
        const auto& layout = expert_layout();
        constexpr std::array roles{"gate", "up", "down"};
        const auto expected_routes = static_cast<size_t>(geometry.n_layers) * roles.size();
        if (!layout.native || layout.latent || layout.n_expert != geometry.n_expert ||
            layout.gguf_off.size() != expected_routes || layout.gguf_file.size() != expected_routes) {
            throw std::runtime_error("expected a non-latent native layout with one route per expert projection");
        }
        const auto paths = strata::gguf_split_paths(argv[2]);
        size_t split_layers = 0;
        for (int64_t layer = 0; layer < geometry.n_layers; ++layer) {
            std::array<size_t, roles.size()> shards{};
            for (size_t role = 0; role < roles.size(); ++role) {
                const size_t route = static_cast<size_t>(layer) * roles.size() + role;
                const auto name = "blk." + std::to_string(layer) + ".ffn_" + roles[role] + "_exps.weight";
                size_t& shard = shards[role];
                const auto* tensor = model.find(name, &shard);
                const auto routed_file = layout.gguf_file[route].empty()
                    ? std::filesystem::path(argv[2]).filename()
                    : std::filesystem::path(layout.gguf_file[route]);
                if (!tensor || !model.in_bounds(*tensor, shard) ||
                    routed_file != std::filesystem::path(paths.at(shard)).filename() ||
                    layout.gguf_off[route] != model.shard(shard).data_start() + tensor->offset) {
                    throw std::runtime_error("expert route differs from shard tensor index for " + name);
                }
            }
            if (shards[0] != shards[1] || shards[0] != shards[2]) {
                ++split_layers;
            }
        }
        std::cout << "version=" << layout.version << " layers=" << geometry.n_layers
                  << " qsa_layers=" << geometry.n_qsa_layers() << " gdn_layers=" << geometry.n_gdn_layers()
                  << " experts=" << layout.n_expert << " top_k=" << top_k
                  << " routes=" << expected_routes << " split_layers=" << split_layers
                  << " arena_bytes=" << layout.total << " largest_blob_bytes=" << layout.max_blob << '\n';

        error.clear();
        if (expert_layout_load(argv[1], geometry.n_layers + 1, geometry.n_expert, error,
                               geometry.n_embd, geometry.n_ff) ||
            error.find("the pack is for another model") == std::string::npos) {
            throw std::runtime_error("wrong-layer-count control was not refused");
        }
        std::cout << "wrong-layer-count rejected\n";
        return 0;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
