# Dhir experiment cards: 2 December 2026

**12 December · close matched stock and no-repack grading.** Both CPU Q4 arms scored **0/12** on whole tasks. On the eleven tasks where both arms reached every frozen check, stock passed **86/483** and no-repack passed **112/483**. Stock reached **9/11** JavaScript pool checks. No-repack failed to load its JavaScript module, so this task is outside the matched check totals. The first matrix publisher stopped on a missing JSON import before reclaiming disk or writing the ledger. The corrected path verified **48** rows and exercised the published-copy check with deletion intercepted. A new idle publication waits for the active native queue. [Stock isolated outcomes](../../../reports/2026-12-12-dhir-q4-stock-full12-isolated.json) · [Paired counts and recovery](../../../reports/2026-12-12-gpt-oss-dhir-passive-handoff-and-ledger-recovery.json)

**12 December · complete matched stock delivery.** Stock repack loaded at the renewed **6 GiB** available-RAM gate and finished all **12** cases. The no-repack and stock model payloads, cutoff and native prompt counts agree. Eleven visible answers differ. Median whole-request time was **19.11 s** for stock and **17.00 s** for no-repack in this run order. Stock's normal exit moved measured available RAM from **3.67 to 6.17 GiB** in **1.00 s**. Keep the unchanged no-repack **0/12** and grade the stock replies separately after the GPT-OSS file queue closes. [Exact matched comparison and closeout](../../../reports/2026-12-12-dhir-stock-full12-closeout-and-gpt-low-live.json)

**12 December · full no-repack coding result.** All **12** original answers completed and ran in the confined grader. **0/12** met the complete task contract. Median delivery was **17.0 s**. Five raw replies used no wrapper, and seven needed the original fenced implementation for grading. Available Windows RAM rose from **4.67 to 6.35 GiB** across the final live sample and normal postflight **6.20 s** later. The stock retry passed a fresh **6 GiB** gate after the weight hash and submitted `intervals` with the same request and all 12 matching native token counts. [Isolated grades and passive RAM](../../../reports/2026-12-12-dhir-q4-no-repack-full12-isolated-and-passive-exit.json) · [Stock dispatch](../../../reports/2026-12-12-dhir-stock-full12-native-dispatch-and-gpt-files-queue.json)

| Frozen task | Passed / executed | Source or behavior finding |
|---|---:|---|
| Intervals | 26/105 | Incorrect subtraction on overlapping intervals |
| TTL/LRU | 4/34 | Rejects a callable clock |
| Dependency order | 49/64 | Does not consistently choose the smallest available task name |
| Streaming CSV | 0/120 | Indexes the input as a sequence and does not parse fields across chunks |
| Scheduling | 18/61 | Considers only the immediately preceding job |
| Inventory | 5/10 | Checks request totals rather than available stock |
| Two-file invoice | 7/15 | Uses floating-point money conversion and references an undefined `Decimal` |
| SQL report | 0/20 | Selects fields from the wrong tables |
| SQL islands | 0/20 | Selects distinct intervals without merging them |
| Strict TypeScript | 1/26 | Strict compilation failed and most pagination cases failed. |
| JavaScript pool | 0/1 | Redeclares `index`, so the implementation fails to load. |
| JavaScript merge | 2/8 | Concatenates replacement arrays and shares nested references with the inputs. |

**12 December · DH08 live comparison.** The installed Dhir 2B Q4 fit the same 4K/f16 CPU allocation in both launch conditions. The default arm allocated **803.25 MiB** of repacked weights and crossed the **3 GiB** host RAM floor before a coding request. At the live snapshot, `--no-repack` reached **1.71 GiB** peak sampled working set and **0.57 GiB** private commit, versus **2.47/1.35 GiB** in the interrupted default arm. Both reserved **448 MiB** KV. The no-repack arm passed a native greeting and sent the first of 12 frozen coding questions. It still needs full collection and isolated grading. Compare the stock arm at a fresh admission before drawing a speed or correctness conclusion. [Exact live and stopped evidence](../../../reports/2026-12-12-dhir-q4-repack-ram-stop-and-full12-no-repack-dispatch.json)

