# Qwen3-1.7B Q6: fast dense control, weak thinking-off coding

**18 December · [SQLite comparison](../../../reports/2026-12-18-sqlite-scale.md)**

| Setting | Task | Original rows | Edge rows | Edge names | Scale joint | Scale result | Original seconds |
|---|---|---:|---:|---:|---:|---|---:|
| Qwen3 1.7B Q6 off | Bookings | 0/20 | 0/5 | 5/5 | 0/4 | Wrong rows | 0.3 |
| Qwen3 1.7B Q6 on | Bookings | 0/20 | 0/5 | 5/5 | 0/4 | Wrong rows | 2.4 |
| Qwen3 1.7B Q6 off | Customers | 0/20 | 0/5 | 0/5 | 0/4 | Unknown `o.quantity` | 0.6 |
| Qwen3 1.7B Q6 on | Customers | 0/20 | 0/5 | 0/5 | 0/4 | Unknown `o.quantity` | 3.1 |

**18 December · [Build order and scheduling](../../../reports/2026-12-18-builds-and-schedules.md).**
On 150 valid inputs, thinking off passed none. The cap-512 answer
passed 92 and all 234 cycle cases. It lost ten of 25 legal orders
after key reversal and failed 24 of 25 with implied prerequisites.

**18 December · [CSV record boundaries](../../../reports/2026-12-18-csv-factorial.md).**
Thinking off passed neither matrix input in all layouts. Cap512 passed
0/120 and 1/150. Both held an exact prefix only at the two early
observations of the long single field. Neither returned correct rows for
that field or the many-record input.

**18 December · [CSV retention and parsing](../../../reports/2026-12-18-csv-retention.md).**
Both Q6 thinking-off and cap512 responses reproduced 4/120 and passed
none of the extra 24 partitions. Neither setting delivered a reliable
incremental parser.

**14 December · Windows worker-pool liveness.**
The GPU16K Q6 reply with the 512-token cap passed **6/10** individual
Windows Node checks. Four checks stayed pending, including synchronous
throw and first failure. Node observed the error escaping in both cases. The unmodified full suite exited without a verdict.
[Exact conditions and outcomes](../../../reports/2026-12-14-worker-pool-windows-named-liveness.md)

**14 December · supplemental weighted scheduling.**
Q6 thinking off produced 0/5 correct returned profits and preserved 0/5 inputs.
Q6 reasoning cap 512 produced 0/3 correct returned profits and preserved 0/5 inputs.
[All cases and original verdicts](../../../reports/2026-12-14-schedule-overlap-cohort.md)

**13 December · supplemental worker pool.** The capped reply scored
**0/3**. It failed to start two workers together, failed to start the
replacement, and lost a null rejection. Thinking off scored **1/3**
by preserving the null rejection, but settled while the replacement
was pending. The original Node grades remain unset for capped and
**4/11** for off. [Exact virtual-time checks](../../../reports/2026-12-13-silent-pool-quickjs-results.md)

**13 December · supplemental CSV.** Thinking-off and cap-512 CSV
replies both scored **0/32** on the supplemental fixture. Thinking off
returned the wrong output type in 28 checks. The capped reply returned
wrong rows in all 32. Both originally scored **4/120**. The uncapped
reply had reached its output limit and remains unscored.
[The WASI comparison and checks](../../../reports/2026-12-13-csv-v2-wasi-archived-results.md)

**13 December ? matched stream review.** At the same 2,048-token
total limit, the 512-token thinking ceiling recovered 10/12 normal
answers from 0/12 uncapped, while thinking off delivered 12/12. All three
arms produced zero full fixture passes. The off and capped median normal
reply took 1.62 and 3.31 seconds, respectively.
[Response timings and exact controls](../../../reports/2026-12-13-frozen-coding-visible-delivery.md)

**13 December ? record both thinking-on CSV attempts.**
Both requests used the same GPU16K f16-KV profile, seed and 2,048-token
overall reply allowance. The request with a **512-token reasoning cap**
produced compilable source and passed **4/120** checks, all for empty
input. The uncapped request exhausted 2,048 generated tokens without
a visible final. The archive did not measure native enforcement of
the requested cap.
[Exact configurations and scores](../../../reports/2026-12-13-experiment-tables-csv-archive-v1/page-0008.md)

**13 December · recover the original translation in the configuration
ledger.** The GPU16K Q6 run used thinking off and an independent
1,024-token output budget. Its plain English passed all six Codex
meaning checks. The raw reply failed the JSON contract. The earlier
coding and editor dispositions stand.
[Exact configuration and response binding](../../../reports/2026-12-13-indic-translation-canonical-adoption.json)

