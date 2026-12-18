# Bonsai 2.5 27B · RTX 3080 experiment card

**18 December · [Editor slot comparison](../../../reports/2026-12-18-editor-slot-budget.md).**
The zero-tensor container failed the tied-output check. A separate
copy omitting the weight-specific Hadamard fields kept all tokenizer
and template hashes unchanged and counted 73,837 peak input tokens.
This isolated check has no slot or model credit. Preserve the earlier
hardware stop.

**18 December. [Repeated merge work](../../../reports/2026-12-18-merge-copy-work.md).** PTQ1_0, Q2_0 and PQ2_0 returned identical code on four supplied sources. It passed 12/12 additional cases. At depth 96 it made 14,262 Python calls by recopying nested defaults. Count these as one implementation. Measured from existing replies in an isolated guest.

**18 December · [Cache clock checks](../../../reports/2026-12-18-ttl-translated-clock.md).** The GPU30 answer and all four extended CPU replies passed 12/12 traces and 5/5 clock checks. CPU plain and one-proposal MTP at 2.75 and 3.5 GiB produced one identical implementation. Only the separate GPU30 reply rejected Boolean capacity. Both implementations retained a value with a NaN lifetime. The CPU runs still exceed 20 minutes. The original 34/34 score stays separate. This was a replay of returned code.

**17 December. PQ2_0 passes at batch 64.** The matched draft-free CPU run
changed batch and microbatch only. It returned byte-identical Python to
the completed PTQ1_0 and Q2_0 runs and passed 6/6 in 1,149.83 seconds.
It started visible code 39.27 seconds sooner than the batch-16 attempt.
Batch 128, a qualified drafting replay and the changed-rule editor save
remain queued. [Matched behavior, timing and memory](../../../reports/2026-12-17-bonsai-pq2-batch64-four-source.md)

**17 December. PQ2_0 reaches the four-file deadline.** Its first visible
code arrived at 436.17 seconds. The 952-character prefix matched the
earlier 965-character Python from stock Q2_0 and PTQ1_0. The engine had
no terminal reply at 1,200 seconds and the attempt remains ungraded.
[Exact coding comparison](../../../reports/2026-12-17-bonsai-pq2-four-source.md)

**17 December. All three packs return an exact greeting on Prism.** On
the same guarded 4K CPU setup, PQ2_0 took 16.20 seconds, PTQ1_0 took 19.02
and Q2_0 took 38.02. Each run loaded the expected Hadamard weights and
closed cleanly. The frozen four-source PQ2_0 grade is pending.
[Matched three-packing result](../../../reports/2026-12-17-bonsai-prism-three-packing.md)

**17 December. Stock Q2_0 qualifies on both CPU binaries.** The same
15-token request returned `READY` in 9.67 seconds with the b13016 build
and 38.02 with the verified Prism CPU build. Both loaded 402 Hadamard
weights. The PQ2_0 acquisition has started for a single-engine comparison
with PTQ1_0 and Q2_0. [Same-file CPU runtime control](../../../reports/2026-12-17-bonsai-q2-llama-vs-prism-cpu.json)

**17 December. Recurrent checkpoints make an exact repeat reusable.**
At 8K on stock Q2_0, attention KV reserved 512 MiB. Two checkpoints
raised maximum process private memory by about 299 MiB and let the
server reuse 153 of 157 prompt tokens. The repeat took 21.13 seconds
versus 67.20 seconds with checkpoints disabled.
[Matched cache and recurrent-state measurements](../../../reports/2026-12-17-bonsai-stockq2-context-reuse.md)

**17 December. Stock Q2_0 matches the previous four-file answer.** The
native 2.5 GiB CPU profile emitted the identical raw Python and passed
6/6 checks. It started writing at 209.27 seconds and completed in
944.42 seconds. The different PTQ1_0 CPU profile with one draft proposal
started at 368.91 seconds and completed in 789.98. Both prompt renders
contained the same 501 tokens. [Exact packing comparison](../../../reports/2026-12-17-bonsai-stockq2-four-source.md)

**17 December. Upstream stock Q2_0 returns the exact greeting.** The
verified 7.15 GiB file served `READY` in 9.67 seconds on CPU in a 4K
slot with 256 MiB F16 KV and a 2.5 GiB resident cap. The owned scope
closed with unchanged Windows event history. The four-file replay uses
the same coding request as the PTQ1_0 comparator and leaves drafting off.
[Stock greeting and measured footprint](../../../reports/2026-12-17-bonsai-stockq2-greeting.md)

**17 December. The matched xhigh cap32 arm passes 6/6.** The identical
537-token xhigh prompt returned raw Python at 811.36 seconds. The first
code arrived at 465.61 seconds and the runtime forced the end of reasoning
at the requested cap. The 256-token xhigh run timed out. Xhigh/32 finished
95.91 seconds ahead of medium/32 and 21.38 seconds behind thinking off.
[Four-arm comparison and exact grade](../../../reports/2026-12-17-bonsai-four-file-xhigh-cap32.md)

**17 December. The shorter medium reasoning arm passes.** Changing only
the cap from 256 to 32 retains the exact native 499-token render. The
32-token run produced code at 426.67 seconds and the final at 907.27.
It passed 6/6 in isolation. Thinking off finished 117.28 seconds sooner
with the same score. The live recovery and alternate packings remain open.
[Matched reasoning-cap experiment](../../../reports/2026-12-17-bonsai-four-file-medium-cap32.md)

**17 December. The live editor opened and deferred before the model.**
Available commit fell below the reviewed 9.5 GiB workbench requirement.
The isolated window closed and all 12 owned processes were verified
gone. Available commit rose from 8.85–8.86 GiB to 10.44–10.51 GiB.
The prepared fixture stayed pristine and the trial sent zero requests.
[Workbench capacity measurement](../../../reports/2026-12-17-bonsai-lantern-workbench-capacity.json)

