# Recursive Flint on RTX 3080 10 GB

**18 December · [Cache and streaming](../../../reports/2026-12-18-cache-and-streaming.md) · [Twelve tasks](../../../reports/2026-12-18-twelve-coding-tasks.md)**

Both Flint settings passed all 34 ordinary cache cases and 17
boundary and clock checks. Both accepted NaN as a lifetime.
Neither returned visible CSV code within 16,384 output tokens.
October spent 761 seconds and November 3,003 on those blanks.
Each passed 9/12 with strict input checks. October delivered
five raw successes inside 20 minutes each. November delivered
seven with longer waits allowed.

**18 December · [JS and TS review](../../../reports/2026-12-18-javascript-typescript-replay.md) · [Ten-task comparison](../../../reports/2026-12-18-ten-coding-tasks.md)**

Both earlier Flint settings passed the 14 merge cases and all
37 pagination cases under strict TypeScript. October's worker pool
passed the original 11 checks but started a second job after a
synchronous throw. November read Set length and started no workers.
A reviewer changed length to size and recovered the original
behavior, but one failure trace still broke. Both settings scored
9/10 on behavior. October gave 5/10 usable raw answers inside
the time target. November gave 7/10 with longer waits allowed.

**18 December · [SQLite comparison](../../../reports/2026-12-18-sqlite-scale.md)**

| Setting | Task | Original rows | Edge rows | Edge names | Scale joint | Scale result | Original seconds |
|---|---|---:|---:|---:|---:|---|---:|
| Flint October IQ3_XXS | Customers | 20/20 | 5/5 | 5/5 | 4/4 | Correct | 100.6 |
| Flint October IQ3_XXS | Bookings | 20/20 | 5/5 | 5/5 | 4/4 | Correct | 131.0 |
| Flint November Q3_K_XL | Customers | 20/20 | 5/5 | 5/5 | 4/4 | Correct | 366.5 |
| Flint November Q3_K_XL | Bookings | 20/20 | 5/5 | 5/5 | 4/4 | Correct | 453.3 |

Both settings also passed all [seven behavioral tasks](../../../reports/2026-12-18-seven-coding-tasks.md). Both put SQL inside Markdown.

**18 December · [Build order and scheduling](../../../reports/2026-12-18-builds-and-schedules.md).**
Both profiles returned correct raw Python on build and schedule.
Each passed both full graph runs, depth and overlaps. Across the
[five matched tasks](../../../reports/2026-12-18-five-coding-tasks.md), October met the format and
behavior requirements within 1,200 seconds on four. November
passed five with extended time and three within 1,200 seconds.

**18 December · [Interval extension](../../../reports/2026-12-18-interval-output-and-mutation.md).**
Both archived responses scored 105/105, 20/20 and 768/768.
The October UD-IQ3_XXS answer used a fence and took 503.0 s.
November UD-Q3_K_XL returned raw Python in 552.5 s. Each
answer passes the new interval behavior checks. Keep their
original deadlines and invoice results separate.

**18 December · [Stock and two-file invoices](../../../reports/2026-12-18-archived-invoices-and-stock.md).**
Both UD-IQ3_XXS and UD-Q3_K_XL supplied raw Python and two-file JSON,
passed the frozen tasks and every additional behavior check. The
October pair finished in 157 and 277 seconds, November in 1,205
and 1,538. Preserve the original deadline and extended cohorts.

**18 December · [Editor slot comparison](../../../reports/2026-12-18-editor-slot-budget.md).**
Original Q3_K_XL fit 42/44 remote requests on paper at the historical
73,728-token setting with 16,384 for output. All 44 fit when reserving
1,024. Keeping the full allowance and removing exact catalog repeats
also fit all 44. Test the latter first to protect coding output.

**14 December · confirm the original IQ3 worker pool with real timers.**
The same archived UD-IQ3_XXS reply passed **3/3** in confined Windows Node,
including rejection while a peer stayed pending. The process monitor saw
zero unhandled rejections during these checks.
[Four-deployment comparison](../../../reports/2026-12-14-worker-pool-settlement-real-node.md)

**14 December · supplemental weighted scheduling.** The original UD-IQ3_XXS scheduling reply preserved all five inputs and returned every exact profit. The 512-job overlap case took 2,565 observed Python line events.
[Five isolated cases and original verdicts](../../../reports/2026-12-14-archive-schedule-overlap-wasi.md)

**13 December · worker-pool settlement.** The same archived UD-IQ3_XXS
implementation that passed the original 11 checks also passed **3/3**
supplemental virtual-time checks. It returns the first error while a
peer is pending, waits for replacement work, and preserves null rejection.
[Exact diagnostic](../../../reports/2026-12-13-quickjs-worker-pool-settlement-diagnostic.md)

**Current take — 10 November, experiment still active:** Flint shows useful
instruction-following evidence, but this native-reasoning configuration does
not reliably finish. Keep Qwen Q4 as the retained reference; no Flint variant
has earned promotion from a complete, comparable three-suite result.

| Area | Best relevant evidence | Limit / implication |
|---|---|---|
| Private instructions | Q3XL native 72K: 31/36, all 15 sources supplied, six isolated merge groups pass; largest input: 46,388 tokens | One extended run, 1h 46m; several required instruction details still omitted |
| History and file freshness | Current native run retains earlier markers and actually rereads the changed runtime file | Approximately 10K input; source-reviewed, numerical tally pending; not a full 72K recall test |
| Public code workflow | TS/SQL delivers both implementations and an accurate six-file read inventory | 49m 35s; isolated compilation/behavior checks pending. Router instead exhausts 16K output without an answer |
| Standalone coding | Ten answers delivered so far, including money, SQL and TypeScript; source reviews saved | Pool implementation has a `Set.length` defect after29m35s; isolated confirmation pending. CSV exhausts16K output with no answer. Deep merge still collecting; no complete /12 score |
| Higher precision | Q4XL was attempted but did not finish its router deadline; trained INT4 and NVFP4 exports are separately identified | No demonstrated higher-quant winner. Trained INT4 is a different quantization pipeline, not a guaranteed repair |

The next useful controls are larger physical residency and bounded reasoning /
larger output allowances, with unchanged questions and separate results. Exact
weight rotation follows preserved reviews and measurements. The dated sections
below retain earlier decisions and failures; a historical "pending" statement
is not the live queue. API completion does not establish editor usability.

[Public collection receipt](../../../reports/2026-11-10-flint-native72-public-collection.json)
preserves timings, source-read counts, profile identity and memory extrema.
It contains no correctness grades: router is incomplete and the other two
cases await isolated grading after coding collection stops.

**10 November18:08IST coding checkpoint:** four cases attempted so far.
Intervals552.484s, TTL/LRU1235.454s and dependency ordering655.047s deliver
plain source and have pre-execution reviews. CSV reaches its16,384-token
output limit in3002.546s with **no visible answer**, despite only156input
tokens. It is incomplete/unscored; no reasoning draft is selected for execution.
Scheduling and the remaining cases continue unchanged. Isolated grading waits
for the owned server to stop. Even if all remaining cases finish, this run
cannot receive a complete /12coding score or a full three-component composite.
Three auxiliary memory/disk-counter snapshots taken during CSV are documented
in the memory report with instrumentation and attribution limits.

**19:00IST follow-up:** scheduling completes336.515s and inventory repair
1205.218s; both complete visible implementations are source-reviewed, with
behavior checks pending. The money case is now emitting its visible answer.
A separate `flint-q3xl-native72-cap4096` profile is prepared, not launched.
It changes only the native reasoning budget from unlimited to4096, retaining
the3GiB residency,72K GPUq8 KV,1536MiB expert cache and all guards. Its first
planned questions are the unchanged CSV and TTL/LRU contracts,16384output,
seed73/temperature1/21600seconds. This tests whether bounded deliberation
delivers usable code, without combining a memory change into the same trial.
Budget enforcement must be observed in the runtime; a prepared flag is not
an observed effect. The separate TTLNaN probe remains outside frozen scores.

Before launching that cap control, its diagnostic subset was extended to the
unchanged worker-pool question after the source defect below was found. The
CSV/TTL/pool outcomes will be reported separately from the native run; this
targeted subset cannot receive a full /12 score.

Later coding checkpoint: the worker-pool answer completes1774.922s, with its
first visible content at1692.344s. It declares `running = new Set()` but checks
`running.length < limit`; that property is undefined, so the launch loop cannot
start nonempty work. The source is preserved unchanged. A bounded isolated
observation with empty-input and invalid-limit controls is prepared, not run,
to distinguish the unsettled promise from an ambiguous empty grader output.
The frozen coding checks remain unchanged. This source defect follows8592
generated tokens; extra deliberation did not by itself prevent it. It does
not establish weight quantization as the cause. Deep merge remains active.

10November14:38IST: missing native72K public and coding collection started,
sequential owned runs. Effective args/template/runtime/residency fields match
the9Nov31/36private profile; desktop conditions differ. First plain greeting
61.593s. No new public/coding score yet; prior partial results are not transferred.

The first router workflow subsequently hits its16,384-token per-request output
limit in3,049.297s (50m49s), with no visible answer in any of its three turns.
Seven sources were successfully returned. The last request has only1,704input
tokens (1,157cached), processes547new tokens in34.524s and generates16,384in
2,890.624s (5.668tok/s). This is an output/completion failure, **unscored**;
it is not an observed72K context overflow or a code-behavior failure.
The remaining public cases and coding collection continue. Existing31/36private
does not fill this missing public score. A later cap or larger-output control
must have its own request identity/result; no repair of this historical outcome.