**10 December storage disposition.** Retired the exact tested Q6_K GGUF for the Devstral transfer after verifying the local full hash and the pinned GGUF restore endpoint. The recorded scores and outstanding higher-precision and editor work remain in this report. [Exact storage and recovery receipt](../../../reports/2026-12-10-devstral-compact-storage-rotation-and-capacity.json)

4December2026IST, actual stopped baseline. This checkpoint now establishes the
19th inference-observed trained identity, not a completed expanded checklist.
The thinkingOFF baseline completes all12 tasks and passes0/12. NativeON,
uncapped/capped reasoning and actual normal VS Code admission are now measured
separately below. No configuration qualifies this model for autonomous coding.

## Latest: cap512 finishes answers but does not establish correct code

The [separately sealed cap512 full12 report](../../../reports/2026-12-03-qwen3-17b-q6-gpu16k-nativeon-cap512-full12.json)
retains the exact ON profile/Q6 weights/GPU29/16K/f16KV and changes only the
request reasoning budget to512. Total output stays2048; T0/seed73 and1200s
whole-case deadline stay fixed. The pinned native source counts each recognized
thinking block separately, including UTF-8 completion and a forced closing
sequence; it can re-arm on a later block. This is not a trained effort level.
Actual logs contain12 activations,12 budget exhaustions and12 completed forced
closes. Ten final answers complete; intervals and multi-file reach output length.

| Frozen task | OFF baseline checks | ON/request512 checks | Cap outcome |
|---|---:|---:|---|
| Intervals |26/105|Unscored|2048 output limit |
| TTL cache |0/34|0/34|Fail |
| Dependency order |7/64|53/64|Fail; missing prerequisite nodes and unheapified initial queue |
| CSV stream |4/120|4/120|Fail |
| Weighted scheduling |17/61|15/61|Fail; mutates jobs and mishandles touching intervals |
| Inventory |3/10|1/10|Fail; accepts bool and adds stock instead of atomic subtraction |
| Multi-file money |0/15|Unscored|2048 output limit |
| SQL report |0/20|0/20|Fail; nonexistent columns and incomplete customer coverage |
| SQL islands |0/20|0/20|Fail; returns first row rather than interval union |
| TypeScript validation |19/26|1/26|Fail; strict TS2322, coercion and union errors |
| JavaScript pool |4/11|Unscored|Isolated process exits0 with empty stdout; missing grader output |
| JavaScript merge |1/8|2/8|Fail; array/null and merge semantics |

All ten complete final answers were read whole and approved unchanged before
isolated execution. Nine yield numeric outcomes, all nine fail; pool remains
null under the frozen classifier. The source visibly creates a never-resolved
outer promise, but that observation is not substituted for a missing numeric
receipt. Both output limits and the pool result keep the full12 total null.
No hidden reasoning or repaired source is graded. The completed dependency
answer improves one finite check count; the other results do not justify a
general reasoning-quality improvement. No campaign composite exists.

Cap load7.328s; task stream times2.438-8.281s, first final content2.047-2.125s.
Sampled59point maxima: process working set1.737GiB, private3.774GiB and60.41C;
minima: availableRAM9.607GiB, availablecommit3.495GiB, freeVRAM3163MiB.
These are whole-run extrema, not uniquely attributed model memory or cache
occupancy. Normal owned stop and no new monitored event are verified.
Grader SHA`f5b7946693cec8b143c8f00a99aa20b55765b469360d71bf2538911ce932d52d`;
root review SHA`efcc7e47ffeb9e36b83d40c745483c3a61bab4c296e17baf16dc81883d05ff76`;
public report SHA`085ba56e56093f3e02a2e8a7671fc7c98a6276134bd43d5329c1e882abeecb7e`.
The finite successor export passes12 mocked controls; public suite378 passes
30.067s after optional cap/controller/grader integration. Historical baseline
reports and their older grader/source pins remain unchanged.

**Checklist disposition before rotation:** provenance/load, supplied-context
1K/12K, file workflow, Hindi, OFF full12 and ON greetings/uncapped/cap512 coding
are reported. Actual normal VS Code is capacity-rejected before native load;
editor code edits/freshness remain untried. Full16K/native32K, physical occupied
cache growth, CPU fallback, q8 cache, higher weight precision and longer-output
reasoning remain pending. This is an honest completed baseline/control report,
not an expanded-complete model. Retain the1.42GB artifact for those useful arms.
Proceed to the distinct4B-Instruct-2507 candidate: its non-thinking instruction
tuning is a practical next test of source/contract compliance. This choice is
a hypothesis, not a claim that parameter count, quantization or turning thinking
off fixes coding. Its own new GPU37/q8KV16K arm requires fresh admission.