Predeclared before loading. These cards supplement the [research record](dhir.md)
and [campaign](../../tasks/2026-12-02-expanded-campaign/2026-12-02-expanded-campaign-v0.13.0.md).

## Why start here

Official 2B Q4/Q8 artifacts provide a small instruction-model and precision
comparison while available system commit is around4GiB. The16K native ceiling
means this is a small-model/Indic control, not a128K replacement. The publisher
fork is required; build all CPU components from one pinned source first. GPU
qualification remains separate until a compatible CUDA toolchain is verified.
Do not use unrelated prebuilt CUDA DLLs with this fork.

Preparation checkpoint2December17:03UTC: the official2B Q4 artifact is fully
hash-verified; the isolated CPU runtime is built from unmodified fork
`4e70a3aa6f6f3511aff4985b4e45c1f88929651c`, with a [build receipt](../../../reports/2026-12-02-dhir-cpu-build.json).
The publisher tokenizer CTest passes1/1; that fixture is not an Indic accuracy test.
Run c collected8/8 Indic answers and stopped normally. Its subsequent
[reviewed result](dhir-measured.md) is2/6 exact deterministic contracts,5/9
isolated code vectors and6/6 Codex AI translation criteria; human translation
validation and a full eight-case total remain pending. Runs a/b ended in controller
ownership and listener checks, not scored model-quality failures.

Later2December checkpoint: Q8 is verified and its paired Indic run is reported:
3/6 strict contracts,5/9 isolated code vectors and6/6 AI-only translation criteria.
Q4/Q8 actual-file probes also completed collection/review. Q4 supplied an answer
after178.344s with manually visible facts3/9, required reads5/6, field mappings0/8
and invalid JSON. Q8 delivered6/6 sources but filled4096 context after219.078s;
its final answer and correctness/JSON grades remain incomplete/unscored. The
earlier Q4 file-a commit rejection is a separate pre-load result. Native tool
transport works; correct use and completed output are separate gates. Six
CUDA13.5 SDK archives are downloaded; no GPU qualification result is claimed.

3December checkpoint: the paired common coding screen is collected, reviewed
and isolated-graded. Both quants complete all four answers but pass0/4 whole
tasks. The [Q4](../../../reports/2026-12-02-dhir-q4-common-coding.json) and
[Q8](../../../reports/2026-12-02-dhir-q8-common-coding.json) receipts preserve
each check denominator and literal source-only formatting separately. This
four-task diagnostic is not a full coding/12 score. Q4's CPU4K/f16 and16K/q8
context reports are also frozen; matched16K precision and GPU comparisons
remain pending. The single-worker CUDA build is active at this checkpoint.

| Card | Question and settings | Exit evidence |
|---|---|---|
| DH00 | Pin fork4e70a3aa; CPU Release, no dependency downloads, server-only target, two compiler jobs | Done: build configuration/log/hash, --version/--help, publisher tokenizer CTest1/1 pass |
| DH01 | 2B Q4, CPU4K/f16KV, t4/b128/u128, seed73/T0, native nothink | Indic cold/warm greeting0.703s each. Telemetry file twin delivers5/6 sources but completed final fails JSON/precedence; facts3/9 manually, field mappings0/8. Earlier file-a rejected before load |
| DH02 | Same profile, eight Indic questions | Collected8/8; deterministic2/6; unchanged reviewed code5/9 isolated vectors; translation6/6 AI-only criteria, human validation pending. No combined full-eight score |
| DH03 | Q4 CPU4K/f16 telemetry profile, t4/b128/u128,T0/seed73; common intervals/TTL/async-pool/deep-merge screen,2048output and1200s per task | All4 answers complete and reviewed;0/4 whole-task passes. Independent checks11/105,4/34,9/11,3/8 respectively; literal source-only format1/4. Separate diagnostic, no coding/12 score or pooled check accuracy |
| DH04 | Q8 with matched Indic,file-probe and DH03 common settings | Verified. Indic3/6 strict,5/9 code,6/6 AI translation; file coverage6/6 but final context-limited/unscored. Common4/4 complete,0/4 whole-task passes; checks39/105,4/34,6/11,2/8 and literal source-only format0/4. No general precision advantage established |
| DH05 | Q4 CPU4K/f16 and16K/q8; matched16K f16 control next, then Q8 if useful/admitted | First pair changes two factors:4K/f16 confirms448MiBKV;16K/q8 confirms952MiB. Completed1K/4K/8K variants expose citation/format defects;12Kcold times out during prefill. No isolated KV-quality claim; matched16K control remains pending |
| DH06 | GPU Q4/Q8 after supported CUDA build and CPU/GPU parity check | GPU qualification unrun; record full-device/process VRAM, actual layers, commit, greeting and same screen; no claim CPU was a GPU benchmark |
| DH07 | 5B MoE Q4 thenQ8 | Fresh architecture/template admission, same screens before any larger suite |
| DH08 | Q4 one-factor CPU `--no-repack` control; preserve current profile,gates and frozen prompts | Planned, not launched. Common-screen logs show803.25MiB CPU_REPACK; compare private/resident memory, timing and output before recommending the tradeoff. No leak or quality improvement is established |