**17 December. Close the matched reasoning pair.** `Medium` began code
at 794.53 seconds versus 925.78 seconds for `xhigh`. Both spent the full
256-token reasoning budget and timed out. Thinking off completed with
6/6 checks. Three dedicated Continue workspaces are ready for the
unchanged-rule, fallback-read and omitted-policy controls.
[Pair results](../../../reports/2026-12-17-bonsai-four-file-xhigh.md) ·
[Prepared workspaces](../../../reports/2026-12-17-bonsai-lantern-editor-preflight.json)

**17 December. Compare xhigh with the completed non-thinking run.**
With a native 256-token reasoning budget, `xhigh` emitted its first code
at 925.78 seconds and timed out at 1,200 seconds. The same four source
messages gave a 6/6 complete answer in 789.98 seconds with thinking off.
The native engine and 3.5 GiB CPU profile were held fixed. The `medium`
control keeps the same budgets as `xhigh`.
[Matched request and runtime evidence](../../../reports/2026-12-17-bonsai-four-file-xhigh.md)

**17 December. Deliver the four-attachment implementation.** The CPU
profile returned valid raw Python and passed 6/6 checks after 789.98 s.
The terminal stream preserved all four frozen sources and used 214
generated tokens. The 3.5 GiB profile with one MTP proposal accepted
104 of 109 draft tokens. Live file discovery, read recovery and saved
changes remain separate. [Verified native answer and grade](../../../reports/2026-12-17-bonsai-four-attachment-implementation.md)

**17 December. Queue the same four-attachment implementation.**
The installed PTQ1_0 CPU profile uses the verified 3.5 GiB working-set
ceiling and one MTP proposal. It receives the same four file contents
and 2,048-token reply limit as the two stock LFM3 Q6 controls. The
Bonsai template uses thinking off and renders its own tokens. Both
profiles get a 1,200 s request deadline. A fresh Qwen4 editor opportunity
takes priority if its reviewed memory admission clears.
[Previous matched task and handoff](../../../reports/2026-12-17-lfm3-q6-implementation-output2048.md)

**17 December 06:02 IST. Close the four-condition comparison.**
All four arms returned identical code with individual 34/34 frozen
grades. The 3.5 GiB one-proposal arm accepted the same 383/404 draft
tokens as the 2.75 GiB MTP run and finished in 26m 34.02s, eight
seconds later. Keep 2.75 GiB and one proposal as the reference for
this workload. The complete editor, context and tool tests stay open.
[Four complete results](../../../reports/2026-12-17-bonsai-ws35-one-proposal.md)

**17 December 05:44 IST. Compare both settings on the same 224-token
decode span.** All four runs produced identical visible text through
token 256. The larger plain working set saved 114.70 seconds from
tokens 32 to 256. The two one-proposal runs took within three seconds
of each other over that span.

| CPU working set | Plain | One MTP proposal |
|---|---:|---:|
| 2.75 GiB | 641.33 s | 405.75 s |
| 3.5 GiB | 526.63 s | 408.41 s |

Both MTP runs accepted 109 of 114 proposals in that window. The
3.5 GiB MTP run had about 2% fewer estimated faults per token. The
full reply and separate fourth grade are still pending.
[Matched MTP counters](../../../reports/2026-12-17-bonsai-mtp-residency-prefix.json) ·
[Matched plain counters](../../../reports/2026-12-17-bonsai-matched-decode-residency-telemetry.json)

**17 December. Both variables on the same cache task.** The registered
3.5 GiB one-proposal arm uses the original draft head, rendered request,
F16 K/V, token allowance and deadline. Its launch will recheck the full
draft digest. The runtime will require 6.2 GiB RAM at review, 6.0 GiB at
native admission and 9.5 GiB commit at entry.

| CPU working-set ceiling | Plain | One MTP proposal |
|---|---|---|
| 2.75 GiB | Completed and graded 34/34 | Completed and graded 34/34 with identical output |
| 3.5 GiB | Completed and graded 34/34 in 33m 00.48s | Completed and graded 34/34 in 26m 34.02s |