**Subsequent measured controls:** nativeON greetings finish0.578/0.547s, with
visible final content at0.531/0.500s and actual separate reasoning channels.
The complete uncapped nativeON full12 attempt then delivers **no final code in
all12cases**: every response reaches2048output in8.156–8.422s. These are12
unscored output limits, not12wrong implementations or a zero correctness score.
Actual normal VS Code opens/settles, but the combined load rejects6.182GiB
availablecommit against7GiB before any model/prompt; the exact owned frontend
closes normally. No editor quality result follows. Request512 reasoning-block
cap is the next useful control; weight precision and placement stay fixed.

| Newly sealed evidence | Scope |
|---|---|
| [ThinkingON greetings](../../../reports/2026-12-03-qwen3-17b-q6-gpu16k-nativeon-greetings.json) |Own plain-prefix native proof, two complete greeting responses;1024qualification cap differs from OFF64 |
| [ThinkingON uncapped full12](../../../reports/2026-12-03-qwen3-17b-q6-gpu16k-nativeon-full12-uncapped.json) |All12attempted,0complete/0graded; qualitynull, normal stop;101memory samples, maximum63.84C |
| [Normal VS Code capacity rejection](../../../reports/2026-12-03-qwen3-17b-q6-gpu16k-live-ide-capacity.json) |Official1.149.0/normal Continue2.0.0 frontend qualified64.719s; no native load or sent prompt |
| [OFF full12](../../../reports/2026-12-03-qwen3-17b-q6-gpu16k-full12.json) |12complete/12isolated,0whole passes; every frozen check reached |
| [OFF actual file reads](../../../reports/2026-12-03-qwen3-17b-q6-gpu16k-file.json) |17calls/6sources;4/9facts,1/8grounded; raw CRLF transport kept separate |
| [OFF Indic](../../../reports/2026-12-03-qwen3-17b-q6-gpu16k-indic.json) |Original strict outcomes preserved, separate8/9isolated codefix and6/6AI translation diagnostic |

Root's source review catches a missing qualification collector pin in the
prospective133-file UI binding. One explicit immutable collector row gives134;
eight focused controls pass0.030s, including the real parent-inventory regression.
The rejected133admission is retained; no model/editor launches under it. This
source correction does not reduce the resource gate. Only later own nativeON
graph/profile is adopted, preserving both OFF profile bytes and metadata results;
eight private mode controls, nine public dense regressions and the complete
367-test suite pass (29.622s full suite). Optional cap sources are not yet adopted.

| Actual GPU29/16K/f16/OFF result | Observation |
|---|---|
| Admission and load |12.576GiB availableRAM,8.043GiB availablecommit,6536MiB freeVRAM; load7.016s in the1K qualification |
| Bare hi |0.109s stream/0.547s controller, first final content0.062s;13input/12output; separate from real editor latency |
|1K supplied context |All3JSON answers7/7typed facts; exact citation mappings6/6cold,6/6repeat,0/6middle edit; edit and omitted-history UNKNOWN correct |
|12K supplied context |12302actual input; all3JSON answers7/7facts, citations0/6cold,0/6repeat,6/6edit; edit and UNKNOWN correct |
| Actual cache reuse |1Krepeat1021cached;12Krepeat12301cached; edits retain415/6055prefix tokens respectively |
|12K cold/repeat/edit time |6.328/0.953/3.750s worker stream;7.047/1.531/4.547s controller |
| Actual six-file tool workflow |17successful read calls,6/6required sources, AGENTS first;4/9typed facts,2/8lexical citation paths,1/8grounded fact+source pair; honest but unsorted inventory |
| Hindi/strict output |8/8complete;0/6strict deterministic task passes. Several answers use Markdown or prose; do not equate format failures with uniformly wrong meaning |
| Hindi semantic defects |Incorrectly authorizes backup deletion before checksum verification, leaves null instead of required default, and misses explicit false precedence |
| Hindi codefix |Original delivered Python fence instead of JSON; unchanged two-line source passes8/9isolated behavior vectors, fails explicitNone fallback; its explanation incorrectly claims that fallback works |
| Translation |AI reviewer checks all6frozen meaning/literal criteria as passing; required JSON format fails. One short example, no multilingual rank |
| All12 frozen code tasks |12complete/12isolated,0whole-task passes; no repaired code and no partial/output-limit nulls in this run |
| Stop/events |Every current baseline run ends with owned normal stop and no new monitored event; this is not a hardware stability certificate |

