# Bolt 74B Q8_0 projector allocation and image budget

The pinned Windows CPU runtime requested a **966,891,520-byte** projector weight buffer (922.10 MiB) during its fit calculation. The probe ran inside a **384 MiB** process and Job limit. Allocation failed, the native process exited, and the owned Job was empty afterward. It returned zero estimates. The text model stayed unloaded and no request was sent. The failed call establishes the size of the first allocation request. Total projector memory, physical residency and image performance still need the full trial.

In this revision, `mtmd_get_memory_usage` constructs the projector in its `no_alloc` path. The loader allocates weight buffers before checking whether to skip reading their data. The helper compiles against the exact pinned headers and loads the installed CPU DLLs from their verified directory. [Native receipt and source hashes](2026-12-14-bolt74-projector-fit-allocation-and-image-budget.json) · [Probe code](../experiments/cpu-memory/bolt_projector_fit.cpp)

## Frozen screenshot geometry

The pinned image preprocessing aligns the image to 32 pixels, then produces one embedding per aligned square for these fixtures. All nine exact request hashes matched. The table reserves 1,024 tokens for generation in the single 4,096-token slot. The last column precedes the system message, chat template, prompt text and image markers. These counts are projections from the pinned source and PNG dimensions.

| Frozen case | Input size | Resized input | Estimated image positions | Remaining slot before text and markers |
|---|---:|---:|---:|---:|
| Image omitted | — | — | 0 | 3,072 |
| Diagnostics | 1,360 × 670 | 1,376 × 672 | 903 | 2,169 |
| Canvas replacement | 390 × 844 | 384 × 832 | 312 | 2,760 |

The pinned native tokenizer later measured all nine text layouts and the image
boundary markers using a GGUF with zero weight tensors. With the projected image
positions included, the largest input is **992 tokens** on diagnostics in
efficient mode. That leaves **2,080 positions** after the 1,024-token output
reserve. The tokenizer peaked at **104.15 MiB** of resident memory.
[Native text and marker counts](2026-12-14-bolt74-screenshot-text-slot-calibration.json)

**Keep the default image limit for the first run.** The Nemotron Omni branch caps the default pixel area at 2,166,784, equivalent to 2,116 merged image positions. Passing a positive custom maximum of 1,024 skips that clamp in this revision and leaves the GGUF's 3,407,872-pixel limit, equivalent to 3,328 positions. Both frozen screenshots fit inside either limit. A large image could consume more of the 4K slot with the custom flag. The pinned decoder uses causal attention for this projector.

The full CPU vision trial remains queued after stock Qwen4 and HotRod. Start with thinking off and check actual image positions, all rendered text positions, allocated weight and compute buffers, and the answers to all three screenshot cases. The existing full launch requires 8.625 GiB of available RAM and 13 GiB of available commit. [Registered launch](2026-12-14-bolt74-q8-projector-installation.json)
