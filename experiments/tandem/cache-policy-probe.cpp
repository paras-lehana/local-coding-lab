#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <functional>
#include <set>
#include <utility>
#include <vector>

#define GGML_ASSERT(x) assert(x)
#define GGML_UNUSED(x) ((void)(x))
#include "release_fragments.inc"

using Route = std::vector<int32_t>;
using Routes = std::vector<Route>;

struct Totals {
    size_t routed = 0;
    size_t hits = 0;
    size_t uploads = 0;
    size_t cpu = 0;
};

Totals replay(const Routes & routes, double share) {
    constexpr int32_t experts = 64;
    constexpr int32_t slots = 8;
    std::vector<int32_t> layer(experts, -1);
    moe_cache_lru cache;
    cache.init(1, experts, slots);
    cache.slot_map[0] = layer.data();
    Totals totals;
    for (const auto & ids : routes) {
        const std::set<int32_t> required(ids.begin(), ids.end());
        std::set<int32_t> accounted;
        for (int32_t id : required) {
            if (layer[id] >= 0) accounted.insert(id);
        }
        const size_t existing = accounted.size();
        std::vector<moe_cache_lru::fill> fills;
        std::vector<int32_t> cpu;
        size_t hits = 0;
        cache.plan_hybrid(0, ids.data(), ids.size(), share, fills, cpu, hits, 1);
        assert(hits == existing);
        for (const auto & fill : fills) {
            assert(layer[fill.expert] == fill.slot);
            assert(accounted.insert(fill.expert).second);
        }
        for (const auto id : cpu) {
            assert(layer[id] == -1);
            assert(accounted.insert(id).second);
        }
        assert(required == accounted);
        totals.uploads += fills.size();
        totals.cpu += cpu.size();
    }
    totals.routed = cache.n_pair_routed;
    totals.hits = cache.n_pair_hit;
    return totals;
}

int main() {
    size_t cma = 17, reserve = 19;
    const bool can_allocate = moe_arena_probe{}.init({{nullptr}}, 8);
    const size_t room = arena_auto_room(cma, reserve);
    assert(!can_allocate && room == 0 && cma == 0 && reserve == 0);
    std::printf("arena_init=%d arena_room=%zu\n", can_allocate, room);
    const char *rule = std::getenv("LLAMA_MOE_VRAM_RULE");
    const char *mode = rule ? rule : "default";
    Routes hot_scan, shifted, uniform;
    for (int i = 0; i < 40; ++i) {
        hot_scan.push_back({0, 1, 2, 0, 1, 2, 0, 1});
        for (int j = 0; j < 8; ++j) hot_scan.push_back({3 + (j + i * 8) % 61});
    }
    for (int i = 0; i < 160; ++i) {
        const int base = i < 80 ? 0 : 13;
        shifted.push_back({base, base+1, base+2, base, 16 + (i % 48)});
        uniform.push_back({i % 59, (i+2) % 59, (i+5) % 59, (i+7) % 59});
    }
    const auto run = [&](const char *name, const Routes & data, double share) {
        const Totals totals = replay(data, share);
        if (share == 0) assert(totals.hits == 0 && totals.uploads == 0);
        std::printf("%s %s %.2f %zu %zu %zu %zu\n", mode, name, share,
                    totals.routed, totals.hits, totals.uploads, totals.cpu);
    };
    run("hot_scan", hot_scan, 1);
    run("shifted", shifted, 1);
    run("uniform", uniform, .35);
    run("cpu_only", uniform, 0);
}