The [1K qualification](../../../reports/2026-12-03-qwen3-17b-q6-gpu16k-qualification.json)
and [12K context report](../../../reports/2026-12-03-qwen3-17b-q6-gpu16k-context12.json)
bind exact profile, own artifact/runtime, request/token/source pins and reviewed
finals. Each is independently graded using the frozen rubric. Four negative
admission controls per run reject unapproved reviews, wrong model, unreviewed
finals and traversal. No filesystem-read credit is awarded for inline context.
File/Indic/full12 numeric exports are being finalized; raw stopped receipts
remain under ignored `local-data/2026-12-03-autonomous/`, with exact run suffix
`root-l-a`. The codefix review/result use `root-m-a`.

| Frozen task | Passed checks | Whole-task outcome |
|---|---:|---|
| Interval subtraction |26/105|Fail; gaps and tuple output mishandled |
| TTL cache |0/34|Fail; expiry/validation contract missed |
| Dependency order |7/64|Fail; edge/in-degree handling |
| CSV stream |4/120|Fail; record/stream contract |
| Weighted scheduling |17/61|Fail; predecessor/optimization behavior |
| Inventory |3/10|Fail; quantity/type behavior |
| Multi-file Python |0/15|Fail; Decimal/rounding integration |
| SQL report |0/20|Fail; schema/column mismatch |
| SQL islands |0/20|Fail; incomplete interval handling |
| Strict TypeScript |19/26|Fail; coercion/limit behavior |
| JavaScript pool |4/11|Fail; work starts before concurrency permits |
| JavaScript merge |1/8|Fail; object/null/merge behavior |

All12 namespace probes and the pinned strict compiler closure pass. The first
grading invocation rejects decimal1.7 in the adapter's profile-name regex before
candidate execution. A narrow safe-name fix plus traversal regressions passes
24focused tests; the unchanged reviewed sources then reach every frozen check.
Selected grade adapter SHA`8f4d78b0c2005620473f143ff486451eb8a0b813fa12219720a754e0c041562a`;
full12 review SHA`24eb2213f2b71d2016552e41a4a06743e1df993c297a65410895538ea2b5b49d`.

Actual native logs report1346.40MiB CUDA model and243.43MiB CPU-mapped model
buffers independently; tied/output mappings must not be added into an invented
physical weight total. Dense attention KV is1792MiB onCUDA0, no recurrent state.
Across the12K run, sampled process working set peaks1.738GiB/private3.719GiB;
system availableRAM reaches10.884GiB, availablecommit4.109GiB, freeVRAM3147MiB,
maximum48.75C. These are whole-run samples, not unique model attribution.
The cache allocation is fixed for the16K slot while logical token occupancy
changes; physical occupied KV growth remains unmeasured. Configured16K is not
proved full16K retention, and omitted-history UNKNOWN is not durable memory.

**Current take:** useful fast runtime/context control and simple literal fact
retrieval. It is presently unsuitable for autonomous instruction-heavy coding:
all files can be returned yet precedence, citations and executable behavior
still fail. Q6 precision does not guarantee correct syntax or reasoning.
Its GPU KV/normal operator placement also differs from the preceding4B CPU-KV
controls, so speed differences do not isolate architecture or parameter count.
NativeON must be measured before model rejection; trained high/ultra effort is
not an established control. Keep weights while those and live-editor checks
remain pending. No production model is promoted or silently left running.

| Required checklist | Latest disposition |
|---|---|
| Identity/provenance |Done full artifact/runtime/header/source verification |
| Short request/native slot |Done OFF greeting and ON cold/repeat greetings/one16K slot; UI remains capacity-rejected |
| Instructions/files |Done baseline collection; precedence/citation failures; changed-file actual editor pending |
| Executable coding |Done all12 baseline collection/review/isolation;0/12passes |
| Context/memory |Done1K+12K cold/reuse/edit/omission; full16K/native32K, physical occupied-cache growth not tried |
| Precision/useful tuning |Q6/GPU/f16/OFF and nativeON uncapped measured; request512 next; CPUfallback/KVquant/higherquant not tried |
| Hindi/USP/modalities |Done8baseline completions, strict and semantic results separated; selected text model has no qualified vision/native image generation |
| Normal VS Code |Actual frontend opens; native capacity rejection before prompt. File/code/freshness quality untried |
| Decision/report/rotation |Partial numeric export/checklist; no retirement, no expanded-complete claim |

