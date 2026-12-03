# Qwen3.5 9B: a bounded apps-open qualification plan

3 December measured continuation: the physical E: copy is fully verified;
greetings, actual-file and Indic diagnostics are reviewed. Common coding's first
attempt was rejected before loading for memory admission. See the
[measured Qwen9 record](../../tasks/2026-12-03-qwen9/2026-12-03-qwen35-9b-v0.13.1.md)
for exact settings, memory and limitations. The preparation text below remains
the original plan; it is not the current execution status or a quality result.

## Exact next controls after common coding

Keep the first measured profile immutable. The coordinator prepared the following
separate drafts; these are **not published runnable profiles or measured results**.
Use fresh authorization, source/profile pins, current admission and output folders.

| Order | Sole initial factor | Fresh available RAM / commit / VRAM gate | Verification before progressing |
|---|---|---|---|
| N01 | ngl2, context4096→16384, CPU f16 KV |9.5GiB /5.5GiB /2560MiB|Expected512MiB attention KV plus separate recurrent state; greet then1K/4K/8K actual-input cold/repeat/edit/omission ladder |
| N02 | ngl2→6 at4K, all other inference controls fixed |9GiB /5.5GiB /3072MiB|Expected1453.959MiB GPU stored spans; output+blocks27–31. Repeat greeting and the same useful baseline question |
| N03 | Conditional ngl8 at4K |9GiB /6GiB /3328MiB|Only after N02's measured benefit and allocation justify it; not automatic |
| N04 | Native thinkingfalse→true at matched16K |N01 gates, then measured pressure|Extend the exact template/request contract first; identical task/output/deadline, separate reasoning/final timings. No verified ultra/xhigh setting |
| N05 | Q4→Q5 at matched placement/context |Recompute from actual Q5 spans and prior measurements|Full physical-E Q5 hash before loading; no inherited Q4 grade |

Baseline file output is valid JSON, so a schema-constrained control is optional,
not a repair of that score. The actual b11838 specialized Qwen parser prioritizes
schema parsing over tools while leaving tool triggers for auto mode; combined
schema/tool requests need qualification. Start any schema study with a tool-free
shape-only schema and no expected values. Keep the ordinary UNKNOWN omission
probe unconstrained. These are independent factors, not an exhaustive cross
product of every possible flag.

3 December 2026. **Prepared, not run.** This is the next small candidate after
the Dhir5 closure. No Qwen9 quality, latency or memory result is claimed. The
[expanded campaign](../../tasks/2026-12-02-expanded-campaign/2026-12-02-expanded-campaign-v0.13.0.md)
retains the larger candidates and incomplete tests. Current free RAM and system
commit, rather than installed64GiB plus10GiB VRAM, decide admission.

## Why this candidate next

Qwen3.5 9B has an existing pinned GGUF and a qwen35 graph in the already reviewed
b11838 engine. Its native262,144-token architecture and explicit thinking switch
make it a useful follow-up for instruction-heavy work. Neither property proves
long-context accuracy. The first4K control qualifies loading, output, memory and
tool compatibility; it cannot satisfy the owner's long-context requirement.
The staged Q4 can be copied and fully verified onto the physical E: model drive
without another network transfer. Its present existence and matching length
are **not** fresh full-hash verification.