At 512 matching tokens the higher-residency plain arm reached the
boundary in 1,324.14 s versus 1,570.78 s. The CPU attention arena stays
at 256 MiB. The 3.5 GiB draft arm measures whether the benefit also
holds with MTP and its extra weight file. Its registered plan SHA-256
is `f2142e2d0c24563edd42c9f89d8c83af65c266d8ee243f2d642567303924afbc`.
[Completed higher-residency result](../../../reports/2026-12-17-bonsai-residency-launch-and-editor-handoff.md#final-result) ·
[Closed 2.75 GiB pair](../../../reports/2026-12-17-bonsai-plain-extended-frozen-ttl-lru.md)

**17 December 05:37 IST. Start the fourth cell after Bolt audio.**
The native server reports `draft-mtp` with the pinned single-proposal
head. Attention K/V reserves 256 MiB for the target and 6 MiB for the
draft. The process held 3.50 GiB resident with about 0.86 GiB private
memory at the sampled decode point. The watcher checks the full
original answer and runs the isolated test only if it matches the
previously reviewed source. Qwen4 waits behind the verified result.

**17 December. Close the full plain and one-proposal comparison.**
Both extended replies completed at 788 tokens and matched byte for
byte. The independently repeated frozen grade was 34/34. Plain took
39m 15s, and one proposal took 26m 26s. Both fenced replies failed
raw formatting. The identical implementation accepts NaN TTL and
Boolean capacity in the supplemental source tests.
[Completed pair and isolated grade](../../../reports/2026-12-17-bonsai-plain-extended-frozen-ttl-lru.md)

**17 December. Measure memory behavior during the extended plain run.**
The owned process stayed at 2.75 GiB resident with a median 453,962
page faults/s. Eight of ten system samples showed zero disk-backed
page reads. A 3.5 GiB resident follow-up keeps the same prompt and
runtime settings as the completed pair above.
[Measured counters and residency control](../../../reports/2026-12-17-bonsai-plain-residency-and-page-faults.md)

**17 December. Verify the extended decoding prefix.** At 128 tokens,
one proposal was 127.77 seconds ahead of the live plain run with
byte-identical visible text at that boundary. The full plain answer and
isolated grade remain open.
[Measured prefix and run status](../../../reports/2026-12-17-bonsai-extended-plain-prefix-and-strata-build.md)

**17 December. Compare the plain and one-proposal coding streams.**
Plain reached 383 visible tokens before the 1,200-second deadline.
The text matched the one-proposal prefix exactly. The same token
boundary took 924.44 s with one proposal versus 1,199.02 s plain.
The CPU coding grade remains open, with the 1,536-token case staged.
[Matched coding comparison](../../../reports/2026-12-17-bonsai-plain-frozen-ttl-lru.md)

**17 December. Run the one-proposal frozen TTL/LRU prompt on CPU.**
The 4K F16 run delivered first text in 138.86 seconds. It accepted
250/261 draft proposals and used all 512 output tokens in 1,179.13
seconds. It ended within `put` before writing `get`. The raw-only
format check failed when the model opened a Markdown fence. Behavior
remains unscored. Keep the matched plain and three-proposal cases open.
[Full native result](../../../reports/2026-12-17-bonsai-one-proposal-frozen-ttl-lru.md)

**16 December. Close the plain telemetry admission window.** Available
commit peaked at 8.692 GiB during 155 samples. The 9.5 GiB gate
deferred the launch. The weighted Qwen4 and LFM3 profiles retained
their order in a fresh window after verified observer closure.
[Admission and handoff](../../../reports/2026-12-16-bonsai-plain-admission-and-weighted-handoff.json)

**16 December. Verify one-proposal startup under the commit guard.** The
server logged the exact head and proposal limit. Available commit fell
from 8.324 to 7.636 GiB before generation. The monitored Job closed
empty. Next compare plain and one-proposal streaming after 9.5 GiB
available commit is sustained, then complete the other proposal depths.
[Memory and launch evidence](../../../reports/2026-12-16-bonsai-one-proposal-startup.md)

**16 December. Capture MTP counts before the request deadline.** The
pinned Prism build supports `timings_per_token` for chat streaming.
Replaying 1,271 legacy events verified that all four saved coding
streams lack timing snapshots. The new body adds only the timing
flag. Compare cumulative counts at a shared generation position and
keep interrupted observations out of final coding scores.
[Exact replay and telemetry settings](../../../reports/2026-12-16-bonsai-stream-draft-telemetry.md)

**15 December. Close the short sequence diagnostics.** Three Jobs
stopped at the commit floor during startup. The remaining arm deferred
after review. No prompt was sent, so draft acceptance remains open on
the short sequence as well as the longer event comparison.
[Short counter control receipts](../../../reports/2026-12-15-bonsai-short-draft-counter-closeout.md)

**15 December. Close the 64-token draft-counter series.** The resident
and commit guards stopped the CPU controls before stream output. Three
of four dispatched the original event prompt. A short sequence probe
keeps the four draft layouts and has its own means of reporting draft
acceptance independent of code quality.
[Matched capacity stops](../../../reports/2026-12-15-bonsai-draft-counter-cap64-capacity-stops.md) · [Adopted rows](../../../reports/2026-12-15-bonsai-event-canonical-adoption.json)

**15 December. Attempt the direct-source wording variant.** The CPU model
received the 378-token request and hit the host commit floor during
prefill. The changed wording remains unscored. The 64-token series
uses the original prompt and records terminal draft counters separately.
[Verified request and stop](../../../reports/2026-12-15-bonsai-direct-source-commit-stop.md)

**15 December. Finish the four Bonsai MTP coding attempts.** All four
compact-scheduler profiles sent the same event prompt. Three reached the
20-minute deadline. The three-proposal profile reached the commit floor.
The saved streams showed plans in comments and no completed code.
Prepare direct-source wording and a separate terminal-counter diagnostic.
[Startup, visible output, limits and memory](../../../reports/2026-12-15-bonsai-mtp-weighted-commit-stops.md)

**15 December. Weighted Bonsai CPU greeting.** The initial mmap load
hit the RAM guard. The isolated no-prefetch loader reached readiness.
With slot snapshots off, the weighted CPU profile returned exact
`READY` at 0.41 decode tok/s. Drafting and file-grounded CPU cases remain open.
[Weighted comparison](../../../reports/2026-12-15-bonsai-prism-weighted-loader-controls.md)

**15 December · initialize both Bonsai dry contexts with the patch.**
The 4K target and 1K external draft built on the CPU with zero allocated
weight and KV storage. The successful stock Job peaked at 825.63 MiB
commit. The patched Job peaked at 172.77 MiB. Pinned and qualified the
CPU-only server launcher for the next weighted comparison.
[Paired dry model evidence](../../../reports/2026-12-15-bonsai-prism-patched-paired-dry.md)

**15 December · build the patched scheduler and measure both arenas.**
Both DLLs passed the ABI comparison and all 24 graphs passed. The linked
candidate allocated 1,230,496 bytes and 281,040 bytes at the archived graph
capacities. The dry model pair is queued behind stock and Qwen3.
[Matched build and actual arena measurements](../../../reports/2026-12-15-bonsai-prism-compact-scheduler-built.md)

**15 December · exercise the stock scheduler.** Both flag settings passed
all eight F32 arithmetic and graph-reset schedules on the stock DLL. MSVC
accepted both scheduler sources in syntax-only mode. The linked candidate
and paired dry model comparison remain open.
[Arithmetic and syntax evidence](../../../reports/2026-12-15-bonsai-prism-stock-arithmetic.md)

**15 December · verify the Windows DLL contract.** All 352 distinct
required names resolve against the pinned Prism stock library. The Qwen4
experimental library listing lacks seven Prism functions. Use the matched
Prism build for the scheduler and weighted trials.
[Stock ABI and mismatch control](../../../reports/2026-12-15-bonsai-prism-stock-abi.md)

**15 December · prepare the opt-in Prism CPU scheduler.** Verified the
exact 1,600-file GGML tree and reconstructed the patch. The source
predicts 622 MiB less scheduler allocation across the dry target and
external draft. Native build and matched comparison are pending.
[Source proof and run order](../../../reports/2026-12-15-bonsai-prism-compact-scheduler-preflight.md)

**15 December · tie both dry allocator failures to the Prism scheduler.**
The stock source formula reproduces the 550,227,616-byte target request
and the 103,500,240-byte draft request. A compact single-CPU scheduler
is a separate Prism experiment. A bounded observer is waiting for the
stock pair's 2.50 GiB dry admission window.
[Exact allocation reconstruction](../../../reports/2026-12-15-bonsai-prism-scheduler-source-match.json)

**15 December · exercise the exact Prism loader before generation.**
Both model objects and the standalone 1,024-token external MTP context
passed with weight allocation disabled. The dry target graph stopped
alone as well as in the paired probe. Start the next reviewed weighted
window with the plain base so the ordinary target load has its own verdict.
[Native loader and reservations](../../../reports/2026-12-15-bonsai-prism-noalloc-loader.md)

**15 December · install the compact external draft without moving the base.**
The 769 MiB file preserves the exact 15 MTP tensors and the three shared
root tensors. The installed Prism library verified their full GGUF
directory without allocating model tensors. The next step is a paired
native load and same-base baseline, zero-attempt, one-token and three-token
comparison. [Artifact and exact conditions](../../../reports/2026-12-15-bonsai-external-mtp-artifact.md)

**14 December · verify the complete draft and the PTQ1_0 upgrade.** All
15 complete draft tensor spans match across the three MTP files. The
installed plain PTQ1_0 backbone and publisher ranges reproduced the
entire PTQ1_0-MTP GGUF checksum through a streaming check. Use `none`
for the plain baseline and distinguish a loaded head with generation
drafts blocked from the one-token and three-token arms.
[Complete payload proof and exact trial settings](../../../reports/2026-12-14-bonsai-complete-mtp-draft-and-controls.md)

**14 December · compare actual weight bytes across the six packings.**
The three plain files match on all 6,144 decoded ternary weights and 2,048
F32 values sampled per comparison. Each MTP package preserves four sampled
backbone ranges. All 15 draft tensors have a byte-identical sample across
the three MTP packages. The Hadamard metadata matches across all six.
Use one Q2_0 file for stock versus Prism, then one PTQ1_0-MTP file for the
depth comparison. [Range evidence and RTX 3080 matrix](../../../reports/2026-12-14-bonsai-three-packing-byte-witness.md)

**14 December ? replay the TTL cache at three capacities.**
The GPU30 PTQ1_0 reply passed all nine larger-cache checks. Its 16 inserts
used 8,320 traced lines at capacity 512, tied for the lowest among the
archived replies. The separate NaN behavior remains a failure.
[Per-deployment capacity and behavior results](../../../reports/2026-12-14-ttl-live-capacity-growth-aot.md)

**13 December ? distinguish a correct citation from a wrong literal.**
Bonsai's known-path file probe supplied all six files. Its only wrong
fact was the cache directory, despite citing the correct host document.
Keep that exact mixed-script path in the next precision and editor tests.
[Per-field results](../../../reports/2026-12-13-six-file-archived-fact-and-citation-errors.md)

**13 December ? check the first request with all six exact files.**
The captured Bonsai template retained all six returns in the final-only
render. Removing the catalog saved **1,137 bytes** and reduced the prefix
shared with the preceding request from **2,976 to 228 bytes**. Calibrate
the exact Prism runtime before treating that as a measured prefill cost.
[Offline controls and runtime alignment](../../../reports/2026-12-13-archived-six-source-tool-choice-render.md)

**13 December · archived file-route check.** The first response requested
all six listed paths before any source body arrived. All six exact returns
later reached finished requests, and the original final grade stands.
The separate root-only test remains open.
[Wire evidence](../../../reports/2026-12-13-file-probe-archived-route-order.json)

**13 December · verify the source of the completion-time difference.** The
archived known-path comparison reconstructs all eight turns across Bonsai and
Qwen4. Bonsai requested all six named files in its first response, before it
received the root instructions. It spent **83.49 s prefilling and 681.76 s
decoding**. Qwen4 spent **356.03 s and 475.35 s**, respectively. The same
properly delivered host file supplied `U+0906`; Bonsai returned `U+0905` at
that position and cited the correct supporting file. The original fact and
citation remain failed. The staged variant removes just the six-path list
from the opening request. Use fresh tool results for later turns.
[Wire evidence and hashes](../../../reports/2026-12-13-bonsai-qwen4-known-path-file-route-comparison.json)

**12 December · publisher-supported effort comparison.** The embedded
template rendered the low value, but Prism says its behavior is close to
xhigh. Compare medium and xhigh as the supported pair on exact tool and
code inputs. Keep low as a separately labeled native fallback diagnostic
and enable_thinking=false as a separate mode. Preserve the same output
budget and report visible finals, reasoning length and executable behavior.
[PrismML generation parameters](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF#-generation-parameters)

**12 December.** Prism's released RTX 4090 MTP preset almost doubled decode, while its released build reduced 2K prefill from **3,137 to 2,468 tok/s**. Our RTX 3080 has no matching publisher result. Pin the same PTQ1_0 MTP file for off/on and compare both a long prompt with a short final and a coding request with a longer final. The portable Q2_0 file remains the stock-versus-Prism control. Neither transfer fits the current disk reserve. [Prism's pinned CUDA preset](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF/blob/28a7093cc25bc151cc2b284c5570f12ce343fdcf/presets/llama.cpp/mtp-cuda.json) [Pinned artifacts](../../../reports/2026-12-12-inkling-strata-and-bonsai-mtp-publisher-preflight.json)

**10 December · sparse-attention derivative.** A community QSA build adds about **200 MiB** of distilled indexer tensors while retaining the ternary base. Its 128K structured-recall suite scored **201/240** with QSA versus **225/240** with dense attention, despite identical **19/20** Python and **12/12** tool results in a smaller 8K screen. The author's matched A10G 128K q8 test went from **30.08 to 48.43 tok/s**, while peak VRAM differed by only **78 MiB**. For this project the recall loss matters more than decode speed. Keep dense first, then test the same QSA artifact and runtime with `LLAMA_QSA_DENSE=1` versus QSA, initially with drafting off. Compare changed instructions, one-character path decoys, missing values, actual occupied context and exact source citations before any promotion. [Author's matched results](https://huggingface.co/sahenjp/Ternary-Bonsai-2.5-27B-QSA-GGUF#benchmarks)

The smallest QSA variant's exact text file is **6.20 GB** and needs **18.28 GiB** free with the current reserve. The author requires a patched Prism engine even for the standard `Q2_0` packing. The published patch failed against the installed stock b13016 source and passed dry application against two pinned Prism revisions, including the source revision of the staged b12303 runtime. This checks source compatibility only. The first native trial requires a separate build, CPU qualification and an actual sparse-path witness. A strong result on 12–24 GiB cards leaves 10 GiB placement unverified. [Artifact and patch pins](../../../reports/2026-12-10-bonsai25-qsa-portable-preflight.json) · [Source checks](../../../reports/2026-12-10-bonsai25-qsa-dry-apply.json)

**9 December · next precision comparison.** The under-6-GB article compares PTQ1_0 to a custom Apple Inkling build. Our comparison will keep the task constant across Prism's 5.994 GB PTQ1_0, stock-compatible Q2_0 and supported PQ2_0. Freeze Unicode paths, nonfinite TTL, failed-read recovery and actual saved code. Fine-tuning merits a separate arm after a trainable base, runtime support and held-out defects are established. [Report and run order](2026-12-09-research-and-resume.md) · [Article ledger](../../../articles.md#9-december-2026--eleven-articles-on-local-coding)

**11 December · pin same-weight format and runtime comparisons.** The publisher lists plain **5.994 GB PTQ1_0**, **7.253 GB PQ2_0** and **7.673 GB Q2_0** files. Each embedded MTP head adds **238,984,096 bytes**. Prism describes these as packings of the same weights. Compare the exact group-64 Q2_0 file across stock and Prism with the required architecture transforms and drafting disabled. Then compare the three plain files in a single compatible Prism build. Measure the same MTP file with drafting disabled and with depths 1 and 3. Hold sampling and output fixed and measure cache reuse, accepted draft tokens, memory, full time and executable results. Fine-tuning follows only if the same failure persists across compatible runtimes and packings and a trainable checkpoint and held-out cases are available. The pinned files do not reopen the interrupted CUDA configuration. [Six publisher pin records and comparison order](../../../reports/2026-12-11-bonsai25-packing-draft-publisher-pins.json) · [Prism formats](https://github.com/PrismML-Eng/Bonsai-demo/blob/main/MODEL-FORMATS.md)

The bounded headers confirmed **851 matching trunk tensor names and shapes** and the same embedded chat template across all six files. The plain files declare **64 blocks**. The MTP files add **one prediction layer with 15 tensors**. The three plain formats use different type IDs for the same 402 packed trunk tensors. Runtime verification still needs exact replies and the file, coding and warm-context tests. [Six bounded headers](../../../reports/2026-12-11-bonsai25-packing-draft-header-preflight.json)

## First executable coding result

The 30-layer profile completed the frozen Python TTL/LRU question in **367.188 s**, with first visible code at **237.922 s** and native decode of **2.51 tok/s**. The original answer failed the source-only instruction because it included a Markdown fence. The unchanged inner Python reached **34/34** checks in Bubblewrap, including all thirty 180-operation traces. It purges expired entries before eviction and keeps each hit's original expiry. The frozen constructor checks cover zero or negative capacity and TTL. An additional isolated test confirmed that the constructor accepted NaN as a TTL and the resulting entry remained available after advancing the injected clock to 1,000,000. [Frozen grader result](../../../reports/2026-12-07-bonsai-2p5-ptq1-gpu30-ttl_lru512.json) · [NaN diagnostic](../../../reports/2026-12-07-bonsai-2p5-gpu30-ttl-nan-diagnostic.json)

The request matched Qwen4's capped TTL/LRU wire payload except for the alias. Both reached 34/34 for this isolated task and failed raw source-only formatting. Qwen4 completed in **355.125 s** and began visible code at **144.640 s**. Bonsai generated 876 total completion tokens versus Qwen4's 1,505. Native implementations and placement differ. The remaining coding cases and normal IDE persistence each need their own result. [Qwen4 collection](../../../reports/2026-12-06-qwen4-35b-q4-experts4-ttl_lru3072-reasoning512.json) · [Qwen4 model report](qwen4-35b-q4.md#isolated-coding-results)

## Moving ten more layers onto the RTX 3080

The same three greeting prompts produced the same exact finals, render hashes and input/output counts. Moving from 30 to 40 GPU layers added **810.71 MiB** of measured CUDA weights. The newest load left a minimum of **2,476 MiB free VRAM** and **6.91 GiB available RAM**. CPU-mapped weights fell from 3,098.52 to 2,287.80 MiB. CPU attention and recurrent allocation stayed at **256.00 and 149.62 MiB**. Both Jobs stopped cleanly with the checked Windows events unchanged. [Paired native report](../../../reports/2026-12-07-bonsai-2p5-ptq1-gpu30-gpu40-qualification-pair.json)

| Effort | 30-layer final | 40-layer final | 30-layer decode | 40-layer decode |
|---|---:|---:|---:|---:|
| Thinking disabled | 6.890 s | 4.187 s | 2.66 tok/s | 3.55 tok/s |
| Medium | 18.579 s | 12.156 s | 2.27 tok/s | 3.67 tok/s |
| Default xhigh | 30.000 s | 18.312 s | 2.51 tok/s | 4.10 tok/s |

This is one observation per setting. Forty GPU layers are the current tested speed choice for this artifact.

## Retention and freshness in the 4K slot

The 40-layer CPU f16 profile answered all seven facts and all six source mappings correctly on the cold, repeat and middle-edit inputs. The original finals were strict JSON. It returned the new middle value after the edit and exactly `UNKNOWN` with the source bundle omitted. The three populated requests each occupied **997 tokens**. The omission control occupied 97. [Native replay, fixture proof and grade](../../../reports/2026-12-07-bonsai-2p5-ptq1-gpu40-context1k-cpuf16.json)

| Case | Cached tokens | Native prefill | First visible | Whole request |
|---|---:|---:|---:|---:|
| Cold | 0 | 26.911 s | 153.016 s | 195.219 s |
| Exact repeat | 993 | 0.681 s | 126.422 s | 175.688 s |
| Middle edit | 42 | 25.060 s | 165.984 s | 213.546 s |
| Source omitted | 0 | 9.817 s | 38.406 s | 38.625 s |

The native process reported **256.00 MiB** of CPU attention KV and **149.62 MiB** of CPU recurrent state for the configured slot. Peak process private commit reached 7.08 GiB, with a 4.50 GiB working-set ceiling. The capture left at least 8.52 GiB available RAM and 1,831 MiB free VRAM. No cache-page resident-byte counter was collected. The first matched CPU q8_0 trial stopped before creating a native process at **5,921 MiB free VRAM** against its **6,144 MiB** floor. Repeat this exact arm when admission qualifies. [q8_0 admission receipt](../../../reports/2026-12-07-bonsai-2p5-gpu40-cpuq8-admission-refused.json)

A separate 30-layer, one-slot CPU q8_0 trial allocated **136 MiB** of attention KV and **149.62 MiB** of recurrent state. Its cold and repeat turns delivered in **273.906 s** and **250.219 s**. Windows restarted during the middle edit. The final lab sample showed **9.24 GiB available RAM**, **20.13 GiB available commit**, **3,081 MiB free VRAM** and **48.62°C** GPU temperature. Windows logged **0x124** and WHEA Event 46 for a Memory machine check. Dump creation failed. The specific hardware cause remains unresolved, and the full q8 replay has no grade. [Interrupted q8 condition and Windows evidence](../../../reports/2026-12-07-bonsai-ptq1-gpu30-cpuq8-whea124-stop.json) · [Microsoft 0x124 reference](https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/bug-check-0x124---whea-uncorrectable-error)

## Linked instructions and exact file values

The 30-layer PTQ1_0 profile completed the frozen three-turn tool workflow in **765.468 s**, with its first visible answer text at **566.297 s**. The server confirmed the 512-token reasoning ceiling on all three turns. The model read `AGENTS.md` first, opened all six exact sources and made a seventh call to reread the local overrides. The answer was strict JSON, reported its reads accurately and returned null for the absent API key. [Verified tool and final-answer evidence](../../../reports/2026-12-07-bonsai-2p5-ptq1-gpu30-linked-files.json)

| Model and condition | Typed facts | Grounded citations | Total |
|---|---:|---:|---:|
| Bonsai 2.5 PTQ1_0, GPU30, CPU f16, default xhigh with ceiling 512 | 8/9 | 7/8 | 765.468 s |
| Qwen4-35B Q4_K_M, GPU30 with four GPU expert layers, CPU f16, default high with ceiling 512 | 9/9 | 8/8 | 832.016 s |

The initial sent request and tool descriptions match across the runs except for the model alias. The models used different runtimes, effort templates and native placement. Bonsai selected the correct file for `cache_dir` and copied `cache/आज-v2` as `cache/अज-v2`. The first Devanagari letter changed from U+0906 to U+0905, which failed the rubric's exact value and grounded citation checks. Bonsai copied the separate Hindi status correctly. [Frozen rubric](../../../benchmarks/checks/file-probe-v1.json) · [Qwen4 comparison evidence](../../../reports/2026-12-06-qwen4-35b-q4-experts4-file1200-reasoning512.json)

The native slot received 668, 1,811 and 2,569 prompt tokens. It reused 0, 863 and 2,355 tokens respectively. Available system RAM reached a minimum of 7.15 GiB, and free device memory reached 2,056 MiB. Peak process private allocation was 5.52 GiB. These are short conversations within a 4K slot. The first executable coding test and the actual-input cache ladder are separate conditions.

**7 December first qualification.** The fully verified PTQ1_0 artifact served all three short requests in the isolated Prism CUDA runtime. The GPU30/CPU f16 4K load used **2,607.05 MiB CUDA weights**, **3,098.52 MiB mapped CPU weights**, **256 MiB CPU attention KV** and **149.62 MiB CPU recurrent state**. The process peaked at **5.13 GiB private commit** and a **4.50 GiB working set**. It left at least **3,305 MiB free VRAM** and **6.32 GiB available RAM**. [Exact configuration and full measurements](../../../reports/2026-12-07-bonsai-2p5-ptq1-gpu30-qualification.json)

| Greeting condition | Native input / output tokens | First visible text | Final wall time | Native decode |
|---|---:|---:|---:|---:|
| Thinking disabled | 19 / 2 | 6.515 s | 6.890 s | 2.66 tok/s |
| Medium | 17 / 35 | 18.282 s | 18.579 s | 2.27 tok/s |
| Default xhigh | 59 / 41 | 29.625 s | 30.000 s | 2.51 tok/s |

Every request returned `READY`, with prefix reuse disabled. The longer xhigh render added a system instruction and 42 more input tokens than the medium render. The first setup attempt supplied a 720 s lifetime to the short Job helper. It refused before creating a process. The corrected 600 s qualification shut down cleanly. Coding accuracy, long history and ordinary IDE behavior have their own trials. [Publisher lineage and capability claims](https://prismml.com/news/bonsai-2-5-27b)

**7 December acquisition and fit update.** Retiring one verified duplicate increased E free space to 19.52 GiB. The complete PTQ1_0 file was verified after an E-local range transfer. The trailing 30, 40 and 48 blocks span **2,423.71, 3,234.42 and 3,881.30 MiB**. All 64 plus output span **5,440.33 MiB** before runtime overhead. The 30-layer condition used 2,607.05 MiB for CUDA weights, above its header span. Try 40 layers with at least 6,144 MiB free VRAM, 48 with at least 6,656 MiB, and full offload with at least 8,192 MiB. Use a fresh short qualification for each and measure actual allocation. Compare f16 and q8 at the same CPU placement and 4K slot. Test offload separately, then compare the same 1K question in an 8K slot and increase occupied input within that slot. [Duplicate retirement](../../../reports/2026-12-07-qwen35-9b-q4-duplicate-retirement.json)

**6 December runtime staged.** The [verified Prism build](../../../reports/2026-12-06-bonsai-2p5-prism-runtime-staging.json) reports build 12303 and detects the RTX 3080 as CUDA0. All 75 files matched their installed inventory and three CUDA DLLs share the same physical files as the Qwen4 runtime. After this staging, the remaining Qwen4 shard leaves about 15.09 GiB on E at the measured snapshot. The Bonsai weight download still needs about 18.08 GiB free under the lab's reserve. Recheck after the Qwen4 run and rotate an exact documented artifact when needed.

**6 December header check.** The [two exact GGUF prefixes](../../../reports/2026-12-06-bonsai-2p5-ptq1-q2-header-plan.json) contain the same 851 tensor entries, native 262,144-token length and template. PTQ1_0 uses type 143 on 402 tensors. Q2_0 uses type 42 for those tensors. The latter requires about 1.56 GiB more weight storage. The observed template renders default `xhigh`, `medium` and `low`. It rejects `high` and `off` as effort values. The separate switch `enable_thinking=false` renders an empty thinking block.

The [cache projection](../../../reports/2026-12-06-bonsai-2p5-ptq1-q2-header-plan.json) has 16 attention layers and 48 recurrent layers. With one 4K slot and no MTP, projected attention KV is 256 MiB in f16 or 136 MiB in q8, plus about 149.63 MiB of fixed f32 state. Keep the full 4K f16 baseline and actual GPU memory check first. Try the q8 and CPU-KV alternatives at the same context before raising it. At 32K, the projection is 2,048 MiB f16 or 1,088 MiB q8 for attention plus the same recurrent state. Workspace and runtime buffers still need to be measured.

**Status on 5 December 2026: researched and queued.** This is PrismML's agent-post-trained release derived from Qwen3.8-27B. The October Bonsai 2 runs belong to a different checkpoint. A 10 GB card could hold most or all of the new model and devote system RAM to context. A file fitting the card establishes neither the runtime allocation nor the reliability of multi-turn work. [PrismML model card](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF/tree/28a7093cc25bc151cc2b284c5570f12ce343fdcf) · [October 3080 evidence](../2026-10-20-bonsai2/2026-10-20-ternary-bonsai2-27b-pq2-ptq1-v0.10.0.md)

## What the article contributes

Caspar's 26 November article makes a testable claim: training for handling tool feedback and recovering from mistaken actions improves a ternary coding agent at nearly unchanged storage cost. PrismML reports a three-benchmark coding average of 54.2 versus 60.5 for the FP16 parent and 37.9 for Bonsai 2. The widely quoted 90% divides aggregate scores. It is not a prediction that nine out of ten local tasks will pass. The article also reports a five-benchmark tool average of 77.2 versus 77.7 for the parent, a small decline in instruction following versus Bonsai 2, and limited long-horizon evidence. That mix makes file rereads, tool error recovery, strict output and working code more informative than a short generation-speed test. [Publisher results and comparisons](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)

## Trial order

| Order | File / condition | Evidence to collect |
|---|---|---|
| 1. Smallest NVIDIA baseline | `Ternary-Bonsai-2.5-27B-PTQ1_0.gguf`, **5,993,834,848 bytes**, Prism fork `prism-b12303-ba8becb`, Win x64 CUDA 12.4. Text only, one slot, 4K, no MTP. Target full GPU placement after its memory worksheet. | Pin actual runtime + CUDA, verify own GGUF and template, native buffers and output. Measure cold and warm bare greeting, TTFT, visible final, decode, working set, private commit and whole-device free VRAM. The Prism runtime ZIP SHA256 is `bdb165beaef64b4361acf64e52e68c5f1d642e20d101aa49a88fcce57fa13151`. [Runtime release](https://github.com/PrismML-Eng/llama.cpp/releases/tag/prism-b12303-ba8becb) |
| 2. Agent and code workloads | After qualification, run the same router, file probe, coding suite, Indic fixtures and normal IDE edit as Qwen4. Keep the controlled comparison and publisher sampling as separate rows. Publisher thinking recipe uses temperature 1.0, top-p .95, top-k 20, min-p 0, repetition penalty 1. | Log successful vs attempted file reads, repeated paths/arguments, retries after an intentionally absent fixture path, steps to final, accurate citations, patch validity and tests passed. Mark wrapper repairs as separate diagnostics. Use the existing isolated evaluator. |
| 3. Long sessions | Qualify 8K→16K→32K→64K actual inputs as fit permits. Compare CPU q8 KV vs GPU q8 at matched input, capacity and output budget. Determine which attention/recurrent states each backend actually places/quantizes. Render the release’s actual effort settings before selecting low/default/highest-supported conditions. | Log first final token, complete code, prefix reuse, stale rules after a real file change and behavior after removal of context. Include cold, warm, edited and omitted controls and actual whitespace on the editor wire. Record capacity and live occupancy individually. |
| 4. Upstream alternative | `Q2_0`, **7,673,194,848 bytes**, with a verified mainline CUDA build that contains the required Hadamard support. Test the same Q2_0 file in both engines first if comparing runtime speed. | PTQ1_0 versus Q2_0 changes encoding, bytes and potentially runtime. This is a deployment comparison. Prism lists b11556 as the minimum upstream build for Q2_0. Test the exact artifact and runtime before describing compatibility on Ampere. [Format compatibility](https://github.com/PrismML-Eng/Bonsai-demo/blob/main/MODEL-FORMATS.md) |
| 5. Optional acceleration and vision | PTQ1_0-MTP is **6,232,818,944 bytes**. Test that same MTP file with drafting off/on if the pinned build permits. Otherwise record changed artifact as well. A separate Q8 projector is **629,246,976 bytes**. | Record acceptance, generation rate, TTFT, complete wall time and grade. Use a screenshot/document read with a known answer and an unreadable field. Distinguish projector loading, image understanding and text completion. Desktop suggestions in the article use several other GPUs and Macs. |
| 6. Disposition | Save one model report and list each condition, original source, supported/unsupported effort settings, real bugs, incomplete work and storage decision. | Compare against Qwen4 and archived Bonsai 2 on common completed evidence. Report long agent tasks separately from frozen 1,200 s scores. |

A single slot removes concurrency as a variable. Temperature affects sampling. Neither setting proves a particular VRAM footprint. To test whether the newer training helps this user's workflow, the decisive outcome is whether the model opens the right files, incorporates feedback and lands a correct saved change in the real editor. [Selection rules and full procedure](plan.md) · [quant files and expected hashes](artifacts.json)

## Reporting checklist and disposition

**16 December CPU draft comparison.** The one-proposal head initialized
before the available-commit stop. The third matched plain-control window
peaked at 9.322 GiB of available commit across 173 samples, below its
9.5 GiB entry requirement. Neither of these attempts reached generation.
Keep native stream comparison, packing precision and all editor save
checks open.
[Startup and follow-up evidence](../../../reports/2026-12-16-bonsai-one-proposal-startup.md)

The plain 32-token stream later reached its requested length cap in
116.53 s, with first text at 26.90 s. This is the measured comparator
for the identical input with the external MTP head. The actual
coding and failed-read recovery checks stay separate.
[Plain native stream](../../../reports/2026-12-16-bonsai-plain-stream-native.json)

The matched one-proposal stream accepted 15/15 drafts and reached the
same 32-token prefix in 104.32 s. Its first visible token took 33.20 s.
Compare with the head loaded and proposals blocked, then with three
proposals, before selecting a speculation mode for real coding.
[Matched stream comparison](../../../reports/2026-12-16-bonsai-one-proposal-vs-plain.md)

All four short streams subsequently closed on the same visible bytes.
The blocked arm proposed zero tokens. Three proposals accepted 22/24
and effectively tied one proposal on wall time, while first text took
6.09 s longer and available commit reached a lower minimum. Carry
one proposal into the next capped coding and failed-read tests.
[Four-way telemetry](../../../reports/2026-12-16-bonsai-four-short-streams.md)

The archived perfect frozen cache rejects Boolean and float capacities.
It still accepts NaN and retains the value after a 1,000,000-tick change.
[Matched constructor tests](../../../reports/2026-12-16-ttl-constructors-across-archive.md)

On December 17 the extended CPU run completed the same TTL/LRU task
with one draft proposal and 788 output tokens in 26m 26s. The unchanged
fenced implementation passed 34/34 frozen checks. It accepted Boolean
capacity and retained the NaN-expiry entry. The bounded CPU runs ended
before a complete answer. [Extended CPU result](../../../reports/2026-12-17-bonsai-extended-frozen-ttl-lru.md)

| Area | Verified coverage and next missing evidence |
|---|---|
| Identity and provenance | **Done for PTQ1_0.** Publisher model and quant revision, file size and SHA256, pinned Prism CUDA release, reviewed template and the measured launch. Continue matching the same release identity across format variants. |
| Short requests | **Done for 30 and 40 GPU layers.** Disabled, medium and native xhigh each returned `READY`; each request disabled prompt-cache reuse. Low live and a same-mode warm control remain untried. |
| Instructions and actual files | **Partial.** Read all six exact files with honest inventory and one Unicode value error. Tool failure recovery and actual reread after an edited file remain untried. |
| Executable coding | **Partial.** GPU30 and extended one-proposal CPU TTL/LRU each passed 34/34 frozen checks and failed source-only formatting. Both retained the NaN-expiry entry. The extended CPU answer also accepted Boolean capacity. The other eleven frozen questions need collection and review. |
| Context and memory | **Partial.** One 4K slot, 997 actual populated tokens and four passing f16 replay controls. CPU q8_0 at 40 layers was refused at admission. The 30-layer q8 arm was interrupted by the recorded 0x124 reboot. Larger allocated and occupied cases and resident-page measurement are still open. |
| Precision and tuning | **Partial.** Matched 30/40 layer greeting pair. Forty layers is the fastest tested phase for greetings. Four short CPU draft arms and the longer one-proposal CPU coding case have results. Q2, 48/full placement, matched KV controls, and the three-proposal full coding case remain open. |
| Advertised strengths | **Partial.** Six-file workflow and one exact Hindi status. Full Indic and multimodal fixtures are untried. Native image generation is outside the text/image-understanding artifact's capabilities. |
| Normal VS Code | **Prepared.** The owned synthetic project is staged. Live greeting, file grounding, saved patch and freshness await the measured 8K cache run. |
| Decision and reproducibility | **Retained for follow-up.** First evidence supports short questions and bounded Python stateful tasks with review. The Unicode and NaN defects are material for exact edits. No promotion or production availability claim. [Comparison](../../model-comparison.md) · [Task index](../README.md) |

The 40-layer f16 control used this argv after replacing `$LabRoot` with the chosen installation directory. Run comparisons with one slot and a separate fresh owned process per measured condition. Capture the original request and answer, native timing, available RAM/commit/VRAM, exact version and final process stop.

```powershell
$runtime = Join-Path $LabRoot 'runtimes/prism-b12303-ba8becb-cuda124'
$weights = Join-Path $LabRoot 'models/bonsai-2p5-27b-ptq1-prism-28a7093/Ternary-Bonsai-2.5-27B-PTQ1_0.gguf'
& (Join-Path $runtime 'llama-server.exe') --model $weights --host 127.0.0.1 --port 8081 `
  --alias lab-bonsai-2p5-ptq1-4k-gpu40 --device CUDA0 --gpu-layers 40 --ctx-size 4096 `
  --parallel 1 --batch-size 32 --ubatch-size 32 --threads 6 --threads-batch 6 `
  --load-mode mmap --no-repack --no-warmup --no-kv-offload --cache-type-k f16 --cache-type-v f16 `
  --flash-attn on --spec-type none --no-mmproj --jinja --offline --verbose
```

The evidence used a Windows Job with an 8 GiB limit per process and per Job, a 4.5 GiB working-set ceiling and the prelaunch resource checks documented in the allocation report. The invocation above supplies native arguments. It does not apply the Windows ownership guard.