## Historical preparation checkpoint

Prepared4December2026IST; source integration adopted, native inference pending.
It does not yet add to18observed trained identities. No production promotion.

Fresh GPU16K authorization passes12.575954GiB availableRAM/8.043247GiB available
commit/6536MiB freeVRAM after full artifact/runtime verification and both event
ranges. Actual inference is next. Final source validation:362public tests pass
29.294s;662staged hash-sensitive blobs match exact working bytes.

The preceding [Qwen3.5-4B Q6 record](../2026-12-03-qwen4/2026-12-03-qwen35-4b-v0.13.2.md)
now records fullGPU full12, native thinking controls and actual normal Continue
workflows. Its GPU speed is useful but one complete coding pass/nine failures/
two unscored answers and invalid-path loops do not satisfy repository work.
Its experimental checklist remains incomplete; weights are retained for the
unrun higher-precision/context arms. Documentation disposition is not a pass.

## Why this next control

Original Qwen3-1.7B changes the trained checkpoint and uses dense attention,
with compact Q6 weights that leave room for a meaningful16K serving baseline.
This can test tool/source behavior under a different model and a fully GPU
profile while apps stay open. It is a capacity/integration control, not a claim
that1.7B is smarter than4B. Qwen3-4B-Instruct-2507 remains the subsequent
downloaded instruction candidate; its own graph and source admission must be
qualified. Different trained checkpoints must not be represented as quant rows.