| Candidate | Why/when to test | Remaining gate, not a quality verdict |
|---|---|---|
| Qwen3.5 9B Q4_K_M | First: source-supported graph, comparatively small existing artifact, explicit thinking and hybrid context architecture | Verified physical E: copy, fresh admission, native placement/template/greeting/tool qualification |
| Same model Q5_K_M | Matched higher precision after Q4 baseline | Existing staged artifact must also be fully verified; adds897,318,912B; preserve matched placement or label differences |
| Flint1.1 Q4_K_M | Next larger instruction/tool-tuned candidate; prepared tokenizer/fit stages |23,387,911,136B download and staged mmap/residency qualification; allocation/commit remains uncertain; no transfer of original Flint scores |
| Param2 17B-A2.4B Q4 | Compact MoE and Indian-language candidate after provenance qualification |10,543,617,344B artifact; bailingmoe2 graph is present, but publisher/tokenizer fidelity and gated-source provenance remain distinct gates; native32K, not invented128K |
| Sarvam30 official GGUF | Official Indian-language MoE; useful same Hindi/code-switch tasks | Six shards19,570,785,664B; approximately18.23GiB exceeds the currently available RAM+VRAM before workspaces. Paging would be a separately admitted experiment, not resident fit |
| Inkling2 Mini IQ4_NL | Looped architecture control with long native context |17,627,940,768B and unsupported inkling2_loop graph in the installed engines; needs a separately pinned compatible runtime. RTX3080 does not acquire native Blackwell NVFP4 behavior |
| Dory1.0 **4B** Q5 | Small looped model; not a9B release | Staged3,673,288,864B artifact; its runtime PR is open/unmerged in the checked source. No installed graph qualification; loop count changes computation |
| Sarvam1 / Edge | Separately scoped base-completion / speech controls | Sarvam1 is a2B base,8K, noncommercial artifact, not an instruction-code baseline; Edge ASR/TTS/translation is not a general coding model |

These priorities do not close requested model/quant/engine rows. Large models
remain pending with explicit storage/runtime/capacity reasons.

## Artifact and actual header

