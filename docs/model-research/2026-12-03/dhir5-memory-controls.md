# Dhir5 Q4 memory controls after CPU qualification

**13 December archive comparison.** The original Dhir 5B Q4 response
preserved the copy-first sequence and file count in raw JSON. It translated
the required filename, leaving its original **4/6** translation rubric score.
Eight other configurations passed meaning and format on the same case.
[Comparison against the same Hindi prompt](../../../reports/2026-12-13-indic-translation-rubric-archive-extension.json)

Prepared3December2026. These four profiles are unrun plans, separate from the
measured CPU4K default. The coordinator alone authorizes and starts a fresh run.
No weight, runtime, clock, pagefile, owner application or historical receipt
changes are part of this preparation. GPU admission may reject while CPU work
continues; a rejection is neither a model-quality failure nor a completed test.

The actual pinned Q4 header declares `dhirmoe`,28blocks,2560embedding width,
20query heads,5KV heads,128head dimension,12experts and top2selection, native16K.
All339named tensor shapes match the
[publisher graph](https://github.com/zenteiq-research/llama.cpp/blob/4e70a3aa6f6f3511aff4985b4e45c1f88929651c/src/models/dhirmoe.cpp):
separate input/output matrices, Q/K normalization and stacked experts in every
block with no shared expert. Shape agreement does not verify numerical tensors,
tokenizer parity or CUDA kernels. The saved header/tensor review is
`local-data/2026-12-02-expansion/dhir5-q4-tensor-source-review-a.json`, SHA256
`d6d113652858b4f4825469629af99eae403b60dda9f9cb698712c3b9ee23b392`.

## What the short CPU control measured

The coordinator's `dhir5-q4-cpu4k-hi-a` completed cold/repeated hi in0.766/0.922s,
with a normal stop. Its stopped loader log reports CPU_REPACK1771.88MiB,
CPU f16KV280MiB, CPU compute11.75MiB and output0.50MiB. Repeated CPU_Mapped
buffer rows are not summed into unique physical memory. During loading and two
short responses, sampled private commitment peaked at2.133598GiB and working
set at4.752956GiB; available RAM/commit minima were5.544853/3.379204GiB.
Those short sampled peaks do not bound long-prefill or tool-workflow memory.
System changes include other apps, and private commitment is not resident RAM.

For this graph, f16KV payload is
`28 * 5 * 128 * 2(K,V) * 2bytes =71680bytes/token`.
q8_0 uses34bytes per32values, so its payload is53.125% of f16 before padding.

| Context | f16 K+V | q8_0 K+V | Measurement status |
|---|---:|---:|---|
|4096|280MiB|148.75MiB|Only CPU f16 measured so far|
|16384|1120MiB|595MiB|Both are planned estimates|

Allocated capacity may remain fixed while retained token counts grow. Neither
that table nor Windows memory deltas gives physically occupied KV bytes.

## Exact profile matrix

All new rows retain the existing4threads, masks, b128/u128, FAon, native
`<|nothink|>`, predict2048, T0/top-p1/top-k0/min-p0, cache-ram0, fitoff,
no-context-shift, timeout1200, offline/noUI and verbosity4. Request-specific
caps/sampling still override server defaults and must be recorded separately.

| Profile | Deliberate inference change | RAM gate GiB | Commit gate GiB | Free VRAM gate MiB |
|---|---|---:|---:|---:|
|`dhir-5b-q4-cpu-4096-telemetry`|Measured default; unchanged|7.5|3.5|500|
|`dhir-5b-q4-cpu-4096-no-repack`|Append only `--no-repack`|7.5|3.5|500|
|`dhir-5b-q4-cpu-16384-f16`|Only context4096→16384|8.5|4.5|500|
|`dhir-5b-q4-cpu-16384-q8_0`|Against16K/f16, change K and V precision together|8.0|4.0|500|
|`dhir-5b-q4-gpu-4096-f16`|Only profile ngl0→29; also requires distinct CUDA build|7.5|8.0|5000|

Every stop floor remains2.5GiB available RAM,1GiB available commit,400MiB free
VRAM and84C. New gates are admission estimates, not instantaneous protection or
permission to retry repeatedly. The existing default profile is byte-preserved.
The four new files are independent plans and do not add authorization membership.

CPU16K/f16 adds840MiB=0.8203125GiB to measured4K capacity. CPU16K/q8 adds315MiB
=0.3076171875GiB. Commit planning uses measured2.133598GiB private peak plus
the extra payload,1GiB stop floor and0.5GiB desktop margin, rounded upward to
4.5/4.0GiB. RAM admission adds the payload delta to7.5GiB and rounds upward to
8.5/8.0GiB. Extra long-prefill allocations can exceed those estimates; the guard
remains active. No assumed repack saving reduces any admission requirement.

The no-repack flag controls extra CPU buffer representations in the pinned
runtime. It does not re-quantize weights or change KV precision. The observed
1771.88MiB repack buffer makes this a worthwhile control, but removing a buffer
does not promise that much less net memory: base placement, kernels, temporary
allocation, timing and numeric output may change. Verify the actual absence of
CPU_REPACK and compare separately reviewed behavior, not the flag alone. Do not
combine no-repack with16K or GPU until its standalone result is reviewed.

## Why GPU commit admission is larger

The2B Q8 CUDA4K control resource-stopped with available commit0.9953575GiB,
despite available RAM7.1289GiB and free VRAM2171MiB. Its sampled private peak
3.310043GiB is censored by that stop. The actual5B CPU footprint alone therefore
cannot set a CUDA commit gate. GPU offload does not imply zero host commitment.

The5B Q4 file is1.115636GiB larger than2B Q8. Our deliberately conservative
budget adds that increment to observed3.310043GiB private commitment, then adds
1GiB unchanged stop reserve,1GiB desktop/system margin,0.5GiB for the censored
peak and1GiB for unmeasured MoE/kernel/workspace behavior:7.925679GiB, rounded
to8GiB. This is a planning heuristic, not a WDDM allocation model. We do not
subtract the smaller5B KV payload to make the estimate fit. File size is only
one allowance, never a stand-alone RAM/VRAM/commit estimate.

The free-VRAM gate5000MiB covers the full3205.94MiB file as a conservative
weight allowance plus280MiB KV,400MiB stop reserve and approximately1114MiB
remaining context/workspace/driver allowance. CPU embeddings, untied output,
mapping and padding mean actual CUDA allocations will differ. ngl29 requests
28blocks plus output within the owner's30-layer ceiling. Verify actual loader
device and layer counts; do not assume all weights or experts are on CUDA just
because the argument is29. At5.4GiB available commit this GPU arm is inadmissible,
even if RAM and VRAM gates pass. Keep apps open and use the independent CPU arm.

## Coordinator execution contract

After the active trial stops, review its final owned receipt and new-event check.
Add the exact next profile to a still-valid reviewed authorization; preserve the
event baseline. Qualify each new arm with `scripts/run_indic_candidate.py`
`--greeting-only --greeting-max-tokens 64`, plain-hi deadline600s, using a fresh
directory. CPU profiles use `dhir-4e70a3aa-cpu`; GPU uses the installed/pinned
`dhir-4e70a3aa-cuda135`. No engine, build, download, grader or broad test overlaps
inference. No unchanged-input retry is automatic after a resource/hardware stop.

For behavior, retain Indic8 and common4 fixture identities. A GPU runtime
comparison changes backend/arithmetic as well as placement; it is not a pure
single-flag experiment across identical binaries. Common4 remains a diagnostic
subset, never a full12-task score. A64-token greeting hit by output length is
incomplete, not proof of intrinsic latency. Human translation review remains a
separate metric.

For context, use the existing owned ladder with16K profile, targets1024/4096/
8192/12288,1024output reserve plus128margin, ordinary600s whole-case/10800s
job allowance and90s stop reserve. All inputs must fit actual one-slot props.
Record cold zero-cache, repeat reuse observed/not-observed, changed-middle facts
and omitted-history honesty separately. Use the explicitly reviewed5B exporter;
the GPU2B and historicalCPU2B exporters must not be relabelled. CPU4K can run only
the1024input rung under this reserve. Actual six-file tools use the separate
file controller and600s whole workflow, not600s for each tool turn.

Preparation inspected the measured stopped log/header and source, then wrote
four new profile files. No new profile, full-weight hash, native command, test
suite or generated-code grader was executed by this preparation task.

## Deferred partial-CUDA route after measured no-repack

Do not treat fullGPU admission8GiB as evidence that every mixed-placement arm
needs8GiB, or subtract1771.88MiB from it without measurement. First complete the
new CPU4K no-repack control with the existing7.5/3.5GiB gates. Compare observed
private commitment, RAM, mapped/base buffers, visible output and whole-case
time against default CPU4K. A missing CPU_REPACK line alone is not the saving.

Only after that result, prepare a separate exact partial-GPU profile and fresh
capacity calculation. Keep4K/f16, no-repack, threads/batches/template/sampling
fixed; request CPU KV with `--no-kv-offload`. Source `common/common.cpp` maps
this to `offload_kqv=false`; it affects the attention/KQV offload path, so this
is more than choosing a memory address. The pinned KV constructor chooses CPU
buffers when offload is disabled. Inspect actual CPU KV and graph placement,
and do not promise a universal speed penalty or improvement.

Separate backend initialization from layer placement where capacity permits:
a CPU-only no-repack result does not include CUDA driver/context cost. A later
CUDA-build/ngl0/CPU-KV control can measure that baseline under its own justified
gate. It is not a CUDA MoE-kernel success. Then one admitted partial placement
may test actual kernels, followed by a separately planned larger step only if
its predecessor is qualified. Do not create an automatic ascending layer loop.

Pinned `llama-model.cpp` uses `i_gpu_start=max(n_layer_all+1-ngl,0)` and assigns
the output as layer28. Thus ngl1 selects **output only**; ngl2 selects the last
transformer block and output. The latter is the minimum source-supported way
to include an actual MoE block with ordinary layer offload. Actual logs/graph
support must still verify that block's experts executed on CUDA. No tensor
override or expert cache is added simultaneously. This source fact is not a
choice of the eventual layer count or an estimate of its memory.

Budget the measured no-repack base plus separately justified CUDA overhead,
selected-layer/output buffers, transfer/workspace uncertainty, unchanged stop
floors and a desktop margin. GPU VRAM and global commit remain independent
gates. If those estimates cannot be supported by the new measurements, keep
the partial arm pending with the concrete capacity uncertainty. The fullGPU
profile's8GiB gate stays unchanged; this route cannot silently relax or reuse it.

Each admitted stage first gets capped hi and an owned normal stop. Compare
Indic/common behavior only after that qualification, with exact source/runtime
and profile hashes. Cache/weight precision, layer count, CPU-KV and no-repack
interventions remain explicit in the comparison. These stages have no new
profile, authorization, runtime action or measured result yet.