| Identity/control | Pinned value |
|---|---|
| Publisher | [Qwen/Qwen3-1.7B](https://huggingface.co/Qwen/Qwen3-1.7B); catalog license Apache2 |
| Quantizer | [unsloth immutable revision](https://huggingface.co/unsloth/Qwen3-1.7B-GGUF/tree/d7f544eead698dbd1f15126ef60b45a1e1933222) |
| Artifact | Qwen3-1.7B-Q6_K.gguf;1,417,755,200bytes;SHA256`6a9cadec4883df6f3efcf337103479dcc6a3efa9f5f8cc64a904dba57808207a` |
| Runtime | b11838-noprefetch-v1;source4231b23dc2c46661d01157aac5245bdcf03ce4b1 |
| First profile | [GPU29/16K/f16](../../../profiles/qwen3-1.7b-q6-gpuall16k-f16-off-no-repack.json):28repeating blocks plus output; CPU input embedding |
| Separate fallback | [CPU0/16K/f16](../../../profiles/qwen3-1.7b-q6-cpu0-cpukv16k-f16-off-no-repack.json); explicit independent admission, never automatic |
| Shared controls |4threads,b16/u16,mmap/no-repack/no-prefetch,no warmup; nativeOFF/enable_thinkingfalse; one slot/checkpoints0/no context shift |
| Dense KV forecast |28layers×8KVheads×128×2K/V×2bytes×16384=1792MiB; no hybrid recurrent state; forecast, not native measurement |
| Admission | GPU:8GiB availableRAM/7GiB availablecommit/5120MiB freeVRAM; CPU:8.5/5.25/1024; unchanged stops2.5/1/400/84C |

Nine source/guard/dispatch controls pass0.040s before native use. Three existing
controllers gain exact-model dispatch; lifecycle, graders and the five4B graph
conditions remain unchanged. Full metadata/header/template bindings are own
1.7B, not reused hybrid geometry. A fresh23-source review and both historical/
recent hardware-event ranges are required. Admission precedes full model hash.

## Ordered execution and checklist

1. Fresh source/profile/artifact/runtime authorization and native1K context
   controls; verify actual closed-thinking template and one16K slot.
2. If that completes, separately collect12K supplied-context controls, actual
   file/precedence/absent-fact task and Hindi/literal/JSON/code diagnostic.
3. Collect all12frozen coding tasks in one run; root reads complete delivered
   code, then uses the existing isolated grader after normal engine stop.
4. Dedicated normal VS Code/Continue source routing, source-grounded code edit,
   isolated behavior and changed-file/history recovery when prerequisites pass.
5. Use measured memory/bottlenecks to select worthwhile KV/thinking/sampling
   controls, preserving first answers and nulls. No blind permutation explosion.
6. Seal sanitized numeric reports, canonical rows and comparison/pros/cons;
   review the complete checklist, record unfinished arms, then rotate exactly.

| Required item | Current status |
|---|---|
| Identity/header/source | Done source review; fresh physical artifact/runtime verification pending |
| Short/native context qualification | Not tried on this16K profile |
| Actual files/instructions/absent facts | Not tried |
| Frozen executable coding | Not tried |
| Longer actual context/KV memory | Not tried;1792MiB is forecast only |
| Precision/KV/placement/thinking | Baselines prepared; no native comparison |
| Hindi/model strengths | Not tried; native vision/image generation unsupported for selected text model |
| Normal VS Code edit/freshness/history | Not tried; own endpoint/source/qualification binding pending |
| Report/decision/retirement | Partial; no quality ranking, no retirement |

See the [source/capacity research](../../model-research/2026-12-03/qwen3-next-controls.md)
and [maintained graph contract](../../../scripts/qwen3_dense_graph_contract.py).


## Historical initial admission record

# Qwen3-1.7B Q6: small coding comparison, no inference yet

3December2026. Distinct original Qwen3 checkpoint, not a second0.6B quantization.
This source-qualified candidate adds no inference-observed identity yet.

Its purpose is a useful small coding/file-grounding comparison after the tiny
runtime control. Q6 retains more weight precision than the original3-bit large
model; this is a test rationale, not a promise of syntax or reasoning quality.
No local answer, measured advantage or model bug has been observed.

| Item | Verified artifact or proposed condition |
|---|---|
| Publisher |[Qwen/Qwen3-1.7B](https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e), Apache2 |
| Quantizer |[unsloth pinned revision](https://huggingface.co/unsloth/Qwen3-1.7B-GGUF/tree/d7f544eead698dbd1f15126ef60b45a1e1933222) |
| Artifact |Qwen3-1.7B-Q6_K.gguf;1,417,755,200B; SHA256`6a9cadec4883df6f3efcf337103479dcc6a3efa9f5f8cc64a904dba57808207a` |
| Local verification |Physical E, full file hash verified09:30:58UTC; actual310tensors, tiedembedding/output, Q6weights/F32norms |
| Graph |28dense layers,hidden2048/FFN6144,16query/8KVheads,head128; source context metadata40960 |
| Initial profile |[CPU2K q8KV OFF/no-repack](../../../profiles/qwen3-1.7b-q6-cpu0-cpukv2k-off-no-repack.json), SHAea86c7fb... |
| Proposed execution |CPU0,mmap/no-prefetch/no-repack,t4/b16/u16,CPUq8K/V,one2Kslot,thinkingfalse/off; WS2.75GiB/reserve3.5GiB |
| Runtime |Existingb11838-noprefetch-v1/source4231b23dc2c46661d01157aac5245bdcf03ce4b1 |
| Required admission |AvailableRAM6.5GiB/commit3.125GiB/freeVRAM1024MiB; unchanged live stops2.5GiB/1GiB/400MiB/84C |
| Actual admission |09:38:57UTC rejects before load: RAM9.940758GiB,commit2.403488GiB,freeVRAM5508MiB |

The [sealed disposition](../../../reports/2026-12-03-qwen3-dense-admissions.json)
contains exact profile, receipt and header pins. No native OOM, answer, load
time or tok/s is measured. Its private-memory forecast is separately larger
than0.6B's; current available RAM or spare VRAM cannot replace Windows commit.

Source-supported reasons to compare it are more learned capacity than0.6B,
native tools/think switch and the same KV geometry. Its2Kq8 cache estimate is
still119MiB, not an observed reservation or physical occupancy. Its template
has different null-content handling from0.6B and is independently pinned.
No model-mode or precision benefit follows from the twelve passing harness
tests. Publisher32K, config40960 and tokenizer131072 remain distinct fields.

| Checklist | Status |
|---|---|
| Artifact/header/source contract |Done;12three-model offline contracts pass |
| Native load/greetings |Capacity-rejected; no inference |
| Actual files, citations and instruction precedence |Not tried |
| Coding/syntax/behavior |Not tried; scoresnull |
| Context growth/reuse/edit/omission |Not tried |
| Thinking/precision/GPU tuning |Not tried |
| Hindi and model strengths |Not tried; no qualified image capabilities |
| Live VS Code code/edit/freshness |Not tried |
| Report/retirement |Initial record made; expanded checklist false, weights retained |

Follow the [family plan](../../model-research/2026-12-03/qwen3-next-controls.md):
qualify greetings first, then separately admit enough context/output reserve
for unchanged file, coding and editor fixtures. No phase-ending approval needed.
