# Strata Inkling Compact32 on the 10 GiB RTX 3080

The four-token qualification stopped during startup when available
**system RAM fell to 2.983 GiB**. The physical GPU still had **6,250 MiB
free VRAM**. The owned Windows Job closed in 11.36 seconds, and the entire
monitored event history matched its prelaunch copy. The engine logged
its CUDA FP16 cache selection. It produced no token IDs or completed
prefill evidence, so there is no runtime speed or coding score.
[Verified startup and stop receipt](2026-12-17-strata-inkling-cuda-host-memory-stop.json)

| Resource | Before launch | Last sample |
|---|---:|---:|
| Available physical RAM | 8.201 GiB | 2.983 GiB |
| Available Windows commit | 11.986 GiB | 6.248 GiB |
| Free dedicated VRAM | 6,457 MiB | 6,250 MiB |
| GPU temperature | 37.47 °C | 39.47 °C |

The process peaked at **5.958 GiB of private commit** under a 6 GiB
Job process limit. Windows reported no Job limit notification in this
receipt. The observed stop was the system-RAM watcher. The byte-identical
7.324 GB GGUF had peaked at 3.928 GiB during earlier CPU-only metadata
inspection. The direct GPU startup uses a different path.
[Original arguments and token input](2026-12-17-strata-233-inkling-exact-prefix-registration.md) ·
[Earlier loader measurements](2026-12-17-strata-233-inkling-compact32-metadata.md)

The model inventory contains fused experts and types that the pinned
source uses to choose a compact trunk on supported single-CUDA cards.
Forcing the compact flag would likely duplicate the existing selection
on this card. The pinned GGUF adapter assembles a trunk byte arena and
its `read_section1` copies that arena. This is a concrete allocation to
instrument. This run does not attribute the whole startup peak to that
copy. Qualify an actually changed loader or native pack before retrying
under the same apps-open footprint. A later same-build run needs a
reviewed envelope with headroom for the measured startup and the RAM
and commit stop floors.
[Pinned compact selection](https://github.com/Niko1221/Strata/blob/4f07a6b1821ddb9f367ed113d68341d7761b1ceb/engine/src/inkling2/ink_gguf_loader.h#L397) ·
[Pinned arena copy](https://github.com/Niko1221/Strata/blob/4f07a6b1821ddb9f367ed113d68341d7761b1ceb/engine/src/inkling2/ink_gguf_loader.h#L1104)

The next independent CPU slot keeps the Qwen4 changed-rule case first
at its existing floors. The fallback uses the installed Compact32 Inkling
on llama.cpp, one 2K FP16 slot, 128 reasoning tokens and 1,024 output
tokens. It repeats the frozen TTL/LRU prompt with 198 rendered tokens
from the portable Inkling trial and keeps the portable 4K result separate.
[Portable TTL/LRU grade](2026-12-11-inkling-mini-iq2-cpu4k-frozen-code-reviewed.json) ·
[Deferred Strata serving comparison](2026-12-17-strata-inkling-reasoning-budget-preflight.md)

At 02:38 IST the selected CPU fallback reached prefill in the local
llama.cpp server. The captured request uses a 780-second deadline and
its 198-token rendered prompt has SHA-256
`3dc38ee6fe4a414540849c8bd4a727a149362689be2337248c160cbffbac5e61`,
matching the portable arm's render receipt. The in-flight process had
a 1.50 GiB working set, with 6.74 GiB RAM and 11.25 GiB commit still
available. The first controller directory contained the engine name,
which caused the process inventory to classify its own Python controller
as an engine. A fresh neutrally named scope passed the same guard and
launched. The old scope sent zero prompts. The CPU coding verdict is pending.