Do not run all combinations if qualification fails. Record why each remaining
card is pending. A failure to call a file tool is a measured integration result,
not a silent substitution of inline file text. Larger public/private suites need
their actual input plus output reserve within16K; record context rejection rather
than truncate the frozen questions. The 12 short coding cases remain applicable.

DH01 uses [file-probe-v1](../../../benchmarks/fixtures/file-probe-v1/README.md):
six allowlisted source files, a saved question and raw file hashes. Supply the
entry-document path and tools; do not inline all files or expose the external
grader rubric. Preserve successful read inventory and tool failures. The mixed
Hindi/Hinglish instructions, missing-secret abstention and host-policy override
test source use independently of the eight Indic questions.

## Memory estimates to validate

Publisher2B config:28layers,8KVheads,128head dimension. Ordinary f16 K+V storage
is28*8*128*2*2=114,688bytes per token:448MiB at4096 and1792MiB at16384, before
alignment/metadata/workspace. q8_0 block overhead means roughly53.125% of f16,
not exactly half. The two4K file-probe loader logs now confirm448MiB CPU f16 KV
(224MiB K plus224MiB V) allocated before prompts. The separate16K/q8 ladder
now confirms952MiB (476MiB each K/V) allocated at load.16K/f16 remains an
estimate until measured; fixed allocation does not prove resident memory or
retention as occupied tokens increase.
Mapped weights still consume resident RAM when touched; they are not all private
commit. Monitor system commit separately. CPU qualification requires at least5/6GiB
availableRAM forQ4/Q8 and3GiBavailablecommit at4K. At16K f16, Q4 requires7GiB
available RAM and Q8 requires8GiB; both require4.5GiB available commit. The separate
16K q8 profiles now require6.25/7.25GiB available RAM for Q4/Q8 and3.75GiB
available commit, derived from952MiB versus1792MiB KV with upward rounding.
Q4 has now completed the16K/q8 load and12 variants through8K input; Q8 at16K
and the matched f16/q8 precision comparison remain unrun. Observed allocation
does not make the admission gates a guarantee for another desktop state. The
earlier3.5GiB commit estimate is not a tested guarantee or permission to lower
floors. Stop floors remain2.5GiBRAM/1GiBcommit/400MiBVRAM.
No app closures or pagefile/hardware changes are authorized by these cards.

Reserved context is not remembered history: llama-server receives the messages
and files supplied by its client. Measure allocated KV separately from occupied
tokens and actual file rereads. This model does not have a verified high/xhigh
thinking control. Do not add a meaningless effort parameter to the comparison.

## DH07: next 5B MoE screen, prepared before download