Source: [Qwen publisher](https://huggingface.co/Qwen/Qwen3.5-9B) and
[pinned quant metadata](https://huggingface.co/api/models/unsloth/Qwen3.5-9B-GGUF/revision/3885219b6810b007914f3a7950a8d1b469d598a5?blobs=true).

| Identity | Value |
|---|---|
| Repository/revision |`unsloth/Qwen3.5-9B-GGUF` / `3885219b6810b007914f3a7950a8d1b469d598a5` |
| Q4 filename/bytes |`Qwen3.5-9B-Q4_K_M.gguf` /5,680,522,464 |
| Expected full Q4 SHA256 |`03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8` |
| Q5 filename/bytes |`Qwen3.5-9B-Q5_K_M.gguf` /6,577,841,376 |
| Expected full Q5 SHA256 |`dc2a39aef291f91a9116ad214058da0d86eb648743a124bd8c333787c4b9c91c` |
| License |Apache-2.0 |
| Actual staged Q4 header snapshot SHA256 |`ed90584a53124282515834bd446095edbbcda39ad4ed994f0de9d9b30438839d` |
| Actual staged Q5 header snapshot SHA256 |`938685f9088cbd0ba160cd566fc852ebc98b9b84a823772addf8679602da7e5a` |
| Actual embedded template SHA256 |`7f0e529032c25183bcd66c7f238da2d377f43be754a94e2725a58c4e16d2ed67` |

Bounded metadata reads observed427tensors in32blocks:24recurrent and8full
attention; hidden4096, FFN12288,16Q/4KVheads of256, native262144. No tensor
beyond block31 or MTP/nextn metadata was observed. Optional speculative decoding
and image projector stay absent from this first text-only condition. The model
family's image-input capability is separate from text testing and image generation.
All427names/shapes match the pinned graph's expected full-attention/recurrent
tensor inventory; no missing, duplicate, extra or mismatched shapes were found.
The bounded source-review receipt SHA256 is
`5021d8517eb57670210c2e1fa66c85784e53c29725ceba34e89256d119e2fff5`.
This does not verify full weight bytes or native kernel behavior.
The separate bounded Q5 header has the same427names/shapes, exact template and
observed tokenizer scalars, with file type17 instead of Q4's15. This is direct
header evidence; full Q5 artifact verification and every runtime/quality test
remain pending.

The actual template enables thinking only when `enable_thinking` is explicitly
true; undefined/false emits a closed empty think block. The fresh publisher
[template](https://huggingface.co/Qwen/Qwen3.5-9B/blob/c202236235762e1c871ad0ccb60c8ee5ba337b9a/chat_template.jinja)
has different default behavior. Preserve the artifact template and pass an
explicit boolean; do not silently replace it or claim `high`/`xhigh` support.
Header EOS248046 corresponds to `<|im_end|>` in the publisher
[tokenizer metadata](https://huggingface.co/Qwen/Qwen3.5-9B/blob/c202236235762e1c871ad0ccb60c8ee5ba337b9a/tokenizer_config.json);
publisher config EOS248044 names `<|endoftext|>`. This observation is not proof
of tokenizer equivalence or a reason to override the artifact EOS.

## Correct placement and memory assumptions

The pinned [b11838 placement source](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/src/llama-model.cpp)
uses `max(n_layer_all + 1 - n_gpu_layers, 0)`, including the output layer.
**ngl2 means block31 plus output/output norm on the GPU**, with embedding and
blocks0–30 on the CPU. It does not mean the first two blocks. The earlier
unrun draft's ngl6/last-six/output-CPU description was incorrect and is superseded.

| Component | Source/header estimate, not measured allocation |
|---|---|
| Output weight |795.703125MiB; output norm adds0.015625MiB |
| Last block31 |124.908203125MiB |
| ngl2 GPU stored tensor spans |920.626953125MiB, including alignment |
| CPU4K f16 attention KV |8×4096×4×256×2×2 =128MiB |
| One base recurrent state |Approximately50.25MiB; snapshots/padding may add more |
| CPU16K attention KV f16/q8_0 |512/272MiB; future controls |
| CPU64K attention KV f16/q8_0 |2048/1088MiB; future controls, not qualified |

The [hybrid graph](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/src/models/qwen35.cpp)
and [recurrent memory](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/src/llama-memory-recurrent.cpp)
require more than a generic bytes-per-token formula. Quantizing4K attention KV
saves only60MiB here. Static reserved KV, retained token counters and physical
resident pages are separate measurements. `--no-kv-offload` also changes the
K/Q/V execution placement; it is not solely a RAM storage switch.

Fresh profile:
[qwen35-9b-q4-gpu2-cpukv4k-no-repack.json](../../../profiles/qwen35-9b-q4-gpu2-cpukv4k-no-repack.json).
Runtime is the existing catalog-pinned **b11838-noprefetch-v1**, base commit
`4231b23dc2c46661d01157aac5245bdcf03ce4b1`, patched llama.dll SHA256
`10331e86ab5bd3f8c08c486f42d900f1dd09dbab218ce54a8684b7ec7b65c35f`.
Keep its CUDA12.4 closure intact; do not mix the Dhir CUDA13.5 DLLs.

Controls:4K/one slot, CPU f16 KV, ngl2, mmap/no-prefetch/no-repack/no-host,
no optional op offload, no warmup, batch/microbatch64, four threads excluding
core0, cacheRAM0/checkpoints0, no context shift, thinkingfalse, T0/seed73 for
the diagnostic. Native thinkingtrue is a later separate profile.

Admission is **9GiB availableRAM,5GiB availablecommit,2560MiB freeVRAM**.
The5.5GiB process working-set cap plus3.5GiB reserve establishes the RAM gate;
the cap can cause paging and is not a commit cap. The commit budget allows
0.899GiB GPU tensor spans +0.4GiB driver +0.5GiB workspace +0.75GiB host heap/
tokenizer/metadata +0.174GiB KV/state +1GiB stop floor +0.5GiB desktop margin,
approximately4.223GiB rounded upward to5GiB. These allowances are not allocator
upper bounds. The measured Dhir5 no-repack greeting private peak0.399GiB supports
testing the flag, but cannot be transferred as Qwen's footprint.

Keep stop floors2.5GiB RAM/1GiB commit/400MiB VRAM/84°C. A roughly3.8GiB free
commit snapshot does not admit this profile; a later5.4GiB snapshot may, subject
to fresh gates. Do not close apps or lower thresholds to force admission.
CPU4K remains a conditional alternative after the CPU-only runtime's native
module qualification; no unqualified CPU route is substituted automatically.

## Coordinator execution sequence

1. Finish/stop the owned Dhir run, review/export it, then record fresh system
   memory, commit, GPU, engine and hardware-event state. One workload at a time.
2. Copy the existing staged Q4 to a new physical E: regular file using the
   reviewed exact-file helper. Stream-hash against the pinned SHA, fsync and
   independently hash the persisted copy before publishing its final filename.
   Refuse redirects/existing destinations; retain source and failed partial
   evidence. No new artifact may be placed through the legacy staging junction.
3. Freeze profile/runtime/header/source checks and a new authorization receipt.
   Verify all427tensor shapes against the pinned graph; actual load logs must
   confirm placement, KV/state allocations and no repack. Full hash/header
   consistency is a prerequisite to loading, not a post-test paperwork step.
4. Use the existing generic `scripts/run_indic_candidate.py` with this profile,
   the exact runtime/model paths, a fresh output directory and authorization;
   pass `--greeting-only --greeting-max-tokens 64 --max-tokens 1024 --deadline 600`.
   It performs cold/repeat greetings, records template/props/owned stop and keeps
   the process/resource guard. Do not run it before gates and hashes pass.
5. Verify actual4K/one-slot props, the empty think block, final visible content,
   normal owned stop, events and measured memory. Output-limited reasoning is
   incomplete, not a delivered answer. No editor availability claim follows.
6. If qualified, collect the same8Indic and six-file tool fixtures using the
   generic controllers. Preserve every tool call and returned file hash; do not
   manually repair native tool syntax. Grade reviewed code only after stop.
7. Common coding/context collectors deliberately allowlist Dhir identities.
   Add an explicit Qwen graph/template/tokenizer contract and offline tests
   before applying the same four coding tasks and1K cold/repeat/edit/omission
   ladder. Do not relabel Qwen as Dhir or reuse tokenizer calibration offsets.
8. Only then expand: matched thinkingfalse/true, ngl2→4→6 as measured headroom
   permits,4K→16K context, f16→q8 KV at fixed context, and Q4→Q5 at matched
   placement. Full12-task coding and longer instruction/file workflows follow
   useful small controls. Context, precision, placement and effort changes remain
   separate rows; no inherited scores or automatic winner promotion.

Primary alternatives: [Flint1.1](https://huggingface.co/RecursiveSI/flint-v1.1),
[Param2 converter](https://huggingface.co/militresearch/Param2-17B-A2.4B-Thinking-GGUF),
[Sarvam30 official GGUF](https://huggingface.co/sarvamai/sarvam-30b-gguf),
[Inkling2 Mini GGUF](https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF),
[Dory runtime PR30306](https://github.com/ggml-org/llama.cpp/pull/30306).
These are source-backed scope/availability observations, not local comparison
scores. The staged header source, current source snapshots and full-hash receipt
are preserved separately in ignored evidence; no private source content appears here.
# Distinct CPU-only16K fallback,3December

N01's unchanged GPU2/16K authorization was rejected before loading at
11.398GiB available RAM,4.391GiB available system commit and5475MiB free VRAM.
This is a capacity result, not a model-quality result. A later snapshot had
3.697GiB commit. Owner applications remain open; do not lower N01's5.5GiB gate.

Prepare a separate `qwen35-9b-q4-cpu0-cpukv16k-no-repack` placement control.
Its sole inference argument change from N01 is gpu-layers2→0. Attention KV
remains CPU f16,512MiB configured at16K, with separate~50.25MiB recurrent state.
Its provisional own-commit envelope is2GiB: prior GPU2/4K peak private~2.016GiB
minus~.899GiB stored GPU tensor spans plus.375GiB KV delta gives~1.492GiB,
then~.508GiB uncertainty. PrivateBytes and WDDM system commit differ, so this
subtraction is a test hypothesis, not a memory bound or fit guarantee.

The distinct load gate is3.5GiB commit=2estimated own+1stop+.5desktop margin;
RAM9.5GiB and VRAM1024MiB. All stop floors remain2.5GiB RAM/1GiB commit/
400MiB VRAM/84C. Retain the5.5GiB working-set cap,3.5GiB reserve, no-repack,
no-prefetch and native off-mode template. CUDA initialization may still consume
memory even with zero tensor offload. Qualify plain hi then only1K input before
larger context or editor tests; observe actual private/system commit and paging.
This does not satisfy N01, GPU utilization, native thinking, higher quantization
or live IDE coverage. Those keep separate pending cells. No apps are closed.
