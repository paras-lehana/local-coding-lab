# Inkling 2 Mini compact Q2_0 expert execution on Windows

The installed b13016 CPU runtime applied Inkling's source weight scales
and selected the requested experts correctly in all **24** operator
cases. The largest difference from the independently decoded dot product
was **3.59 × 10⁻⁸**. This qualifies the sampled CPU math for the first
mixed placement test. End-to-end loading, CUDA parity, generation and
coding scores for these three artifacts remain open.
[Numeric, provenance and Windows Job receipt](2026-12-14-inkling-compact-q2-cpu-experts.json)

| Control | Variants × physical layers | Largest absolute error |
|---|---:|---:|
| Prepacked Q8_0 activations and no external scale | 3 × 2 | 0 |
| Prepacked Q8_0 activations and the original F32 expert scales | 3 × 2 | 1.19 × 10⁻⁸ |
| Prepacked Q8_0 activations with distinct test scales 0.5, 2 and −1 | 3 × 2 | 0 |
| F32 activations quantized by the backend with the original expert scales | 3 × 2 | 3.59 × 10⁻⁸ |

Each pinned file supplied rows 64–66 for experts **0, 23 and 127** in
physical layers **0 and 6**, plus the original 128-value scale vector
from each layer. Layer 0 runs before the loop. Layer 6 is its first core
layer. The three files supplied **20,568 bytes** across the 24 weight
and scale ranges. Matching row ranges and whole scale vectors had equal
SHA-256 digests across the files. This establishes equality for 18
sampled rows and two scale vectors per file. The packs differ elsewhere
in size and in measured output divergence.
[Exact publisher revision](https://huggingface.co/drofn/Inkling-2-Mini-8GB-GGUF/tree/1101a9e52698296910262e191abde703e4f9e2ea)
· [File and divergence comparison](2026-12-14-inkling-mini-8gb-ladder-windows-preflight.md)

Each graph multiplied 1,152-wide weight rows by two fixed inputs. The
reference decoded the FP16 block multiplier and four two-bit codes per
packed byte, then multiplied the dot product by the selected expert's
F32 scale. The six routing positions included a repeated expert and a
masked slot. All three outputs for the masked slot were exact zero in
each case. The model loader looks up the optional `.scale` tensor when
choosing a compatible weight buffer. The ordinary no-cache graph passes
that scale to `ggml_mul_mat_id_ext`, the operator exercised here.
[Loader source](https://github.com/ggml-org/llama.cpp/blob/fac2b1567e5ad734819fb2d30287d7e64721255d/src/llama-model-loader.cpp#L1335-L1359)
· [Expert graph source](https://github.com/ggml-org/llama.cpp/blob/fac2b1567e5ad734819fb2d30287d7e64721255d/src/llama-graph.cpp#L1980-L1994)

The single-thread CPU probe used a 4 MiB graph arena per case. Its
one-process Windows Job had a 128 MiB commit ceiling and a 15-second
deadline. It exited cleanly in **0.41 s**, with at least **3.49 GiB**
available physical RAM and **11.09 GiB** available commit during monitored
admission. LFM3 and HotRod retained their existing reservations.

Keep the 32K artifact first. Start at one 2K slot with q8_0 KV, mmap,
drafting off and a verified reasoning ceiling. After storage and runtime
admission, measure both CPU and GPU placement before comparing coding
deliveries. The transfer still needs about **19.32 GiB** free on E with
the current reserve. The sampled run had **12.71 GiB** free.
[Full placement and coding sequence](2026-12-14-inkling-mini-8gb-ladder-windows-preflight.md#next-qualified-runs)
