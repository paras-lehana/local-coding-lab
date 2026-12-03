# Flint release refresh — 2 December 2026

**Metadata research only.** No model was downloaded, converted, loaded or scored
for this refresh. It extends the [living campaign](../../tasks/2026-12-02-expanded-campaign/2026-12-02-expanded-campaign-v0.13.0.md).
All original Flint measurements remain attached to their original weights and
runtime. They cannot be assigned to this newly released checkpoint.

## What changed today

At 18:20 UTC, the [publisher API](https://huggingface.co/api/models?author=RecursiveSI&limit=100&full=true)
listed seven repositories, including **Flint 1.1**, its INT4 checkpoint and its
NVFP4 checkpoint, modified at 17:08–17:09 UTC today. Search results still showed
the older four-repository inventory. This illustrates why a current publisher
enumeration is necessary before declaring a requested release unavailable.

The requested name **Flint Max remains unverified**: it was absent from that
specific public inventory. Flint 1.1 is a verified, separately named release;
we do not silently rename it to Max or claim no Max release exists anywhere.

The [pinned publisher card](https://huggingface.co/RecursiveSI/flint-v1.1/blob/db1fdc0fbffecf3b1df4fa2b0d44b75e5237e469/README.md)
describes new post-training of the original base, targeting more reliable tool
use and instruction following. Its reported benchmark improvements are
publisher results, not measurements on our machine. The card retains text-only
input/output, reasoning, multi-turn tools and a 262,144-token configured context.
It recommends preserving returned reasoning history and budgeting at least
32,768 output tokens for difficult tasks. Those recommendations do not establish
an ultra-effort switch or promise that our 10GB GPU can hold that context.

## Exact artifacts and separate precision routes

The [machine-readable metadata receipt](../../../reports/2026-12-02-flint-v11-release-metadata.json)
contains every advertised weight filename, byte count and upstream SHA256,
plus the source-response fingerprints. Its SHA256 is
`815ca1995a9d9e81e040a159400b941857cc3a3ece35419397e2df08216ef775`.
These are remote identities; a future local download must still pass full hashes.

| Source | Pinned revision | Listed weight bytes | Local disposition |
| --- | --- | ---: | --- |
| [Publisher BF16](https://huggingface.co/RecursiveSI/flint-v1.1/tree/db1fdc0fbffecf3b1df4fa2b0d44b75e5237e469) | `db1fdc0fbffecf3b1df4fa2b0d44b75e5237e469` | 79,575,138,064 across15 shards | Not downloaded; unsuitable as a straightforward resident baseline with64GiB total RAM and apps open |
| [Publisher INT4](https://huggingface.co/RecursiveSI/flint-v1.1-int4/tree/9f9dcd02462e03e17d9a6c6ecee4885fde852697) | `9f9dcd02462e03e17d9a6c6ecee4885fde852697` | 25,053,940,400 across5 shards | MLX safetensors; trained group32 affineINT4/INT8 embeddings; no Windows loader qualification |
| [Publisher NVFP4](https://huggingface.co/RecursiveSI/flint-v1.1-nvfp4/tree/cfe46781e18094d2cd010f043dafb67c280e6ff1) | `cfe46781e18094d2cd010f043dafb67c280e6ff1` | 22,870,077,160 across379 files | Specialized packed safetensors; publisher requires a Flint-aware loader; not a GGUF or a measured3080 route |
| [ggml-org Q4_K_M](https://huggingface.co/ggml-org/Flint-v1.1-GGUF/tree/a7ce8c40816ae0cfc1e21cfa3c57724177ec3f14) | `a7ce8c40816ae0cfc1e21cfa3c57724177ec3f14` | 23,387,911,136 | First practical higher-precision Windows candidate once runtime and memory admit it |
| [Unsloth Q3_K_XL](https://huggingface.co/unsloth/flint-v1.1-GGUF/tree/3a53d35c54c9cc25c24d535df4d262e10ab04b33) | `3a53d35c54c9cc25c24d535df4d262e10ab04b33` | 18,544,260,864 | Smaller admission option and quant-family comparison with old Q3XL; still a different model |
| Same Unsloth revision, Q4_K_XL | same | 25,105,479,424 | Alternate tensor recipe; compare separately from ggml-org Q4_K_M |
| Same Unsloth revision, Q6_K_XL | same | 36,369,282,816 | Higher-precision control after a useful lower-quant result and fresh admission |
| Same Unsloth revision, Q8_0 | same | 42,350,360,320 | Large optional precision control; current apps-open budget is unproven |
| Same ggml-org revision, Q8_0 | same | 42,350,359,520 | Distinct conversion/hash from Unsloth Q8; do not substitute one identity for the other |

The complete receipt also tracks Unsloth IQ1_M, IQ2_XXS, IQ3_XXS, Q2_K_XL,
Q5_K_XL and both converters' BF16 outputs. They are available alternatives,
not an instruction to download every file or evidence of successful inference.
The two quantizers' Q8 filenames/sizes are close but their hashes differ.

The [ggml-org conversion card](https://huggingface.co/ggml-org/Flint-v1.1-GGUF/blob/a7ce8c40816ae0cfc1e21cfa3c57724177ec3f14/README.md)
requires a llama.cpp build containing Flint support and links PR30928. Its
Q4_K_M keeps small non-expert tensors at Q8_0; this matters when comparing
the named quant to an XL recipe. It declares no image projector, MTP or DFlash
sidecar. A current conversion card is source-level support evidence, not a
successful load of our old pinned Windows binary.

## Runtime and host implications

The [rec source](https://github.com/recursive-oss/rec/blob/0a4aea6e212c26b2ccb155cb8aa9a978a74fa106/README.md)
still targets Apple Silicon with at least48GB unified memory. The current
[v0.1.2 release](https://github.com/recursive-oss/rec/releases/tag/v0.1.2)
ships Darwin ARM64 assets, not a Windows CUDA executable. Keep that route
inapplicable to this Windows host; do not treat an Apple throughput comparison
as a prediction for an RTX3080. Publisher INT4 and NVFP4 trained checkpoints
also differ from post-training GGUF conversions and from each other.

My recommendation is to prioritize **Flint1.1 Q4_K_M**, with **Q3_K_XL as a
separately admitted smaller control**, after closing the current Dhir memory
diagnostics. The reason is the relevance of the advertised tool/instruction
improvements and the existing Flint architecture experience, not a presumed
quality gain from file size. Preserve both original Flint defects and the new
candidate's unanswered questions. No result here justifies promotion.

Before loading, pin a compatible Windows runtime, verify chat/tool parsing and
the exact weight hash, then estimate attention/expert/KV placement and check
available RAM, system commit and VRAM independently. A23.4GB file does not fit
merely because installed RAM is64GB. Start with a short greeting, the frozen
file-probe and common coding; measure each full request. Then test context
growth, changed-source freshness, omitted-history honesty and native reasoning
with the same controls used for other models. Preserve the native sliding/full
attention distinction when estimating KV. DFlash/MTP capability must remain
unsupported for these exports unless a separately identified draft route is
verified. Native image generation and image understanding are inapplicable to
the text-only checkpoint; HTML/SVG code remains an ordinary coding test.

Original official Flint INT4-GGUF and NVFP4-GGUF revisions/hashes remain unchanged
from the10November catalog. They remain separate pending precision lanes; the
new1.1 release does not retroactively complete them. No experiment ran during
this metadata refresh.

The follow-up [apps-open feasibility review](flint-v11-feasibility.md) compares
the identical publisher graph/template metadata with our old qualified runtime,
separates mmap residency from system commit, and proposes32K and smaller4K
qualification screens. Its3December source audit retains the smaller screen's
6.5GiB commit gate: no-repack was already enabled, the graph's lazy flag does
not apply to experts, and lower residency does not establish lower private
commit. CPU-only placement remains an unmeasured alternative. These estimates
still require header/runtime/load qualification; no fit or quality result is
inferred for Flint1.1.
