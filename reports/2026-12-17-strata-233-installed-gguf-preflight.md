# Strata 0.2.33 preflight against the installed GGUFs

The installed Qwen4 and Inkling have different storage requirements for
Strata. This check inspected their actual headers and the pinned 0.2.33
source. It sent zero model requests.

| Existing model | Local input | Strata preparation | Decision |
|---|---|---|---|
| Qwen4-35B Q4_K_M | Three shards with 0, 118 and 764 tensors | Stock preparation reads one input shard into a new single-shard trunk | A multi-shard adaptation and more space are required for this checkpoint |
| Inkling Mini Compact32 | One 7.324 GB `inkling2_loop` GGUF with 744 tensors | Setup passes the original file as `--native` and can extract the tokenizer separately | Candidate for a same-weights Strata test |

The Qwen4 first shard contains only metadata. The n-gram table is in
shard two, alongside other weights. The stock splitter opens only the
first file it receives and writes the selected tensors into a new GGUF.
Passing shard one would supply zero tensors to copy. Shards two and
three contain **19.899 GiB** of non-table tensor spans, before the
new header and pack. E: had **17.067 GiB free**. A full prepared copy
would exceed current disk capacity even before reserving space.
[Pinned setup](https://github.com/Niko1221/Strata/blob/4f07a6b1821ddb9f367ed113d68341d7761b1ceb/terminal/setup.py#L12185) ·
[Pinned splitter](https://github.com/Niko1221/Strata/blob/4f07a6b1821ddb9f367ed113d68341d7761b1ceb/terminal/tools/qwen4_split_gguf.py#L129)

Compact32 uses IQ2_XXS, IQ2_XS, IQ1_S and Q2_0 in its routed experts.
The pinned CUDA source lists all four types. The signed feed lists
SM86 and driver 580.65 or newer for the Windows Inkling engine.
Control and the engine require **1.208 GiB** for their retained
archives plus expanded files. The snapshot leaves **3.358 GiB**
above the existing lab reserve after that estimate. Current GPU
memory and runtime support for this exact tensor layout still need
a native check.
[Pinned CUDA type dispatch](https://github.com/Niko1221/Strata/blob/4f07a6b1821ddb9f367ed113d68341d7761b1ceb/engine/src/inkling2/cuda/ink_moe_cuda.cuh#L529) ·
[Exact header and package evidence](2026-12-17-strata-233-installed-gguf-preflight.json)

Stage only the signed Windows package after the current timed native
scope. Run an owned metadata open before inference. If it accepts
the artifact, start one small text slot with drafting, vision and
conversation snapshots disabled. Use the same frozen SQL problem and
review the rendered tokens, effort and F16 cache before calling the
result a matched comparison. The existing CPU grade is **0/20** at
both 128 and 512 reasoning tokens. The new backend's score is open.
[CPU reference](2026-12-17-inkling32-compact-4k-frozen-sql-cap512.md)
The signed package was subsequently staged in an isolated E:
directory. The actual Compact32 metadata open succeeded with
CUDA masked at a 4 GiB process cap and peaked at 3.928 GiB.
[Native loader and memory controls](2026-12-17-strata-233-inkling-compact32-metadata.md)
