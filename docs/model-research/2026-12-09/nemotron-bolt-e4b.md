# NVIDIA Nemotron 3.5 Bolt E4B

**Disposition.** The official text GGUF requires **5.76 GiB** of transfer space, or **18.26 GiB** free including the lab's reserve. The exact weights, projector and draft artifact are listed below. All local trials are pending. [Full-precision model](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16) · [Official GGUF repository](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB)

**10 December storage review.** Full hashes identified nine groups of identical runtime binaries, totaling **4.02 GB** of duplicate logical bytes. Even recovering the whole upper bound would leave the text transfer about **1.92 GB** short at the measured free space. A disposable NTFS check confirmed that an in-place update to one hardlink also changes its other name. Installed binary paths are untouched. [Exact duplicate inventory and NTFS control](../../../reports/2026-12-10-bolt-e4b-runtime-duplicate-storage-review.json)

Ten download-cache archives contribute another **1.97 GB** of publisher-verified bytes. The idle cleanup can release those ZIPs using exact paths and hashes. This leaves about **3.97 GB** still needed at the measured free space unless additional storage is recovered. The idle handoff has since removed all ten archives. Available E-drive space rose to **15.62 GB**, leaving a **3.98 GB** shortfall against the text transfer and reserve. [Executed cleanup](../../../reports/2026-12-10-bolt-download-cache-reclaim-executed.json) [Archive names, hashes and restore links](../../../reports/2026-12-10-bolt-download-cache-verified-archives.json) · [llama.cpp release assets](https://github.com/ggml-org/llama.cpp/releases/tag/b13016) · [NVIDIA component metadata](https://developer.download.nvidia.com/compute/cuda/redist/redistrib_13.5.0.json)

This is NVIDIA's post-training of Gemma 4 E4B for multi-turn tools, conversation and grounded inputs. The 4GB release name does not describe its file size. NVIDIA documents a 64K ceiling and text input/output in the Q4 card. Its official repository also lists a separate projector. Check renderer support, projector pairing and image sensitivity before scoring vision. The Q4 and BF16 are variants of this one trained checkpoint. The earlier Bolt 74B roster entry is separate. [Publisher model and license](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB#model-summary)

| Optional component | Revision | Exact bytes | Expected SHA-256 |
|---|---|---:|---|
| `Nemotron-3.5-Bolt-E4B-Q4_K_M.gguf` | `f42033d1f1cbbb6c01610ee05d33644e7a611f49` | 6,180,446,624 | `813360d24b7a366bd376f6ad479d4064d33c00568a9ca69eee514832f31f6514` |
| `Nemotron-3.5-Bolt-E4B-mmproj-BF16.gguf` | `f42033d1f1cbbb6c01610ee05d33644e7a611f49` | 991,551,840 | `c63a6789192d19d8880b0a63c2d56cbda10a3e8f647ed3fd25deceb0bd00244b` |
| `Nemotron-3.5-Bolt-E4B-DFlash-BF16.gguf` | `0949a2eb7152ec6fda1a91ff9302aecbcd464fbf` | 736,812,096 | `8103aa42fd31fb661c3fbe8701d04d698ea2c5d09351dc3e8c9da639958de989` |

**10 December · pinned header and template preflight.** Bounded reads confirmed the Q4's `gemma4` architecture, 42 blocks and declared 65,536-token capacity. Its embedded template independently changes the thinking marker and the spoken-conversation instruction. With no variables supplied, Jinja2 used thinking off. The existing offline b13016 ChatSession helper supplied thinking on by default and serialized the file tool. Test the actual server and client with explicit values before setting a default. [Header, template and exact render hashes](../../../reports/2026-12-10-nemotron-bolt-e4b-gguf-preflight.json)

The separate projector declares `gemma4v` vision with a 2,560-wide projection and includes an audio encoder. The draft identifies as `dflash`, matches the target's 2,560 embedding width and references layers 6, 12, 18, 24 and 36 of the 42-block target. The installed b13016 source registers both architectures and the projector type. These checks establish the metadata route. Full-weight load, media behavior and draft speed and correctness remain pending. [Pinned architecture registration](https://github.com/ggml-org/llama.cpp/blob/fac2b1567e5ad734819fb2d30287d7e64721255d/src/llama-arch.cpp#L66) · [Publisher recipes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB#quick-start)

**10 December · CPU cache sizing.** The pinned header and b13016 source assign separate K/V storage to four global and twenty sliding layers. Eighteen later layers reuse earlier K/V. A single slot with a 16-token microbatch projects these attention payloads, before weights, compute buffers and runtime overhead.

| Slot | Compact f16, Flash Attention off | Compact f16, Flash Attention on | Compact q8_0, Flash Attention on |
|---:|---:|---:|---:|
| 2,048 | 77 MiB | 62 MiB | 32.94 MiB |
| 8,192 | 173 MiB | 158 MiB | 83.94 MiB |
| 32,768 | 557 MiB | 542 MiB | 287.94 MiB |
| 65,536 | 1,069 MiB | 1,054 MiB | 559.94 MiB |

With Flash Attention off, the allocator pads local V rows to the maximum layer width. At 65,536 tokens, enabling full SWA with f16 and Flash Attention raises the projected payload to 3,584 MiB. Start with the 2K f16 CPU baseline. Change Flash Attention first, then the K/V type, so we can attribute differences to each setting. The first launch must record actual cache bytes and effective backend. These projections carry no load, speed or correctness credit. [Exact calculation](../../../reports/2026-12-10-nemotron-bolt-e4b-kv-projection.json) · [Gemma 4 layer reuse](https://github.com/ggml-org/llama.cpp/blob/fac2b1567e5ad734819fb2d30287d7e64721255d/src/models/gemma4.cpp) · [Sliding-window allocation](https://github.com/ggml-org/llama.cpp/blob/fac2b1567e5ad734819fb2d30287d7e64721255d/src/llama-kv-cache-iswa.cpp)

1. Establish a single-slot text baseline without draft or projector. Verify runtime placement and both template controls with explicit values. Measure a matched seed-73 greedy pass and a separate publisher sampling pass with temperature 1.0 and top-p 0.95.
2. Test recovery after a file-tool error, live grounded instructions, exact Hindi paths, the frozen code tasks and a saved edit. Compare against the original E4B family lane and compact tool specialists. Measure cold and reused prompt segments through the actual 4K/6K input rungs.
3. After independent GPU admission, test DFlash with the same weights, prompt, effort, context and memory telemetry. Require equivalent useful results and a faster end-to-end workflow before adopting it.
4. If the supplied projector loads correctly, run a matched image-present/image-omitted check before the scored screenshot. Qualify the audio route separately if the runtime exposes it. Native image generation remains outside the scope of this release.

The publisher applies OpenMDW 1.1 to Bolt and identifies Apache 2.0 for its Gemma base. The registry records the publisher's exact revision and text artifact. [License and deployment](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB#licenseterms-of-use) · [Draft model](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-DFlash)
