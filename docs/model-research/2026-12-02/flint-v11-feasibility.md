# Flint 1.1: apps-open feasibility review

Source review on 2 December 2026 UTC; **no Flint 1.1 weights were downloaded,
loaded or benchmarked**. This supplements the [release verification](flint-release-refresh.md)
and the [expanded campaign](../../tasks/2026-12-02-expanded-campaign/2026-12-02-expanded-campaign-v0.13.0.md).
The first proposed larger candidate remains ggml-org **Q4_K_M**, but current
available system commit does not admit the proposed starting profile. Finish
the small Dhir controls first and repeat admission after their owned stop.

**3 December source follow-up:** the smaller4K proposal below retains its
**6.5GiB available-commit gate**. Existing Flint controls already disable CPU
repacking. Lower residency and an additional lazy flag do not establish a
further saving; see the [allocation audit](#3-december-source-audit-no-extra-repack-saving).
This follow-up performed no download, load or new performance measurement.

## Why the old runtime is plausible, but not yet qualified

The original publisher revision `2a247be0c0aec895ccb0ac7ca92229ec6df37288`
and Flint 1.1 revision `db1fdc0fbffecf3b1df4fa2b0d44b75e5237e469` have
byte-identical small source files:

| File | Bytes | SHA256 shared by the two source revisions |
| --- | ---: | --- |
| config.json | 2,451 | `a57c33d11f725099105b657043c113149763066d204fd472d0b2ee399abc2ba7` |
| chat_template.jinja | 2,328 | `7940f4ffa3275c36caa4a582f845aaad79da11018b3961e8fbcad6ae29733466` |
| tokenizer_config.json | 30,439 | `159ac88217e90ffd0a4a294726048bb302829e82e1958dc85bb203aa79138fbf` |
| generation_config.json | 202 | `a499c71895e008abd572558a5ad5904feaed92cf2a3b6e2cb0e9cabf03b96ed3` |

The publisher APIs also advertise the same tokenizer.json LFS identity:
10,879,128 bytes, SHA256
`a263cce0b7e2b03f7ee07ce809783ef4b47f160c3f268a4ea1524f638da45b68`.
That larger file was **not downloaded** in this review; its identity is remote
metadata. Sources: [original config](https://huggingface.co/RecursiveSI/flint/blob/2a247be0c0aec895ccb0ac7ca92229ec6df37288/config.json),
[1.1 config](https://huggingface.co/RecursiveSI/flint-v1.1/blob/db1fdc0fbffecf3b1df4fa2b0d44b75e5237e469/config.json)
and [1.1 template](https://huggingface.co/RecursiveSI/flint-v1.1/blob/db1fdc0fbffecf3b1df4fa2b0d44b75e5237e469/chat_template.jinja).

Both configurations describe 49 layers, including two leading dense layers,
47 MoE layers, 256 routed experts/top6, shared experts, hidden width2048,
32 query heads, four KV heads and head dimension128. Attention mixes 14 full
layers with35 sliding layers using window513; full layers omit RoPE. The
reviewed b11838 graph already implements this architecture. The old isolated
runtime source is pinned at `4231b23dc2c46661d01157aac5245bdcf03ce4b1`, with
the cataloged opt-in mmap patch and llama.dll SHA256
`10331e86ab5bd3f8c08c486f42d900f1dd09dbab218ce54a8684b7ec7b65c35f`.
See the [runtime catalog](../../../catalog/runtime.json) and
[patch](../../../experiments/llama-mmap-prefetch/loader-b11838.patch).

This is strong source-level compatibility evidence, **not a successful GGUF
load**. Before admission, inspect the new GGUF header/tensor types, tokenizer
and template against this runtime; preserve its exact converter revision and
full weight hash. The new post-training checkpoint cannot inherit original
Flint's scores or numerical equivalence claims.

Native tool calls use `<tool_call>name<arg_key>key</arg_key><arg_value>value</arg_value>...</tool_call>`.
The template renders returned `reasoning_content` in assistant history and
tool results as observation messages. Verify parser output and actual retained
reasoning fields in a small tool round trip. A template keyword alone does not
prove that a client preserved those fields. There is no native `enable_thinking`
switch in this template; an engine reasoning budget is a separate control.

## What the old profile actually demonstrated

The [original native72K profile](../../../profiles/flint-q3xl-private72k-native-u128.json)
uses all non-expert layers on the GPU, CPU routed experts, 1,536MiB GPU expert
cache, q8_0 GPU K/V, 73,728 context capacity, batch/ubatch128, four decode/eight
batch threads, a3GiB process working-set cap, and opt-in disabled initial mmap
prefetch. Its admission thresholds are **9.5GiB available RAM, 11GiB available
commit and6,200MiB free VRAM**. They are not automatically reduced for1.1.

Its [measured report](../../../reports/2026-11-09-flint-native-private72k.json)
records original Q3_K_XL, not1.1: load20.453s; cold/warm greeting57.907/37.672s;
private31/36 in6,386.703s. The largest actual input was46,388 tokens, so the
result does not establish72K retrieval accuracy. Peak private memory was
5.449GiB and working set3.000GiB; minimum free RAM8.454GiB, commit19.499GiB
and VRAM1,440MiB. Global GPU KV was1,071MiB plus27.891MiB sliding-window KV.
The source log separately reported1,551.39MiB CUDA model,175.35MiB CUDA
compute,22.35MiB host compute and0.57MiB output buffers. The GPU expert cache
is another allocation; reported buffer sums do not account for every driver,
workspace or concurrently used device allocation.

Available system commit fell by7.827GiB between preflight and the run minimum;
desktop applications were also active, so this is not exclusively attributable
to the model. Peak private bytes, file-backed pages, physical working set,
system commit and device VRAM measure different things.

The mmap patch only disables the loader's **initial prefetch** when
`LLAMA_LAB_NO_MMAP_PREFETCH=1`; later file faults and paging still occur. The
Windows working-set limit constrains process residency, not virtual mappings,
private commitment, driver allocations or VRAM. A3GiB cap therefore does not
mean that a23GB model needs only3GiB of total host resources. The expert cache
also has request-size-dependent behavior; it is not evidence that every
selected expert permanently resides on the GPU.

## Calculated starting budget for the new Q4_K_M

The [pinned ggml-org conversion](https://huggingface.co/ggml-org/Flint-v1.1-GGUF/blob/a7ce8c40816ae0cfc1e21cfa3c57724177ec3f14/README.md)
is23,387,911,136 bytes, SHA256
`fc382a81e3be5b848eb2d38e90037ee334ec3f7ffcaaffef2988f858ca09c637`.
The card says small non-expert tensors remain Q8_0. This differs from both
Unsloth XL recipes and the old Q3XL artifact. The following is a proposal
calculated from that card/configuration, not measured allocation:

| Component | Proposed32K screen | Assumption/uncertainty |
| --- | ---: | --- |
| GPU non-expert weights | approximately1.7GiB | Q8_0 attention, shared/dense MLP, output; CPU input embeddings; router/norm precision and header require verification |
| GPU expert cache | 512MiB | Smaller separately labeled control than the old1,536MiB setting |
| Full-attention q8_0 K/V | 476MiB | `14 * 4 * 128 * 2 * 34/32 * 32768` bytes; block-aligned head width |
| Sliding-window K/V | approximately28MiB | Old observed allocation at batch/ubatch128; runtime rounding must be remeasured |
| GPU compute buffers | approximately175MiB | Old observed value only; new tensor recipe may change workspace |
| Driver/workspace/desktop variation | reserve approximately1GiB plus400MiB stop floor | Not a universal allocation formula |

For orientation, the full-attention q8_0 component is59.5MiB at4K,
1,071MiB at72K and1,904MiB at128K. These are capacity estimates, not evidence
that context contents are retained correctly or that physical memory grows
with each occupied token. The14/35 layer split matters: applying full-attention
KV to all49 layers would overestimate this graph.

An initial **32K / cache512 / resident3** proposal should require at least
**9.5GiB available RAM, 8GiB available system commit and5,500MiB free VRAM**,
while retaining stop floors2.5GiB RAM/1GiB commit/400MiB VRAM and84C.
The8GiB commit gate is a conservative provisional budget based on the old
5.449GiB private peak plus variation/headroom, with reduced cache/KV. CUDA
allocations do not have a validated universal1:1 system-commit charge here.
These thresholds need reviewed profile construction and short qualification;
this note does not make a launchable profile or promise fit/performance.

During the concurrent Dhir2B trial the parent observed about4.68GiB available
commit, with roughly10GiB RAM and5.4GiB VRAM available before that model load.
Those snapshots are context, not a fresh Flint preflight. **4.68GiB commit is
below both the old11GiB gate and this proposed8GiB gate.** Do not download the
large checkpoint merely to discover that the unchanged old profile rejects it,
and do not close the owner's apps or silently lower admission thresholds.

## Smaller4K qualification alternative

The32K proposal is not the smallest useful screen. A separate4K greeting/tool
qualification is defensible from the **measured26October smaller-buffer run**,
not merely by lowering the72K profile's thresholds. The
[original32K/cache512 report](../../../reports/2026-10-26-flint-q3xl-greeting.json)
used Q3XL, CPU49 experts, GPU q8 KV, batch64/ubatch16 and the same mmap runtime.
Its peak private memory was3.440GiB. Preflight commit8.237GiB fell to a minimum
4.846GiB, a3.392GiB whole-system difference with other applications active.
Reported CUDA buffers were model1,551.39MiB, full KV476MiB, SWA27.89MiB,
expert cache508.53MiB and compute67.56MiB. It completed both greetings;
this establishes an allocation reference, not1.1 quality or current fit.

Prepare **a new4K/cache0/resident2 profile**, retaining CPU49 routed experts,
GPU non-expert layers, GPU q8_0 K/V, batch64/ubatch16, mmap/no-repack and the
reviewed no-initial-prefetch runtime. Keep native reasoning and record request
output limits separately. Cache256 is a later one-variable placement control,
not an automatic rescue of a failed run. Neither proposal edits the old profiles.

| Budget item |4K/cache0 calculation or assumption |
|---|---|
| Full-attention KV |59.5MiB, down416.5MiB from the measured32K run |
| SWA KV |About27.89MiB reference allocation; confirm runtime rounding |
| GPU expert cache |0 requested; verify that no expert-cache allocation remains |
| GPU non-expert/compute |Approximately1.7GiB model plus68MiB compute; new GGUF tensor recipe/header must qualify |
| Private/commit reference |Retain the old3.440GiB measured private peak as a conservative baseline; **do not subtract GPU buffer savings from commit one-for-one** |
| Extra provisional commit allowance |0.75GiB for new quant/loader/workspace differences,1.25GiB concurrent-system variability, plus1GiB stop floor:3.440+0.75+1.25+1=6.440GiB |
| Physical residency |2GiB cap plus the existing6.5GiB startup reserve; neither caps system commit or driver memory |

Provisional qualification gates are therefore **8.5GiB available RAM,
6.5GiB available commit and4,500MiB free VRAM**. The GPU gate exceeds the
estimated model/KV/compute subtotal by more than2GiB, covering driver/workspace
uncertainty and the unchanged400MiB stop floor. The commit allowances are
explicit planning margins, not statistical confidence bounds or a guarantee.
A current6.5GiB preflight may just reach this distinct screen's gate; resample
immediately before launch and refuse if below it. Keep2.5GiB RAM/1GiB commit/
400MiB VRAM/84C running floors, event monitoring and owned stop. Unexpected
allocation logs or a header mismatch invalidate the estimate before testing.

First collect readiness and a plain greeting with600s whole-request limit and
an explicitly recorded512-token request cap. A response that exhausts its
output budget without a final answer is incomplete, not a syntax or quant
failure. Next use one small native read-only tool round trip with up to1,024
output tokens and at least256 context tokens reserved; measure the full
rendered input and all tool turns against the4K window. This verifies transport,
parser behavior and basic completion only. It does not answer the owner's
long-context question, replace the full file-probe, or satisfy the publisher's
32K-output recommendation for difficult reasoning. Accurate larger-context
evaluation remains pending after measured memory and completion justify it.

The4K/cache256 arm adds up to256MiB GPU cache and may change driver commitment;
keep the same proposed gates only if measured cache0 headroom and the actual
allocation calculation support that addition. Otherwise raise its gate. Do
not silently attach cache256 to the first screen, inherit scores between arms,
or lower an admission threshold after rejection. CPU paging may make either
arm slow; the600s simple-greeting criterion still applies.

## 3 December source audit: no extra repack saving

The coordinator's approximately5.4GiB available-commit snapshot is below the
proposed6.5GiB qualification gate. A source audit found no supported reason to
lower that gate. The audit inspected the retained b11838 checkout at
`4231b23dc2c46661d01157aac5245bdcf03ce4b1`; its only tracked source difference
is the six-line opt-in initial-prefetch patch already cataloged above. No
binary was run, weights fetched, profile changed or memory test performed.

| Control or claim | Pinned source and existing evidence | Consequence for this proposal |
|---|---|---|
| Disable CPU repack | [`common/arg.cpp`](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/common/arg.cpp#L2426) sets `no_extra_bufts`; [`llama-model.cpp`](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/src/llama-model.cpp#L1173) skips extra CPU formats. The measured32K/cache512 greeting, native72K profile and all15prefill controls already include `--no-repack` | Retain it; no second saving is available to claim |
| Repack is dense-only | [`repack.cpp`](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/ggml/src/ggml-cpu/repack.cpp#L5208) supports compatible3D `MUL_MAT_ID` expert tensors; its backing allocation uses the ordinary CPU allocator | Disabling repack can matter for MoE, but that benefit is already present in these baselines. Dhir's803.25MiB repack observation is not a transferable Flint saving |
| Smaller resident cap means lower commit | The [measured prefill controls](../../../reports/2026-11-09-flint-prefill-controls.json) show private peaks3.907/3.909GiB for two resident1 controls and3.907GiB for the matched resident3 control | A2GiB working-set change did not remove2GiB private commitment. Smaller residency can increase paging |
| Cache0 is just a smaller positive cache | [`llama-context.cpp`](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/src/llama-context.cpp#L561) constructs the MoE cache only when size is positive | Zero really disables the cache object. A tiny positive cache can instead fail to hold the experts for one token; qualify cache256 separately |
| `--lazy-mode on` adds expert streaming | [`llama-model-loader.cpp`](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/src/llama-model-loader.cpp#L1351) requires `TENSOR_READ_LAZY`; [`flint.cpp`](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/src/models/flint.cpp#L61) creates expert tensors with flags0 | This switch does not activate a new lazy expert path for this graph. Ordinary file mapping/page faults remain |
| Four checkpoints duplicate four complete KV caches | The server uses partial-state snapshots; [`llama-kv-cache.cpp`](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/src/llama-kv-cache.cpp#L2082) skips full-attention KV when writing partial-only state | Checkpoints0 may avoid host SWA snapshots, but is not a four-times-full-KV saving and changes edited-prefix reuse behavior |

The old32K/cache512 greeting's3.440GiB private peak remains the smaller
measured reference. The9November2K/windowed/cache1536 control still reached
4.335GiB private memory despite its small context; it also had larger batching
and expert cache, so it is not a one-variable comparison with the greeting.
The old ubatch4/cache25672K control reached3.869GiB versus roughly3.907GiB
for ubatch16: this tens-of-MiB difference is not the approximately1.1GiB gap
between the current snapshot and proposed gate. These old fixed-prefix
controls end at32 output tokens and carry no completed coding score.

Mapped source tensors and cached experts also have different ownership. The
Windows mapping is read-only/file-backed, and the loader binds covered tensor
data directly to offsets; GPU or other allocated representations are copied.
The [expert-cache implementation](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/src/llama-moe-cache.cpp#L255)
retains host expert tensors while allocating GPU banks plus small CPU slot
maps. Cache misses upload selected experts from the original mapped data.
Requests above32tokens or exceeding available expert slots can bypass the
cached path. CPU49 therefore describes routed-weight placement; it is not
proof that every expert operation always executes on CPU. It includes all47
MoE layers because Flint's first two layers are dense.

A separate CPU-only4K proposal is technically plausible: `--device none`,
`--gpu-layers0`, cache0 and explicit no-op-offload can avoid model GPU
placement while retaining mmap/no-initial-prefetch/no-repack. The pinned
[device parser](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/common/arg.cpp#L1128)
and [backend initialization](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/src/llama-context.cpp#L431)
support that distinction. Merely using ngl0 in a CUDA binary does not prove
that every driver-discovery cost disappears. CPU KV/compute buffers, file
faults and exact quantized-attention compatibility would need qualification;
there is no measured CPU Flint allocation baseline here. Do not silently
assign this alternative a lower launch gate or borrow Dhir's memory figures.

Checkpoint0 is another optional cold-greeting control, not part of the current
proposal. The server's [partial snapshot call](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/tools/server/server-context.cpp#L2725)
stores bytes in a [host vector](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/common/common.cpp#L2389).
Four fully populated windowed-SWA payloads would be on the order of112MiB
plus metadata using the old27.89MiB reference, rather than four full-context
caches. Actual snapshots depend on request progress; a short greeting may
save little or nothing. No saving is measured, and removing checkpoints
changes the later repeated/edited-history experiment.

At5.4GiB available commit, keeping the1GiB running floor leaves4.4GiB, only
0.960GiB above the old3.440GiB private peak. The proposed gate reserved2GiB
for new quant/loader uncertainty and desktop variation. Subtracting GPU
KV/cache bytes from system commit one-for-one is unsupported. The existing
4K/cache0/resident2 reductions are already included in the6.5GiB proposal;
repeating no-repack or lowering residency does not close that evidence gap.
Keep its8.5GiB RAM/6.5GiB commit/4,500MiB VRAM admission and unchanged running
floors until a separately reviewed allocation measurement supports a change.

## Ordered next checks

1. Finish and stop the owned Dhir run; sample current RAM, commit and VRAM.
2. Complete smaller Dhir5B qualification when its own separate gates pass.
3. If the proposed4K qualification or32K budget is available, inspect source/header
   compatibility, record that distinct profile and download/hash only the pinned
   Q4_K_M artifact. A4K success is a qualification step, not a long-context result.
4. Run bounded greeting, native tool/parser round trip and the same frozen
   file-probe/coding controls. Preserve actual inputs, final completion,
   reasoning, TTFT, whole-request time, allocation logs and memory minima.
5. Only after useful completion, compare32K/72K, cache512/1536, and CPU/GPU
   quantized KV one change at a time. Warm repeated prompts and edited-middle
   sources require separate labels. Do not promote based on a fast greeting.
6. If Q4 cannot be admitted or its paging cost is poor, consider the independently
   pinned1.1 Q3_K_XL (18,544,260,864 bytes) as a smaller control. Weight size alone
   does not guarantee lower private commit; re-estimate actual placement.

The official1.1 INT4 and NVFP4 safetensors and Apple-only rec runtime remain
separate unqualified routes. No native image-generation claim, Windows rec
claim, DFlash/MTP claim or inherited old-model quality score follows from this
review. The requested name Flint Max remains unresolved as documented in the
release note.

## 3 December proposed CPU qualification stages

This is a separate source-derived route, not a lower gate for the GPU profile
above. Keep the older6.5GiB commit admission unchanged. A copied, pinned
CPU-only dependency subset must exclude GPU plugins and control executable
directory, working directory, PATH and GGML_BACKEND_PATH before every native
probe. Merely requesting zero GPU layers does not establish that isolation.

The source-only sequence first constructs the tokenizer with `vocab_only`, then
runs the fit estimator with `no_alloc` and dummy tensor storage. The latter
estimates graph/scheduler needs without materializing model weights; neither
stage produces an answer. Proposed process and job commit ceilings are1GiB,
with fresh3.5GiB available commit and5GiB available RAM before either stage.
These are admission/design values; actual constructor and estimator allocations
are not measured yet. A fresh Windows job must apply and verify limits before
resuming its suspended native child. Initial harmless allocation probes pass,
but a separate timeout probe exposed a cleanup timing race; revised enforcement
validation remains required before model preparation uses the helper.

Only successful, reviewed stage receipts can justify a later distinct4K
CPU load/greeting proposal, capped at2GiB private commit with fresh4.5GiB commit
and6.5GiB RAM admission, explicit no-warmup and a3GiB resident ceiling. The
source-derived4K f16 KV payload is164.5MiB (112MiB full attention plus52.5MiB
windowed attention); q8_0 is87.390625MiB. These are architecture-specific
estimates, not total RAM requirements or measured allocations. Tokenizer heap,
workspaces, logs, paging and desktop variation still need accounting. A23GB
mapped file does not require23GB private commit, but touched pages still compete
for physical RAM and SSD bandwidth.

No1.1 CPU load, greeting, coding result, GPU-memory saving or fit claim follows
from this plan. Qualify native tool/parser behavior and the frozen short source
and coding tasks before attempting32K/72K. Preserve all older Flint evidence
under its original checkpoint and settings.