This is a new architecture qualification, not an extrapolated2B result. The
[publisher5B config](https://huggingface.co/zenteiq-ai/Dhir-5B-A1.7B/blob/b2e70cd2c335dd9758983992fcc734574dba866e/config.json)
pins28layers,20query/5KV heads,128head dimension, hidden width2560,12experts
and top2 routing. The [pinned fork graph](https://github.com/zenteiq-research/llama.cpp/blob/4e70a3aa6f6f3511aff4985b4e45c1f88929651c/src/models/dhirmoe.cpp)
implements normalized softmax routing, no shared expert and an untied output
matrix. Its [converter](https://github.com/zenteiq-research/llama.cpp/blob/4e70a3aa6f6f3511aff4985b4e45c1f88929651c/conversion/dhir.py)
stacks the released per-expert projections. Those source checks do not prove
the GGUF tensors or output are correct; inspect the downloaded header and
native template before a fresh load.

| CPU4K/f16 preparation | Q4_K_M | Q8_0 |
| --- | --- | --- |
| Catalog identity | `dhir-5b-q4` | `dhir-5b-q8` |
| Download bytes | 3,361,673,024 | 5,422,206,560 |
| Weight GiB | 3.130802 | 5.049823 |
| Estimated f16KV at4096 | 280MiB | 280MiB |
| RAM admission | 7.5GiB available | 9.5GiB available |
| System commit admission | 3.5GiB available | 3.5GiB available |
| Profile | [Q4 CPU4K](../../../profiles/dhir-5b-q4-cpu-4096-telemetry.json) | [Q8 CPU4K](../../../profiles/dhir-5b-q8-cpu-4096-telemetry.json) |
| Profile SHA256 | `3917734bcdb5f890aa5ea6862a667ced5fc136456d2d77ea52f2f6ff21236a16` | `c4bce8a78fd7698785eaff10820a652ef02c310272e707d07fd24024bca3411d` |

Both GGUFs use publisher revision
`b5381fa9c861244b0295dbbfe6b444a430626ede`. Expected weight hashes remain in
the [catalog](../../../catalog/models.json) and [Dhir record](dhir.md).
Neither5B file was downloaded or tested when these cards were prepared.
The runtime remains the independently built CPU publisher fork; a separate
GPU runtime/profile requires its own qualification and allocation evidence.

The KV calculation is28*5*128*2(K+V)*2bytes =71,680bytes/token:
280MiB at4K,1120MiB at16K. It differs from2B because5B has fewerKV heads.
For a later q8_0 control, block-scale overhead gives an estimated148.75MiB
at4K or595MiB at16K; no such allocation has been measured for5B. The CPU4K
RAM gate budgets the entire touched mapped weight footprint,280MiBKV,
1.5GiB runtime/graph/workspace allowance and2.5GiB remaining RAM, rounded
up to7.5/9.5GiB. The commit gate separately budgets280MiBKV,1.5GiB runtime
allowance, the1GiB stop reserve and rounding headroom to3.5GiB. These are
conservative planning allowances, not measured maxima or a fit promise.
MoE workspaces and Windows desktop demand can still exceed them.

The common controls remain CPU-only, four threads, batch128/microbatch128,
native nothink/Jinja, seed73/T0, top-p1/top-k0/min-p0, context4096, mmap,
no context shifting and no application closure. Model profile output2048 is
not the request cap: use64 for the cold/warm greeting and the explicit fixture
cap for subsequent cases. Keep stop floors2.5GiB RAM,1GiB commit,400MiBVRAM
and84C; CPU load still requires500MiB freeVRAM for the unchanged host guard.

Execute Q4 first: verify the full hash and `dhirmoe`/28/5/128 metadata, render
the native template, calibrate actual server tokens including its BOS policy,
then collect the greeting, unchanged eight-case Indic suite, six-file tool
probe and frozen short coding screen in separate receipts. Review all answers
before isolated grading. Record syntax, actual reads, field citations and
zero/false handling separately. An output/context limit remains incomplete;
do not extend4K silently or award correctness for source delivery alone.
Run the matchedQ8 control only after its own9.5GiB admission, using the same
questions and effective settings. Neither5B size nor active-parameter count
establishes an accuracy gain over2B.

The context collector now has explicit prepared2B/5B header contracts; this
does not qualify5B inference. Its offline context exporter still restricts
grading to2B. Extend the exporter only after a reviewed5B graph/template
qualification; do not bypass its allowlist. Native16K remains the ceiling. Full private
instruction workloads that do not fit require an explicit capacity outcome,
not truncation. GPU placement,16K, quantizedKV and any later retrieval scheme
are separately planned controls, and not a claim of128K context.
