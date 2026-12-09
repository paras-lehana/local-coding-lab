# NVIDIA Nemotron 3.5 Bolt E4B

**Disposition.** The official text GGUF requires **5.76 GiB** of transfer space, or **18.26 GiB** free including the lab's reserve. The exact weights, projector and draft artifact are listed below. All local trials are pending. [Full-precision model](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16) · [Official GGUF repository](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB)

This is NVIDIA's post-training of Gemma 4 E4B for multi-turn tools, conversation and grounded inputs. The 4GB release name does not describe its file size. NVIDIA documents a 64K ceiling and text input/output in the Q4 card. Its official repository also lists a separate projector. Check renderer support, projector pairing and image sensitivity before scoring vision. The Q4 and BF16 are variants of this one trained checkpoint. The earlier Bolt 74B roster entry is separate. [Publisher model and license](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB#model-summary)

| Optional component | Revision | Exact bytes | Expected SHA-256 |
|---|---|---:|---|
| `Nemotron-3.5-Bolt-E4B-Q4_K_M.gguf` | `f42033d1f1cbbb6c01610ee05d33644e7a611f49` | 6,180,446,624 | `813360d24b7a366bd376f6ad479d4064d33c00568a9ca69eee514832f31f6514` |
| `Nemotron-3.5-Bolt-E4B-mmproj-BF16.gguf` | `f42033d1f1cbbb6c01610ee05d33644e7a611f49` | 991,551,840 | `c63a6789192d19d8880b0a63c2d56cbda10a3e8f647ed3fd25deceb0bd00244b` |
| `Nemotron-3.5-Bolt-E4B-DFlash-BF16.gguf` | `0949a2eb7152ec6fda1a91ff9302aecbcd464fbf` | 736,812,096 | `8103aa42fd31fb661c3fbe8701d04d698ea2c5d09351dc3e8c9da639958de989` |

**10 December · pinned header and template preflight.** Bounded reads confirmed the Q4's `gemma4` architecture, 42 blocks and declared 65,536-token capacity. Its embedded template independently changes the thinking marker and the spoken-conversation instruction. With no variables supplied, Jinja2 used thinking off. The existing offline b13016 ChatSession helper supplied thinking on by default and serialized the file tool. Test the actual server and client with explicit values before setting a default. [Header, template and exact render hashes](../../../reports/2026-12-10-nemotron-bolt-e4b-gguf-preflight.json)

The separate projector declares `gemma4v` vision with a 2,560-wide projection and includes an audio encoder. The draft identifies as `dflash`, matches the target's 2,560 embedding width and references layers 6, 12, 18, 24 and 36 of the 42-block target. The installed b13016 source registers both architectures and the projector type. These checks establish the metadata route. Full-weight load, media behavior and draft speed and correctness remain pending. [Pinned architecture registration](https://github.com/ggml-org/llama.cpp/blob/fac2b1567e5ad734819fb2d30287d7e64721255d/src/llama-arch.cpp#L66) · [Publisher recipes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB#quick-start)

1. Establish a single-slot text baseline without draft or projector. Verify runtime placement and both template controls with explicit values. Measure a matched seed-73 greedy pass and a separate publisher sampling pass with temperature 1.0 and top-p 0.95.
2. Test recovery after a file-tool error, live grounded instructions, exact Hindi paths, the frozen code tasks and a saved edit. Compare against the original E4B family lane and compact tool specialists. Measure cold and reused prompt segments through the actual 4K/6K input rungs.
3. After independent GPU admission, test DFlash with the same weights, prompt, effort, context and memory telemetry. Require equivalent useful results and a faster end-to-end workflow before adopting it.
4. If the supplied projector loads correctly, run a matched image-present/image-omitted check before the scored screenshot. Qualify the audio route separately if the runtime exposes it. Native image generation remains outside the scope of this release.

The publisher applies OpenMDW 1.1 to Bolt and identifies Apache 2.0 for its Gemma base. The registry records the publisher's exact revision and text artifact. [License and deployment](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB#licenseterms-of-use) · [Draft model](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-DFlash)