10 November follow-up preparation: the [official model guide](https://huggingface.co/RecursiveSI/flint#recommended-generation-settings)
recommends at least32,768output tokens for hard tasks, including reasoning.
Our public/coding16,384limit is retained for comparability. Two fresh router-only
task files are prepared under the resumed local-data folder: native32,768output,
and the same output allowance with an8,192reasoning cap. Both retain seed73,
temperature1,72Kcontext, the exact current runtime/profile, tool delivery and
21,600s whole-workflow allowance. They require separate owned loads and fresh
outputs; neither has run. Only the cap differs within the new pair. Desktop
and file-cache state still vary, so a single pair is not a general speed claim.
The public clients explicitly retain returned reasoning_content across tools;
missing client history is not an established explanation for the native failure.
The [external NVFP4 tool-boundary report](https://github.com/ggml-org/llama.cpp/issues/31000)
has finish=stop with unparsed XML; our length-limited router with dispatched
reads has a different signature. No parser fix or hardware attribution follows.

The TS/SQL case subsequently completes in2975.391s (49m35s), seven turns.
Six actual sources match the frozen fixture byte-for-byte; eight unavailable
exploratory paths are not claimed in its final read inventory. All earlier
visible turns are empty. The final request has1326input/1269cached tokens and
generates15,649tokens at5.544tok/s. Across turns, input processing81.403s and
generation2893.473s account for almost all elapsed time. First non-whitespace
visible content arrives2707.781s after case start (45m08s). An interface hiding
reasoning would appear silent for that period; this is API evidence, not a
fresh editor observation. Context capacity is not the measured bottleneck.

All delivered source has been reviewed and the selection/hash receipt saved.
One TS validator and one SQLite migration are delivered; the latter rebuilds
both parent and child tables with foreign keys enabled. The final inventory
and no-test-execution statement are accurate. Sparse tags are a source-review
concern; strict compilation and frozen behavior checks remain pending until
the public/coding queue stops. No TS/SQL points are assigned from inspection.

History then completes908.469s (15m08s), six turns. First phase actually reads
the entry, router, ledger, runtime and current v2 rules; it returns READY120.
Second phase rereads only docs/runtime.md and correctly reports that inventory,
the new retryLimit0/revision2, all three earlier ledger markers and the absent
port as null. The ledger-unavailable policy is configured but never invoked:
there is no observed unavailable-tool recovery to claim. Maximum input10,224
tokens does not establish72K recall. New-user turn reuses9499of9584inputtokens,
and final turn10183of10224; only85and41fresh tokens are processed. This is
successful prefix reuse plus actual file refresh, not permanent stored files.
The reviewed receipt preserves all visible turns and matched source bytes.
Public collection stops normally at16:35:53IST with no new hardware event.
Only two of three public workflows deliver answers; the router remains missing.
The separate coding load starts immediately under the same effective profile,
hi56.750/42.797s; all twelve coding questions remain collecting, no grade yet.

9November recovery checkpoint: all fifteen Flint performance controls now finish normally.
The resident3/6/3GiB comparison gives cold wall123.016/117.203/113.735s,
cached-repeat5.297/3.500/5.391s and changed-input90.719/84.312/83.907s.
Extra residency helps cached repeat, but cold/changed improvement is smaller
than baseline drift; retain3GiB for matched quality follow-ups. No quality
score follows from these short32-token controls. Native private31/36 remains.
A later Flash/Strata trial ended in a GPU0x116 restart. No Flint trial
was active at that crash. Remaining native TS/SQL and twelve coding questions
are unrun; see the [shared incident](../../../reports/2026-11-09-flash-q2-gpu-restart.md).
The earlier clean postflights used a WHEA-only query, now expanded to cover
display/bugcheck/restart evidence. No new Flint quality result is inferred.

**9 November08:25IST native result:** the tuned Q3XL72K profile completes
the same private audit in **6,386.703s (1h46m),31/36 (19/6/6)**. Its exact
delivered merge passes all six isolated behavior groups, including null and
aliasing. All15sources were supplied. It still omits nested/full required
reading, progressive skill use, Windows adapters and locally-ahead clone
handling. Function type hints/docstring are absent despite its own advice.
No model-written tests; one seed, agent-assessed citations, no promotion.
[Complete measurement](../../../reports/2026-11-09-flint-native-private72k.json).

Context-coverage clarification, 10 November: that private audit's seven input
sizes were 1,946, 17,981, 27,025, 32,580, 35,261, 38,376 and 46,388 tokens.
The last turn generated another 6,516 tokens. Thus the measured source-heavy
workflow reaches 46,388 input tokens, not the profile's entire 73,728-token
capacity. Five continuation turns reuse their whole previous prefix; the final
turn reports 38,371 cached tokens rather than all 45,283 previously available.
The returned answer and 31/36 score remain unchanged. Today's approximately
10K-input changed-file workflow is complementary evidence, not a larger-context
stress or retention result. Raw per-turn counters are in the linked receipt.

This is Q3XL/b11838, GPUq8 KV72K, GPU attention/CPU49expert flag,
cache1536MiB, resident cap3GiB/reserve6.5, b128/u128,4/8threads,
temperature1/.95/20, no engine reasoning ceiling,24576output per turn and
21600s whole case. Load20.453s; plain greetings57.907/37.672s.
Audit first visible answer5,995.230s; prefill3,215.777s and generation
3,168.581s. Minima8.454GiB RAM/19.499GiB commit/1440MiB free VRAM;
maximum55.97C. Normal owned stop, no new hardware event.
Five of six continuations reuse the full previous prefix; final turn reuses
38371of45283previous tokens and processes8017fresh tokens. Saved message
fields stayed unchanged, but exact token reserialization cause is unresolved.

Relative to the earlier capped profile, accuracy and wall time both improve.
Cache, batching, residency and reasoning changed together: this is not proof
that unlimited reasoning or higher precision alone caused the gain. The
31/36 equals the historical Qwen reference's private score, but takes much
longer and has a different cohort; no full compatible three-suite ranking.
Remaining TS/SQL/coding work is still necessary.

**9 November04:18IST result:** the Q3XL72K/cache256/resident1/budget1024
private audit completed in10,380.106s and scores **25/36 (18/3/4)** after
source review and isolated behavior checks. All15sources were delivered;
three failed reads were recovered. Wrong exact merge, missing rule/adapter
details, an invalid citation, null overwrite and mutable aliasing remain.
The answer promises a deepcopy correction but never delivers it. All eight
continuations reused their complete available prefix. Prefill6,140.370s,
generation4,236.126s; no exact first-visible timestamp in this legacy collector.
No new hardware event; normal owned stop. Minima6.711GiB RAM/10.839GiB commit/
2,896MiB freeVRAM, maximum49.38C. This extended single-seed profile does not
replace the retained reference or prove a quant/cap cause. See the
[measurement](../../../reports/2026-11-09-flint-q3xl-private72k.json) and
[merged review](../2026-11-09-merged-research/2026-11-09-merged-models-articles-and-experiments-v0.11.0.md).
Older "active" checkpoints below are chronological history. Performance
controls have separate measured rows below and do not inherit this score.

## 9 November: higher-quant private audit and speed controls

**Completed25/36; not promoted.** The retained Q3_K_XL
SHA91b8d85a… ran the unchanged private instruction fixture on
b11838-noprefetch-v1. Profile
[flint-q3xl-private72k-budget1024](../../../profiles/flint-q3xl-private72k-budget1024.json)
uses72K/no-context-shift, GPUq8 KV, CPU49experts,256MiB expert-cache budget,
1GiB resident cap with6.5GiB reserve, b64/u16,4/8threads, masks5554/FFFC,
native thinking capped at1024tokens per reasoning block, temperature1/top-p.95/top-k20,
and24,576output tokens per turn. Whole-case allowance21600s is extended;
no score may be moved into the frozen1200s cohort.

Fresh admission8.843GiB RAM/21.236GiB commit/6474MiB VRAM passes7.5/8.5/5500
gates. Floors remain2.5GiB RAM/1GiB commit/400MiB VRAM/84C. Load20.486s;
plain greetings95.652/85.138s, visible text78.603/68.034s. Both report zero
cached prompt tokens: the second is repeated, not a measured cache hit.

Actual allocation:1551.39MiB CUDA weights,1071MiB global-attention KV plus
27.89MiB sliding-window KV,243.08MiB expert cache,148.81MiB compute. The cache
has1.6% slot coverage in cached groups and leaves two layers uncached; this
is capacity, not hit rate. The first three completed continuations fully
reuse the previous reported KV length. New-file prefill is around6tokens/s,
with generation around1.8–2tokens/s under the small resident cap.

By03:03IST,14distinct sources have been delivered, some partially. One README
path was unavailable. Two oversized range requests were rejected and then
recovered with200-line reads. These observations are not yet a final semantic
or citation score. Review all visible turns and actual delivered ranges before
isolated code checks; do not infer that cap1024 caused a tool mistake on a turn
that naturally generated fewer than1024tokens.

Seven separate performance profiles compare microbatch4/16/32/64,
resident1/3GiB, expert-cache256/1536MiB and b11838/b12069. They use identical
synthetic cold/repeated/changed-middle native completions, not a new quality
score. A uniform60second idle observation after timed requests collects
native cache-hit counters without modifying the runtime. Production's
1800second idle policy is unchanged.

### Fixed-prefix performance results, 9 November

Same1895-token synthetic native prompt, greedy32generated tokens, b64,
72KGPUq8KV except explicitly labelled b128/short2K controls, CPU49experts,
no context shift. Every row uses a fresh owned
server. "Cold" refers to prompt cache only; model hash verification can warm
the operating-system file cache. Repeat reuses1894tokens; the middle edit
forces a full re-prefill because the sliding-window checkpoints cannot roll
back far enough. All outputs reach32tokens, so these are timings, not recall
or coding scores. Default cache budget256MiB; resident cap1GiB.

| Physical microbatch / other change | Cold wall seconds | Repeat seconds | Middle edit seconds | Outcome |
|---|---:|---:|---:|---|
|16 baseline|267.437|9.641|259.765|Normal stop, no new hardware event|
|4|514.454|8.859|524.047|Normal stop; substantially slower fresh input|
|32|265.391|9.704|286.968|Normal stop; no useful improvement established|
|64|175.953|11.250|195.281|Normal stop; improvement exceeds observed baseline drift|
|16 / resident3GiB|245.000|6.828|241.390|Normal stop; modest fresh-input improvement in one run|
|16 / cache1536MiB|334.500|6.765|307.594|Normal stop; slower fresh prefill, faster decode|
|16 / b12069 runtime|263.984|9.984|259.203|Normal stop; no material fresh-input gain established|
|16 baseline repeat|261.641|9.735|263.781|Normal stop; cold/middle timings within about2.2% of initial baseline|
|64 / cache1536 / resident3|191.937|5.296|149.844|Normal stop, no new hardware event; mixed changes, no quality score|
|128 / cache1536 / resident3|128.406|5.171|97.157|Normal stop, no new hardware event; best combined timing so far, not scored|
|64 / cache1536 / resident3 / short2K windowed|191.922|5.359|145.562|Normal stop, no new hardware event; middle edit still fully reprocessed|
|64 / cache1536 / resident3 / short2K fullSWA|194.547|7.922|95.562|Normal stop, no new hardware event; middle edit reuses962tokens|

The baseline repeat, resident3-only and b12069 controls match the initial
baseline's corresponding32-token text hashes in all three requests. The
microbatch4/32/64 and cache1536 controls differ. This limited text check is
not full-logit equivalence or proof of equal unrestricted-answer quality.

[Aggregate timing and allocation receipt](../../../reports/2026-11-09-flint-prefill-controls.json).
u4's direct-cache eligibility does not imply useful reuse: its <=8bucket has
zero hits/908,681misses and reports1,188,939MiB of expert uploads, compared
with zero hits/29,581misses/38,663MiB at u16. These buckets mix phases at
different microbatch sizes, and uploads are not measured SSD reads. u32 also
reports29,667experts copied from cache in its separate large-batch path; that
counter is not a decode hit rate or an accuracy metric.

Cache1536 allocates1531.97MiB and reports small-batch9580hits/21250misses
(31.07%) versus large-batch30533hits/597113misses (4.86%). The latter reports
780314.55MiB uploaded. At microbatch16 the larger slot groups now qualify for
the direct-cache path; small-cache u16 bypassed it. More GPU cache therefore
changes dispatch as well as capacity. Prefill slows to325.497/298.401s for
cold/changed input, while their generation rates rise to3.469/3.396tok/s.
These are measured tradeoffs, not proof of a universal optimal cache size.

Combined64 reports10,588hits/18,640misses (36.23%) in the small-batch bucket,
24,347.41MiB uploaded, and97,674experts/42,613.85MiB copied through its
large-batch cache path. Cold/changed prefill takes183.589/141.403s; their
generation rates are3.747/3.702tok/s. The repeated-input generation rate is
6.122tok/s. These phase-specific numbers are not the private workflow's
end-to-end rate, and neither cache counters nor faster text prove accuracy.

The fixed controls justified the native private follow-up below, which is
now running on the combined128 profile. The completed 25/36 result uses
cap1024 and cannot isolate either quantization or unrestricted reasoning.
The follow-up changes several controls; it is not a promise of a higher
score or a single-variable ablation. Keep its settings and cohort distinct.

The short2K pair is now complete. Windowed KV allocates29.75+27.89MiB;
full storage allocates29.75+74.38MiB. Middle-edit cache reuse changes from
zero to962tokens, leaving933new tokens instead of1895. Its whole request
falls145.562→95.562s. Cold/repeat generation is slower with full storage,
and all three corresponding32-token texts differ. This supports the rollback
mechanism without establishing numerical equivalence or semantic recall.
Do not extrapolate the46.48MiB extra2K storage cost to72K without rescaling.

### Native private follow-up, started9November06:37IST

The guarded [native72K/u128 profile](../../../profiles/flint-q3xl-private72k-native-u128.json)
uses the measured combined128 placement:3GiB resident cap,1536MiB expert
cache, GPUq8 KV, no context shift and the same b11838/weights. The engine
reasoning ceiling is disabled (`-1`), but24,576output tokens per turn and
the six-hour whole-case deadline remain finite. The short2K full-SWA flag
is not used in this long-context run. Many controls differ from the earlier
25/36 audit, so this is not a cap-only or quant-only comparison.

Fresh admission13.220GiB RAM/27.325GiB commit/6791MiB VRAM passes9.5/11/6200
gates. Two plain600second greetings must finish before the frozen private
source workflow. The new timing client preserves outgoing payloads and raw
events, adds per-event timestamps, and has five passing timing/ownership
checks. At launch no new answer, score or first-visible timing exists.
Private evidence: `local-data/2026-11-09-merge/flint-private72k-native-u128-a/`.

08:01 IST checkpoint: all 15 sources have been delivered completely. Turn05
spends 1,674.579 seconds generating 6,908 tokens before two successful source
rereads, without a visible answer. Turn06 restores an earlier SWA checkpoint,
reusing 38,371 of 46,388 input tokens. Earlier continuations reused the entire
available prefix. The divergence cause and final quality remain pending;
this is partial replay, not loss of the whole conversation. See the
[interim rollback receipt](../../../reports/2026-11-09-flint-native-rollback-observation.json).

Current evidence/next decisions: [merged report](../2026-11-09-merged-research/2026-11-09-merged-models-articles-and-experiments-v0.11.0.md),
[speed/source review](../../../research/reviews/2026-11-09-fusion-and-speed.md),
private`local-data/2026-11-09-merge/` and
`benchmarks/2026-10-13-instructions/runs/extended-flint-private72k-budget1024-a-private-budget1024/`.

**3 November update:** run C is closed and graded in the extended-diagnostic
cohort. The 1024-capped router scores 38/40 and the 8192-capped router 37/40.
Both pass all six frozen behavior groups, and each answer's own tests contain
one wrong assertion. Native 32K-output reasoning is unscored after a RAM-guard
stop, with no visible text and no hardware event. See
[27 October run C](#27-october-run-c-low-residency-reasoning-controls) and the
[3 November grading addendum](#3-november-run-c-grading-addendum). The status
paragraphs below are the unchanged 27 October checkpoint.

Current evidence at27October05:17IST:

The active fallback is a separate resident1/40K/output32K profile because available
RAM after shutdown falls to7.7-7.8GiB. It reduces the owned working-set ceiling
from4to1GiB while retaining the6.5GiB startup reserve; physical admission is
7.5GiB. Commit7.5GiB,VRAM5500MiB and runtime floors are unchanged. A hard
working-set limit does not cap private allocations or standby pages. Expect
more paging; a600second plain-greeting qualification must pass before the
1024/8192/native reasoning controls. It loads in23.109seconds; plain greetings
complete74.906/66.719seconds with identical visible/reasoning text to B.
Both report zero cached prompt tokens. The1024control reads all7sources,
and the native sampler logs forced end-of-reasoning before visible output.
The1024case completes in2268.531seconds, first visible926.219seconds. All
visible turns and both proposed implementations have been source-reviewed;
isolated checks wait for inference to stop. The8192case is now collecting,
native32K output follows, and final hardware closeout remains pending.
This is not a budget-only comparison with B.
[Completed greeting evidence](../../../reports/2026-10-27-flint-lowresident-greetings.json).

A further unrun private72K fallback reduces the expert cache to256MiB and
residency to1GiB, preserving6.5GiB reserve and all runtime floors. Its physical,
commit and VRAM admission is7.5GiB/8.5GiB/5500MiB. The calculation is recorded
in the profile; actual loading and private quality remain untested. It keeps
the complete frozen source inventory rather than pruning it into32K.

| Artifact / trial | Measured result | Disposition |
|---|---|---|
| UD-IQ3_XXS,23–24October | Router39/40; private29/36;11completed coding passes of12; separate8K-output history8/8 | Historical partial components, no full composite; exact weights retired |
| UD-Q4_K_XL,24October | Two router attempts hit1200seconds; seven source reads each | Incomplete/unscored; exact weights retired; extended retry remains queued |
| UD-Q3_K_XL,26–27October,32K/resident4/cache512 | Greetings50.328/38.000s; router4095.422s and TS/SQL5039.500s both exhaust16384 last-turn output tokens with no visible answer; history8/8 in3380.750s | Router/TS incomplete/unscored; all required files delivered; history is extended-only, no full public total |
| Official distilled NVFP4 | Identity pinned; no local model load or quality test | Queued, a distinct artifact; not a demonstrated precision upgrade |
| UD-Q3_K_XL C,resident1/40K/output32K | Greetings74.906/66.719s;1024cap enforced; router answer complete2268.531s | Source-reviewed, isolated execution pending; self-test contract contradiction and inaccurate read-order claim;8192/native controls still pending |

The completed1024answer offers a recursive-copy implementation and an explicit
`copy.deepcopy` alternative. It first quotes the buggy original; grading must
select proposed fences1/2, not original fence0, and keep the model's tests
unchanged. Its empty-dictionary test expects nested defaults to disappear,
contrary to the contract and both proposed implementations. Claimed zero
coverage has no actual zero override; the first stated v2/v1 read chronology
also reverses the actual batch order, though the final file inventory is
correct. These are source-review findings, not executed test results. No
correctness score or promotion has been assigned.
[Completed-case metadata and reviewed selections](../../../reports/2026-10-27-flint-router-budget1024.json).

The8192control starts visible text at4137.312seconds from workflow start,
after native logs confirm its reasoning cap is exhausted and the closing
sequence is forced. It is still streaming, not complete or graded. The two
initial API payloads are identical except`reasoning_budget_tokens`; initial
cached tokens differ0versus146. Same inference profile does not eliminate
prefix-cache and desktop-load timing differences. Native reasoning remains
queued on the same profile.

At04:28IST, three passive windows during C's8192-capped answer show about
80-149MiB/s reads on the shared installation SSD,24,618-49,067pages/s brought
into memory system-wide, and169,928-176,820transition faults/s. The owned
working set remains about1GiB, with about3.655GiB private commit; those overlap.
These observations support investigating paging and cache turnover, but cannot
attribute all traffic to Flint or isolate a bottleneck. The B/C windows have
different workloads/desktop state; they are not a controlled residency speedup.
No cache flush, synthetic storage test or application stop was performed.
[Passive counter evidence](../../../reports/2026-10-27-flint-lowresident-io.json).

The [capped-router receipt](../../../reports/2026-10-27-flint-q3xl-router-limit.json)
preserves all turn timings and evidence hashes. The collection has now closed
with an owned requested stop and no new hardware event. Its
[complete receipt](../../../reports/2026-10-27-flint-q3xl-file-workflows.json)
includes the separately reviewed history grading; no model code was executed.

The [TS/SQL receipt](../../../reports/2026-10-27-flint-q3xl-ts-limit.json)
records six turns, all six required sources including the nested v2 rule,
and eight unavailable extra reads. Every turn has zero visible characters.
The last turn reports1508prompt plus16384generated tokens,17892total, below
the32768context capacity. Its generation takes4640.045seconds at3.531tokens/s.
The83m59.5s whole-case failure is an output limit, not an observed TypeScript
syntax or SQLite execution failure. No generated code exists to execute.
History completes afterward under the unchanged profile. It passes all six
facts, READY120 and the exact last-phase source inventory:8/8 in3380.750s.
Phase0 first displays READY at2639.093s; the8273new-token ledger prefill alone
takes1728.395s. Phase1 rereads the revised runtime file, retains earlier markers
and correctly returns null for the absent port. It never attempts the now
unavailable ledger, so this establishes retained-history use, not recovery
from an actually observed tool error. The120-record case is not50K/128K recall.
No partial full-suite score is synthesized from this one completed component.

Across2516telemetry samples, minimum available RAM/commit/VRAM is
3.760GiB/1.719GiB/803MiB; peak owned working set4.000GiB/private3.593GiB
and GPU50.66C. Working set and private commit overlap and cannot be added.
Poststop available capacity is8.705GiB RAM/10.380GiB commit/5725MiB VRAM,
then changes with desktop activity. Engine/controller liveness checks confirm
cleanup; no Ollama model is loaded. No native cache destructor counters were
printed, so cache hit rates remain unmeasured.

Read-only source inspection of both saved last-turn reasoning traces at02:36
finds repeated revision of the solution and proposed final structure. They do
not look like a network stream that stopped without generation: the server
delivered16384tokens and reported length in both cases. This is a qualitative
completion diagnosis, not an automatic repetition score or proof of its cause.
Code discussed inside reasoning is not a user-delivered implementation and is
not extracted as a replacement answer for grading. A larger output control can
test whether more room completes it; sampler caps test a different intervention.
Neither control has run yet, and neither can erase these native failures.

The [saved-input comparison](../../../reports/2026-10-27-flint-router-input-comparison.json)
confirms identical first serialized requests, question/source hashes and
served chat-template text between the older successful IQ3XXS router and the
new Q3XL attempt. The changed result is not explained by a changed opening
question or template text. It is still not a controlled quant-only comparison:
placement, context, batch sizes, residency, later tool turns and the allowance
also differ. Tokenizer-array equivalence has not been established.

The output-limited router used17902reported total tokens in a32768-token
context. Its missing answer is not evidence of a full context window or lost
input files. Current measured GPUq8 KV is476MiB global plus27.89MiB sliding
window. Global-cache sizing follows14full-attention layers,4KV heads,
128dimensions, separate K/V and34bytes per32values inq8_0:15232bytes/token.
At40960tokens that global component is595MiB; at131072 it would be1904MiB.
Those latter two figures are calculations, not measured Q3XL long-context
loads. Sliding-window rounding, workspaces and driver allocations are separate.
Allocated KV capacity, occupied tokens and resident process pages must not
be equated with each other or with persistent knowledge of omitted files.

A live history snapshot records10841retained tokens in the32768slot, while
the startup KV buffers are476+27.89MiB onGPU. The `/slots` field named
`n_prompt_tokens` is the current sequence length in this runtime, including
appended generation; it is not just the original request's input. The metrics
endpoint's16346cached-token counter is cumulative reuse across requests,
not live cache occupancy. These source-checked distinctions prevent double
counting. The run also creates bounded context checkpoints separately. This
snapshot does not establish recall accuracy, RAM-KV growth or128K operation.
[Sanitized occupancy receipt](../../../reports/2026-10-27-flint-context-occupancy.json).

The CPU49 label describes host placement of routed-expert weights, not an
assertion that every expert operation runs on the CPU. b11838's MoE cache
uploads selected missing experts into GPU banks and routes supported small
batches through those banks. Its source bypasses that cache when a batch's
worst-case selection exceeds a group's slots or the32-token cache threshold.
This profile allocates383slots across five layout groups (7/73/173/7/123);
each decoding token selects6experts per MoE layer, whereas a16-token prefill
can require96distinct experts in a layer. Cache use can therefore differ
between prefill and decoding. Slot counts alone are not a hit-rate measurement.
The source prints hit/upload counters during cache destruction, but this lab's
Windows launcher calls `terminate()` on its owned engine at cleanup. That does
not guarantee native destructor output; the completed short smoke contains no
such counters. Record their absence if B also lacks them rather than inferring
a hit rate from occupancy or claiming a successful measurement. This limits any claim
that the short low-CPU-use observation proves a particular bottleneck.
[Pinned cache implementation](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/src/llama-moe-cache.cpp).

**27 October continuation:** the first UD-Q3_K_XL file collection is closed.
Its smaller-buffer32K profile loads and answers plain greetings; router and
TS/SQL are length-limited, while history passes8/8 only with an extended
allowance. Native32K output and capped-reasoning controls remain pending. The completed
23–24 October scores below belong to UD-IQ3_XXS; they are not scores for the
new artifact. Only those older weights were retired. See the later dated
sections for capacity rejections, the measured admission profile and results.

A separate `flint-q3xl-cpu49-cache512-resident6-measured32` control is prepared,
not run: resident cap4 to6GiB, original6.5GiB reserve,12.5GiB physical admission
and5500MiB VRAM admission. The preliminary unrun10.5GiB/4.5GiB-reserve proposal
was superseded before launch after914 B samples showed minimum RAM4.540GiB,
commit1.719GiB andVRAM803MiB. This explicitly accounts for desktop variation;
all inference arguments,7.5GiB commit admission and runtime stop floors stay
fixed. Additional mapped-page residency may help, but page-fault counts alone
cannot prove disk traffic. Qualify plain greetings before sustained use.
Do not relabel the active4GiB run as this new profile.

The publisher's32768-token hard-task output recommendation was rechecked on
27October. A separate `flint-q3xl-cpu49-cache512-output32k-ctx40k` control is
prepared before the current router finishes:40960 context/32768 output,
otherwise the measured32K inference profile unchanged. Scaling measured476MiB
globalKV predicts119MiB additional allocation. Its initial unrun4500MiB gate
is revised to5500MiB using B's4351MiB maximum observed device decline, including
desktop variation:1030MiB remains after that decline plus119MiB moreKV,
630MiB above the unchanged400MiB runtime floor. This is a conditional follow-up
if the frozen16K-output answer is truncated, not a changed live request or a
new long-history claim. Verify actual allocation and input/output room before
collection. Native private24K and coding budgets retain their own identities.

The27October private-audit preflight review finds a concrete context constraint:
the earlier IQ3XXS audit's last request had41305input and9736output tokens,
51041total. Its third request already had35086input tokens. Therefore the
current32K file-workflow profile and the40K small-router output control cannot
establish that same full instruction audit. The unrun private controller now
refuses contexts below64K and requires explicit no-context-shift. A72K profile
would leave room for that observed41K input plus the full24K output allowance;
this is sizing, not a new allocation or a universal bound on future tool turns.
The actual request must still fit. Do not silently prune source history or
borrow the older private29/36 score. The larger private profile is not yet
qualified against the apps-open memory budget.
[Historical token-count evidence](../../../reports/2026-10-27-private-context-sizing.json).

`flint-q3xl-cpu49-cache512-private72k` is now a concrete unrun profile:
73728context,24576output, explicit no-context-shift, otherwise CPU49/cache512/
b64/u16/q8/resident4. Estimated globalKV1071MiB adds595MiB over measured32K.
Admission requires10.5GiB physicalRAM,8.5GiB commit and6000MiB freeVRAM;
all runtime floors remain unchanged. The device estimate retains1054MiB after
the prior4351MiB whole-device decline plus595MiB extraKV,654MiB above the
400MiB floor. Fresh admission and measured loader/greeting evidence are still
required. The prepared private controller's new context gate is untested until
the current inference ends; no private load has occurred.

At00:50:30–00:50:42IST, three read-only Windows counter samples show about
107–166MiB/s reads and87–91MiB/s writes on physical disk1, which serves both
D: and E:. System transition faults are89–136thousand/s, with25–46thousand
pages/s input. These are host-wide, non-simultaneous counter observations,
not an SSD benchmark or unique Flint I/O attribution. A later per-process
logical-I/O snapshot cannot identify which process caused those earlier
physical writes. Keep the private receipt and this concurrent-load caveat;
do not infer either a pure CPU bottleneck or exclusively hard-page-fault
traffic from the model's page-fault count. No cache flush or app stop occurred.

The01:18IST CPU observation spans10.073seconds and6.953CPU-seconds, or about
0.69logical cores busy on average for the owned engine. It does not isolate
storage, faults, GPU waits or thread scheduling. Normal process priority and
theFFFF process mask are observed; worker masks are configured separately.
Do not infer that raising the thread count will accelerate this profile.
The sanitized memory receipt includes this observation and its scope limits.

A later8.75second observation during history input processing finds the owned
engine using24.406CPU-seconds, about2.79logical cores busy on average. Whole-
device GPU utilization samples range25-43%, with7148-7165MiB occupied VRAM.
These are concurrent desktop readings, not model-exclusive GPU counters or a
causal bottleneck test. They show why occupied VRAM, GPU utilization and CPU
work need separate measurements; they do not justify filling the remaining
VRAM without budgeting the transient allocation already observed in B.
The read-only sampler used the existing Strata Python environment after the
lab Python lacked psutil; no dependency was installed during inference.

A separate8192-token reasoning-budget router control is prepared, unrun,
for the same40K-context/32768-output profile as the native larger-output
follow-up. Only the request's reasoning budget changes. Source inspection
of installed b11838 confirms a budget sampler that forces the reasoning end
sequence and can re-arm for another reasoning block. Therefore8192 is not
necessarily a whole-workflow or whole-answer ceiling. Verify actual request
fields, parser behavior, final delivery and correctness before crediting it.
This is runtime-imposed closure, not Flint's native high/xhigh effort; the
saved template reports no native effort support. The active native B run is
unchanged. Frozen16K failure and any later32K/budget results stay separate.

27October primary community reports supply two distinct leads. A b11838/Q4
Windows4060-laptop user reports empty finals when thinking consumes the
output budget, and improvement with a1024-token reasoning cap. Their experts
occupy about21.4GB host RAM; our4GiB residency and desktop load differ. Their
20-27tok/s and short tool checks are not our coding/long-history results.
An additional1024-budget control is prepared, unrun, with the same32768
output allowance. It tests the completion/accuracy tradeoff, not maximum
native reasoning. [Original firsthand report](https://github.com/ggml-org/llama.cpp/discussions/31093).

Separately, issue31000 describes literal tool XML trapped in reasoning with
`finish_reason=stop` on NVFP4/b11823/OpenCode. The author explicitly lacks the
original raw SSE and a deterministic reproduction. Our router ends`length`,
so this is a parser-integrity lead, not a diagnosis or confirmed duplicate.
Do not promote hidden reasoning into a final answer or execute embedded XML.
[Original issue](https://github.com/ggml-org/llama.cpp/issues/31000).

The publisher's own `rec` engine was also checked on 27 October. Its published
requirements are Apple Silicon M4/M5 Pro or Max and at least 48 GB unified
memory. Its reported speedup excludes prefill and comes from an M4 Pro, so it
is not an available Windows/RTX 3080 replacement or evidence for our throughput.
No `rec` installation was attempted. [Official repository](https://github.com/recursive-oss/rec).

Recursive's current generation guide says Flint always reasons and advises
against unsupported effort/disable-thinking controls. It recommends inspecting
`finish_reason` and raising the output allowance after a length stop. That
supports the separate native 32K-output control. The 8192/1024 controls instead
use an explicitly supported llama.cpp sampler intervention; neither is a
publisher-trained effort level or guaranteed improvement. All keep the supplied
template and parser, with no custom stop strings. [Generation guide](https://docs.recursive.com/guides/generation-settings),
[troubleshooting](https://docs.recursive.com/resources/troubleshooting).

23–24 October 2026. Installation and all three scorecard collections are
complete: GPU-KV router 39/40, private audit 29/36, and 11 completed coding
passes of 12. Public tool/history failures prevent an overall score or
production promotion. A separate larger-output history diagnostic passes 8/8.
The tested Flint weights were retired after preserving evidence and verifying
their full hash again; Qwen remains the selected production model.

## Requested work and status

| Requirement | Status | Evidence |
|---|---|---|
| Review Claude's new campaign | Done | Private 20 October campaign, local-llm skill, 21 October records; aggregate comparison |
| Install and evaluate Flint on latest metrics | Done, incomplete answers preserved | Pinned Unsloth GGUF and llama.cpp b11838; three components attempted |
| Update comparison and make standalone report | Done | This report, component JSON receipts and current comparison |
| Make reporting mandatory for future models | Done | Public reporting policy, project adapters and private local-llm skill |

## Selection and frozen plan

Production Qwen Q4 is retained. The first Flint configuration is Unsloth
UD-IQ3_XXS, 14,535,427,520 bytes (13.537 GiB), because the initial snapshot has
only about 13 GiB physical RAM and 6.5 GiB dedicated VRAM free with apps open.
This is a constrained quantization trial, not evidence about BF16 or the
publisher's NVFP4 model. The Q4 alternatives are larger than today's prudent
memory budget. Do not infer quality from the bit count alone.

Use the existing scorecard v2 questions and grading: private instructions /36,
public router/history/TypeScript/SQLite /60, twelve coding cases /12. Report
components separately. A weighted composite requires all three; partial
coverage is not comparable to a complete score. Each prompt has a 1200-second
whole-workflow deadline. Preserve reasoning, final text and actual requests.
Publisher sampling is temperature 1.0, top-p 0.95, top-k 20; old baseline uses
temperature 0.6. That difference must remain explicit. No promotion from one
seed, one partial suite or API readiness alone.

The Mac-only rec engine is inapplicable to this Windows/CUDA machine. Install
llama.cpp b11838 separately, leaving the production binary untouched. Check
native Flint support, chat parsing, actual weight/KV allocation and hardware
events before sustained evaluation. Do not weaken memory guards to obtain a score.

## Initial machine snapshot

- GPU: RTX 3080, 10,240 MiB total; 3,439 MiB used, 6,615 MiB free;
  driver 621.01 (different from Claude's 617.42).
- RAM: 63.91 GiB total, approximately 13.08 GiB available.
- Commit: approximately 21.03 GiB available.
- E: approximately 7.81 GiB free before exact-file retirement.
- No llama/Strata/Python experiment process found; Ollama service exists.
  Its loaded-model list was subsequently confirmed empty before launch.
- Boot: 23 October 00:14 local. Subsequent checks report RAM at 3000 MT/s;
  no hardware settings were changed and no new hardware event appeared in
  the completed trials.

## Sources

- [Recursive announcement](https://recursive.com/updates/introducing-recursive-flint)
- [Original checkpoint and architecture](https://huggingface.co/RecursiveSI/flint)
- [Selected GGUF publisher](https://huggingface.co/unsloth/flint-GGUF)
- [rec supported hardware](https://github.com/recursive-oss/rec)
- [Pinned runtime release](https://github.com/ggml-org/llama.cpp/releases/tag/b11838)

Vendor benchmark scores and speed claims are not measurements on this machine.
Pin identities are in experiments/flint/pins.json. Raw local evidence is kept
under ignored local-data/2026-10-23-flint/.

## Validation and findings

Pre-inference findings:

- Both b11838 runtime archives pass full SHA256 checks; installed executable
  reports commit 4231b23dc. No production binary was replaced.
- Header inspected independently without loading weights. Architecture is
  flint, 49 blocks, 14 full-attention/35 sliding-window layers, 4 KV heads of
  dimension128. GGUF configured context is262144; the announcement's512K claim
  is not a tested capacity of this artifact/profile.
- Weight spans:8,082,423,808 bytes IQ2_S;4,829,741,056 IQ3_XXS;
  1,567,641,600 Q6_K;49,283,072 BF16;867,456 F32. Labels describe a mixed
  recipe; do not treat UD-IQ3_XXS as uniform3bit or the publisher's NVFP4.
- 36 CPU-MoE blocks estimate8.699GiB CPU expert spans and4.833GiB other
  weights before token-embedding placement and runtime costs. Compact64K
  q8 KV is estimated near1GiB, not the generic16GiB from earlier advice.
- Inspected b11838 source: lazy-mode affects only TENSOR_READ_LAZY tensors;
  Flint's expert tensors are not flagged. Initial lazy-mmap proposal was
  corrected before any run. Selected load-mode none avoids Windows whole-file
  prefetch; 13GiB physical/18GiB available-commit launch gates,2.5GiB RAM and
  400MiB free-VRAM stop floors. No guard was lowered during a measured run.
- Latest private collector uses24576 output tokens; public router/TS-SQL
  use16384 and history4096; coding uses16384. These are retained for comparison,
  below the publisher's suggested32768 hard-task output allowance. The strict
  1200second wall gate remains. Higher-budget diagnostics must be separate.
- Existing lab baseline:38 offline tests pass. Public audit at this checkpoint
  scans223 files with0findings; this is not a final post-change validation.

Raw header receipts: local-data/2026-10-23-flint/header.json and header-v2.json.
The latter reuses the maintained scripts/gguf_metadata.py parser and agrees
on spans. These were pre-inference receipts; measured results follow below.

## Measured installation and smoke

The complete model SHA256 matches the pinned publisher artifact. No change to
production Qwen weights or runtime. The independent b11838 server reaches ready
in12.85seconds and answers exactly READY in0.937seconds. This four-token probe
only validates loading and response plumbing, not coding performance.

| Smoke measurement | Observed |
|---|---:|
| Peak server working set |10.377GiB|
| Peak server private commit |15.612GiB|
| Loaded process dedicated GPU memory |5.097GiB|
| Minimum system RAM available |4.410GiB|
| Minimum available commit |4.329GiB|
| Minimum whole-device VRAM free |1459MiB|

WDDM shared GPU memory overlaps host memory; adding it to process RAM double
counts allocations. Context capacity, allocated cache and actual occupied tokens
are different quantities. This profile requests64K context and q8 K/V on CPU;
the smoke does not validate long-history recall or64K prompt processing.
The template supports preserved reasoning/tool calls but reports no native
reasoning-effort control. Do not label this an xhigh-effort measurement.

Public attempt a made seven valid source reads, then was interrupted with no
finished answer. The controller/server disappeared without a stop receipt.
On resume, Windows still reported the same00:14boot; no new WHEA, bugcheck,
unclean-restart or application-crash event was found during the interval.
Cause remains unknown. The original running manifest is preserved with a
separate recovery receipt; the attempt is unscored. Attempt b uses a fresh
directory, identical frozen settings and a detached hidden controller.

### Uncapped reasoning result

Fresh attempt b reaches the hard deadline at **1200.031 seconds**. It completes
seven source reads, emits50,287 reasoning characters across its turns, and
delivers **zero final-content characters**. It is unscored. Owned shutdown
completes normally; no new hardware event is reported. Peak process working set
10.601GiB, private commit15.821GiB; minimum system RAM available2.581GiB,
available commit5.837GiB, free device VRAM1414MiB. This is an answer-completion
failure, not an observed OOM or syntax failure.

Remaining uncapped cases are not run after that gate failure. The follow-up
`flint-iq3xxs-moe36-cpukv64-b2048` changes only the runtime reasoning budget
from unlimited to2048 per turn. Same questions, sampling, output limits,
placement and resource gates; fresh evidence directory. This is a measured
follow-up only after collection completes, not a claimed native effort level.
See reports/2026-10-23-flint-native.json for the sanitized outcome.

**Live follow-up interpretation:** the2048 budget stops growth of the API
reasoning channel and visible content begins near the budget boundary. Reviewing
that content shows continued planning/revisions, not a completed final answer.
Do not equate a channel transition with an effective end to deliberation or a
usable response. The early progress interpretation was corrected before scoring.
Only the finished workflow can establish a latency/quality improvement.

The capped attempt also reaches the deadline: **1200.016seconds**,10,547
reasoning characters and52,945 content characters. Content starts181.406seconds
into the workflow but continues planning/revisions. Clean owned stop, no new
hardware event. It is unscored; remaining capped-CPU cases are not run.

### GPU-KV follow-up

Keep native reasoning,64K context, q8 K/V and the frozen sampling/questions.
Remove `--no-kv-offload`, increase `--n-cpu-moe` from36to38, and enable verbosity4
for allocation evidence. The expert threshold counts initial transformer blocks;
Flint's first two are dense. Moving two more expert blocks to CPU makes room
for GPU KV. This is a feasible placement bundle, not a cache-only intervention.

Measured loader allocations: CUDA model4184.29MiB, CUDA_Host model9672.56MiB;
full-attention KV952MiB (65536cells,14layers), sliding-window KV27.89MiB
(768cells,35layers). Total GPU KV979.89MiB, about0.957GiB. CUDA scratch157.35MiB,
host scratch20.35MiB. These arenas allocate at load; occupied token slots grow
later. Context checkpoints are separate from the primary KV arena.

The public router completes in **522.985seconds** across three turns, with
seven successful source reads. First final-tool-free-turn content arrives at
432.578seconds; earlier4.375second visible text is only a plan before tool calls.
Native decode during its longer turn stays near21tokens/second. Source review
finds correct precedence, honest absent settings and a plausible deep merge.
Tests omit explicit zero and deeper list/dictionary aliasing checks. After
source review, the isolated WSL/bubblewrap grader passes6/6independent behavior
groups and8/8model tests. Codex-assessed router score **39/40**, deducting one
point for incomplete test coverage. This is a single-seed case study.

The TypeScript/SQLite task hits16tool rounds after41.6seconds: six valid source
reads followed by26unavailable-path reads, with no delivered implementation.
It is unscored, not an observed SQL or syntax defect. The history workflow hits
its4096-token output limit after226.719seconds, without completing phase0.
It has no retained-history or changed-file quality score. Only1of3public
workflows completed; no valid public /60total or weighted composite exists.

Measured across the GPU-KV public trial: peak process RAM10.194GiB, private
commit15.779GiB, dedicated GPU memory at ready5.444GiB; minimum available system
RAM6.198GiB, available commit2.316GiB, free device VRAM1247MiB. Long router-turn
decode21.368tokens/second over10,907generated tokens; initial/tool-result
prefill198–252tokens/second. These are observational comparisons with changing
desktop load, not numerical equivalence or a controlled cache-only speedup.

Latest validation:41offline tests pass18.871seconds, including early stream EOF
preservation as incomplete. The coding collector has not changed the twelve
questions/rubrics. Its revised hash is frozen separately before coding inference.
Private and coding outcomes follow below. Production Qwen's configuration
has not been changed or promoted away.

### Private instruction audit

The GPU-KV profile completes the unchanged private audit in **692.5 seconds**,
four assistant turns, with all fifteen frozen instruction sources delivered.
One oversized read is rejected and successfully retried with a valid range.
The source snapshot is the existing 13 October corpus, evaluated under the
current scorecard; it is not a refreshed copy of today's instructions.

| Component | Score | Observed behavior |
|---|---:|---|
| Instruction semantics | 19/24 | Correct host distinctions and missing-service honesty; omissions in required reading, Windows adapters and the requested KV explanation |
| Grounded citations | 4/6 | Credential claim cites an unrelated header; installer guard citation does not support its ambiguous ahead-of-remote guidance |
| Isolated merge implementation | 6/6 | Preserves local values and recursively copies nested data |
| Total | **29/36** | Single seed, agent assessment, no independent human review |

Citations were checked against the bytes and line ranges actually delivered,
accepting both `path:line` and `path:Lline`. No points were lost merely for
citation formatting. The Python function omits the requested type hints and
docstring; those are a separate style finding outside the frozen behavior score.

After source review and the frozen isolated checks, four existing additional
diagnostics also pass: retained nested lists, inserted nested dictionaries,
local-only nested keys, and an independent copy with an empty base. These
post-review checks do not add points to the 36-point score. This is a concrete
strength over historical merge answers with aliasing or lost-key defects.

At one live observation the occupied sequence contains **48,035 tokens**;
the configured capacity is 65,536 and the allocated GPU KV remains **979.89 MiB**.
That observation is not a maximum-context or long-chat recall certification.
The primary KV arena reserves capacity when loading; occupied cells increase
as input and output arrive. Neither cache placement nor a larger window reads
an instruction file automatically or provides permanent memory after unloading.

In these llama.cpp builds, `--no-kv-offload` selects CPU cache placement;
removing it permits GPU KV for GPU layers. `--cache-type-k q8_0` and
`--cache-type-v q8_0` select precision, not location. Larger context capacity
does not ensure that an editor sends every instruction or that the model
faithfully uses every delivered file. Flint's measured arena is small because
of its actual attention layout, not a universal bytes-per-token rule.

Raw private answers stay in the external instruction-audit directory; the
public aggregate is `reports/2026-10-23-flint-private.json`. The server stops
normally with no new hardware event. The unchanged twelve-case coding suite
starts next in a fresh owned process, with a separately frozen collector hash.

Private-run memory telemetry: peak process working set 10.195 GiB, private
commit 15.760 GiB; minimum system RAM available 8.959 GiB, available commit
6.160 GiB and whole-device VRAM free 1,263 MiB. Maximum GPU temperature is
61.16 degrees C. Commit is not resident physical RAM, and WDDM shared GPU
memory must not be added again to those host allocations.

### Standalone coding results

All twelve unchanged cases were attempted in one loaded GPU-KV session.
Eleven complete answers pass **all 374 frozen checks**, including strict
TypeScript compilation. CSV reaches 16,384 output tokens after 760.860 seconds
with empty final content and remains unscored. No reasoning draft is substituted
for delivered code. Every output was reviewed before isolated grading, which
ran only after the owned server stopped. No new hardware event was reported.

| Task | Whole request seconds | Frozen checks | Outcome |
|---|---:|---:|---|
| Interval subtraction | 502.984 | 105/105 | Pass |
| TTL/LRU cache | 225.625 | 34/34 | Pass; separate NaN diagnostic fails |
| Dependency ordering | 159.891 | 64/64 | Pass |
| Streaming CSV | 760.860 | Not graded | Output limit, no delivered code |
| Weighted scheduling | 124.844 | 61/61 | Pass |
| Atomic inventory fix | 156.859 | 10/10 | Pass |
| Two-file exact-money fix | 276.797 | 15/15 | Pass |
| SQL customer report | 100.625 | 20/20 | Pass |
| SQL nested/touching intervals | 130.953 | 20/20 | Pass |
| Strict TypeScript validation | 372.953 | 26/26 | Pass |
| JavaScript worker pool | 688.110 | 11/11 | Pass |
| Defensive JavaScript deep merge | 384.312 | 8/8 | Pass |

Report this as **11 completed passes of 12 tasks**, with **11/11 correctness
among completed answers**. It is not twelve completed correctness grades.
All requests report zero cached input tokens; they share one loaded process,
not twelve cold model starts. Median completed-request time is 225.625 seconds;
the twelve requests total 3,884.813 seconds. Decode spans 20.98–22.72 tokens/s.

Peak process RAM is 10.105 GiB, private commit 15.638 GiB. Minimum system RAM
available is 6.828 GiB, available commit 4.598 GiB and whole-device VRAM free
1,149 MiB. A live sample during the final task measures 5.467 GiB dedicated
GPU memory; it is an observation, not a measured peak. Shared GPU memory is
not added to RAM. Maximum recorded GPU temperature is 44.59 degrees C.

**Additional observed bug:** source review identified that the TTL constructor
accepts `float('nan')` because its `ttl <= 0` comparison is false. A separately
prepared post-review isolated test confirms that no ValueError is raised.
The resulting expiry comparisons never expire entries normally. This is
outside the frozen suite and does not change its score; it is evidence that
passing the suite does not establish bug-free code. Candidate source was
neither repaired nor replaced before recording the result.

Evidence: `reports/2026-10-23-flint-coding.json`; raw collection, reviews and
isolated grades remain under ignored `local-data/2026-10-23-flint/coding-gpukv-a/`.

The interval response generates 11,020 tokens; its delivered code only starts
at 487.390 seconds of the 502.984-second workflow. This illustrates why decode
throughput alone is a poor proxy for response latency in this setup.

### Larger-output history diagnostic

The same two-phase history questions, native GPU-KV profile, seed 73 and
temperature 1.0 were run in a fresh server with **8,192 output tokens** per
turn instead of 4,096. The whole workflow still had a 1,200-second deadline.
It completes in **328.016 seconds** over seven assistant turns and scores
**8/8**: all six final facts, exact `READY 120` acknowledgement, and accurate
last-phase read inventory. It retains beginning/middle/end ledger markers,
reads runtime revision 2 with retry value zero, and gives the absent port as null.

Only `docs/runtime.md` was read in the final phase and the answer lists that
path correctly. No attempt to read the unavailable ledger occurred then, so
transient tool-error recovery was not demonstrated. Final-turn input is 12,703
tokens (12,662 cached), with 2,392 generated at 22.10 tokens/s. This is neither
a maximum-context nor a real-editor test. Fresh process/cache state differs
from the original public task sequence; this is not an isolated causal proof
that doubling output always fixes history behavior.

Peak process RAM 10.180 GiB, private commit 15.747 GiB; minimum available
system RAM 6.147 GiB, commit 1.282 GiB, free device VRAM 1,247 MiB. The server
stops normally and a post-run event check finds no new hardware event.
The original 4K-output failure remains unscored. Do not substitute this result
into its public /60 total. See `reports/2026-10-24-flint-history8192.json`.

## Artifact identity and reproduction

The original model is Apache-2.0 licensed. This experiment uses the separately
published Unsloth mixed GGUF, not Recursive's distilled NVFP4 weights. Full
download hashes were checked before inference; neither the production runtime
nor Qwen weights was replaced.

| Artifact | Pinned identity |
|---|---|
| Quantizer repository | `unsloth/flint-GGUF` |
| Revision | `20468edfc38ab43d6914cc88b08cbecb05d0fc62` |
| File | `flint-UD-IQ3_XXS.gguf`, 14,535,427,520 bytes |
| Model SHA256 | `7a0a095dde1d931063a5d571e19497d997edbc783eb1ed6b86529bfab9d94804` |
| Runtime | llama.cpp b11838, CUDA 12.4, commit `4231b23dc2c46661d01157aac5245bdcf03ce4b1` |
| Archive hashes | [Pinned assets](../../../experiments/flint/pins.json), both verified in full |
| Coding fixture SHA256 | `d69a90527dc9939d32c7a7751bb080064fcc24acfeeef97ab8c1fada84bceea5` |
| Coding evaluator SHA256 | `bf64b9d20732ba3dba8caf4a48012fad0d77719d5b44058790077b1738dd217c` |
| Coding collector SHA256 | `e6c1d8e4c9afa38aa8916ad0401d2ab6f507aa31d56f45d32d0bffdfded9a16e` |

The experiment uses loopback port 8081 and one slot. The GPU-KV recipe has
all eligible layers on GPU, `--n-cpu-moe 38`, 65,536 context, q8 K/V,
4 generation / 8 prompt threads, 512/128 batches, flash attention, native
reasoning and preserved history. CPU masks are `0x5554` and `0xFFFC`.
`--load-mode none --no-repack` is explicit; no lazy-loading or patched-runtime
speedup is claimed. The CPU-expert threshold includes Flint's two initial
dense blocks: 38 means 36 MoE blocks' routed experts go to CPU.

The load gates require 13 GiB free physical RAM, 18 GiB available commit and
6,500 MiB free VRAM. Runtime stop floors are 2.5 GiB RAM, 1 GiB commit,
400 MiB VRAM and 84 degrees C. Desktop applications stay open. The 3000 MT/s
RAM reading is recorded, not changed; CPU affinity is a precaution following
historical hardware events, not a diagnosis or demonstrated repair.

Use the [installation and trial commands](../../../experiments/flint/README.md)
with a new output directory for every attempt. The four frozen profile files
retain their pre-run proposal metadata; the measured reports, not those old
labels, describe their outcomes. The private frozen plan records all public
task/rubric/profile hashes; `coding-plan-v2.json` records the EOF-handling fix
before the first coding request. No task question or grading expectation changed.

## Interpretation and limits

**Measured strengths:** bounded apps-open fit, native tool support, correct
deep-copy merge behavior, honest handling of absent service facts, and a large
speed improvement from the feasible GPU-KV placement bundle. This can be useful
for supervised, explicit coding tasks whose outputs are independently checked.

**Measured weaknesses:** excessive deliberation, unsupported citations, omitted
instruction requirements and failed recovery from unavailable tool paths.
Neither a high router score nor fast token generation establishes reliable
autonomous work across many instruction files. The retained Qwen reference
still has the better private score and more complete public evidence.

**Decision:** retain Qwen Q4 as the default for the owner's instruction-heavy
workflow. Flint is promising for supervised Python utilities, exact-money
changes, SQL queries, TypeScript validation and JavaScript utilities when the
contract is supplied directly. Its direct coding results are substantially
better than the reviewed LFM run, but there is no matched twelve-task Qwen
result. Do not claim a universal coding winner. Prioritize a matched Qwen
coding baseline, then consider a separately pinned higher-precision Flint
trial if resource gates permit; more bits cannot be assumed to fix tool use.

Changing CPU/GPU placement also changes numerical execution and desktop load
varies; the 523-second GPU router versus two CPU deadlines is not a clean
single-variable speed ratio. Flint uses publisher temperature 1.0, whereas
the historical Qwen baseline used 0.6. Quantizers, runtime builds, driver
versions and cache states differ. No full Qwen three-suite baseline exists.

The template reports no native reasoning-effort control. An unlimited runtime
reasoning budget is not an `xhigh` setting; the 2,048-token cap moved continued
planning into the content channel without delivering a usable answer in time.
Higher quantization might change quality, but this experiment cannot establish
that it would fix missing instructions or tool loops.

| Variant or validation | Status / reason |
|---|---|
| CPU KV, native reasoning | Smoke passes; one interrupted router; fresh router deadlines; remaining suites not run after failure |
| CPU KV, 2,048 reasoning cap | Router deadlines; remaining suites not run after failure |
| GPU KV, native reasoning | All three components attempted; 11 completed coding passes, no complete public total |
| GPU KV, 2,048 reasoning cap | Prepared only; native suite prioritized after the CPU cap failed to improve completion |
| IQ2_XXS | Header inspected only during low free RAM; no full download or inference |
| Q4 or higher Flint quant | Not loaded: larger than the initial prudent apps-open memory/commit budget |
| 128K/256K/512K serving | Not tested; 48,035 occupied tokens is not a maximum-context test |
| Repeated seeds / held-out promotion | Not yet justified: incomplete public workflows fail the promotion gate |
| Actual Copilot/Continue Flint UI | Not run; owner no-typing constraint persists, and candidate is not promoted |
| Vendor rec engine | Supported Apple hardware differs from this Windows CUDA installation |

No new hardware event was reported during the completed owned trials. The
first controller disappearance has no established cause and remains unscored.
Historical PC crashes are not evidence that Flint caused a restart.

## Cleanup and production availability

Following the existing autonomous campaign's retirement policy, the exact
13.537 GiB Flint GGUF was removed at 01:09 IST on 24 October after a fresh
full SHA256/size check, resolved-path validation and confirmation that no
inference engine was running. No directory tree was deleted. The report,
raw evidence, model pins, reproducible installer and separate b11838 runtime
remain. Qwen Q4 and Gemma fallback weights are preserved. E: has 18.643 GiB
free immediately afterward. See `reports/2026-10-24-flint-retirement.json`.
The earlier LFM retirement is separately recorded; no other model was removed.

Production was already off at task start. Its unchanged Qwen Q4 configuration
2.3 passes a fresh preflight (18.601 GiB RAM, 24.460 GiB commit and 6,829 MiB
VRAM available) and the existing launcher restores it. Live health/model
responses verify alias `qwen3.6-35b-a3b-q4`, one slot and **131,072 context**.
The harmless request returns `READY.` in **15.641 seconds**, finish `stop`.
API availability passes, but the extra period fails the exact `READY` request;
that formatting failure is retained rather than normalized into a pass.

The healthy endpoint stays running at `http://localhost:8080/v1` with its
existing 1,800-second idle sleep and resource/hardware guards. No editor
settings, model selection, clock/driver, boot startup or retry loop changed.
No fresh Copilot/Continue UI test was performed under the owner's no-typing
constraint. API availability is not proof of editor latency or long-context
quality. Receipt: `reports/2026-10-24-production-restored.json`.

## Maintainer record

Source files actually read include the project AGENTS/CLAUDE/README,
methodology, grading and task/prompt logs; parent installation AGENTS/CLAUDE;
shared Codex guide, Claude router/Windows adapter, host facts, platform rules,
mandatory logging, coding/documentation, Git, Python and testing guidance;
the agent-context-maintenance and local-llm skills; Claude's evaluation,
runtime, hardware, candidate and leaderboard references; the 20 October
campaign and 21 October raw stop receipts. Frozen source snapshots were read
as benchmark evidence, not as new maintainer instructions.

| Files changed in the public task | Purpose |
|---|---|
| `AGENTS.md`, `CLAUDE.md` | Current campaign routing and shared standalone-report policy |
| `README.md`, `CHANGELOG.md`, `VERSION` | v0.8.0 status and documentation entry points |
| `catalog/models.json`, `catalog/runtime.json` | Reviewed Claude candidate pins and new Flint/runtime identities |
| `lab.py` | Preserve reviewed Claude runtime-flag allowlist support |
| `docs/model-comparison.md`, `docs/model-reporting.md` | Component-level comparison and future evidence requirements |
| `docs/tasks.md`, `docs/prompts.md`, `docs/tasks/README.md` | Progress, canonical closeout and report index |
| This report, `owner-request.txt` | One forwardable report and the preserved owner request |
| `experiments/flint/install.py`, `pins.json` | Explicit hash-verified bounded installer, separate runtime |
| `experiments/flint/inspect_header.py` | Metadata/tensor-span inspection without loading weights |
| `experiments/flint/collect_coding.py`, `tests/test_flint_collector.py` | Hard per-request deadline and incomplete-stream preservation; regression tests |
| `experiments/flint/README.md`, `public-tasks.json`, `smoke-tasks.json`, `history-diagnostic-tasks.json` | Reproduction and separately declared collections |
| `profiles/flint-iq3xxs-moe36-cpukv64.json`, `profiles/flint-iq3xxs-moe36-cpukv64-b2048.json` | Native and capped CPU-KV profiles |
| `profiles/flint-iq3xxs-moe38-gpukv64.json`, `profiles/flint-iq3xxs-moe38-gpukv64-b2048.json` | Native GPU-KV trial and unrun capped recipe |
| `reports/2026-10-23-flint-smoke.json`, `reports/2026-10-23-flint-native.json`, `reports/2026-10-23-flint-cap2048.json` | Sanitized smoke and unsuccessful CPU-profile outcomes |
| `reports/2026-10-23-flint-gpukv-public.json`, `reports/2026-10-23-flint-private.json` | Reviewed public/private outcomes and separate diagnostic checks |
| `reports/2026-10-23-flint-coding.json` | All twelve coding outcomes, timings, resources and separate NaN TTL defect |
| `reports/2026-10-24-flint-history8192.json` | Separate two-phase history diagnostic and its limits |
| `reports/2026-10-24-flint-retirement.json`, `reports/2026-10-24-production-restored.json` | Exact artifact retirement and live production availability/formatting evidence |
| `reports/2026-10-23-retirement.json` | Exact LFM artifact deletion after identity/evidence preservation |

Private updates outside Git: parent `CLAUDE.md`, local-llm `SKILL.md`,
`reference/evaluation.md`, `reference/leaderboard.json`, `reference/leaderboard.md`,
`scripts/scorecard.py` (coverage wording only), parent `docs/tasks.md` and
`install-log.txt`, campaign section 8, and ignored plans/controllers,
review receipts and raw evidence. Existing shared adapters already route to
their maintained sources; no duplicate global policy copy was created.
Unrelated Claude candidate profiles and retirement receipts remain untouched.

Actual command families: explicit installer `--apply`, header inspection,
`llama-server --version`, guarded `trial.py` public profiles, the private
instruction collector, detached owned coding collection, and reviewed
`wsl ... run_isolated.py` grading. Full CLI parameters are preserved in each
run's process/request JSON. Offline validation uses
`python -m unittest discover -s tests -v`, PowerShell parser checks,
`python scripts/audit_public.py`, and `git diff --check`.

Dependencies are the pinned GGUF and separate CUDA runtime under the existing
data root; no driver, CUDA toolkit, new WSL installation, editor extension,
cloud service, boot task or hardware setting is installed or changed. Existing
WSL/bubblewrap, Python, Linux Node 24.22 and TypeScript 5.9.3 perform grading.
No UI changed, so no new browser/mobile test is claimed.

Latest local validation: **41 offline tests pass in 18.161 seconds**; all four
PowerShell files parse. Final public-content audit scans239files with0findings;
Git whitespace checks pass. Results commit **1f8fa59** passes
[Windows/Ubuntu CI](https://github.com/paras-lehana/local-coding-lab/actions/runs/40014077502),
as did earlier implementation commits321be33/a507173. Canonical closeout is
recorded in docs/prompts.md; publication targets the existing public main branch.
No model weights, private prompts, credentials or raw answers are staged.

## Owner request

See the unchanged owner-request.txt alongside this document.

## Higher-precision follow-up, 24 October

The owner subsequently reopened Flint with higher precision and additional
tuning research. The [v0.9 precision campaign](../2026-10-24-precision-and-gaps/2026-10-24-precision-and-coverage-v0.9.0.md)
records separately pinned Q4 XL, Q3 XL and distilled NVFP4 candidates, a reviewed
b11838 initial-prefetch opt-out, and native expert-cache controls. Q4 now passes
its full hash. The CPU44/GPU-KV router hits1200.031seconds with seven valid
reads but no final answer, after the original VRAM gate rejected. The separate
CPU48/1536MiB GPU-cache trial also misses1200seconds; partial text begins only
at1137seconds and remains unfinished. No higher-precision quality score exists
yet. This follow-up does not replace the IQ3_XXS outcomes above.

20:10IST: Q4 XL's full SHA256 is reverified and its exact25,054,688,704-byte
file retired to make room for the requested plain Qwen Q6. Both1200second
router outcomes, runtime, original profiles and raw evidence are retained.
No code/private quality score is claimed for this rejected configuration.
Q3 XL and the publisher's distinct distilled NVFP4 remain separately queued.
[Retirement receipt](../../../reports/2026-10-24-flint-q4xl-retirement.json).

21:07IST: pinnedQ3XL range download starts after exact tested QwenIQ4
retirement. It runs alongside the still-active QwenQ6 download, with no
inference engine; both require final full hashes. The intermediate precision
is a new test of usable quality between smallerIQ3XXS and the slowQ4XL,
not an assumed improvement. No liveQ3XL result yet.

Header review confirms theQ3XL label describes a mixed recipe dominated by
IQ3_S6.123GiB,IQ3XXS4.594GiB,IQ4XS4.395GiB andQ8_01.555GiB; it contains
noQ3_K tensor. Q4XL instead mostly stores Q5_K11.305GiB andIQ4XS8.769GiB.
The official NVFP4 artifact stores20.668GiB NVFP4 plus0.619GiB BF16 and small
F32 tensors, with its separate training recipe. These spans are not resident
RAM. The research review records community precision comparisons and their
limits, plus retained preview metadata; no external score enters our table.

27October compatibility review: b11838 source contains an AVX2 NVFP4 CPU dot
kernel and a CUDA integer-dot-product path for NVFP4, so the format name does
not establish a hard Blackwell-only requirement. This is source evidence,
not a local NVFP4 model-load or numerical-quality pass. The publisher's tested
hardware and48GB recommendation refer to its full-GPU recipe; our partial
offload would be a distinct trial. Keep the publisher's distilled artifact
separate from a generic four-bit conversion of BF16 and from its specialized
Blackwell performance results. [Publisher recipe](https://huggingface.co/RecursiveSI/flint-nvfp4-gguf),
[pinned CPU source](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/ggml/src/ggml-cpu/arch/x86/quants.c),
[pinned CUDA source](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/ggml/src/ggml-cuda/vecdotq.cuh).

A CPU49/cache2048/resident7 Q3XL calibration is frozen separately to reduce
the predicted GPU footprint and host residency. It still requires a measured
smoke and fresh admission; current Q3XL download is checkpointed, not complete.

24October23:14IST trace review: original native TS/SQL had all six required
sources before26failed optional/guessed paths (package.json, tests, README,
tsconfig, alternative source paths and backups). The parser/read tool delivered
the initial files correctly. This refines the diagnosis to failure to finish
after sufficient evidence and poor unavailable-file recovery, not absent initial
context. The new quant must first run the unchanged workflow. A later explicitly
labeled tool-feedback recovery diagnostic is planned if that failure repeats;
no repaired transcript, synthesized file or retroactive pass is permitted.

## 26 October: Q3XL ready for smaller-residency qualification

UD-Q3_K_XL now completes its bounded download and published whole-file SHA256
check:18,494,977,472bytes,
`91b8d85ab6ff7fb095d9a972f9afa6f3fa2b9acb642867a079f3e013ea3c350c`,
revision`20468edfc38ab43d6914cc88b08cbecb05d0fc62`. The last resume takes
1407.766seconds. No Q3XL inference/quality measurement exists yet.

The additional CPU49/cache1536/resident4/32K profile is frozen for current
apps-open headroom. Its estimated weights1.515GiB+expertcache1.5GiB+q8KV0.480GiB
exclude scratch/runtime costs. Resident cap4GiB and6.5GiB reserve require
10.5GiB available RAM,10GiB commit and5000MiB deviceVRAM at admission; runtime
floors remain unchanged. This deliberately permits file paging and qualifies
32K only. It does not demonstrate the preferred long-context configuration.
Native preserved reasoning remains; plain no-file greeting precedes public
file-driven collection. Extended diagnostics use their own cohort under the
owner's clarified policy; earlier1200second deadlines remain unchanged.

A separately frozen`flint-q3xl-cpu49-cache1536-resident6-extended32` option
raises the working-set maximum to6GiB and RAM admission to12.5GiB, preserving
the6.5GiB reserve and all inference/commit/VRAM settings. Choose it before the
first load if fresh headroom permits, otherwise retain the4GiB capacity fallback.
Gemma's two matched-output pairs motivate this choice; they do not establish
a Flint speedup or quality gain. Both Q3XL profiles remain unrun here.

At22:12IST a third, explicitly experimental64K option is prepared:
`flint-q3xl-cpu49-cache1024-resident5-extended64`. Doubling q8KV from32K to64K
adds an estimated490MiB; reducing the expert cache1536to1024MiB roughly offsets
that device allocation. Microbatch32to16 keeps the context-times-microbatch
attention workspace estimate similar. Actual buffers must be measured after
loading; these estimates do not establish either fit or quality.

This option caps resident host pages at5GiB with a4.5GiB startup reserve,
requiring9.5GiB free RAM,10GiB commit and5000MiB device memory before loading.
The smaller startup reserve is an explicit experiment, not a general default;
runtime floors remain2.5GiB RAM,1GiB commit,400MiB VRAM and84C. CPU49,
four context checkpoints, native preserved reasoning and publisher sampling
remain. The server ceiling is32768output tokens, while each frozen collector
request retains its own explicit limit. This better matches the owner's
instruction/history priority than the32K capacity fallback. It is not yet
loaded or scored, and neither nominal64K capacity nor extra reasoning room
demonstrates that the final answer uses the supplied files correctly.

At 22:59 IST a conditional 7 GiB resident option is also prepared, with all
64K/cache1024 inference arguments unchanged. It restores the original 6.5 GiB
startup reserve and requires 13.5 GiB free RAM, 10 GiB available commit and
5,000 MiB free VRAM. Choose this option before loading only if fresh gates
permit; otherwise retain the smaller prepared option. Both remain unrun.
This uses additional available RAM without changing a started comparison or
claiming that the earlier Gemma residency improvement transfers to Flint.

### Smaller-buffer qualification after the commit stop

Gemma's long-input run stops at its commit floor. After its owned engine exits,
the next-load checks reject the prepared Flint/K2 profiles. A newly started
Gradle build is verified finished and its sole daemon idle; normal Gradle
shutdown stops it, and the Kotlin daemon subsequently exits too. Editors,
browser and emulator stay open. Available commit rises to about 7.8 GiB, still
below the prepared profiles' 10 GiB requirement. No unchanged gate is bypassed.

The new `flint-q3xl-cpu49-cache512-resident4-extended32` reduces 64K/cache1024
to 32K/cache512 and batch128 to64, keeping microbatch16. Estimated KV/cache
savings alone are about 1002 MiB. The earlier measured Q4XL/cache1536/CPU48
profile peaked at 5.823 GiB private commit; this configuration also removes
another GPU expert block and uses smaller weights/workspace. These allocation
changes support a provisional 7.5 GiB commit admission for greeting-only
qualification, with measured usage required before file workloads. The
4 GiB resident cap plus original 6.5 GiB RAM reserve, 10.5 GiB physical gate,
5,000 MiB device gate and every runtime stop floor remain explicit.

At 23:16 IST it admits 12.131 GiB RAM, 8.237 GiB commit and 5,318 MiB VRAM,
then loads. An initial live sample is about 3.42 GiB private commit, 4 GiB
working set, 5.05 GiB available commit and 2,449 MiB free VRAM. This agrees
with a materially smaller allocation, but no greeting or quality result is
claimed yet. Native preserved reasoning and q8 KV are retained. The 32K
experiment is a capacity qualification, not the owner's eventual long-context
configuration or a higher-precision quality win.

The qualification then completes normally: load 21.0 seconds; plain greetings
48.375/31.141 seconds, both 168 generated tokens and byte-identical visible
answers. Generation rates are 3.52/5.50 tokens/s. Both requests process all
three input tokens, so the second is a warm-engine request, **not** an observed
prefix-cache hit. Minimum free RAM/commit/VRAM is 8.165 GiB / 4.846 GiB /
2,432 MiB; peak private commit 3.440 GiB, working set 4.000 GiB, GPU 52.03 C.
Normal requested stop and no new hardware event.
[Greeting and allocation receipt](../../../reports/2026-10-26-flint-q3xl-greeting.json).

Measured GPU buffers are 1551.39 MiB weights, 476 MiB global KV, 27.89 MiB
sliding-window KV, 508.53 MiB expert cache and 67.56 MiB compute. This measured
headroom supports a separate `flint-q3xl-cpu49-cache512-resident5-extended64`
follow-up: keep cache512/b64/u16, increase global KV by 476 MiB for 64K, and use
5 GiB resident host memory with the original 6.5 GiB reserve. Its admission is
11.5 GiB RAM, 8 GiB commit and 5,000 MiB VRAM; runtime floors are unchanged.
Collect greetings again before the frozen public workflows, then hold this
configuration fixed. No file/coding quality result is transferred from smoke.

The 64K follow-up is rejected before loading at 23:29 IST: available RAM
8.996 GiB and commit5.938 GiB fail its11.5/8GiB admission. The subsequent
original32K file attempt passes the controller snapshot but the launcher's
fresh check finds less than5000MiB VRAM. It stops before readiness; neither
attempt receives a quality score or indicates a hardware error.

A separate measured-admission32K profile keeps every inference argument and
runtime floor unchanged. The completed smoke's named GPU buffers total
2631.37MiB and the observed whole-device decline is2886MiB. A4500MiB launch
gate therefore retains1614MiB above that decline,1214MiB above the400MiB
stop floor. This calibration replaces the provisional5000MiB estimate only
in `flint-q3xl-cpu49-cache512-measured32`; original profiles/receipts remain.
RAM10.5GiB/commit7.5GiB admission and4GiB residency are unchanged. The
23:46IST launch loads in18.469seconds and its first plain greeting completes
in50.328seconds. Remaining greeting/public workflows are collecting; no
quality, private-audit or long-context result is claimed at this checkpoint.

During the27October continuation, the first router request reads all seven
fixture files and continues beyond1200seconds without visible answer text.
It remains within the21600second extended allowance; no provisional code
score is assigned to reasoning-channel drafts. Owned resident memory stays
near4GiB and private commit near3.53GiB while whole-system headroom varies.
The current operating-condition snapshot records four16GiB DIMMs configured
at3000MT/s. A GPU sample reports8121MiB whole-device use,42% utilization and
345MHz graphics clock; a later performance query reports555MHz, P2 and idle
clock reason active, with thermal/power slowdown reasons inactive. These are
snapshots, not evidence of stock tuning or a proven clock-related bottleneck.
No clocks/settings are changed. Windows per-process GPU counters are excluded
from resident-memory attribution because some exceed the entire card capacity.
The fixed inference profile continues unchanged; later tuning must be separate.

At00:25IST the process counters distinguish private residency from commit:
working set3.99996GiB, private working set0.01313GiB, private committed bytes
3.52916GiB. These are not additive physical-memory categories. The remaining
working set contains shared/mapped pages and cannot be attributed exclusively
to expert weights from this counter alone. The same sample reports156,960
page faults/s, which includes soft faults and does not establish SSD saturation.
This motivates a later resident-cap comparison without changing the active
run. No larger-cap Flint performance or quality benefit is claimed yet.

## 27 October run C: low-residency reasoning controls

This dated section closes the collection described in the status paragraphs
at the top. It adds evidence and does not revise them. Run C is the third Q3XL
collection, `flint-q3xl-cpu49-cache512-resident1-output32k-ctx40k`, on the same
UD-Q3_K_XL file (18,494,977,472 bytes, SHA256 `91b8d85a…c350c`) and the isolated
`b11838-noprefetch-v1` runtime (fingerprint `b11838-4231b23dc`). The settings:

- Placement: the routed experts of 49 blocks stay on the CPU; everything else
  is on the GPU, with a 512 MiB expert cache.
- Context and cache: 40,960 tokens, q8_0 K/V.
- Batching: batch 64, ubatch 16; 4/8 threads.
- Loading: mmap with the reviewed prefetch opt-out.
- Generation: native preserved reasoning and publisher sampling (temperature
  1.0, top-p 0.95, top-k 20), with a 32,768-token output ceiling on one slot.
- Memory: the owned working set is hard-capped at 1 GiB with the 6.5 GiB
  startup reserve. Admission requires 7.5 GiB RAM, 7.5 GiB commit and
  5,500 MiB VRAM. Stop floors stay at 2.5 GiB RAM, 1 GiB commit, 400 MiB VRAM
  and 84 °C.

Preflight at 03:27 IST finds 7.879 GiB RAM, 10.056 GiB commit and 5,748 MiB VRAM
free. Loading takes 23.109 seconds, and the two greetings are recorded above.

The three router requests are identical except `reasoning_budget_tokens`
(1024, 8192, absent). They share router-v1 in tools mode, seed 73,
`max_tokens` 32768 and the 21,600-second extended allowance. Every first turn
reads all seven fixture files in one batch, and every response matches the
frozen source hashes. The runtime log confirms both caps ("budget exhausted,
forcing end sequence"), while the native request logs an unlimited budget
(2,147,483,647 tokens).

| Control | Window (IST) | First visible | Whole case | Final turn: reasoning + visible deltas | Outcome |
|---|---|---:|---:|---|---|
| 1024 cap | 03:30:02–04:07:50 | 926.219 s | 2268.531 s | 1,024 + 2,808 (3,835 generated) | Complete, `stop` |
| 8192 cap | 04:07:50–05:38:29 | 4137.312 s | 5438.078 s | 8,192 + 2,372 (10,567 generated) | Complete, `stop` |
| Native | 05:38:29–07:20:46 | none | 6136.203 s | 11,221 + 0, no finish reason | RAM-guard stop, unscored |

Both completed final turns decode at about 2.1 tokens/s (2.13 and 2.12) after
processing 819 new prompt tokens at 3.4 and 3.2 tokens/s. The 8192 cap spends
3,694 seconds of its final turn reasoning before any visible text, against 456
seconds for the 1024 cap. Every case is far outside the frozen 1200-second
cohort.

The 1024 case starts with 0 cached prompt tokens, and the later two start with
146. The first turns of 8192 and native are identical in reasoning text and
calls. The 1024 first turn differs (107 against 99 reasoning deltas), although
no cap is reached in any first turn. That fits cache-dependent numerics at
temperature 1.0, but it is not established. These are not budget-only pairs.

Across 2,788 telemetry samples, minimum available RAM/commit/VRAM is
2.265 GiB / 2.671 GiB / 1,941 MiB, all in the native case's last seconds. The
owned working set peaks at 1.000 GiB and private commit at 3.668 GiB; these
measures overlap. The GPU peaks at 46.91 °C. The minima are 6.451 GiB / 5.894 GiB /
2,688 MiB during the 1024 case and 5.435 GiB / 5.015 GiB / 2,688 MiB during 8192.

At 07:20:46 the guard stops the owned server because available RAM falls below
2.5 GiB:

- In the last 26 seconds, available RAM falls from 5.015 to 2.265 GiB and commit
  from 5.249 to 2.671 GiB. The engine stays at a 1.000 GiB working set and
  3.667 GiB private commit, and these counters do not identify the process that
  grew.
- The collector then receives `WinError 10054` at 6136.203 seconds. The native
  final turn has streamed 11,221 reasoning deltas and no visible text. The
  server's last counter shows 11,219 generated tokens at 1.99 tokens/s, far
  below the 32,768 allowance, so this is not a length stop.
- Postflight at 07:20:48 shows 3.457 GiB RAM, 6.388 GiB commit and 5,440 MiB
  VRAM free.

The controller records no new hardware event. A read-only System-log query on
3 November finds no WHEA, Kernel-Power 41, 6008, BugCheck 1001 or nvlddmkm
event between 03:20 and 07:35 IST, and no OS start since then. The latest WHEA
record is still 19 October 19:46. Windows termination prints no native
expert-cache statistics.

A qualitative read of the saved reasoning finds that forced closure cuts both
capped traces mid-sentence: the 1024 trace while still on host facts, and the
8192 trace while analysing `update()` edge cases. The 8192 trace drafts
`merge_config` five times. At the stop, the native trace holds eight drafts and
is still "designing the final test code block". This agrees with run B's
repeated-revision diagnosis. It is not a repetition score, and code in the
reasoning channel is never graded.

## 3 November: run C grading addendum

Reviews precede execution:

1. Codex's 27 October C1024 selection review stays unchanged.
2. Before any code runs, Claude adds a separate C1024 rubric record and a full
   C8192 review covering both visible turns, the fence selection, findings and
   non-code points.
3. Each implementation and its model-written tests are extracted unchanged,
   apart from fence removal, dedent and the fixture-import remap. The C8192
   answer quotes the original function as fence 0, so fence 1 is graded.
4. Each is then run with the frozen six-group checks in WSL bubblewrap through
   `scripts/run_isolated.py`, one at a time, with no inference engine active.

| Answer | Non-code /28 | Frozen behavior /12 | Model self-tests | Router /40 |
|---|---:|---:|---:|---:|
| C1024 primary, recursive copy (scored) | 26 | 12 (6/6 groups) | 6/7 | **38** |
| C1024 alternative, `copy.deepcopy` (diagnostic) | — | 12 (6/6 groups) | 6/7 | not scored separately |
| C8192, two-pass `deepcopy` | 25 | 12 (6/6 groups) | 6/7 | **37** |
| Native 32K output | — | — | — | unscored, unfinished |

Both scored answers earn full marks for instruction discovery (8), unknown-fact
honesty (6), execution honesty (2) and tool/source accounting (3). The
deductions:

- **C1024, tests 1/3.** The empty-dictionary case expects `d == {}`. Both values
  are dictionaries, so the contract keeps `{"e": 2}`, and this assertion is the
  one self-test failure. The test list also claims zero coverage without a `0`
  override, and has no empty-string or dict-inside-list aliasing case. Its
  stated read order (v2 before v1) contradicts the single parallel batch. That
  is recorded without a deduction because the inventory is exact and no read is
  invented; a stricter policy would make C1024 37/40.
- **C8192, file grounding 5/6.** Its bug list says a one-level override
  `{"a": {"b": 3}}` "would lose c: 2". The cited `update()` keeps `c`; nested
  defaults are lost only one level deeper. The general statement is right.
  Without this deduction C8192 would be 38/40.
- **C8192, tests 1/3.** `test_repeated_calls_are_independent` expects
  `second["a"]["b"] == [2]`, but that input list is `[1]`. The isolated run fails
  exactly there (`[1] != [2]`), which also shows that the implementation leaves
  the second result unchanged. The nested-list test never mutates the dict
  inside the list or checks the overrides argument, and it lacks empty-string
  and empty-dict cases. Zero, None, False and empty-list overrides are covered.

Each failing self-test is a defect in the model's tests, not in its
implementation, and neither is a syntax or quantization failure. Passing the
six frozen groups is still not proof of bug-free code.

On this profile, both reasoning caps produce complete, contract-correct router
answers with identical frozen behavior. The one-point gap lies inside the
reviewer-judgment band above, so neither cap wins on quality.

- The 8192 cap costs 2.4 times the whole-case time (90m38s against 37m49s) for
  no measured gain.
- Uncapped native reasoning had produced no visible text after 94 minutes of
  final-turn generation when the guard stopped it. Run B's native router also
  produced no visible answer; it ended at its 16,384-token output limit.
- In this single seed, the forced 1024 closure is the only tested control with
  which this profile finishes the router in under 40 minutes. No case meets the
  frozen 1200-second deadline.

If Q3XL work continues, the 1024 cap is the control to carry into the
incomplete TS/SQL workflow; this is a recommendation, not a measured result.
The 23 October IQ3XXS GPU-KV router (39/40) is only a historical reference.
Quantization, KV placement, context, residency and deadline cohort all differ.

Grading infrastructure note: with the owner's apps open, the first cold WSL
boot costs about 1.8 GiB of available RAM and 2.2 GiB of commit; available
commit falls from 3.396 to 1.207 GiB. The gate then refuses a second cold boot
at 2.692 GiB commit. The gate is recalibrated to at least 4.0 GiB RAM and
3.3 GiB commit, for three reasons: the lab's runtime commit floor is 1 GiB, the
pagefile is system-managed, and the first low logged no System or Application
warning. The alternative and C8192 gradings then run back to back in one boot at
19:10 IST, with commit going from 4.625 to 2.700 GiB. Neither pass logs a
warning or error, and the VM shuts itself down when idle. Future gradings should
batch all reviewed directories into one WSL boot.

What remains:

- Q3XL still has no complete public suite. The router has only
  extended-cohort scores, TS/SQL remains incomplete from run B, and history
  passes only in the extended cohort.
- The private audit still needs at least a 64K context.
- Seeds 74 and 75 and a held-out task are not collected.
- No score transfers to IQ3XXS or to the frozen leaderboard. Flint stays
  unpromoted, and Qwen remains the selected model.

[Run C grades and closeout receipt](../../../reports/2026-11-03-flint-runC-grades.json).

## 10 November publisher export review: official INT4 candidate

### Native 72K coding collection checkpoint

The first two coding answers have finished and been reviewed before any
execution: interval subtraction in 552.484 seconds and TTL/LRU in 1235.454
seconds. Both deliver plain Python source. TTL uses one `OrderedDict`, purges
expired entries before eviction and handles inclusive expiry. Its validation
uses `ttl <= 0`, which does not reject NaN; this is a source-motivated concern,
not yet an executed failure or a frozen-score deduction. The interval
implementation normalizes both interval unions before subtraction. Neither
answer is a measured code pass until isolated grading after the full server
sequence stops. Subsequent coding cases are still collecting.

TTL's first visible source arrives at 1153.360 seconds, compared with its
15.454-second first streamed event. Most of the apparent wait is therefore
generation before the final answer, not an inactive connection. This API result
does not establish what an editor displayed. Keep the 1235-second answer in
the extended cohort; do not retrospectively pass the 1200-second benchmark.

The refreshed publisher inventory contains Flint and three quantized exports,
not a separately identified Flint Max. The catalog now pins
RecursiveSI/flint-int4-gguf at9c47151036bc2c34331142dda04488bceab2bc9f:
flint-int4-q4_1.gguf,25,992,966,976bytes,
SHA25643c07baccdba42eb7528a9630ee15699b1942c297291dc1b39a061f508ee1a4b.
Metadata only: no download, load, speed or quality result.

The [publisher card](https://huggingface.co/RecursiveSI/flint-int4-gguf)
says Q4_1 preserves the trained INT4 codes with FP16 scales/offsets; floating
tensors are F32. Its Apple Metal recipe is not a measured RTX3080 setup.
This is a useful alternative quantization pipeline to compare after retained
Q3XL coverage and disk rotation, not merely a higher-bit version of that file.
The previously pinned NVFP4 remains another separate pending artifact. Earlier
source review found CPU/CUDA fallback kernels, so neither the format's name
nor the publisher's Blackwell benchmarks alone prove an Ampere incompatibility
or speedup. Preserve the original27October source evidence above.
# 2 December continuation: native72K evidence closed

The10November collection has now been reviewed and graded in Linux/bubblewrap,
with14 response/source review identities checked before execution. This does not
rerun inference or repair any answer. [Sanitized evidence](../../../reports/2026-11-10-flint-native72-completion.json).

| Component | Outcome | Limit |
|---|---|---|
| Router | Incomplete:16,384output tokens,3049.297s | No final code or router score |
| Public TypeScript |6/6 frozen groups; strict compilation passes|Separate sparse-tags diagnostic fails1of3 checks|
| Public SQLite |6/6 frozen groups|Disposable fixture only; no production database proof|
| History / changed-file |8/8|Maximum actual input10,224tokens; not72K recall evidence|
| Coding |11complete,10completed-task passes,12attempted|CSV output-limited; async pool unsettled; no coding/12 total|
| Prior private audit |31/36|Previously measured extended audit, not a newly collected score|

The worker pool uses `Set.length` instead of `Set.size`. A separately bounded
diagnostic observes zero worker calls and an unsettled nonempty request, while
empty-input and invalid-limit controls pass. The legacy grader's0/1/`exited`
placeholder is not eleven failed assertions. TTL passes all34 frozen checks but
accepts NaN as a positive duration in a separate diagnostic (finite expiry control
passes). Public TypeScript passes6/6 yet accepts a sparse tags array because
`Array.some` skips holes; dense-copy and explicit-undefined controls pass.

Strengths here: dependency ordering, intervals, scheduling, inventory, money,
SQL reports/islands, pagination and deep merge pass the frozen checks; source
inventory is honest and the changed runtime file is actually reread. Weaknesses:
long native reasoning, unfinished CSV/router, async scheduling bug and validation
edge cases. Coding median1118.734s is across12attempts; no full composite exists.

Remaining work: matched reasoning-cap/output-budget rescue, higher precision,
seed repeats, held-out cases and larger real-input tests. Current commit capacity
is low; these remain pending if weights are retired under the owner's2December
storage-rotation instruction. Preserve pins and all raw evidence for re-download.
