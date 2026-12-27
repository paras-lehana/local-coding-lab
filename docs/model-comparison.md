# Current model comparison

**28 December · [Muse and Strata plan](../docs/tasks/2026-12-28-local-models/2026-12-28-muse-and-strata-v0.13.16.md)** · [Paired Qwen4 results](../reports/2026-12-28-qwen4-paired.md) · [Strata guide](../docs/strata-config.md)

| Model and configuration | What is known | Remaining decision |
|---|---|---|
| Qwen4 Q4_K_M, CPU 8K Q8 high/512 | 3/4 changed-rule contracts, 1,239 s total, literal tool tags on separate six-file replay | Retains earlier saved-edit lead. Test again with a final-only interface. |
| Qwen4 NVIDIA-derived GGUF, identical runtime | 3/4, 2,274 s total, six-file deadline with zero answer text | No gain over Q4 here. Exact conversion retired. Native Blackwell untested. |
| [Muse Glimmer 1.5 INT4 Q4_K](../reports/2026-12-28-muse-glimmer.md) | Full 14.61 GiB file verified. 84/84 clean archived inputs plus replies fit 64K in offline accounting. Reducing tools raised 32K coverage from 48 to 60. Exact greeting in 122.56 s with 8 GPU layers versus 410.11 s CPU. Four layers and Q8 RAM KV loaded at 64K and 128K. See the [apps-open tuning report](../reports/2026-12-28-apps-open-capacity.md). | Tool reliability, context retention, time per accepted change and vision remain unscored. |
| [Mellum2.1 Instruct and Thinking Q4_K_M](../reports/2026-12-28-mellum.md) | Instruct Q4_K_M greeting passed in 2.157 s. Instruct chose the stale rule and 400 ms on the linked replay. Thinking answered the greeting and hit the output cap on the revised-rule request. The correct values appeared in incomplete visible text. See the [resume report](../reports/2026-12-28-native-chat-preflight.md). | Compare quick fixes against autonomous reads. |
| [Bonsai 2 27B Q2_0](../reports/2026-12-28-bonsai2.md) | All seven archived histories render natively at medium with the isolated tokenizer. The 2.5 results stay separate. | Stock transform-aware comparison queued. |

The older table below records the release review **before** the 23 December queue finished.

**23 December · [NVIDIA Qwen4 versus installed Q4_K_M](../reports/2026-12-23-qwen4-nvfp4.md).**
Q4_K_M leads source-based editor work. The NVIDIA release and its
conversion add configurations to the same trained identity. All 110
editor request pairs have equal token costs. The [linked-revision study](../reports/2026-12-23-linked-revision.md)
found both versions in the retained chat. Rank actual answers separately.

| Qwen4 35B A3B configuration | Source checks | Saved edit | KV and effort | Status |
|---|---|---|---|---|
| ggml-org Q4_K_M | 9/9 facts, 8/8 citations | Continue 6/6 at 3 GiB target | CPU Q8, high/512 reference | Earlier separate trials. CSV CRLF regression remains. |
| NVIDIA ModelOpt | Local untested | Untested | Publisher BF16 KV, xhigh | Blackwell/Linux path outside this rig |
| NVIDIA-derived GGUF | Untested | Untested | Planned CPU Q8, high/512 | First eligible comparison. Sample and token checks only. |

**18 December · [Four editor profiles](../reports/2026-12-18-undo-recovery.md).**
Resetting the conversation after an incorrect policy removed earlier
versions from all 16 follow-up requests. The [cost by checkpoint](../reports/2026-12-18-undo-context.md)
includes the actual tool list and reserves output separately.
This changes setup guidance only. Keep the [twelve coding tasks](../reports/2026-12-18-twelve-coding-tasks.md)
and [six-file ranking](../reports/2026-12-18-rtx3080-decision.md) separate.

[Twelve coding tasks](../reports/2026-12-18-twelve-coding-tasks.md) · [Cache and CSV](../reports/2026-12-18-cache-and-streaming.md) · [Full table](../reports/2026-12-18-experiment-tables-twelve-v1/index.md)

The twelve-task comparison verified 69 visible answers and three
output-limit stops. Both Flint settings reached 10/12 for ordinary
workloads and 9/12 with the stricter constructor checks. October gave
five raw, strict successes within the time target. November gave seven
with longer waits allowed. Qwen3.6 Q4 reached 8/12 in a separate
series with a changed memory limit.

[Ten coding tasks](../reports/2026-12-18-ten-coding-tasks.md) · [JS and TS replays](../reports/2026-12-18-javascript-typescript-replay.md) · [Configuration table](../reports/2026-12-18-experiment-tables-typed-v1/index.md)

Both original Flint settings passed 9/10 behavioral tasks.
October led on raw output inside 20 minutes per task with 5/10.
November provided 7/10 with longer waits allowed. Qwen3.6 Q4's
8/10 combines two working-set limits. None of the six worker pools
met all failure checks.

[Seven matched tasks](../reports/2026-12-18-seven-coding-tasks.md) · [61 SQL replies](../reports/2026-12-18-sqlite-scale.md) · [All settings](../reports/2026-12-18-experiment-tables-sql-scale-v1/index.md)

Both original Flint configurations passed all seven behavioral tasks.
November Flint led on correct raw output at 5/7. October Flint led
at 4/7 under 1,200 seconds per task. Qwen3.6 Q4 and IQ3 delivered
both SQL queries directly. Qwen4 remains first for file-grounded work.

[Five tasks under matched scoring](../reports/2026-12-18-five-coding-tasks.md) · [Dependency and scheduling study](../reports/2026-12-18-builds-and-schedules.md) · [Current table](../reports/2026-12-18-experiment-tables-builds-v1/index.md)

Gemma 4 26B and both Flint settings passed all five behavioral
groups. For raw output within 20 minutes per task, October Flint
led these six settings on four of five. Qwen4 passed all 384
build cases twice and retains the instruction lead.

[Six preserved interval programs](../reports/2026-12-18-interval-output-and-mutation.md) · [Full table](../reports/2026-12-18-experiment-tables-interval-review-v1/index.md)

Gemma 12B generated the fastest correct function among the six.
November Flint alone met the raw Python requirement with full
behavior. The two Qwen3.6 settings failed for different reasons.
Keep source-only formatting and caller mutation visible in reviews.

**18 December · [Twelve more checked responses](../reports/2026-12-18-archived-invoices-and-stock.md).**
For the two-module invoice and atomic stock tasks, October Flint
returned both requested formats and passed all checks in 157 and
277 seconds. November Flint passed in the extended cohort. Qwen3.6
Q4 and Gemma 26B passed the behavior checks. Gemma 12B led the CSV
diagnostics but failed all five extra invoices. Keep leaders by task.

**18 December · [CSV correctness and input retention](../reports/2026-12-18-csv-factorial.md).**
The same recorded requests now have two additional controlled checks.
Neither score changes the original coding suite or instruction ranking.

| Selected answer | Controlled inputs /120 | Endings /150 | Observed defect |
|---|---:|---:|---|
| Gemma 4 12B QAT | 118 | 145 | Lost a final standalone quoted empty field and buffered all input. |
| Qwen3.6 Q4 | 72 | 120 | Split commas in quotes and changed embedded CRLF. |
| Gemma 4 26B QAT | 68 | 120 | Lost or joined data after an unquoted LF. |
| Qwen4 Q4 high/512 | 48 | 60 | Joined records across CRLF and added a row after a final LF. |
| Qwen3.6 IQ3_S | 36 | 64 | Dropped the separator after a closing quote. |

**17 December. Exact filenames in 25 checkpoints with pinned requests.**
Fifteen returned `logs/आज.txt` exactly at least once. Qwen3.5 0.8B Q8
and Bolt E4B took 0.89 and 1.61 s. Inkling copied it in all four
settings. The same small Qwen Q8 scored 1/6 on the four-file code task
below. Preserve the separate coding, retrieval and saved-edit rankings.
[Model table and evidence](../reports/2026-12-17-exact-hindi-path-across-models.md) ·
[Current workflow leaders](tasks/2026-12-11-december-article-review/2026-12-17-recheck-and-execution.md#ranking-for-this-workstation)

**16 December. Compare single-setting Qwen3.5 precision on project sources.**
With the same exact request Q4 reached 0/6, Q6 got 2/6 and Q8 got
1/6. All finished in under 18 seconds. LFM3 Q6 remains the better
completed compact result on the matched four-file question.
[Three native quants](../reports/2026-12-16-qwen35-four-attachment-precision.md)

**16 December. Grade stock LFM3 Q4 and Q6 on the same four files.**
With the same reasoning budget the 1.25 GiB Q6 answered 5/6 in
456.64 s and Q4 answered 3/6 in 54.57 s. Q6 at 1.50 GiB produced a
matching prefix and stopped on host RAM. QAD's separate 4/6 result
took 55.74 s.
[Matched precision and working-set limits](../reports/2026-12-16-lfm3-continue-precision-and-residency.md)

**16 December. Compare compact Qwen and LFM3 with four exact files.**
Qwen3.5 Q6's complete answer took 16.44 s and scored 2/6. LFM3 QAD's
bounded answer took 55.74 s and scored 4/6. Qwen4's previous live
Continue answer retains its separate 6/6 result.
[Native comparison and original editor evidence](../reports/2026-12-16-qwen35-q6-continue-read-only.md)

**16 December. Grade LFM3 QAD on four exact attached files.**
Default reasoning used 1,024 tokens without visible text. At a
128-token budget the complete 4/6 report took 55.74 s and missed
the exact falsy explanation and four-file inventory.
[Paired direct API results](../reports/2026-12-16-lfm3-qad-continue-read-only-reasoning.md)

**16 December. Match the same screenshot with explicit severity values.**
The Qwen3.5-0.8B Q6 response passed all 12 diagnostic fields and left
the redacted commit null. Its omission control also passed. Use the
earlier 10/12 result for the unconstrained severity field.
[Matched output constraint](../reports/2026-12-16-qwen35-q6-4k-typed-severity.md)

**16 December. Compare exact visual diagnostics and abstention.**
Under the same schema and explicit cue, Qwen3.5-0.8B Q6_K and Q8_0
returned identical finals. Both got 10/12 diagnostic fields and
passed omission. Bolt E4B verified projector delivery but hit the
available-RAM stop before a complete screenshot answer.
[Matched Qwen media quality](../reports/2026-12-16-qwen35-q8-4k-typed-abstention.md)
· [Bolt native media delivery](../reports/2026-12-16-bolt-e4b-4k-screenshot.md)


**15 December · apply consecutive settings overrides to archived JavaScript answers.**
Qwen4 35B Q4 passed **6/6**. Qwen3.5 9B Q4 cap 1024 and Qwen3 4B
Thinking Q6 cap 512 passed **4/6** each. Both Phi-4-mini Q4 replies passed
**3/6**. Four deep-case interruptions map to two distinct implementations
with repeated recursive calls. Thirty-two of 37 deployments have full
new scores. [Every model result](../reports/2026-12-15-js-merge-reapplication.md)

**14 December · replay LFM3 Q4's worker-pool draft in Windows Node.**
The unchanged draft scored **6/11**. Its five limit checks passed.
All valid limits returned undefined without a callback. The process
saw no unhandled rejection. The original model reply reached its
output cap and still has no final-answer score.
[Frozen verdicts and control](../reports/2026-12-14-lfm3-worker-pool-draft-windows-node.md)

**14 December · Python inventory transactions.**
2 of 16 graded deployments passed all eighteen stages in
both modes. The check counts rejection behavior, exact balances and
unchanged requests separately. [Carried-stock and reset results](../reports/2026-12-14-inventory-transaction-holdout-wasi.md)

**14 December · grade LFM3's SQLite draft sequence.**
Base Q4 and base Q6 returned no passing fixtures in their closed
drafts. QAD's twelfth draft passed 8/20 by grouping each resource
into one interval. Its last three drafts and all three completed
grammar replies scored 0/20. [Exact sequence and controls](../reports/2026-12-14-lfm3-sql-draft-wasi-comparison.md)

**14 December · compare TTL expiry at integer precision boundaries.**
Qwen4 Q4 high/512 passed **3/5**. Casting the lifetime to float
caused early expiry in both large-integer cases. The other 14
deployments passed all five. Each had passed **34/34** frozen checks.
[Deterministic cases and exact deployments](../reports/2026-12-14-ttl-clock-boundaries.md)

**14 December · test the archived 7B and 14B FIM insertions.**
Both exact assemblies passed **4/10** held-out equality cases.
They raised five type errors on unhashable inputs and discarded
one NaN occurrence. The frozen scores stay at **6/11**.
[Isolated results](../reports/2026-12-14-coder-fim-isolated-equality.md)

**14 December · verify worker-pool promises and guest interruptions.**
Qwen3 8B Q4 passed **2/10** in independent virtual time. Empty
input and NaN left no runnable work to settle their promises.
The compact Q8 Infinity call hit the guest interrupt and has no
correctness grade. [Exact controls and model results](../reports/2026-12-14-worker-pool-quiescence-and-interrupt.md)

**14 December · complete Gemma 3 4B QAT's two deep cases.**
The GPU35 reply handled the long chain and disconnected cycle, for
**2/4** complete checks. The wide DAG and Unicode still failed.
All seventeen archived deployments now have four-case verdicts.
[Recovered cases](../reports/2026-12-14-gemma-dependency-depth-recovery.md)

**14 December · check dependency resolution on deeper graphs.**
Qwen4 Q4 high passed all four cases. Qwen3 4B Instruct Q6 passed
three and raised a false cycle on the wide acyclic graph with
duplicate prerequisites. Coder 7B Q4 hit Python's recursion limit
on the 1,250-task chain. The original frozen suite scores retain
their own scope.
[All seventeen deployments](../reports/2026-12-14-dependency-scale-archive.md)

**14 December · isolate the last two scheduling replies.**
Phi-4-mini Q6 returned three correct profits. Qwen3.5 2B Q6 returned
one of its three correctly. Both reordered all five caller lists and
reached the line ceiling on both 512-job cases.
[Exact recovery and original fuel exits](../reports/2026-12-14-schedule-overlap-single-case-recovery.md)

**14 December · distinguish root-only discovery from known-path reads.**
Across 30 archived workflows, 28 followed the root to all five active
sources and 29 carried the updated runtime into a later request. The
original Gemma 4 26B 320-record count still fails. Coder-Next recovered
a mistyped path on the second profile.
[Model-by-model route audit](../reports/2026-12-14-history-root-discovery-audit.md)

**14 December · compare additional archived schedulers.**
The CPU and GPU Qwen3.5 4B Q6 arms preserved every input and passed
four and three full cases respectively. Five other completed replies
hit the 512-overlap limit. All 11 completed replies missed at least
one part of the contract. The original frozen verdicts remain separate.
[Exact cohort](../reports/2026-12-14-schedule-overlap-cohort.md)

**14 December · check scheduler overlap and input preservation.**
Qwen4 Q4 and original Flint passed five supplemental scheduling cases. The two tested input shapes distinguish an immediate compatible predecessor from a fully overlapping set.
[Exact supplemental results](../reports/2026-12-14-archive-schedule-overlap-wasi.md)

**13 December · replay the original worker-pool assertions individually.**
Qwen3.5 0.8B Q8 yielded three passes from nine verdicts. Qwen3 8B
Q4 yielded two from eight. The 0.8B Infinity guest aborted during
cleanup, and two 8B cases stayed pending. The original Linux
grades are preserved. [Complete per-case diagnostics](../reports/2026-12-13-compact-and-8b-independent-pool-assertions.md)

**13 December · isolate a higher weight quant on the same file prompt.**
Qwen3 0.6B Q4 and Q8 both returned **3/9 facts** with and without
the output schema. With a schema, Q8 raised grounded citations from
**0/8 to 1/8** and still failed the complete file rubric. All cases
rendered the same 1,605-token prompt for their CPU 2K profile.
[Matched profile and grades](../reports/2026-12-13-qwen3-q8-2k-matched-final-native.md)

**13 December · worker-pool checks after a silent grader exit.** Qwen3.5
9B Q4 and Qwen3 1.7B Q6 thinking off each passed **1/3** supplemental
tests. Both preserved a null rejection and failed to deliver the first
asynchronous rejection while a peer was pending. The 1.7B capped reply
passed **0/3**. [Exact failures and original verdicts](../reports/2026-12-13-silent-pool-quickjs-results.md)

**13 December · test mixed CSV boundaries.** Qwen4 Q4 high/512
passed **12/32** checks, all partitions of three inputs. Coder 14B
passed **1/32** and failed every split of the successful whole input.
The other ten complete replies passed **0/32**. These are supplemental
isolated results. [Scores, failure types and exact evidence](../reports/2026-12-13-csv-v2-wasi-archived-results.md)

**13 December · compare worker-pool settlement.** Flint UD-IQ3_XXS
passed **3/3** new virtual-time checks, the capped Qwen4 CPU answer
passed **1/3** and Qwen2.5-Coder-14B Q4 and Qwen3-8B Q4 each passed **0/3**.
The fixture tests delivery of the first error, waiting for replacement
work and preserving a null rejection. [Results and runtime limits](../reports/2026-12-13-quickjs-worker-pool-settlement-diagnostic.md)

**13 December · replay two archived TTL/LRU load outcomes.**
Qwen3 0.6B Q8 raises `NameError` at the class header before any
behavior check. Qwen3.5 2B Q6 reaches **0/34** in a separate
source-bound diagnostic after its lock import is allowed. The
constructor lacks the injected clock parameter, so every case stops
before testing cache state. The original grades are preserved.
[WASI diagnostics and controls](../reports/2026-12-13-wasi-archived-ttl-screen-diagnostics.json)

**13 December · grade the screened Qwen3.5 0.8B Q4 inventory answer.**
The exact response passed **4/10** in a separate hash-bound WASI
diagnostic. It failed all four substantive stock/atomicity cases and
accepted floats and Booleans. Its archived Q8 answer failed the same six
checks. The profiles differ in several settings, so this score gives no
isolated quantization effect. The original source-only failure and empty
frozen verdict are retained.
[Exact inventory results](../reports/2026-12-13-qwen35-0p8b-q4-inventory-wasi-diagnostic.json)

**13 December · enforce answer types in Qwen3 0.6B Q4.** The packet
with a schema had the same six file results and **1,605** input tokens
as the original. It finished in **31.91 s** versus **27.61 s** and
passed the submitted schema. Both scored **3/9 facts and 0/8 grounded
citations**. The typed response still failed the frozen inventory and
missing-source rules. [Matched response, schema and grades](../reports/2026-12-13-qwen3-0p6b-q4-typed-final-native.json)

**13 December · test a policy-precedence reminder on Qwen3 0.6B Q4.**
Both cold replies used the same six supplied files and scored **3/9
facts and 0/8 grounded citations**. The reminder changed the answer
without correcting any additional fact. The original cue reproduced
its earlier visible answer byte for byte. [Exact matched CPU pair](../reports/2026-12-13-qwen3-precedence-cue-native-pair.json)

**13 December · inspect compact Qwen3.5 0.8B Q4's inventory implementation.**
The unchanged response ignores caller stock, compares requests against
their own subtotal, and accepts invalid float and Boolean quantities.
This source review adds concrete failure evidence to the screened answer.
The original frozen verdict remains unset. The later WASI diagnostic
records the behavior separately. [Exact source and admission receipt](../reports/2026-12-13-qwen35-0p8b-q4-inventory-source-review.json)

**13 December ? check LFM3 Q4 file routing after discovery.**
Both discovery routes and both eagerly exposed tool routes delivered all
six exact sources in the required order. Each reply ran into the original
output limit, so strict final facts and citations remain unscored.
[Reconstructed requests and original finishes](../reports/2026-12-13-lfm3-deferred-root-route-exact-recheck.json)

**13 December ? verify compact Qwen3.5 0.8B Q4 coding accuracy.**
Ten replies completed and nine received a verdict, with seven reaching
all behavior checks and zero passing a full task. The clipped pair and
screened inventory carry no verdicts.
[Per-task scores and defects](../reports/2026-12-13-qwen35-0p8b-q4-completed-frozen-grades.md)

**13 December ? finish the compact Qwen3.5 0.8B Q4 coding requests.**
Ten of twelve frozen cases ended normally. TypeScript and JavaScript
worker pool exceeded the 2,048-token output limit. One completed Python
reply failed static syntax parsing. Isolated behavior grades are pending.
[Delivery and cap outcomes](../reports/2026-12-13-qwen35-0p8b-q4-coding-tail.json)

**13 December ? test Qwen3.5 0.8B Q4 at 1,029 occupied tokens.**
CPU-only greeting completed in 0.437 s. Three supplied-source replies
scored 7/7 facts each, with 0/6, 0/6 and 2/6 exact citations. The
repeat reused zero prompt tokens. The model returned exact `UNKNOWN`
when source and history were omitted.
[Memory, stream and source checks](../reports/2026-12-13-qwen35-0p8b-q4-live-qualification.md)

**13 December ? compare coding delivery and thinking overhead.**
Qwen4 Q4 delivered eight normal finals and seven full passes on twelve
frozen tasks. LFM3 began all twelve inside a minute and completed three.
Qwen3 1.7B Q6 completed 12/12 with thinking off, 10/12 at a 512-token
reasoning ceiling and 0/12 uncapped under the 2,048-token output ceiling.
All three 1.7B profiles had zero full passes.
[All thirteen settings and exact response timelines](../reports/2026-12-13-frozen-coding-visible-delivery.md)

**13 December · verify the long-history tool cases past 50K actual tokens.**
On the 640-record case Qwen3.6 Q4 with a 2,048 MiB expert cache passed
in **365.38 s** at **52,030** peak input tokens. Gemma 4 26B QAT
passed at **52,231** in **631.56 s**. The matched Qwen3.6 Q6 passed
in **3,296.89 s**. Gemma 4 31B and Coder-Next 80B completed the
120-record case. All 25 completed runs recovered the six facts, and
only 19 met the count, format and read-inventory contract.
The separate Strata Flash-Next 120-record arm passed in 219.01 s.
The 640-record Strata arm received 51,534 input tokens and stopped
without a visible final despite reusing 51,481 on its last request.
[Per-deployment scores and original wire checks](../reports/2026-12-13-archived-long-history-verification.md)

**13 December · compare six actual Continue four-file requests.**
The six requests carried the same exact file contents and core
question. Qwen4 completed all six analysis items in 193.31 s.
Three models hit their output budget and two stopped mid-response.
A later Qwen4 save passed 6/6 independent groups. Dory's separate
edit request returned no visible content before the recorder stopped.
[Wire versus edit outcomes](../reports/2026-12-13-continue-four-attachment-wire-comparison.md)

**13 December · compare generated tests with independent merge checks.**
Qwen3-Coder-30B had two 7/7 authored suites with only 2/6 and 3/6
independent groups passing. GLM-4.7-Flash Q6 had two fully passing
authored suites with invalid roots still failing. Across 19 replies,
three original model-test scripts exited zero with zero tests executed.
[Exact test counts and packaging variants](../reports/2026-12-13-router-authored-test-cross-check.md)

**13 December · verify the raw Qwen2.5-Coder fill-in-the-middle pair.**
The 7B and 14B deployments received the same 83 native prompt tokens and
returned the same Python algorithm. Both original insertions passed
**6/11** isolated checks. Their nonstream worker durations were 11.88 s
and 32.33 s under different launch settings. Ten held-out cases show how
hashability, cross-type equality and object identity can change correctness.
[Exact insertion review](../reports/2026-12-13-coder-fim-matched-archive.md)

**13 December · compare occupied context with the same scoring rules.**
Qwen3-8B Q4 reached **29,666** actual tokens and returned byte-identical
answers with CPU q8_0 and GPU q4_0. The cold turn took **469.89 s** and
**46.41 s** respectively. At a matched 4,118 tokens and fixed q8_0
precision, GPU KV cut cold prefill from **12.77 s to 4.40 s**.
Qwen4 Q4 completed its **12,267**-token CPU rung with all facts and
mappings but zero repeat reuse. Dhir-5B f16 completed 8,199 tokens
while its q8_0 trial reached the deadline. The instruction-file and
editor ranks use their dedicated original tests.
[Per-setting context comparison](../reports/2026-12-13-archived-context-ladder-cross-profile.md)

**13 December · compare the twelve frozen coding tasks within each launch setting.**
The audit matched **156 requests across 13 settings**. Four settings
reached all 12 task verdicts and passed no whole task. Qwen4 Q4
default high passed all seven of its fully graded tasks. Four original
replies hit the output limit and TTL/LRU was screened.
The matched JavaScript cap checks pass offline.
[Coverage and original gaps](../reports/2026-12-13-coherent-frozen-coding-coverage.md)

**13 December · distinguish stateful cache behavior from source screening.**
Fifteen deployments passed **34/34** across 57 original replies.
Qwen3.5 4B Q6 GPU33 led the passing requests at **14.64 s** with
a fenced reply. Dory 4B Q5 was the only unfenced 34/34 reply in
the archive. Qwen4 Q4 high with the 512-token cap passed the frozen
suite and a separate NaN TTL check. Six source-screened replies and
five modified-evaluator diagnostics remain visible.
[Cache behavior and exact settings](../reports/2026-12-13-archived-ttl-cache.md)

**13 December · report interval correctness and input mutation separately.**
Qwen4 35B Q4 passed **105/105**. Qwen3 4B Instruct Q6 passed **98/105**
in **4.72 s** with two failures from input mutation. Coder 14B Q4
returned equal intervals on **70/105** and passed **11/105** overall.
Four deployments changed inputs after producing correct results.
[Per-profile interval results](../reports/2026-12-13-archived-interval-subtraction.md)

**13 December · compare reporting and nested-interval SQL behavior.**
Qwen4 Q4 high with four GPU expert layers passed both tasks at
**20/20** with Markdown-fenced SQL. GPT-OSS 20B medium passed the
interval task at **20/20** with an unfenced query. Most reporting
failures reference unknown columns. Nineteen interval replies executed
and returned wrong rows. [Exact archived comparison](../reports/2026-12-13-archived-sqlite-reporting-and-islands.md)

**13 December · compare atomic fixes and exact money across two files.**
Qwen4 Q4 and Coder 14B Q4 pass **10/10** inventory checks. Coder 14B
leads invoice behavior at **14/15** and accepts a Boolean quantity.
Qwen3 14B IQ3_XXS gives the strongest raw JSON response at **11/15**.
Four replies fail to load, including Qwen4's raw JSON with restricted
introspection. The separate relaxed-evaluator run scores 8/15.
[Thirty original responses and case groups](../reports/2026-12-13-archived-python-inventory-and-invoice.md)

**13 December · distinguish Python ordering, profit, and mutation.**
Qwen4 Q4 passed 64/64 dependency checks and 61/61 scheduling checks.
Qwen3 4B Instruct missed only the repeated dependency, which it treated
as a cycle. Three scheduling replies matched all 60 small profit results
and still scored 19/61 because they sorted the caller's list in place.
[33 original replies and check groups](../reports/2026-12-13-archived-python-dependency-and-scheduling.md)

**13 December · compare worker-pool behavior and missing verdicts.**
Eleven original responses had all frozen check results. Dhir 2B Q4 CPU
reached 9/11 in two runs with the same implementation. It missed ordered
bounded execution and synchronous success. Only Coder 7B passed ordered
bounded execution. Two load failures and six absent verdicts remain
outside the numeric comparison. [Exact receipts](../reports/2026-12-13-archived-javascript-worker-pools.md)

**13 December · separate deep cloning from immediate immutability.** In
37 JavaScript merge runs, 34 left inputs unchanged during the call, while
15 deeply copied left-only branches. Qwen4 Q4 passed 8/8 with fenced
source. Both Phi-4-mini Q4 profiles passed 7/8 and missed the combined
object, array and null case. Qwen3.5 9B Q4 with a requested 1,024-token
cap passed 5/8, up from 4/8 with thinking off.
[Complete comparison and exact settings](../reports/2026-12-13-archived-javascript-deep-merge.md)

**13 December · recover four older TypeScript results.** Qwen3 14B
IQ3_XXS passed **20/26**, mainly by rejecting invalid inputs. DeepSeek
14B compiled and passed all valid inputs, yet failed all 19 invalid-input
checks for **6/26**. Gemma 4B QAT scored **4/26** and Qwen3 8B **3/26**.
The 22-deployment comparison keeps runtime checks separate from build and
reply format. [Four recovered results](../reports/2026-12-13-typescript-older-receipt-recovery.md)

**13 December · separate TypeScript compilation, behavior and format.**
Qwen4 35B Q4 passed **26/26**, with a fenced reply. Qwen3 4B Instruct
passed all **25 runtime checks** and failed strict compilation. Flint's
two samplers both scored **24/26** and failed different checks. The 18
archived runs contain 16 distinct implementations.
[Pagination comparison](../reports/2026-12-13-archived-typescript-pagination-comparison.md)

**13 December ? show the CSV results alongside the rest of the benchmark.**
The new columns make it possible to filter for compile acceptance, raw
format, partition regressions, and errors from taking the length of the
supplied iterator. Postflight checks preserved all older selected grades.
[CSV matrix](../reports/2026-12-13-experiment-tables-csv-archive-v1/index.md)

**13 December ? compare the same streaming CSV behavior across deployments.**
Twelve terminal answers produced valid Python syntax. Qwen4 high/512
passed **75/120**, Coder 14B **44/120**, and Coder 7B **17/120**.
Three output-limit replies remain ungraded. None of the twelve solved
all checks. The comparison reveals both partition-invariant failures
and regressions introduced by splitting a passing input.
[CSV task comparison](../reports/2026-12-13-archived-csv-chunk-comparison.md)

**13 December ? measure the size and warm-prefix cost of Qwen4 file controls.**
Final-only keeps all **1,765 input tokens**. Catalog removal saves **151**
tokens and reduces the **1,151-token** shared warm-up prefix to **11**.
A mid-chat switch away from high leaves **9** shared tokens with the
original high-effort primer. Retain the exact catalog for the initial
matched replay. Model grades remain unchanged.
[Exact native token calibration](../reports/2026-12-13-qwen4-six-file-native-token-calibration.md)

**13 December ? separate compact Qwen coding failures from its output cap.**
All twelve Qwen3.5-0.8B prompts use **96?242 input tokens**. Q4, Q6 and
Q8 share exact tokenizer and template metadata. CSV streaming, invoice and
deep merge hit the old reply limit with room in the slot. Their larger-cap
tests are prepared alongside the fixed-budget baseline.
[Matched input calibration](../reports/2026-12-13-compact-coding-input-and-output-cap-calibration.md)

**13 December ? compare which facts actually survive six-file delivery.**
Across 12 archived profiles, seven JSON replies allowed field review. Only
**2/7** copied the exact cache path and **3/7** copied the Hindi status.
Three replies cited the expected cache-path file and still gave the wrong
value. Dhir 5B read just the root and reversed the deletion rule. The
profiles differ in entry prompts and runtime.
[Per-model and per-field results](../reports/2026-12-13-six-file-archived-fact-and-citation-errors.md)

**13 December ? distinguish a real final from visible tool markup.**
With final-only enabled, all five archived templates rendered the authored
tool syntax as visible text without a structured call. This behavior held
across three stream chunk sizes in the b13016 parser. Regrading the exact
archived wire preserved Qwen4 **9/9 and 8/8**, Bonsai **8/9 and 7/8**,
Qwen3.5-9B **9/9 and 7/8**, and Bolt off **7/9 and 6/8**. The Bolt
thinking-on stream reached its cap and remains incomplete.
In the previously measured Qwen3-0.6B native trial, final-only emitted
297 visible characters of tool markup and zero structured calls. Adding
a closing cue produced a JSON object with **3/9 facts and 0/8 grounded
citations**. Both had all six source texts.
[Parser controls and archive regrades](../reports/2026-12-13-six-file-final-output-parser-controls.json)

**13 December ? test the six-file answer handoff without loading weights.**
A final-only request left the rendered prompt unchanged in all five
archived profiles. Removing the catalog shortened the prompt while
reducing the prefix shared with the preceding request. Qwen4's exact
archive is first in the matched generation plan. Native timing and model
ranks are unchanged.
[Render measurements](../reports/2026-12-13-archived-six-source-tool-choice-render.md)

**13 December · compare file-answer timing by configuration.** The
configuration matrix now displays all-source arrival, time remaining, final
visibility and additional reads for five archived runs. Other configurations
carry the default `not-tried` status for these measurements. Original fact
and citation scores are preserved.
[Configuration table](../reports/2026-12-13-experiment-tables-six-file-timeline-v1/index.md)
· [Verified adoption](../reports/2026-12-13-six-file-timeline-canonical-adoption.json)

**13 December · compare the time to actually see a grounded file answer.**
On the known-path opening, capped Qwen4 began its final at **760.36 s** and
kept **9/9 facts and 8/8 citations**. Qwen3.5-9B first emitted text at
**140.06 s** on a turn that still requested a tool. Its terminal answer
began at **270.56 s** and scored **9/9 and 7/8**. Bolt E4B thinking off
discovered all six paths from AGENTS.md and finished in **98.66 s** with
**7/9 and 6/8**. The deployments and path hints differ.
[Timelines and matched-request controls](../reports/2026-12-13-six-file-answer-timeline-and-final-only-controls.json)

**13 December · separate worker-pool delivery from promise settlement.**
Eight archived requests contain the exact same user prompt. Original Flint
passed the historical **11/11** isolated checks. Qwen4 CPU with bounded
reasoning delivered JavaScript whose success promise never resolves and
whose failure can get stuck waiting for a pending peer. Coder 14B can return
before replacement workers complete. Gemma 3 4B scored **8/11** in its
bounded follow-up. The uncapped Qwen4 GPU arm reached its output cap with
zero visible code. Three new checks distinguished the authored failure modes
without changing any model grade.
[Source and response pins](../reports/2026-12-13-worker-pool-settlement-cross-model-review.json)

**13 December · recover the Qwen3-1.7B Indic configuration.** Its original
Q6 GPU16K translation scored **6/6** on the Codex meaning rubric and failed
strict JSON. The archived request and startup-profile pins establish the
actual settings on its new table row. Ten other configurations carry the
same format column. [Configuration tables](../reports/2026-12-13-experiment-tables-indic-translation-v1/index.md)

**13 December · engine and quant recheck.** Qwen4 Q4 continues to lead
this lab's linked instructions and verified editor-save workload. Qwen3.5-9B
remains the quicker grounded control and Flash-Next is the larger challenger.
Stock and Tandem v0.6.0 Windows builds are ready for the matched GPU baseline
after admission. The Tandem v0.6.1 code change was verified against the exact
published source. Strata 0.2.30 Compact v3 changes both pack and intended
route relative to v2. The two updates remain pending local token generation.
[Ranked checkpoint and exact next runs](tasks/2026-12-11-december-article-review/2026-12-11-december-article-review-v0.13.1.md#13-december-article-decisions-and-live-status)
· [Publisher and source evidence](../reports/2026-12-13-article-engine-release-preflight.json)

**13 December · compare edited-prefix recovery on the same frozen rules.**
Reverified 24 terminal native requests across six archived Qwen4 and Bolt
E4B arms. Four checkpoints at 1,024-token spacing captured **99.4%** of
Qwen4's unchanged prefix and **99.3%** of Bolt's. For Qwen4, moving from
two to four at that spacing saved **318.44 s** on the edited turn with the
same visible final and **126.188 MiB** more saved checkpoint payload.
Bolt's zero-to-four comparison saved **51.16 s** and kept the same final.
Every substantive answer still scored **7/7 facts and 6/6 mappings**.
[Exact native measurements](../reports/2026-12-13-checkpoint-common-prefix-recovery-review.json)

**13 December · parse the two archived JavaScript worker-pool answers.**
Node 24.14.0 accepted the exact code-fence contents from Qwen3.5-0.8B Q8
and Qwen3-8B Q4. The syntax control rejected malformed JavaScript. The
original replies still fail the source-only format, and both behavior
grades remain unset. The prior source reviews identify defects in
loop termination, worker scheduling and Promise completion. The canonical
table now shows the syntax result on each original configuration.
[Syntax evidence and source hashes](../reports/2026-12-13-worker-pool-archived-syntax-check.json) ·
[Canonical adoption](../reports/2026-12-13-worker-pool-syntax-canonical-adoption.json)

**13 December · verify screenshot delivery before grading.** Both native
engines received the same PNG bytes and their omission controls decoded
zero image tokens. Qwen4 Q4 decoded **882 image tokens**, returned raw JSON
with **12/12 fields**, and left the hidden commit null. Gemma 3 12B QAT
decoded **256 image tokens** and returned fenced JSON with **10/12 fields**
on the two expected rows, both codes wrong and two extra rows. Neither
omission returned the exact empty result. The archived times reflect the
original GPU/CPU placements and memory ceilings.
[Exact requests, streams and decode counts](../reports/2026-12-13-archived-native-screenshot-delivery.json)

**13 December · seven archived file routes reconstructed.** Every opening
named all six paths. Qwen4 Q4 and Qwen3-14B IQ3_XXS followed the root and
routers before opening the policies, received all six exact sources in
finished requests and delivered a final. The shorter Qwen4 and Dory 4B
runs followed that order and timed out. Both carried all six sources into
acknowledged requests, with three in finished turns. Bonsai received all six
and finished after requesting them together. Qwen3-0.6B Q8 received five,
and Qwen3.5-0.8B Q8 received none. Existing fact and citation grades stand.
[Per-turn route evidence](../reports/2026-12-13-file-probe-archived-route-order.json)
· [Four route and source-delivery columns](../reports/2026-12-13-experiment-tables-file-route-audit-v1/index.md)

**13 December · separate reading supplied paths from discovering them.** The
same six-path opening prompt led Bonsai 2.5 to request all six files before
receiving `AGENTS.md`. Qwen4 opened the root, then the two linked instruction
files, then the three policy sources. Both received seven exact tool returns
including one repeat. Qwen4 had **9/9 facts and 8/8 citations**. Bonsai had
**8/9 and 7/8**, with one Devanagari substitution after receiving the correct
host file. Bonsai finished **66.55 s** sooner because its prefill was **272.53 s**
shorter, offsetting **206.41 s** more decode. The two model and runtime profiles
differ. Root-only opening requests are ready to test ordering without the
path list. [Exact wire comparison](../reports/2026-12-13-bonsai-qwen4-known-path-file-route-comparison.json)

**13 December · distinguish weak compact coding from output cutoffs.** All
five Qwen3.5-0.8B Q8 Python selections parse and still fail whole-task
behavior. Bare SQL fails via a missing column on one task and incorrect
results on the other. Three replies reach the cap. The worker-pool heap
abort remains unscored along with the three incomplete replies. The verified
Q6 acquisition is queued for matched qualification.
[Exact archive review](../reports/2026-12-13-qwen35-0p8b-q8-archived-coding-failures.json)

**13 December · Flash-Next's 51K final stopped early.** The IQ3_XXS final
stopped at 293 tokens with zero visible text under an 8,192-token allowance.
Both final-turn replays recovered six facts. Prefill accounted for **95.45%**
of their measured time gap as cache reuse changed alongside effort. The
one-time frontend retry passed the exact-request mock comparison. Native
recovery and the same live editor task used for Qwen4 remain open.
[Exact archived streams and frontend controls](../reports/2026-12-13-flash-long-history-close-retry-controls.json)

**13 December · Qwen4 coding and file delivery under a reasoning ceiling.**
Four archived matched questions produced **one complete answer without the
explicit ceiling and four with 512 reasoning tokens**. The linked-file
answer passed all nine facts and eight citations. The code grades still show
two Markdown format failures, a CSV behavior failure and a screened two-file
answer with a confirmed rounding defect. Use this as evidence for the 512
reference profile on these tasks. Broader effort and quant comparisons remain
open. [Exact native and grading evidence](../reports/2026-12-13-qwen4-q4-matched-reasoning-ceiling-review.json)

**13 December · reassess the Indic command-copy miss.** Across eleven exact
archived configurations, Qwen4 Q4, Qwen3-4B Instruct Q6 and Qwen3-8B Q4 passed
the unchanged command-copy rubric. Qwen3.5-9B's only miss was the prompt's
terminal period. The same punctuation appears inside the fenced Qwen3.5-2B
and Coder-7B answers. Those two models separately delivered strict JSON
translations that each passed six meaning criteria in Codex review. Their
original broader Indic grades stand. [Archived results and follow-up prompt](../reports/2026-12-13-indic-command-and-translation-archive-review.json)

**13 December · compare Hindi translation and exact output together.**
Eight of eleven archived finals met all requirements in the Codex review.
Dhir 2B Q8 CPU wrapped its otherwise correct translation in Markdown.
Qwen3-1.7B Q6 sent correct plain English without JSON. Dhir 5B Q4 CPU returned
valid JSON but translated the filename, preserving its prior **4/6** grade.
Dhir 2B Q4 passed both requirements on CPU and GPU. This single prompt leaves
the full Indic checklist and human review open.
[Comparison with exact response hashes](../reports/2026-12-13-indic-translation-rubric-archive-extension.json)

**13 December · refine K2's terminal source-workflow outcome.** Its archived
q8 replay emitted six unexecuted read calls as visible text after all six
source bodies were supplied. It never delivered the requested JSON facts.
The same K2 native template rendered a matched inline arm with all six source
bodies and no tool syntax. Qwen4 Q4 retains the actual file-grounding lead.
[K2 replay review and exact alternate prompts](../reports/2026-12-13-k2-archived-tool-echo-and-final-render.json)

**13 December · archived worker-pool source review.** Qwen3-8B Q4's saved answer has no Promise success path and omits the callback parameter. Qwen3.5-0.8B Q8's separate archived answer has an unbounded loop for an infinite limit. Both original eleven-check grades remain unset. The next confined execution preserves both exact inputs and reports each assertion or missing verdict separately. [8B source review](../reports/2026-12-13-qwen3-8b-worker-pool-source-and-grade-queue.json) · [0.8B source review](../reports/2026-12-13-qwen35-0p8b-worker-pool-source-and-grader-admission.json)

**13 December · locate the worker-pool defect in the archived Qwen3.5-0.8B answer.** The saved JavaScript accepts Infinity. The inner loop keeps the item index fixed while growing two collections, which accounts for unbounded allocation consistent with the original V8 heap-exhaustion result. The answer also accepts NaN and stores callback closures without executing them. The original eleven-check grade remains unset. A new isolated per-check diagnostic with authored controls stopped during WSL startup before executing any candidate checks, when host availability fell from **3.80 to 2.82 GiB**. The retry requires **4.5 GiB** available RAM and yields to higher-priority native work. [Source review and grading receipts](../reports/2026-12-13-qwen35-0p8b-worker-pool-source-and-grader-admission.json)

**13 December · Qwen3 Q8 deduplication saves prefill and loses final delivery.** Removing seven byte-identical successful read returns reduced the cold request from **2,698 to 1,460** tokens and prefill from **24.612 to 11.373 s**. Five distinct file bodies and the same incorrect Claude-router lookup stayed in both inputs. The original closed in **38.610 s** with parseable JSON, a failed schema, **3/9 facts**, and **0/8 citations**. The shortened request closed its stream in **15.640 s** with three requests for files already present and no visible final. No returned call executed. Both runs reused zero cached tokens and the owned Job closed with unchanged Windows stopping records. Test source compaction against final delivery and grounding as well as prefill. [Native pair and grade](../reports/2026-12-13-qwen3-q8-tool-history-dedup-native.json)

**13 December · same awake history gives different results with Q4 prefix reuse.** The Q4 and Q6 runs used a single 8K slot, CPU f16 KV, a 1.25 GiB resident ceiling and idle sleep disabled. Every scored request used the same 89-token render and token IDs. Q4 recovered the label in **2/2** full replays and returned `UNKNOWN` in **2/2** replays that reused 45 tokens. Q6 recovered it in **4/4**, including both with reuse. Q4 cached prefill took **0.478–0.583 s** versus **1.006–1.055 s** for full prefill. Q6 calls ended in **5.063–5.906 s**. All eight setup replies were exact `READY`. For this fixture, Q4 without reuse is a reproducible workaround. General file recall and the internal cause remain open. [Matched request, token and closure evidence](../reports/2026-12-13-lfm3-awake-prefix-cache-matched-quants.json)

**13 December · matched LFM3 Q4 and Q6 idle-history test.** At the same 1.25 GiB resident ceiling, 8K single slot, f16 CPU KV and 30-second idle timer, Q6 passed **4/4** and Q4 passed **2/4**. Only the native model path and alias changed. With the same prompts, Q6 recovered the exact label both warm and after sleep. The warm request reused **37 of 81** tokens. After sleep it started with zero cached tokens and returned the label in **6.906 s**. The omitted history returned `UNKNOWN`. Q6 reproduced its four passes at 1.0 GiB. Both Jobs closed with two native sleep/wake cycles and unchanged Windows stopping records. [Matched receipts](../reports/2026-12-13-lfm3-q4-q6-matched-native-idle-history.json)

**13 December · LFM3 Q6 wakes twice and passes 4/4 exact history controls.** At 8K with f16 CPU cache and a 1.0 GiB resident ceiling, the 30-second idle timer brought sampled process RSS down to **7.32 and 7.61 MiB**. A warm request reused **37 of 81** input tokens and returned the exact label. The post-sleep request with that same history reused **0 of 81**, reconstructed it, and returned the label in **8.062 s**. The post-sleep request without the history returned `UNKNOWN` in **3.531 s**. Minimum sampled available RAM was **3.38 GiB**, the Windows stopping records were unchanged and the Job closed. The earlier Q4 run passed **2/4** at a different 1.25 GiB ceiling. Keep the equal-ceiling comparison open. [Native receipts](../reports/2026-12-13-lfm3-q6-ws1-native-idle-and-history.json)

**13 December · Qwen3 Q4 native final-delivery controls finish.** At 2K CPU q8_0 and a 384-token output cap, `tool_choice: none` kept the original 1,573-token prompt and converted three repeated structured reads into three literal tool tags in **22.313 s**. Removing the catalog returned fenced JSON in **25.391 s**. Adding the final user cue returned parseable JSON in **29.297 s**. Both JSON bodies failed the strict schema, scored **3/9 facts and 0/8 citations**, and made five wrong default substitutions. All three received the same six files and executed zero new reads. The owned Job closed and restored the admission observer. [Native receipts](../reports/2026-12-13-six-file-final-delivery-native-qwen3-q4.json)

**12 December · corrected router replay repeats the same three reads.** With the exact Claude router supplied, Qwen3 Q4 received **1,573 input tokens** versus **1,460** in the archived-error arm. Both issued the same three calls for files they already had and produced zero visible final text, in **19.86 and 19.20 s** respectively. Both Jobs closed cleanly. The tool calls stayed unexecuted and no final-answer grade was assigned. [Matched terminal receipts](../reports/2026-12-12-qwen3-06b-q4-matched-native-router-reads.json)

**12 December · compact Qwen3 Q4 finishes three guarded CPU cases.** The verified 2K q8_0 run reserved **119 MiB** cache and sampled a peak **0.569 GiB** resident. The six supplied files rendered as **990 input tokens**. The reply closed in **17.36 s** at **23.60 tok/s** decode. It failed raw JSON. The unchanged fenced body got **4/9 facts and 0/8 citations** and used defaults for five fields governed by current host or local rules. The two literal prompts finished in **0.297 s and 2.047 s**, with both exact checks failing. The Job closed with unchanged monitored events and the same parked observer resumed. The early matched router pair now uses the same launch profile when RAM admits it, with the lighter scan used only before taking the slot. [Native timing, receipt and grade](../reports/2026-12-12-qwen3-06b-q4-compact-native-three-cases.json)

**12 December · matched Bolt E4B occupied-history test.** Four checkpoints saved **51.49 s** of native prefill on a changed 5,687-token request at the same 2 GiB resident ceiling and 8K f16 CPU slot. Both arms supplied the same sources and passed **7/7 facts and 6/6 citations** on their substantive cases, with byte-identical visible responses for all four cases. This adds a compact context-reuse result. Qwen4 still leads the autonomous six-file workflow and independently verified Continue save. [Exact Bolt pair](../reports/2026-12-12-bolt-e4b-5687-checkpoint-pair-complete.json) · [Leaders by task](tasks/2026-12-11-december-article-review/2026-12-11-december-article-review-v0.13.1.md#decisions-for-this-workstation)

## 12 December SQLite task across five models

Eight archived configurations received the same SQLite user question, at temperature 0 and seed 73, with a 1,200-second whole-request deadline and a 4K slot. Each isolated grade covers the same 20 interval fixtures. Qwen4 used a hybrid profile with four GPU expert layers and a 3,072-token limit. The other rows used CPU-only profiles with a 2,048-token limit. Flint and Mistral received the same additional system instruction. Treat times as measured deployments. [Exact inputs, responses and runtime profiles](../reports/2026-12-12-sql-islands-source-and-behavior-cross-model.json)

| Model and setting | Bare query | SQLite fixtures | Time |
|---|---|---|---:|
| GPT-OSS 20B MXFP4, medium | Pass | **20/20** | 1,004.22 s |
| Qwen4-35B-A3B Q4_K_M, high default | Markdown fence | **20/20** after extracting the unchanged query | 280.66 s |
| GPT-OSS 20B MXFP4, low | Markdown fence | 0/20 | 405.86 s |
| GPT-OSS 20B MXFP4, high | No visible SQL | Ungraded | 1,200 s deadline |
| Nemotron 3.5 Bolt 74B, thinking off | Pass | 0/20 | 502.66 s |
| Recursive Flint 1.1 IQ2, resident 3.5 and 2.5 GiB | Pass | 0/20, same query in both | 77.66 and 149.14 s |
| Mistral Small 3.2 UD-IQ2_XXS | Pass | 0/20 | 257.06 s |

This test exposes two practical failure modes. A syntactically plausible query can misuse a nested window function or split nested intervals by looking only at the immediately preceding end. A correct query can still break automated delivery when the model wraps it in Markdown. The 20-fixture pass and the raw format check both matter for code supplied directly to a client.

**12 December.** The Bolt 74B 8K CPU file-effort comparison closed cleanly. All three arms hit the **1,200 s** deadline without a final answer. Thinking off forwarded **5/6** exact file returns, efficient forwarded **4/6**, and thinking on forwarded **3/6**. The last forwarded result in each arm lacked a completed following native turn. The 8K slot reserved **64.00 MiB** for attention KV and **164.69 MiB** for recurrent state. At exit, available physical RAM rose **2.81 GiB** against the live median. The six post-exit samples reached **7.36 GiB**, below the **7.625 GiB** higher-residency gate. The queued controller samples its own admission window. [Closed cohort and passive RAM evidence](../reports/2026-12-12-bolt74-three-file-effort-arms-closed.json)

**12 December.** Bolt 74B thinking on reached the **1,200 s** deadline with **3/6 exact tool results forwarded** and no final. Thinking off forwarded **5/6** under the same deadline. In the first three turns both evaluated **983 fresh tokens**. Thinking on decoded **152** tokens in **346.72 s**, versus **89** in **201.73 s** with thinking off. The efficient arm has started at **638 rendered input tokens**. The unfinished finals remain unscored. [Matched deadlines and efficient handoff](../reports/2026-12-12-bolt74-thinking-on-file-deadline-efficient-start.json)

**12 December.** Bolt 74B thinking off read **five of six** linked sources and reached the deadline without a final answer. The missing file was the local override. Its file-workflow grade stays open. [Exact source-delivery and deadline evidence](../reports/2026-12-12-bolt74-six-files-thinking-off-deadline.json)

**12 December.** Bolt 74B thinking off passed **0/20** isolated SQLite checks. Thinking on and efficient reached the deadline without visible SQL. The three supplied-rule replies recovered the updated retry count and missed the verbatim rule. In the live six-file run, thinking off has returned two exact sources, with **656 of 866 input tokens** reused on its second turn. Final file and editor grades are pending. GPT-OSS 20B medium leads this newer SQLite effort comparison with **20/20**. Qwen4 Q4 still leads the linked-file and saved-edit measures. [Bolt report](model-research/2026-12-11/nemotron-bolt-74b.md) · [SQLite grades](../reports/2026-12-12-bolt74-isolated-sql-and-post-exit-admission.json) · [Rankings and current plan](tasks/2026-12-11-december-article-review/2026-12-11-december-article-review-v0.13.1.md)

**12 December.** Bolt's seven-case 4K CPU f16 Job closed with unchanged monitored Windows events. The omission control requested the exact allowlisted file through `read_file` in **251.56 s**. The fixed control did not execute the call, and the stream delivered no final `UNKNOWN`. The omission stayed unscored. The separate autonomous file-read test remains queued. [Closed cohort](../reports/2026-12-12-bolt74-seven-cases-closed-and-passive-ram.json)

**12 December.** The three Bolt supplied-rule effort arms returned the updated numeric value and failed the full-rule check. Thinking on and efficient returned byte-identical assignment text in **407.25 s** and **406.77 s**. The omission control is live at **293 input tokens** and has no supplied tool return. [Matched replies and omission handoff](../reports/2026-12-12-bolt74-supplied-rule-cohort-and-omission-start.json)

**12 December.** Bolt 74B's thinking-on supplied-rule reply took **407.25 s** and returned the current assignment `retries = 2`. The strict and boundary-normalized full-rule checks both failed. Thinking off delivered the correct numeral in **224.00 s** at the same **353 input tokens**. Efficient mode started with the same supplied rule and **360 input tokens**. [Paired replies and efficient handoff](../reports/2026-12-12-bolt74-supplied-changed-rule-on-complete-and-efficient-handoff.json)

**12 December.** Bolt 74B returned the numeral **2** in **224.00 s** from the supplied changed-rule prompt with thinking off. The retry value matches the current source. The strict and whitespace-normalized full-rule checks both failed. The first answer had **353 uncached input tokens** and **221.63 s** of prefill. Thinking on started with the same prompt and supplied tool return. [Changed-rule evidence](../reports/2026-12-12-bolt74-supplied-changed-rule-off-complete-and-on-handoff.json)

**12 December.** All three Bolt 74B SQLite arms have terminal dispositions. Thinking off delivered the query in **502.66 s**. Thinking on and efficient both reached **1,200 s** without visible SQL. Efficient streamed **2,231 reasoning characters** and reached a native decode counter of **494**. Both deadlines remain unscored, and the off answer awaits the isolated frozen suite. The same server cleared the slot and started the first supplied changed-rule case with **353 prompt tokens**. [Three effort outcomes](../reports/2026-12-12-bolt74-sql-effort-closed-and-supplied-rule-start.json)

**12 December.** Bolt 74B's thinking-on SQLite arm hit the **1,200 s** deadline with **2,018 streamed reasoning characters** and no visible SQL. The native log reached a **498-token** decode counter, then recorded cancellation and slot release. The same process started efficient mode with **129 input tokens**, versus **122** in the thinking-off and thinking-on arms. The timed-out result remains unscored. [Terminal stream and handoff](../reports/2026-12-12-bolt74-sql-thinking-on-deadline-and-efficient-handoff.json)

**12 December.** Bolt 74B's thinking-off SQLite case delivered one bare query in **502.66 s**. The unchanged source nests a window call and compares with only the previous interval's end. The nested-overlap counterexample and terminal stream are verified. The isolated score is pending, and the thinking-on arm is now active. [First SQL source review](../reports/2026-12-12-bolt74-frozen-sql-off-first-source-review.json)

**12 December.** Dropping three archived Qwen4 reasoning blocks preserved both exact facts and strict JSON in the matched 8K CPU q8_0 replay. Measured input was **2,872 vs 2,260** uncached tokens. Keeping history took **929.19 s** and dropping it took **859.41 s**. Prefill fell by **122.33 s** and total time by **69.78 s**. The owned Job closed with the reviewed event history unchanged. The changed-rule editor check remains open. [Verified paired replies and Windows samples](../reports/2026-12-12-qwen4-archive-thinking-retention-pair-closed.json)

**12 December ? GPT-OSS medium passes SQLite.** Its unchanged bare query passed **20/20** isolated checks. Low passed **0/20**. The later **3 GiB** low replay finished in **277.61 s**, versus **405.86 s** at **2.5 GiB**, with byte-identical visible SQL and reasoning. These runs distinguish a speed change from an answer-quality change on this fixture. [Medium grade](../reports/2026-12-12-gpt-oss20b-harmony-medium-sql-isolated-grade.json) ? [Exact residency replay](../reports/2026-12-12-gpt-oss20b-harmony-low-ws3-replay-closed.json)

**12 December ? Bolt 74B qualifies for short text on CPU.** Both exact literals completed at **20.27 and 39.47 s** in one 2K f16 slot. The full-weight model used a **2.5 GiB** resident cap and no GPU offload. Its coding and file-grounding ranks remain open. GPT-OSS's low-effort fenced SQLite body passed **0/20** in isolation. Its medium answer still awaits execution. [Bolt literals](../reports/2026-12-12-bolt74-official-text-first-native-literals.json) ? [GPT-OSS grade](../reports/2026-12-12-gpt-oss20b-harmony-low-sql-isolated-grade.json)

**12 December ? close the matched GPT-OSS SQLite effort comparison.** With one CPU slot, the same **165-token** request and a **2.5 GiB** resident cap, low finished in **405.86 s**, medium in **1,004.22 s**, and high reached **1,200 s** without visible SQL. Medium met the query-only contract and addressed the nested-interval error on source review. Isolated grades for both completed answers are pending. [Exact matched results](../reports/2026-12-12-gpt-oss20b-harmony-sql-effort-closeout.json)

**12 December · GPT-OSS medium addresses the nested-interval error in source review.** The unchanged medium reply uses a running earlier maximum and passed the query-only format. It completed in **1,004.22 s**, against **405.86 s** for low at the same **165-token** input and **2.5 GiB** cap. Both replies await isolated behavior scores. [Verified response evidence](../reports/2026-12-12-gpt-oss20b-harmony-medium-sql-source-review.json)

**12 December · Flint 1.1 publisher sampler isolated grades.** Against greedy at the same native profile, the sampler's Python reply completes sooner and falls from **34/34 to 4/34** behavior checks. All 30 operation traces fail on the returned cache. Both TypeScript answers score **24/26**, but the publisher sampler fails strict compilation and the explicit-undefined default case. The sampler's SQLite answer reached its output limit. [Exact isolated grades and source hashes](../reports/2026-12-12-flint11-publisher-sampler-isolated-grades.json)

**12 December · GPT-OSS 20B MXFP4 qualifies at low Harmony effort.** One 2K CPU slot with a 2.5 GiB resident ceiling delivered both exact short literals. English took **38.53 s** and Hindi **50.48 s**, with **54 MiB** native CPU KV allocation. This is the 57th observed checkpoint. Bolt 74B remains the only first-reply target. Linked instructions, code, occupied context and the editor have no new GPT-OSS grade. [GPT-OSS measurement](../reports/2026-12-12-gpt-oss20b-mxfp4-first-literals.json) · [Current ranked metrics](tasks/2026-12-11-december-article-review/2026-12-11-december-article-review-v0.13.1.md#ranking-and-current-position)

**12 December · grade Mistral SQLite and close Sarvam's reasoning comparison.** Mistral's unchanged query passed **0/20** isolated SQLite checks. Sarvam's 32-token reasoning budget delivered a final in all four matched cases. Its thinking-on greeting stayed exact at **8.219 s**. All three Hindi path finals translated the filename, including the larger uncapped-thinking request. [Mistral grade](../reports/2026-12-12-mistral-frozen-sql-isolated-0-of-20.json) · [Sarvam results](../reports/2026-12-12-sarvam30-budget32-hindi512-closed.json)

**12 December · close Mistral Small 3.2's compact coding run.** SQLite returned query-only source and awaits its isolated grade. Python and TypeScript exhausted their **1,200 s** limits without terminal answers. The exact 4K CPU run remains one observed configuration; its planned larger working-set comparison requires exact weight restoration. [Three-case closeout](../reports/2026-12-12-mistral-frozen-code-closeout-and-passive-ram.json)

**12 December · Mistral Small 3.2 UD-IQ2_XXS.** The concise 4K CPU profile finished its first frozen SQLite reply in **257.062 s**. Its raw response is query-only. Source review found an invalid window definition and an interval filter that admits empty rows. The executable score remains open. [Original-answer review](../reports/2026-12-12-mistral-small32-ws35-first-frozen-sql-review.json)

**12 December · Sarvam 30B Indic IQ2_M.** At 2K with CPU f16 KV, thinking on
produced exact READY in **17.703 s**. English off and both Hindi arms emitted
only reasoning up to the 192-token cap. This qualifies a new model identity.
Its linked-file, code and Hindi fidelity grades remain open.
[Four literal results](../reports/2026-12-12-sarvam30-indic-thinking-literal-qualification.json) · [Model report](model-research/2026-12-11/sarvam-30b-iq2-m-indic.md)

**12 December · follow up on Flint 1.1's Python result.** The unchanged implementation that passed **34/34** frozen behavior checks accepted Boolean capacity and let a NaN TTL entry survive an advance of 1,000,000 seconds. K2's high/512 implementation had the same outcomes on the separate constructor checks. [Flint diagnostic](../reports/2026-12-12-flint11-ttl-constructor-diagnostics.json) · [K2 diagnostic](../reports/2026-12-11-k2-high512-heldout-and-compact-queue-closure.json)

**12 December · Flint 1.1 intact UD-IQ2_XXS.** The 4K CPU f16 replies passed **34/34** Python behavior checks inside a Markdown fence, **24/26** strict TypeScript checks and **0/20** SQLite checks. The 2.5 and 3.5 GiB working-set profiles returned the same three implementations. Count one grade per implementation. The earlier **11/12** broad coding result is from the original Flint UD-IQ3_XXS. [Matched Flint 1.1 grades](../reports/2026-12-12-flint11-matched-coding-isolated-grades.json)

**11 December · latest ranked checkpoint.** Qwen4 Q4 leads the six-file instruction and verified editor-save tests. Qwen3.5-9B Q4 is the faster grounded reference. Bonsai 2.5 PTQ1_0 is the compact candidate with a strong Python case. Flint leads the older frozen full coding suite. K2 IQ2 qualifies on short replies and read all six files under both efforts, with no visible final on either. Its unchanged high/128 and low/512 SQLite answers each passed 0/20 checks. High/512 Python passed 34/34 frozen checks inside its fence and failed two held-out edge cases. [Ranked handoff and pending lanes](tasks/2026-12-05-qwen4-35b-plan/2026-12-11-article-decisions-and-handoff.md) · [K2 closed and graded cases](../reports/2026-12-11-k2-high512-heldout-and-compact-queue-closure.json) · [Current article-driven test order](tasks/2026-12-11-december-article-review/2026-12-11-december-article-review-v0.13.1.md#execution-checklist-and-decision-rules)

**11 December · Qwen4's saved Continue edit passes 6/6 and 12/12.** The exact file written through the normal Accept control passes every isolated merge group. The changed-rule request and Copilot result remain open. Mistral's shorter supplied history starts visible text **139.39 s** earlier, while both arms end at the deadline without a score. [Saved-file grade](../reports/2026-12-11-qwen4-continue-exact-saved-merge-behavior.json) · [Closed shorter arm](../reports/2026-12-11-mistral-small32-iq2-final-only-deduplicated-closed.json)

**11 December · Mistral's archived history reached the cutoff.** The final-only 3.5 GiB CPU arm supplied all six files and displayed **661 characters** before the 1,200 s deadline. No completed source grade. The matched deduplicated arm has started. [Archived arm](../reports/2026-12-11-mistral-small32-iq2-final-only-archived-closed.json)

**11 December · dense Qwen3-32B IQ2_XXS qualifies.** The one-slot CPU profile returned `READY.` in **16.06 s** and the exact Hindi path in **47.83 s**. It used **512 MiB** f16 CPU KV and decoded **0.28 tok/s** in both short checks at a **4 GiB** resident ceiling. This establishes its first native responses. Code and file-grounding scores stay open. [Qwen3-32B standalone report](model-research/2026-12-11/qwen3-32b-iq2.md)

**11 December · first verified Qwen4 save in Continue.** Normal Accept wrote the generated Python merge edit in **1,142.59 s** with Q4_K_M and an 8K q8 CPU slot. VS Code added a final newline and preserved the proposal's AST. No executable grade has been assigned to this saved file. Continue's automatic post-edit generation prevented submission of the changed-rule question. [Live edit and stop receipts](../reports/2026-12-11-qwen4-continue-cpu8k-saved-edit-and-followup-stop.json)

**11 December · Bolt E4B grounds six actual files.** Thinking off completed the 8K, three-tool fixture in **98.66 s**, scoring **7/9 facts and 6/8 grounded citations**. Thinking on received the same six exact files and hit the 1,024-token output limit in **308.45 s** with no final text. The saved-edit workflow remains open. [Matched source-tool runs](../reports/2026-12-11-bolt-e4b-8k-actual-tools-pair.json)

**11 December · first Granite H-Small IQ2_XXS evidence.** Exact `READY` in **3.485 s**, altered Hindi filename in **21.015 s**, and **32.00 MiB** attention K/V plus **147.48 MiB** recurrent state at 2K on CPU. Source grounding, executable code and a comparable long-context result remain open. [Granite model report](model-research/2026-12-11/granite4-h-small-iq2.md)

**11 December · Devstral at 4.5 GiB resident.** The same six-file task finished in **981.84 s** with six verified reads and a normal stop, compared with a deadline at 1.5 GiB. The final has extra text after a JSON object, so the strict source rubric has no fact or citation grade. [Closed matched workflow](../reports/2026-12-11-devstral-iq2-cpu-4p5-files-closed.json)

**11 December · two completed low-bit Mistral-family controls.** Magistral's concise explicit-thinking setting took **116.28 s** for a greeting with extra punctuation and **102.41 s** for the exact Hindi path. Its concise neutral setting returned both exact in **22.16 s** and **33.30 s**. Devstral produced source-only SQLite in 350.41 s and scored **0/20** on the unchanged query. [Magistral](../reports/2026-12-11-magistral-iq2-1p5-concise-thinking.json) · [Devstral](../reports/2026-12-11-devstral-iq2-sql-isolated-grade.json)

**11 December · Qwen3-14B capped at 256 reasoning tokens.** The real six-file question reached the 1,200 s limit at 2 GiB resident and 640 MiB f16 KV. One exact source reached the model and there was no visible final. The earlier thinking-off result at 4 GiB resident scored 6/9 facts and 5/8 citations. This outcome adds no quality score and changes both thinking and residency. [Closed capped run](../reports/2026-12-11-qwen3-14b-iq3-2p0-cap256-files.json)

**11 December · Magistral default-system results.** At **1.5 GiB** resident, the original default-system greeting returned exact `READY` in **181.77 s**. The Hindi path reached the **600 s** deadline after emitting **423 reasoning characters** and zero visible answer characters. The native 128-token reasoning budget activated for both requests. Both used the same **320 MiB** f16 CPU KV allocation, and available Windows RAM stayed above **3.84 GiB**. The matched concise system message returned exact READY in 22.16 s and the Hindi path in 33.30 s. [Matched comparison](../reports/2026-12-10-mistral-m40-cpu2k-1p5-system-pair.json) [Native receipt](../reports/2026-12-10-mistral-m40-cpu2k-1p5-default.json)

**10 December · intact Flint 1.1 CPU qualification.** The 11.09 GiB UD-IQ2_XXS passed both literal requests at a **2.0 GiB** resident ceiling, with **14.66 s** English and **28.23 s** Hindi. Native reasoning budget 128 activated for both. Inkling Mini used a 1.5 GiB ceiling and its model-specific minimal effort, so the short timings describe each deployment. Flint 1.1's matched coding evidence is still open. [Flint 1.1](model-research/2026-12-10/flint11-reap50-and-intact.md) · [Inkling Mini](model-research/2026-12-02/inkling.md)

**10 December · Inkling Mini apps-open CPU qualification.** The portable 8.49 GB UD-IQ2_XXS passed both English and exact Hindi paths at minimal effort with a **1.5 GiB** resident ceiling. The greeting took **33.05 s** and the Hindi final **112.56 s**. Both keep reasoning in its own API field. The 2K CPU slot measured **264 MiB** attention KV plus **3.66 MiB** recurrent state. Precision, real files and held-out coding remain open. [Standalone model record](model-research/2026-12-02/inkling.md)

**10 December · dense Qwen3-14B IQ3 coding.** The same CPU configuration that read six exact sources and scored 6/9 facts passed **0/3** completed frozen coding tasks. Individual behavior checks were TTL/LRU **0/34**, two-file invoice **11/15** and SQLite intervals **0/20**. TypeScript was stopped and remains ungraded. The observable defects are constructor signature, rounding and Boolean validation, and incorrect interval merging. [Isolated results](../reports/2026-12-10-qwen3-14b-iq3-frozen-prefix-isolated.json) · [Full model record](model-research/2026-12-10/qwen3-14b-iq3-xxs.md)

**10 December · two dense Mistral 24B checkpoints.** Mistral Small 3.2 returned **2/2** exact literals, including Hindi in **128.69 s**. Magistral Small 1.2 returned **1/2** under a native 128-token reasoning cap. It translated the Hindi path over **401.72 s**. Mistral Small used **108.10 s** for greeting prefill on its default system prompt, while Magistral used **25.43 s** of prefill and delivered its first visible greeting after **92.36 s**. These use the same 2K f16 CPU slot and 3.5 GiB resident ceiling. Actual code, file grounding and higher quantization are still open. [Mistral Small](model-research/2026-12-10/mistral-small32-iq2.md) · [Magistral Small](model-research/2026-12-10/magistral-small12-iq2.md)

**10 December · Sarvam-M literal and response-format comparison.** The 24B IQ2_XS is **2/2** for raw English and Hindi literals with thinking off in **11.33 s** and **24.09 s**. With thinking on, both replies include a thought segment in the content field and fail the exact format. The publisher's suffix parser recovers **2/2** at **269.70 s** and **417.30 s**. These are short diagnostic results at 4K CPU f16 and 3.5 GiB peak residence. File and coding ranks are still based on the measured shared tasks. [Sarvam-M configuration, findings and open work](model-research/2026-12-10/sarvam-m.md) · [Leaders by task](tasks/2026-12-05-qwen4-35b-plan/2026-12-09-research-and-resume.md#status-and-ranking)

**10 December · matched instruction and precision results.** Qwen4 35B Q4 still leads the actual six-file workflow with **9/9 facts and 8/8 grounded citations**. Dense Qwen3-14B IQ3_XXS retrieved the same six sources, scored **6/9 and 5/8**, and took **19m 07s** with thinking off. It returned three wrong fact fields and an unsorted source inventory. [Current rankings](tasks/2026-12-05-qwen4-35b-plan/2026-12-09-research-and-resume.md#status-and-ranking) · [Qwen3-14B unchanged file result](model-research/2026-12-10/qwen3-14b-iq3-xxs.md)

LFM3 Q4_K_M, Q6_K and QAD Q4_0 received byte-identical source prompts through the same 8K CPU path. Q6_K led the eager replay with **5/9 facts and 3/8 citations**. QAD used less resident memory, **1.20 GiB** peak, and scored **3/9 facts** in both histories, with **1/8** eager and **0/8** deferred citations. Higher-precision coding remains open. Param2 Q2_K produced four native outputs under a 3.5 GiB resident cap and missed every exact greeting and Hindi-path condition. [LFM3 quant comparison](model-research/2026-12-09/lfm3-17b.md) · [Param2 short screen](model-research/2026-12-10/param2-17b-low-bit.md)

**10 December · Devstral Small 2507 IQ2_XXS.** Exact `READY` in **236.58 s** and exact Hindi path in **244.14 s** at 4.5 GiB peak CPU working set. Native prompt counts of 1,233 and 1,254 include the built-in default system instructions. The 2K slot reserves **320 MiB** of f16 KV. A matched 1.5 GiB pair measured the short explicit system message at **14.03 s** for the greeting and **25.73 s** for the Hindi path. The same-cap implicit requests took **253.74 s** and **290.89 s**. All four replies were exact. Its compact 4K run found all six files with 640 MiB CPU KV and reached the deadline at 1,200.14 s with a partial answer. It has no grounded fact or citation score. [Closed 4K workflow](../reports/2026-12-10-devstral-iq2-cpu-1p5-files.json) [Matched native pair](../reports/2026-12-10-devstral-iq2-cpu-1p5-pair.json) [Native scope and next measurements](model-research/2026-12-10/devstral-small-2507-iq2.md)

**10 December · LFM3's publisher sampler and thinking cap.** With thinking off, one of three frozen coding prompts completed. Its invoice still used an unbound `Decimal` and rounded per line. The other two requests used all 3,072 tokens. With the native 256-token cap, all three exhausted both reasoning and overall output budgets. [Exact paired cohort](../reports/2026-12-10-lfm3-publisher-sampling-capped-reasoning.json)

**10 December · LFM3 structured final.** With all six source files present, asking for a final without tools still used 1,024 tokens without completing. A generic JSON constraint ended both replays in under 48 s. Each copied a prior file response rather than answering, so both graded **0/9 facts and 0/8 grounded citations**. [Matched replay measurements](../reports/2026-12-10-lfm3-final-only-vs-json-object.json)

**10 December · best measured Qwen4 partial reuse after a rule edit.** Four checkpoints at 1,024-token spacing restored **3,009 of 6,236 tokens** and answered in **570.92 s**. Two at the same spacing reused zero tokens and took **889.36 s**. Both changed-rule answers were byte-identical with **7/7 facts and 6/6 source mappings**. The four-checkpoint profile kept about **126.19 MiB** more saved state. This improves repeated instruction-heavy turns when a usable state survives before the change. The cold request still took **910.80 s**. [Full four-case run](../reports/2026-12-10-qwen4-multiturn-6236-cp4-spacing1024-closed.json) · [Matched two-checkpoint run](../reports/2026-12-10-qwen4-multiturn-6236-cp2-spacing1024-closed.json)

**10 December · Qwen4 multi-turn reuse and fresh rules.** At 6,236 actual input tokens, a repeat reused 6,232 and cut the reply from **852.66 to 117.94 s**. A changed rule invalidated both saved checkpoints and took **931.14 s** after a full prefill. All three answers pass **7/7 facts and 6/6 source mappings**, including the new rule. Omission returned exact `UNKNOWN` in **30.38 s**. [Closed matched cohort](../reports/2026-12-10-qwen4-multiturn-6236-cp2-spacing8192-closed.json)

**10 December · LFM3 frozen coding.** Thinking off delivered **3/12** normal finals. Multi-file omitted required imports, TypeScript accepted unsafe numeric inputs, and JavaScript offered two fenced merges with shallow aliases. The three matched thinking-on cases exhausted **3,072 tokens** with no visible result. The entire 8K CPU cohort stayed at about **1.23 GiB** peak working set and closed without a new monitored event. [All 15 results](../reports/2026-12-10-lfm3-q4-cpu8k-frozen-full12-and-thinking.json)

**10 December · Nemotron 3.5 Bolt E4B Q4.** Exact greeting **0.594 s** with thinking off and **0.750 s** with it on. Exact Hindi path **1.610 s**. One 2K CPU slot used **77 MiB** KV and **3.16 GiB** peak residency. The short-test result qualifies the model for the real source and frozen-code comparisons. [Native qualification](../reports/2026-12-10-nemotron-bolt-e4b-q4-first-cpu-qualification.json)

**10 December · isolated coding evidence.** Qwen4 passed the frozen JavaScript deep merge **8/8** after extracting the unchanged code from a fence. Its JavaScript pool stayed pending after all three callbacks ran. Qwen2.5-Coder-14B passed inventory **10/10**, recovered **14/15** cross-file checks and returned 10 of 12 requests. DeepSeek reached all selected TypeScript and SQLite checks and scored **6/26** and **0/20**. Original formatting and native deadlines remain separate evidence. [Isolated grades](../reports/2026-12-10-three-model-isolated-coding-grades.json)

**10 December · LFM3 retrieves the files and exhausts its final answer budget.** The four measured arms each read all six instruction files. A 16-tool deferred request used **399** initial tokens versus **1,512** eager, but ended at **194.33 s** compared with **171.99 s** eager. Both deferred arms made two additional search calls. Every final had **1,024 generated tokens** and zero visible answer characters. There is no grounded fact or citation score for these runs. [Four native cohorts](../reports/2026-12-10-lfm3-q4-eager-deferred-real-grounding.json)

**10 December · Qwen4 retains the changed rule at 12,267 actual tokens.** Cold, repeat and edited supplied-context answers score **7/7 facts and 6/6 source mappings**. The edited answer uses the new rule in **1,178.42 s**. Omission returns exact `UNKNOWN` in **33.09 s**. The full CPU cohort closes with unchanged monitored events. The two-checkpoint configuration is queued for the same input. [All four occupied 16K-slot cases](../reports/2026-12-10-qwen4-q4-cpu16k-occupied-closed.json)

**10 December · zero-checkpoint repeat at 12,267 tokens.** The unchanged repeat used **zero retained tokens** and finished in **1,158.64 s**, against **1,161.26 s** cold. It returned the same strict JSON with **7/7 facts and 6/6 source mappings**. First visible text took **1,093.69 s**; native prefill accounted for **1,066.05 s**. Reusing a saved state is the next matched test at this occupied input size. [Exact pair](../reports/2026-12-10-qwen4-q4-cpu16k-occupied-repeat.json)

**10 December · Qwen4 at 12,267 actual input tokens.** A 16K CPU q8_0 slot and 4 GiB process working-set ceiling produced strict JSON with **7/7 facts and 6/6 source mappings** in **1,161.26 s**. Cold prefill took **1,070.45 s** at **11.46 tok/s**. The slot reserved **212.50 MiB** for attention and index caches, twice the 8K allocation. The zero-checkpoint repeat and changed rule remain in progress. [Cold context evidence](../reports/2026-12-10-qwen4-q4-cpu16k-occupied-cold.json)

**10 December · Qwen4 6K checkpoint repeat.** At **6,144 input tokens**, the unchanged repeat used **6,140** retained tokens and processed four in **1.010 s** of native prefill. Its **74.078 s** wire reply was byte-identical to the new cold response, with **7/7 facts and 6/6 source mappings**. The prior zero-checkpoint repeat took **754.80 s**. The middle edit reread all 6,144 tokens, applied the new rule in **660.30 s**, and retained **7/7 facts and 6/6 source mappings**. The omitted source returned exact `UNKNOWN` in **26.36 s**. The 16K-slot test followed the clean closure. [Four measured cases](../reports/2026-12-10-qwen4-q4-cpu-checkpoint2-6144-closed.json)

**10 December · Qwen4 fresh-rule and omission checks with checkpoints.** The changed-middle request reprocessed all **4,066** tokens and scored **7/7 facts and 6/6 source mappings**, with the new rule present, in **501.81 s**. The omitted source returned exact `UNKNOWN` in **26.25 s**. The unchanged repeat was the fast arm. Both middle checkpoints invalidated as expected and the Job closed cleanly. [Completed comparison](../reports/2026-12-10-qwen4-q4-cpu-checkpoint2-4096-closed.json)

**10 December · Qwen4 CPU prompt checkpoints.** In the same 8K slot, the two-checkpoint arm reused **4,062 of 4,066** tokens on the repeated rule question. Prefill took **1.415 s**, compared with **526.423 s** in the prior zero-checkpoint control. The repeat took **115.235 s** on the wire, with **7/7 facts and 6/6 source mappings**. One restored snapshot was **63.094 MiB**. The four-request cohort then closed with the fresh rule and omission checks passing. [Exact matched repeat](../reports/2026-12-10-qwen4-q4-cpu-4k-checkpoint2-repeat.json)

**10 December · LFM3 1.7B Q4_K_M.** The already-loaded CPU model returned exact `READY` in **0.406 s** with thinking off and **4.297 s** with it on. Startup took **4.27 s**, peak residency was **1.16 GiB**, and the 2K f16 attention allocation was **29 MiB**. The Hindi path appeared within a longer answer that hit the output limit. Coding, actual file reads and the editor remain unscored. [Exact qualification](../reports/2026-12-10-lfm3-q4-cpu2k-first-qualification.json)

**10 December · DeepSeek 14B at 8.5 GiB CPU residency.** The publisher-style Q4 greeting returned `READY` after leading newlines in **140.92 s**. The frozen Python TTL/LRU case reached its **1,200 s** deadline without code. The 256-token reasoning cap closed the native thinking channel while visible deliberation continued. The 4K slot allocated **768 MiB** of f16 KV on CPU. SQLite completed in **338.53 s** and failed strict format. A static trace found that its query merges disjoint bookings. TypeScript delivered fenced code in **610.48 s** with unsafe integers, incorrect error labels and missing exports on review. Both isolated grades remain queued. [Greeting](../reports/2026-12-10-deepseek-14b-ws8p5-visible-greeting.json) · [TTL/LRU receipt](../reports/2026-12-10-deepseek-14b-ws8p5-ttl-capped-closed.json) · [SQLite review](../reports/2026-12-10-deepseek-14b-ws8p5-sql-capped-source-review.json) · [TypeScript review](../reports/2026-12-10-deepseek-14b-ws8p5-ts-capped-source-review.json)

**9 December · 4K freshness and abstention.** In the 8K CPU q8_0 slot, Qwen4 answered all three 4,066-token requests with 7/7 facts and 6/6 source mappings. It returned the new middle value in 584.42 s and answered exactly `UNKNOWN` when the source was absent. The profile did a full prefill on both the repeated and edited inputs. This gives a clean correctness baseline for the two-checkpoint comparison. [Four-case closed result](../reports/2026-12-09-qwen4-q4-cpu8k-occupied-4096-closed.json)

**9 December · Qwen4 actual 4,066-token cold input.** The 8K CPU q8_0 deployment returned all seven facts and six source mappings in 715.31 s. Its 540.32 s of prefill dominates the cold wait. The native startup reserves 106.25 MiB across attention and index cache, plus 63.09 MiB of recurrent state. The next comparison is the repeated input and an edited middle rule. [Cold evidence](../reports/2026-12-09-qwen4-q4-cpu8k-occupied-4096-cold.json)

**9 December evening · editor latency and file accuracy.** Qwen4's 4 GiB CPU profile delivered the four-file Continue diagnosis in 607.04 s, versus 291.09 s for the earlier 6 GiB run with identical request bytes. It correctly identified falsy overrides, missing keys and nested mutation, with one overgeneralization about empty dictionaries. The two bare native greetings took 8.00 s and 20.03 s while the 516-token Continue greeting took 194.33 s. For an interactive deployment on this PC, measure the client's full prompt and time to visible output. [Measured native profile](../reports/2026-12-09-qwen4-q4-cpu-4gib-qualification.json) · [Two live Continue turns](../reports/2026-12-09-qwen4-q4-continue-4gib-chat.json)

**9 December · source-grounded coding.** Qwen4 Q4 leads the matched six-file deployments at 9/9 facts and 8/8 citations. Qwen3.5-9B Q4 got 9/9 and 7/8 in 346 s, and Bonsai PTQ1_0 got 8/9 and 7/8 in 765 s. Flint leads the broader frozen coding cases among the reported candidates. Replaying two real Continue requests with only read and edit tools saved 1,125 input tokens per turn. The smaller tool set still needs a live save test. [Rankings and limitations by metric](tasks/2026-12-05-qwen4-35b-plan/2026-12-09-research-and-resume.md#status-and-ranking) · [Native token measurement](../reports/2026-12-09-qwen4-continue-tool-token-cost.json)

**8 December Qwen4-35B-A3B Q4_K_M on CPU.** The same Q4 used in the GPU comparison serves a 2K q8_0 slot. Its exact greeting takes **3.563 s** with effort off and **9.171 s** at high. The first nested effort form stops during rendering before inference. In its separate 8K Continue profile, `READY` takes **100.573 s** and the correct four-file diagnosis **291.088 s**. The 3,497-token Agent request takes **450.506 s** to request a file read. The tool returns the exact source and the requested switch interrupts the next response. The saved-edit and fresh-rule checks remain open. [CPU API settings](tasks/2026-12-05-qwen4-35b-plan/qwen4-35b-q4.md#same-q4-weights-on-cpu) · [CPU editor evidence](../reports/2026-12-08-qwen4-35b-q4-8k-cpu-live-continue.json)

**7 December DeepSeek-R1-Distill-Qwen-14B Q4_K_M.** The default 4K CPU greeting uses all **192 generated tokens** in reasoning and produces no visible answer. The matched **16-token reasoning budget** forces the thinking tag closed and first displays text in **13.843 s**. The visible text continues to analyze the prompt and reaches the output cap. The exact publisher-style prompt with temperature 0.6 also uses all 192 tokens without an answer, in **92.000 s**. The effort labels on the stock template render identically. A bounded publisher-style arm and coding trials remain open. [DeepSeek exact conditions](tasks/2026-12-07-deepseek14b/deepseek-r1-distill-qwen-14b.md)

**7 December Qwen2.5-Coder-14B Q4_K_M.** The first CPU 4K greeting is exact in **6.141 s**. Its TTL/LRU body passes **4/34**, and its raw fill-in-the-middle insertion repeats the 7B's **6/11** result and unhashable-input error. The native file test makes no reads and gets **2/9 facts and 0/8 grounded citations** inside its fence, even though it names `AGENTS.md`. When given actual source bytes directly, all three 4K context answers preserve **7/7 facts and 6/6 citations** inside fences. Its normal Continue source reply reverses the falsy-value rule. Qwen4 remains ahead on the common instruction and Python tasks. [Qwen 14B evidence and pending checks](tasks/2026-12-07-qwen25-coder14/qwen25-coder-14b-q4.md)

**7 December Gemma 3 12B.** The QAT-derived Q4_0 copied the Hindi filename exactly at three CPU residency ceilings. Raising the ceiling from 5.5 to 8.5 GiB raised decode from **0.254 to 2.121 tok/s** and reduced wall time from **34.516 to 8.985 s**. The measured 2K KV allocation stayed **528 MiB**. The native template drops the tested file schema. Its first frozen Python response passes **4/34** and overwrites expiry on a successful read. [Gemma 12B comparison](tasks/2026-12-07-gemma3-12b/gemma3-12b-qat.md)

On a 4K CPU final-only replay with six verified source returns, Gemma gets **8/9 facts and 7/8 grounded citations** inside its JSON fence in **502.313 s**. It reverses the cache-deletion prohibition. The earlier six-file discovery ended at its final deadline. Qwen4 remains the stronger measured option for autonomous discovery and policy enforcement. [Gemma source result](tasks/2026-12-07-gemma3-12b/gemma3-12b-qat.md#read-only-file-adapter)

Gemma 12B's screenshot yields **10/12** exact fields inside a fence and two extra rows. Qwen4's strict result is **12/12**. Gemma invents five rows when given no screenshot. Normal Continue sends four exact files, and its partial output names the right instruction paths but gets the falsy override behavior wrong. [Screenshot comparison and editor evidence](tasks/2026-12-07-gemma3-12b/gemma3-12b-qat.md#screenshot-diagnostics)

**7 December NVIDIA Dory 4B.** At two loops with a 256-token reasoning budget, Dory returned strict Python and passed **34/34** frozen TTL/LRU checks in **211.672 s** on CPU. A separate check found that `NaN` TTL leaves a value retrievable after the clock advances. Both autonomous file workflows delivered **6/6** sources and stopped before a complete final. Replaying those six exact file returns with further tool calls disabled scored **9/9 facts and 8/8 citations** in **442.250 s**. Its unsorted source inventory failed the strict contract. The Qwen4 and Bonsai results include the complete tool workflow under their own profiles. [Dory comparison](tasks/2026-12-07-dory-4b/dory-4b-q5.md)

**7 December Olmo 3 7B Think.** The empty-thought template delivered `READY` in **8.063 s** and missed the Hindi path. The unchanged TTL/LRU question yielded a complete program in **421.515 s** and scored **0/34** because its constructor omitted the injected clock. The six-file manual adapter received a final in **101.062 s** with **0/6** actual reads, **2/9** facts and **0/8** grounded citations. Olmo retained all seven facts inside fences when sources were supplied inline. The model remains a CPU/context comparator. [Olmo matched report](tasks/2026-12-07-olmo3-7b/olmo3-7b-think.md)

**7 December Param-1 Instruct.** Q4 and Q6 both copied the exact Hindi filename and missed the exact `READY` instruction. Q4 scored **4/34** on TTL/LRU. Q6 repeated itself at frequency penalties 0.00 and 0.50, and both runs timed out. Q4 read **1/6** files and produced the same malformed final at 2K and 4K. Available context was sufficient for both delivered turns. Qwen4 and Bonsai remain ahead on both linked-file and isolated code evidence. [Param-1 report](tasks/2026-12-07-param1-instruct/param1-q4.md)

**7 December Sarvam-1 base control.** Both city examples passed. Both original path copies failed, and both short demonstrated copies passed. The two Python continuations parsed and passed 1/6 isolated behaviors. The 7,642-token context reused its prefix under all four cache combinations and failed exact long-path retrieval. GPU q8_0 used 476 MiB and answered cold in 2.468 s. CPU q8_0 allocated the same cache in RAM and answered cold in 14.531 s. [Sarvam-1 model report](tasks/2026-12-07-sarvam1/sarvam1-iq4xs.md)

## 7 December · compact agent versus Qwen4

| Matched task | Bonsai 2.5 PTQ1_0 | Qwen4-35B Q4_K_M |
|---|---|---|
| Linked files, 512 reasoning tokens allowed per turn | Six real files. 8/9 typed facts and 7/8 grounded citations in 765.5 s. It copied one Devanagari letter incorrectly. | Six real files. 9/9 typed facts and 8/8 grounded citations in 832.0 s. |
| Python TTL/LRU, 512 reasoning and 3,072 output tokens allowed | 34/34 frozen behaviors, source-only format failed. A separate NaN input left a cache item without normal expiry. 367.2 s at 30 GPU layers. | 34/34 frozen behaviors, source-only format failed. The same NaN input raises `ValueError`. 355.1 s at four GPU expert layers. [NaN check](../reports/2026-12-07-qwen4-35b-q4-ttl-nan-diagnostic.json) |
| 4K slot, CPU f16 KV, roughly 1K actual inline input | All four controls passed at 40 GPU layers. Cold/repeat/edit took 195.2/175.7/213.5 s. CPU attention/state arenas were 256.00/149.62 MiB. | All four controls passed at four GPU expert layers and a 4.5 GiB working-set ceiling. Cold/repeat/edit took 300.0/72.2/239.2 s. CPU attention plus sparse-index arena was 100 MiB and recurrent state 63.09 MiB. |
| Normal VS Code | Separate synthetic workspace prepared. Live test awaits its qualified 8K profile. | Continue displayed the greeting, received four byte-exact attachments and read the proposed edit's target. Its exact proposal passed 6/6 isolated merge groups. Accept/save and freshness still need live verification. [Proposal grade](../reports/2026-12-07-qwen4-35b-q4-archived-continue-proposal-grade.json) |

The same questions and scores are useful comparisons. The actual tokenizer lengths, build, placement and reasoning template differ. For now, Qwen4 has the more accurate file-workflow result, and Bonsai offers smaller weights and a good first coding result. Broader coding and normal editor results are required before a promotion. [Bonsai model report](tasks/2026-12-05-qwen4-35b-plan/bonsai-2.5.md) · [Qwen4 model report](tasks/2026-12-05-qwen4-35b-plan/qwen4-35b-q4.md)

**6 December. Qwen4 in normal Continue.** The owned VS Code greeting displayed `READY` after a 111.181 s wire exchange. A second request delivered four byte-exact attachments through the UI. The answer correctly identified the local policy and three bugs, with first visible text at 128.422 s. The separate edit trial closed with an unaccepted proposal, and its original file is untouched. [Live Continue evidence](../reports/2026-12-06-qwen4-35b-q4-normal-continue-references.json)

**6 December. Qwen4 capped two-file fix.** The original prompt exhausted its output allowance. The matched 512-token ceiling delivered both files as strict JSON in 501.125 s. The implementation mishandles both positive and negative half-cent ties. [Two-file retry and arithmetic traces](../reports/2026-12-06-qwen4-35b-q4-experts4-multi_file3072-reasoning512.json)

**6 December. Qwen4 screenshot diagnostics.** The verified projector test read all 12 fields and returned null for the redacted commit. The image-omission control correctly noticed the missing attachment and answered in prose, failing the JSON requirement. [Vision pair](../reports/2026-12-06-qwen4-35b-q4-vision-diagnostics.json)

**6 December. Qwen4 Hindi and Hinglish.** It passed 8/8 strict JSON formats and 6/6 deterministic instruction checks. The translation met six reviewed criteria. Its bilingual Python fix passed 9/9 isolated behavior vectors. [Indic screen](../reports/2026-12-06-qwen4-35b-q4-experts4-indic-eight.json) · [Code grade](../reports/2026-12-06-qwen4-35b-q4-experts4-indic-code-grade.json)

**6 December. Qwen4 capped CSV.** The 512-token reasoning ceiling produced a complete parser in 302.437 s after the default-high request ran out of output without producing code. Reviewing the capped implementation exposed a missing CRLF boundary and an extra row after a trailing line break. [Capped CSV and static traces](../reports/2026-12-06-qwen4-35b-q4-experts4-csv_stream3072-reasoning512.json)

**6 December. Qwen4 isolated coding.** Seven of eleven diagnostic questions delivered complete source. The unchanged fenced implementations passed 306 of 306 isolated checks across Python, SQL and strict TypeScript. All seven replies failed the source-only format. Scheduling's standalone assertion remains incorrect, and four questions exhausted the output allowance. [Scores and individual evidence](tasks/2026-12-05-qwen4-35b-plan/qwen4-35b-q4.md#isolated-coding-results)

**6 December. Qwen4 reasoning effort.** Native low, off and xhigh rendered and all returned the expected greeting. Off delivered in 3.500 s and emitted no reasoning. Xhigh took 8.469 s. This screen measured settings and delivery. Coding quality at those effort levels remains open. [Native effort screen](../reports/2026-12-06-qwen4-35b-q4-experts4-effort-greetings.json)

**6 December. Qwen4 mixed q8 residency.** The 5.5 GiB working-set condition preserved all four final answers and reduced cold time from 205.640 to 136.672 s. The same 4K allocation remained in use. [Measured pair](../reports/2026-12-06-qwen4-35b-q4-experts4-context1k-offload-q8-ws55.json)

**6 December. Qwen4 2,024-token occupied input.** All four finals matched the earlier 1,040-token replay in the same 8K slot. The exact repeat reused 2,020 tokens and finished in 42.312 s. The middle edit restored 13, took 247.031 s and returned the changed value. Native cache reservation stayed at 200 MiB. [2K input result](../reports/2026-12-06-qwen4-35b-q4-experts4-8k-slot-2k-input.json)

**6 December. Qwen4 capped TTL/LRU.** Matching the original 3,072-token request except for its 512-token reasoning ceiling reduced wall time from 1,012.422 to 355.125 s. Both replies contain complete fenced code. The capped version uses imports supported by the frozen grader and still needs all 34 checks. [Capped TTL/LRU result](../reports/2026-12-06-qwen4-35b-q4-experts4-ttl_lru3072-reasoning512.json)

**6 December. Qwen4 actual 2K harness stop.** The 8K loader qualified. The fitter rejected 2,048 before generating a request. The same bounded calibration now has an explicit local 2K target for the queued retry. [Harness-stop result](../reports/2026-12-06-qwen4-35b-q4-experts4-8k-slot-2k-input-harness-stop.json)

**6 December. Qwen4 launched capacity versus input length.** A native 8K slot doubled the mixed f16 KV and sparse-index allocation from 100.00 to 200.00 MiB. With the same actual 1,040-token input, all four finals matched the 4K control. The edit returned the new value and reused 13 tokens. [8K capacity comparison](../reports/2026-12-06-qwen4-35b-q4-experts4-8k-slot-1k-input.json)

**6 December. Qwen4 JavaScript deep merge.** The output limit stopped it inside the function after 629.953 s. The 11-question delivery pass closed with seven complete fenced answers and four output limits. Three limits occurred before any code was emitted. Isolated behavior grades remain separate. [Deep-merge result](../reports/2026-12-06-qwen4-35b-q4-experts4-js_merge3072.json)

**6 December. Qwen4 JavaScript worker pool.** At default high effort it reached the 3,072-token output cap after 618.656 s with no visible code. The matched retry keeps the original prompt and total output budget and adds a 512-token reasoning ceiling. [Worker-pool result](../reports/2026-12-06-qwen4-35b-q4-experts4-js_pool3072.json)

**6 December. Qwen4 TypeScript validation.** It delivered complete fenced source in 458.594 s. Strict compilation and runtime behavior are still pending under the pinned TypeScript 5.9.3 checker. [TypeScript result](../reports/2026-12-06-qwen4-35b-q4-experts4-ts_validation3072.json)

**6 December. Qwen4 SQL interval merging.** It returned a fenced query using a running prior maximum in 280.656 s. The format check failed and the 20 SQLite behavior checks are queued. [SQL interval result](../reports/2026-12-06-qwen4-35b-q4-experts4-sql_islands3072.json)

**6 December. Qwen4 SQL reporting.** The high-effort profile emitted a complete query after 200.094 s. The fence failed the raw format check, while its preaggregation and join logic await 20 read-only SQLite fixtures. [SQL reporting result](../reports/2026-12-06-qwen4-35b-q4-experts4-sql_report3072.json)

**6 December. Qwen4 two-file coding.** The high-effort profile used the 3,072-token allowance without emitting either file, reaching the limit in 692.859 s. Its source and behavior grades are unavailable. The paired reasoning512 follow-up keeps the original prompt, seed, slot and output allowance. [Two-file result](../reports/2026-12-06-qwen4-35b-q4-experts4-multi_file3072.json)

**6 December. Qwen4 inventory reservation.** The fifth complete coding answer under the current profile arrived in 580.250 s and used a Markdown fence. Its ten behavior checks remain open. [Inventory delivery](../reports/2026-12-06-qwen4-35b-q4-experts4-inventory_fix3072.json)

**6 December. Qwen4 weighted scheduling.** The model delivered the full dynamic-programming candidate in 335.610 s. Its generated self-test expects 17 where the mathematical optimum is 13. The raw source-format failure, wrong embedded expectation and pending imported-function grade are separate results. [Scheduling review](../reports/2026-12-06-qwen4-35b-q4-experts4-schedule3072.json)

**6 December. Qwen4 streaming CSV.** The same high-effort coding profile produced 3,072 tokens without visible code and reached its output cap in 767.266 s. The dependency-order task had already finished under the same allowance. The matched CSV retry changes only the reasoning ceiling. [CSV outcome](../reports/2026-12-06-qwen4-35b-q4-experts4-csv_stream3072.json)

## TTL/LRU across local models

All rows use the frozen TTL/LRU task and its 34 behavior checks. The documented runtime, placement, effort and output limits differ by deployment.

| Deployment | Isolated behavior checks | Raw source-only format | Whole request |
|---|---:|---|---:|
| [Inkling 2 Mini UD-IQ2_XXS, CPU 4K and minimal](model-research/2026-12-02/inkling.md) | 4/34 | Pass | 1,017.469 s |
| [Granite 4.0 H-Small IQ2_XXS, CPU 4K](../reports/2026-12-11-granite-h-small-iq2-cpu4k-frozen-code-reviewed.json) | 4/34 on the unchanged Python fence | Fence | 294.953 s |
| [Qwen3.5-4B Q6, GPU33 and thinking off](../reports/2026-12-03-qwen35-4b-q6-gpu33-cpu4-full12.json) | 34/34 on extracted code | Fence | 18.250 s |
| [Qwen3-8B Q4, native thinking on](../reports/2026-12-05-qwen3-8b-q4-gpu37-12k-native-on-ttl.json) | 34/34 | Fence | 66.796 s |
| [Qwen3-8B Q4, same deployment with a 2,048 thinking-token ceiling](../reports/2026-12-05-qwen3-8b-q4-thinking-budget2048-ttl.json) | 5/34 | Fence | 24.906 s |
| [Qwen4-35B-A3B Q4, high with 3,072 total output tokens](../reports/2026-12-06-qwen4-35b-q4-experts4-ttl3072-isolated.json) | 34/34 in the separate one-import diagnostic | Fence | 1,012.422 s |

A compact model can solve this isolated backend task correctly. The matched Qwen3-8B pair lost behavior checks when thinking was capped. Qwen4's 512-token ceiling helped the linked-file workflow. Its own capped TTL/LRU replay is queued to test the effect on code directly.

**6 December. Qwen4 dependency ordering.** Complete answer in 216.625 s, compared with 649.734 s for the interval task in the same profile. Both use Markdown fences, as did TTL/LRU. The tasks have separate frozen behavior checks and those two behavior grades remain queued. [DAG delivery evidence](../reports/2026-12-06-qwen4-35b-q4-experts4-dag3072.json)

**6 December. Qwen4 interval coding.** The second completed frozen code answer also used a Python fence. The 3,072-token high-effort condition delivered the full response at 649.734 s. This establishes a second source-only format failure. Its 105 isolated behaviors remain pending. [Interval evidence](../reports/2026-12-06-qwen4-35b-q4-experts4-intervals3072.json)

## Linked instruction files across local models

These completed runs used identical frozen questions, source fingerprints and the same nine-fact/eight-citation rubric. They represent separately tuned local deployments with different templates, runtimes and controls.

| Deployment | Required files read | Typed facts | Grounded citations | Strict schema | Whole workflow |
|---|---:|---:|---:|---|---:|
| [Qwen4-35B-A3B Q4, high with 512 reasoning tokens](../reports/2026-12-06-qwen4-35b-q4-experts4-file1200-reasoning512.json) | 6/6 | 9/9 | 8/8 | Pass | 832.016 s |
| [Qwen3.5-9B Q4, reasoning off](../reports/2026-12-03-qwen35-9b-q4-file-probe.json) | 6/6 | 9/9 | 7/8 | Pass | 346.110 s |
| [Dhir-5B-A1.7B Q4, CPU](../reports/2026-12-03-dhir5-q4-file-probe.json) | 1/6 | 1/9 | 0/8 | Fail | 19.968 s |

Qwen3.5-9B got every fact right and was more than twice as fast. It missed the supporting citation for the cache-deletion permission, which matters when relying on repository instructions to justify a file operation. Qwen4 is the strongest source-grounding result in this comparison. Keep Qwen3.5-9B available as a smaller quality reference while evaluating Qwen4. Flash-Next still needs this exact tool-delivered fixture for a head-to-head score. [Flash-Next model record](tasks/2026-10-26-flash-next/2026-10-26-flash-next-v0.10.0.md)

**6 December. Qwen4 Windows working set.** At the same 4K CPU f16 and four GPU expert layers, 5.5 GiB resident ceiling improved cold/repeat/edit to 179.781/52.766/188.234 s. The answers matched the 4.5 GiB condition byte for byte. This case shows a benefit from the larger process working set alongside the separate cache results. [Working-set comparison](../reports/2026-12-06-qwen4-35b-q4-experts4-context1k-cpuf16-ws55.json)

**6 December. Qwen4 isolated TTL/LRU behavior.** The complete Python answer failed the source-only contract because of a Markdown fence. The unchanged evaluator stopped at the `numbers` import safety screen. A separate isolated diagnostic allowed that one standard-library import and passed all 34 behavior checks with the original inner code. The remaining eleven tasks and wider coding comparison stay open. [Isolated result](../reports/2026-12-06-qwen4-35b-q4-experts4-ttl3072-isolated.json)

**6 December. Qwen4 four-way cache matrix complete.** Forced-CPU q8_0 matched all four f16 final bodies, as did both mixed-placement arms. Mixed q8_0 was quickest on the cold, repeated and edited 1K requests. The shortest omission took 16.140 s on CPU f16 versus 16.422 s on mixed q8_0. The 8K slot and 2K actual-input arms are queued independently. [Forced-CPU q8_0 evidence](../reports/2026-12-06-qwen4-35b-q4-experts4-context1k-cpuq8.json)

**6 December. Qwen4 mixed q8_0 cache control.** All four originals matched the mixed f16 finals byte for byte. Allocated attention and sparse-index cache fell from 100 to 53.12 MiB, and recurrent state stayed at 63.09 MiB. Cold/repeat/edit took 205.640/44.141/190.438 s across the same measured 1K inputs. Larger-slot allocation and longer input still have independent trials. [Matched precision evidence](../reports/2026-12-06-qwen4-35b-q4-experts4-context1k-offload-q8.json)

**6 December. Qwen4 same-input f16 cache placement.** Offload-requested placement preserved all four original finals, including source paths and the changed value. It brought the cold 1K request from 299.954 to 233.031 s and the warm repeat from 72.172 to 48.437 s. Native attention KV used 16 MiB CPU and 64 MiB CUDA. Sparse-index and recurrent state also split across devices. The q8_0 and larger context tests stay open. [Matched placement report](../reports/2026-12-06-qwen4-35b-q4-experts4-context1k-offload-f16.json)

**6 December. Qwen4 linked instruction files.** Four GPU-routed layers with a 512-token reasoning ceiling and the same 1,024-token output cap delivered a strict answer in 832.016 s. Qwen4 returned 9/9 facts with 8/8 positive citations, distinguished the missing key, and reported all six unique files honestly. The uncapped run began visible JSON later and clipped mid-citation. This one matched API fixture supports testing the capped profile in the editor and on coding. [Full matched measurement](../reports/2026-12-06-qwen4-35b-q4-experts4-file1200-reasoning512.json)

**6 December · Qwen4 one-window context baseline.** The [1K CPU f16 replay](../reports/2026-12-06-qwen4-35b-q4-experts4-context1k-cpuf16.json) passes all required facts and citations in cold, repeat and edit, with UNKNOWN for omission. Whole-request times were 299.954, 72.172 and 239.204 s for the 1,040-token cases. The middle edit caused a 13-token checkpoint restore despite 430 shared tokens. This establishes the short inline-context comparison point.

**6 December · Matched Qwen4 coding output allowance.** The same high-effort TTL/LRU prompt clipped at 2,048 output tokens and finished at 2,252 tokens when allowed 3,072. Both raw replies use Markdown fences. The full retry took 1,012.422 s with 2.32 tok/s native decode. The separate frozen-screen and inner-code grades appear above. [Matched evidence](../reports/2026-12-06-qwen4-35b-q4-experts4-ttl3072.json)

**6 December ? Qwen4 initial result.** The [Q4_K_M trial](tasks/2026-12-05-qwen4-35b-plan/qwen4-35b-q4.md) produced both 4K greetings. Request-to-visible-final was 17.44 s cold and 8.03 s on repeat, with 2.60 and 3.35 generated tokens/s. Earlier Flash 31.813/9.437 s timings are a different runtime, prompt profile and timing cohort. Qwen4 now has a viable short-request condition. Its first file probe verified six reads and pinned the fourth 1,782-token request, but the 450 s limit left no final to grade. Four GPU-routed layers also delivered six exact reads and reached reasoning for the final request before the same deadline. The source-grounded and coding comparison remains open.
The [5 December comparison plan](tasks/2026-12-05-qwen4-35b-plan/plan.md) distinguishes Flash-Next’s measured strengths from Qwen3.6 Q4’s reference scores and sets the conditions for a Qwen4 head-to-head. The Qwen4 matched file score is recorded above. Bonsai 2.5 has a staged runtime and no local scored response yet.

Latest [Gemma QAT GPU35 selected coding](tasks/2026-12-05-gemma3-4b/2026-12-05-gemma3-4b-qat-v0.13.12.md):
[TTL4/34 in7.844s](../reports/2026-12-05-gemma3-4b-qat-gpu35-cpukv-ttl.json),
[JSmerge4/8 in4.594s](../reports/2026-12-05-gemma3-4b-qat-gpu35-cpukv-js-merge.json),
[SQL0/20 in3.828s](../reports/2026-12-05-gemma3-4b-qat-gpu35-cpukv-sql-report.json).
All raw-source formats fail. SQL initially failed at the wrapper. Removing
only the wrapper leaves an undefined column error on all twenty fixtures.
[Inner SQL diagnostic](../reports/2026-12-06-gemma3-4b-qat-gpu35-sql-inner-diagnostic.json)

Actual CUDA35/CPUq8,
7GiB process AND Job/WS3/600s, clean stops/no new monitored event. Same three
frozen task types as CPU; generated code differs despite T0/seed73. Backend,
placement and2versus7GiB cap differ, so no isolated quality cause or pooled
full12 score. Cache119.53125MiB is capacity. Coverage30/52/22/0 unchanged;
Q6 coding, remaining tasks, actual files/editor/context/Indic/vision remain open.

Latest [GPU35 with RAM q8 KV](../reports/2026-12-05-gemma3-4b-qat-gpu35-cpukv-hi-and-context.json)
gives Gemma QAT hi0.828s/supplied1K6.422s, versus CPU4.125/70.672s, same actual
payloads exceptalias and same fenced answer. The [default tool interface](../reports/2026-12-05-gemma3-4b-qat-default-tools-render-only.json)
omits definitions and rejects tool history400; no actual-read quality score.
Separate [unchanged SQL inner query](../reports/2026-12-05-gemma3-4b-qat-sql-inner-diagnostic.json)
fails all20semantic fixtures while canonical wrapper0/20 remains unchanged.
[PTQ Q6 CPU4K](../reports/2026-12-05-gemma3-4b-ptq-q6-cpu4k-hi-and-context.json)
now measures hi6.671s and1030input/177output context67.390s/first35.172s.
Its JSON fence still fails canonical format; unchanged inner7facts/6maps is a
separate diagnostic. Own119.53125MiB RAM q8 cache/2GiB process AND Job/WS4,
166.328s clean stopped/no new event. PTQ vocabulary262144 versus QAT262208,
training/conversion/quantization and WS3/4 budgets differ; no pure bit-depth
cause or quality upgrade. Q6 coding/editor remain untried;0extra identities,
full12null and no promotion. Report131beb1e… .

Latest [Gemma3-4B QATQ4_0 CPU4K coding](tasks/2026-12-05-gemma3-4b/2026-12-05-gemma3-4b-qat-v0.13.12.md):
TTL4/34 in80.594s, JSmerge3/8 in26.125s, SQL0/20 in48.516s. The unchanged
sqlite fence causes all20SQL syntax errors in the frozen extractor; the separate
unchanged-inner diagnostic also fails0/20semantic fixtures. Raw source-only format fails all3. Clean
native stops and isolated grading; no combined full12 or model promotion.

**Latest5December disposition:** Qwen3-8B's [28-report finite record](../reports/2026-12-05-qwen3-8b-final-disposition.json)
is sealed; its Q4/Q6 [weights are retired](../reports/2026-12-05-qwen3-8b-retirement.json).
Canonical1009configs/861seals/154metrics/228columns now includes the combined
follow-up. [Gemma3-4B QAT](tasks/2026-12-05-gemma3-4b/2026-12-05-gemma3-4b-qat-v0.13.12.md)
has a [sealed CPU4K result](../reports/2026-12-05-gemma3-4b-qat-cpu4k-hi-and-context.json): hi4.125s and
1030input70.672s. Strict JSON fence failure remains; inner7/7facts6/6maps
is a separate diagnostic. Positive CPU9module proof/HTTPnull, no actual
file/code/editor or intelligence-ranking claim. Coverage30/52/22/0. Earlier dated paragraphs retain their cutoffs.

**5December08:18UTC final M32 cache result:** [GPUq4/29K](../reports/2026-12-05-qwen3-8b-q4-ws4p5-gpuq4kv-context29k-replay.json)
passes all three strict7/7facts6/6maps answers, middle update and omissionUNKNOWN.
Same29666-token question: cold46.406s/repeat3.343s/edit28.797s versus RAMq8
469.890/56.469/334.218s. CUDAq4 cache1296MiB; private peak6.4605GiB/WS4.5GiB,
whole-device freeVRAM minimum937MiB. Device AND precision change, so these are
separate diagnostic conditions. Fixed allocation, logical tokens and physical
KV pages remain different measures; no128K or file-discovery claim. Actual-file
and coding defects below remain. No more new M32 arms before report/retirement
and M50; current canonical baseline105/942/798 awaits one combined append.

**5December07:17UTC continuation:** [Q6 ON TTL](../reports/2026-12-05-qwen3-8b-q6-gpu28-native-on-ttl.json)
passes34/34 in782.953s but violates raw-source-only format with a Python fence.
Q4ON's66.796s/34checks and Q6OFF's36.687s/4checks retain their own conditions;
this does not establish a pure quantization ranking or a complete coding score.
The matched q8KV placements preserve finite facts/maps, while RAM4K increases
cold/repeat from GPU6.063/1.860s to22.765/9.938s. Both allocate918MiB capacity;
reuse/live tokens are not unique resident-memory measurements. Read the current
[model report](tasks/2026-12-05-qwen3-8b/2026-12-05-qwen3-8b-q4-v0.13.9.md)
for the three sealed cache controls, actual-file/JS/SQL failures and the running
larger-context diagnostic. New report/ledger/checklist adoption precedes exact
rotation to M50; no promotion or expanded-complete claim.

**5December06:09UTC continuation:** [Q6GPU28/OFF](../reports/2026-12-05-qwen3-8b-q6-gpu28-hi-and-ttl.json)
hi1.563s, TTL36.687s/4of34checks: stored values are discarded and expiry is
returned instead. Actual GPU/CPU weights4563.05/1845.58MiB, q8KV229.5/76.5MiB.
No matched quant ranking or full12score. [GPU actual4K replay](../reports/2026-12-05-qwen3-8b-q4-gpu-context4k-replay.json)
passes strict7/7facts6/6maps cold/repeat/middle edit, cache3/4117/1963;
omission returns UNKNOWN. [Normal Continue D](../reports/2026-12-05-qwen3-8b-q4-normal-editor-d-code-and-freshness.json)
records manual verbatim save and correct supplied probe/history recovery;
input Python indentation was stripped before transmission, so its1/6code
diagnostic cannot rank clean-source model accuracy. Finite ON/cache/file
controls remain in progress; no promotion or expanded-complete claim.

**5December04:06UTC M32 update:** [GPU supplied1K replay](../reports/2026-12-05-qwen3-8b-q4-gpu-context1k-replay.json)
has strict7/7facts6/6maps on cold/repeat/edited input, correct middle refresh
and omissionUNKNOWN. Cold/repeat2.641/1.688s and cache3/1021/14/0 demonstrate
within-process prefix reuse, not longer-context or physical KV growth.
[Indic8](../reports/2026-12-05-qwen3-8b-q4-gpu-indic8.json) completes8answers:
3/6strict contracts,5/8literal JSON; separately decoded fenced code9/9isolated
vectors and6/6Codex translation criteria do not give human/all-eight accuracy.
These API successes do not repair the normal editor's hidden-router/read loop.
Q6 coding/file quality and full live workflow remain pending; canonical863/728,
29observed/52targets and0expanded-complete are unchanged. No promotion.

Further03:48UTC: [normal Continue I02](../reports/2026-12-05-qwen3-8b-q4-normal-editor-i02-loop.json)
actually performs nine successful reads/four unique paths, cycles policy files
and skips hidden routers. No final before original cancellation475.345s; score
null. Last complete input2423/cached2289 is below16K, so this does not prove
context exhaustion. Clean empty/exited Job/no new event. Coding/freshness pending.

5December current M32 checkpoint: [Qwen3-8B report](tasks/2026-12-05-qwen3-8b/2026-12-05-qwen3-8b-q4-v0.13.9.md).
Observed29/52,23unobserved,0expanded-complete. Six real file reads originally
yield5/9facts/3of8grounded; [readable inner-tool JSON](../reports/2026-12-05-qwen3-8b-q4-readable-tool-file.json)
gives7/9/5of8, exact Hindi/cache text, but precedence/citation rules still fail.
[OFF GPU partial12](../reports/2026-12-05-qwen3-8b-q4-gpu37-fixed12-partial.json)
and [tail8](../reports/2026-12-05-qwen3-8b-q4-gpu37-tail8.json) retain10numeric
task failures, CSV length and JS pool unscored; no combined full12 score.
[ON12K TTL](../reports/2026-12-05-qwen3-8b-q4-gpu37-12k-native-on-ttl.json)
passes34/34 in66.796s; [matched thinking cap2048](../reports/2026-12-05-qwen3-8b-q4-thinking-budget2048-ttl.json)
gives5/34 in24.906s. Both retain format failure; no high/ultra tier.
[Q6 CPU16K hi](../reports/2026-12-05-qwen3-8b-q6-cpu16k-hi.json) is57.5s under
WS5.5, not code-quality evidence. [Normal Continue I01](../reports/2026-12-05-qwen3-8b-q4-normal-editor-i01.json)
visibly returns READY in42.062s main wire, separate title4.5s; window expires,
I02 unsubmitted/null. Source/code/edit/freshness, Q6 largerWS, long context and
full Indic aggregate/human validation remain pending; short Indic is measured above. CUDAq8 allocations306MiB4K/918MiB12K are capacities,
not measured physical growth. No production selection or complete model score.
New M32 rows await a separate canonical ledger import;863configs/728seals
are the existing Phi-final table snapshot, not a count of these new results.


**5 December: Phi final measured disposition; no promotion.** All9report areas
are reviewed in the [model record](tasks/2026-12-04-phi4-mini/2026-12-04-phi4-mini-q6-v0.13.11.md),
with expanded coverage incomplete. Quantizations/settings remain one identity.

| Phi observation | Measured result | Limit |
|---|---|---|
| [Same print-enabled TTL evaluator](../reports/2026-12-05-phi4-mini-instruct-matched-print-ttl-diagnostics.json) | Q4/Q6/Q8=33/34,4/34,8/34; all whole tasks fail | Frozen Q4/Q6 load screens0/1 leave34behavior checks unreached; Q8frozen8/34 stays unchanged. Q4 `>=` is correct; trace12cause is not isolated. |
| [Q4 selected CPU code](../reports/2026-12-05-phi4-mini-instruct-q4-selected-coding.json) versus [Q8](../reports/2026-12-05-phi4-mini-instruct-q8-selected-coding.json) | JS7/8vs1/8; SQL0/20both; TS9/26strict compile pass vs20/26strict compile fail | All whole tasks fail; no monotonic quant winner or matched full12score. |
| [Q4 CUDA merge](../reports/2026-12-05-phi4-mini-instruct-gpu-cpu-js-merge.json) | 2.187s wire/.328s first content,124in315out,168.724native tok/s;7/8checks | Primitive-array bug persists. CPU/GPU source texts and serving conditions differ; this is not a pure KV comparison. |
| [Actual normal Continue/code/freshness](../reports/2026-12-05-phi4-mini-instruct-normal-editor-and-freshness.json) | READY delivered; I02zero tools/invented access. E exact code raises NameError before6groups. F correctly returns current2/0, old1/3 and earlier marker | E episode incomplete/unscored. F181.734s/1843in81out/0cached after restart proves resent client history, not surviving KV or actual file reads. |

Q4/Q8 supplied-context finals match; fixed CPU272MiB/GPU272MiB q8 cache and
CPU16K1088MiB are allocations, not occupied KV growth. The longer Q6 trial
delivers actual1K/4K/8K but nominal12Kdeadlines; later variants remain unrun.
All8Indic questions have split-condition diagnostic coverage; no matched full8
or independent human validation. Reliable source-use, full12precision, successful
12K+, physical KV growth and a complete live edit/freshness workflow remain gaps.
Wider Cartesian arms are deferred/not-tried for these semantic/source/native
context prerequisites, not marked complete. [Exact Q6/Q8 retirement](../reports/2026-12-05-phi4-mini-q6-q8-storage-retirement.json)
is complete; keep Q4 inactive. [Official M32 Qwen3-8B](tasks/2026-12-05-qwen3-8b/2026-12-05-qwen3-8b-q4-v0.13.9.md) is downloaded/full-hash
verified for a distinct8B dense native thinking/tool-template comparison;
actual inference, fit and better coding remain unproved at this cutoff.

**Earlier5December checkpoint (superseded above):** [Phi Q4/Q8 CPU4K replay](../reports/2026-12-05-phi4-mini-instruct-q4-q8-cpu4k-context-replay.json)
uses identical requests except model identity and produces identical final text
for all four variants. Cold/repeat/edit wire times are51.109/22.328/40.469s for
Q4 and69.187/33.531/56.750s for Q8; omission1.140/1.563s. Both fail strict JSON
on the three fenced answers; separate extracted facts7/7 and mappings6/6 remain
diagnostics. Both answer UNKNOWN to the isolated omission. Higher precision
shows no gain on this small probe; serial desktop timings are not randomized.
Q8's frozen TTL8/34 still fails the task. Other coding precision work continues.

[Q4 CUDA33 with CPU KV](../reports/2026-12-05-phi4-mini-instruct-q4-cuda33-cpuq8-hi.json)
now qualifies:2368.57MiBGPUweights,480.81MiBCPUembedding,272MiBCPUq8KV, one hi
0.703swire/20.077native tok/s. This is not code quality or general throughput.
Clean owned stop/no new monitored event; preceding infrastructure failures are
preserved. Actual owned software editor qualifies, but two native attempts stop
before HTTP on an unexpected second Job PID. No live model UI pass is claimed.
CPU/GPU KV comparison and diagnosis continue; no Phi promotion or new identity.

**4December20:52UTC:** [Matched Phi prefill comparison](../reports/2026-12-04-phi4-mini-instruct-q6-matched-prefill-batches.json)
completes all three native batch/microbatch arms16/16,64/64and128/128 with
identical1K/4K request bodies. Whole wire times are58.813/275.781s,
50.359/225.953s and47.766/208.359s respectively. Final texts are unchanged:
strict JSON fails every answer; optional inner facts7/7, paths5/6and6/6.
This is a useful ordered timing diagnostic, not an accuracy gain or randomized
performance claim. All own stops are clean with no new monitored stop. Q6
matched baseline coding, Q4/Q8 precision and normal GUI checks remain active;
no extra trained identity, expanded-complete model or GPU qualification.

**4December20:27UTC continuation:** [Phi static16K RAM-KV](../reports/2026-12-04-phi4-mini-instruct-q6-static16k-partial-long-input.json)
delivers1012/4085/8182input-token answers in60.656/263.625/739s. All fail the
strict JSON contract; optional unchanged inner diagnostics retain7/7facts
with5/6,6/6,0/6literal source paths. Nominal12Kreaches the shared action/request
deadline; repeat/edit/omitted remain unrun. CPUq8KV1088MiB is fixed allocation,
not measured physical growth. Source-read contention is documented without
inventing case alignment or causal slowdown. Raw owned CPU-module observations
validate despite an absent summary field; owned cleanup is proved, no new stop.
Matched exact-input batch16/64/128prefill controls are next; first baseline
is collecting. Canonical ledger remains804configs/669seals; the23row tuning/Indic
mapper passes15controls103.152s but is not adopted. No new trained identity,
expanded-complete model, GPU qualification or normal-editor model pass.

**4December19:40UTC checkpoint, work continues:** the
[current matrix](experiment-matrix.md) now has104groups/804configurations/
669sealed attempts,153metrics/32dimensions/227columns. All old rows/seals,
candidate headers and80legacy references remain. This includes Phi's nine
additional coding results; all12questions have separate diagnostics, no matched
full12/composite. [Six greeting controls](../reports/2026-12-04-phi4-mini-instruct-q6-cpu4k-six-greeting-controls.json)
finish12normal replies around1.6–2.3s; CPU4K f16/q8/q4 allocation512/272/144MiB
is measured, long-context accuracy is not.
[Remaining Indic06/08](../reports/2026-12-04-phi4-mini-instruct-q6-indic-remaining.json)
both fail JSON format; optional unchanged code8/9failsNone, inner translation
6/6Codex-review only. Their matrix rows and the six controls' rows remain pending.
[Q4 artifact/header](../reports/2026-12-04-phi4-mini-instruct-q4-artifact-and-header.json)
is full-hash verified, but native Q4 quality remains untried. Q8 remains researched,
not downloaded. [Inactive LFM weight](../reports/2026-12-04-lfm25-12b-q6-artifact-retirement.json)
is exactly retired for storage; incomplete LFM arms remain on the plan.
Phi Q6 stays installed. Fixed16K/1K–12K input-replay source/Job controls pass;
native collection is next. Normal model prompts/edit/freshness in VS Code,
weight precision and further selected interactions remain active. Nothing here
promotes a model, restores a production endpoint or proves hardware stability.
Coverage remains28observed/52targets/24unobserved/0expanded-complete.

**4December19:18UTC tuning:** [six Phi controls](../reports/2026-12-04-phi4-mini-instruct-q6-cpu4k-six-greeting-controls.json)
complete12normal greetings in1.578–2.250s. Actual4K CPUKV f16/q8/q4 is
512/272/144MiB; private peaks0.612/0.377/0.251GiB. No long-context quality or
clear speed winner follows. Owned cleanup/CPU-module/history proofs repeat.
Canonical matrix now104groups/786configs/651seals after the23row preserving
append;9coding and6tuning reports await their next finite row additions.
Remaining precision/actual longer inputs/Indic06+08/live editor checks remain
active; no retirement or model promotion. Identity coverage stays28/52/24/0.

**4 December18:56UTC continuation:** Phi's
[remaining-nine report](../reports/2026-12-04-phi4-mini-instruct-q6-remaining-nine-coding.json)
now records unchanged isolated results: intervals38/105, CSV16/120,
schedule12/61, inventory9/10, multi-file0/1load screen (15expected checks;
remaining behavior not reached), SQLreport0/20, SQLislands0/20,
TypeScript21/26including a failed strict compile, JS pool4/11. All nine whole
tasks fail. All12coding questions now have original responses and separately
reviewed diagnostics when combined with the earlier TTL/merge/DAG records;
these are different pre/postincident runs, not a matched full12 score.
Current Q6 CPU4K/q8/t4/b16/u16 responses take22.719–62.406s with
5.578–6.125decode tok/s; timings are not a causal comparison across the reboot.
Original11provider records/5known stops persist and no added classified stop
is observed during these runs. This is not a hardware-stability/GPU clearance
claim. The owner reopens all declared useful arms before rotation: repeated
greeting, precision/KV/thread/batch/context, remaining Hindi and compatible
normal-editor file/edit/freshness tests continue. No Phi retirement or M32
weight download. Coverage stays28observed/52targets/24unobserved/0expanded
complete; canonical ledger remains104groups/763configurations/628seals until
the separately reviewed additive append. Earlier checkpoint dispositions below
are historical, not current completion or an instruction to skip these arms.

**4 December Phi report review:** [Phi-4-mini Instruct Q6](tasks/2026-12-04-phi4-mini/2026-12-04-phi4-mini-q6-v0.13.11.md)
is response-observed identity28/52,24unobserved/0expanded-complete. It is not
selected: separate [TTL/JS](../reports/2026-12-04-phi4-mini-instruct-q6-cpu4k-coding-diagnostics.json)
and [DAG](../reports/2026-12-04-phi4-mini-instruct-q6-cpu4k-dag.json) checks fail
whole tasks; the [16K actual-file baseline](../reports/2026-12-04-phi4-mini-instruct-q6-cpu16k-baseline-file.json)
makes0reads and falsely claims access. The [V3 compatibility attempt](../reports/2026-12-04-phi4-mini-instruct-q6-toolsbridge-v3-file-failure.json)
passes native render probes then returns SSEerror500/no final; HTTPstatusunknown,
qualitynull. [Cache replay](../reports/2026-12-04-phi4-mini-instruct-q6-cpu4k-context-replay.json)
observes1/1011/412/0cachedtokens; three fenced outputs fail strict format,
omissionUNKNOWN passes. [Hindi](../reports/2026-12-04-phi4-mini-instruct-q6-indic-six.json)
passes1/6strict, five semantic gradesnull. [Actual normal VS Code](../reports/2026-12-04-phi4-mini-instruct-q6-normal-editor-capacity.json)
qualifies63.656s, selects Phi and verifies6readtools, but settled commit4.457523<4.5
refuses native;0modelUIprompts, no editing/freshness score. The owned window closes
normally. All nine report areas have explicit dispositions; remaining coding,
GPU/quant/long-context arms stay untried. The first additive ledger is adopted:
104groups/763configurations/628sealed attempts,153metrics/32dimensions/227columns;
all prior752rows/617seals/80legacyrefs retained. Later Phi arms are sealed reports
pending their separate append. Next experimental candidate M32Qwen3-8B Q4 is an
own-header/boolean-thinking dense comparison, not a quality ranking. No promotion;
exact weight rotation follows publication/checklist verification.

**Earlier addition:** [LFM2.5-1.2B Instruct Q6](tasks/2026-12-04-lfm25-12b/2026-12-04-lfm25-12b-v0.13.11.md)
is identity 27/52, with 25 targets still unobserved and no complete expanded
checklist. Its CPU hi/context delivery is 0.797/22.187s; inline facts 7/7,
exact citations 4/6, invalid citation value types. The native embedded template
also omits prior structured tool calls. Its separate
[baseline actions](../reports/2026-12-04-lfm25-12b-q6-hard1g-baseline-actions.json)
make zero file reads while claiming one, with1/9typed facts/0grounded citations.
Unchanged isolated TTL4/34 and JS merge0/8 both fail the whole contract.
A publisher-template-only contrast restores history but still makes zero reads;
its [two-arm report](../reports/2026-12-04-lfm25-12b-q6-publisher-template-file.json)
keeps the pre-generation harness failure separate. The
[remaining-ten report](../reports/2026-12-04-lfm25-12b-q6-remaining-ten-coding.json)
grades intervals8/105, DAG49/64, CSV0/120, schedule12/61, inventory6/10,
two-file0/1load check of15expected, SQLreport0/20, SQLislands0/20, TS0/26 and
JSpool6/11. Every whole task fails; the two-file load never reaches14 remaining
checks. These and earlier TTL/merge are separate diagnostics, not a matched
full12 score. The [replay](../reports/2026-12-04-lfm25-12b-q6-context1k-replay.json)
retains7/7facts/4of6citations and correct edit/UNKNOWN, but all four observed
cache counts are0 underTTTF. [Strict Hindi](../reports/2026-12-04-lfm25-12b-q6-indic-six.json)
passes0/6; five format failures have ungraded/null semantics, not semantic zeros.
The [normal editor attempt](../reports/2026-12-04-lfm25-12b-q6-normal-frontend-failure.json)
fails backend qualification before a model prompt; edit/freshness stay untried.
The owned window closes normally. This publisher-discouraged coding control is not
selected; report readiness for tested arms is not expanded checklist completion.

**Earlier4December protocol checkpoint:**26distinct response-observed models /52source-pinned
targets /26unobserved /0expanded-complete. [Granite H-Tiny Q4](tasks/2026-12-04-granite/2026-12-04-granite-h-tiny-v0.13.10.md)
completes its bounded CPU protocol and supplied1K diagnostic: hi1.453s,
1K36.375s,7facts/4literalcitations. No file/code/editor qualification or
promotion. Original0.6B CPU16K now completes four1Kcontrols with actual prefix
reuse, but fenced JSON/citation defects persist. Separate stopped TTL/JS coding
fails: TTL0/1definition/load check, expected34not reached; JS0/8behavior checks,
all stack overflow. No pair/full12score. Older dated notes retain their scope.

The [canonical matrix](experiment-matrix.md) is103groups/752configurations/
617sealed attempts after the CPU coding, LFM protocol, actions/frontend,
48-row M46 follow-up and two-row normal-frontend appends. Every previous
row/seal/header and80legacy references remains unchanged. M27's
[exact Q8 retirement](../reports/2026-12-04-qwen35-0p8b-artifact-retirement.json)
follows its finite report/checklist disposition; unrun coverage remains explicit.
The [next small-family plan](model-research/2026-12-04/lfm25-12b-plan.md) retains
the publisher's warning against using LFM2.5-1.2B for programming. Its downloaded
Q6 acquisition alone was not inference evidence; its later stopped protocol is
reported above. [Phi4-mini](model-research/2026-12-04/phi4-mini-instruct-plan.md)
remains a pending independent coding hypothesis.

**4December07:01UTC:** extra [originalQwen3-0.6B](tasks/2026-12-03-qwen3-dense/qwen3-06b-q8.md)
is response-observed identity25,with2bare CPU-only greetings,not a coding/file/
editor recommendation. Stream0.594/0.438s; privatepeak0.225887GiB versus
WS0.778091GiB across22samples. OwnCPUq8KV119MiB at2K and12cached repeat
tokens do not prove long-context retention or a causal CUDA saving. Original
51targets/27unobserved and0expanded-complete remain. M27's22CPU rows are now
canonical101groups/671configs/536seals,all prior rows and evidence retained.

**4December M27CPU follow-up:** [Qwen3.5-0.8B Q8](tasks/2026-12-04-qwen35-0p8b/2026-12-04-qwen35-0p8b-v0.13.9.md)
establishes identity24 through the [own CPU0 qualifier](../reports/2026-12-04-qwen35-0p8b-q8-cpu0-context1k.json),
not an intelligence upgrade. Bare hi0.719s;1Kfacts7/7,exactpaths2/6,edit/UNKNOWN
correct,cache0. NativeCPU weights763.78MiB/KV102/RS19.27/CUDA_Hostcompute4.09
and processWS1.240/private0.842GiB peaks are different quantities,not physical
KVgrowth. Separate actual-file answer fabricates6reads after0calls. Full12
has8graded whole failures,3length/null and1isolatedheap/null; qualifier,
full12,file and UI-refusal reports are sealed,full12/composite null.
Normal editor preflight refuses commit4.75
before frontend; no actual prompt/edit/history pass. Registry24/0expanded;
matrix649configs/514seals includes only its earlier GPU admission so far.
GraniteH-Tiny Q4 is downloaded/hash-verified only. No promotion.

**4December finite tuning follow-up:** own M28
[Q8](../reports/2026-12-04-qwen35-2b-q8-hi-context1k-file.json) uses the same
Q6OFF/CP0 inference arguments, independent larger-weight gates and22-source
authority. Hi0.203s; supplied1K/12K facts7/7 but literal citations0/6. Actual
file query reads0sources while falsely claiming all6; onlyapi_key=null matches
the fixed rubric, which is no proof of source absence. Selected unchanged
TTL0/34 and merge3/8 both fail whole contracts in isolation; no full12score.
No useful precision improvement or production promotion is observed.
[Q6CP2 at12K](../reports/2026-12-04-qwen35-2b-q6-cp2-context12k.json) restores
12252of12256input tokens on repeat; native prefill17.91s cold/43ms repeat.
Middle edits reprocess and citations remain wrong.19.266MiB checkpoint logs
are serialized states, not physical KVgrowth. Earlier nativeON retains file
defects and fails to deliver merge even at8192output. These are distinct
configurations of the same identity23, with zero expanded-complete checklists.

**Previous distinct candidate:** [Coder7 Q4](tasks/2026-12-04-qwen25-coder7/2026-12-04-qwen25-coder7-v0.13.7.md)
is identity22. GPU5/CPUq8KV16K hi2.781s; inline retrieval preserves facts/citations
inside forbidden fences, but actual-file probe performs zero reads and invents
values/read inventory ([file evidence](../reports/2026-12-04-qwen25-coder7-q4-gpu5-cpukv16k-file.json)).
[Full12](../reports/2026-12-04-qwen25-coder7-q4-gpu5-cpukv16k-full12.json)
now completes and grades all12unchanged answers:0/12whole passes; DAG49/64,
intervals24/105,TTL7/34,SQL0/20each andTS0/26. Namespace/compiler probes pass;
candidate TS2339/TS2322/runtime errors remain failures. The
[Indic record](../reports/2026-12-04-qwen25-coder7-q4-gpu5-cpukv16k-indic.json)
keeps strict0/6,JSON1/8 without stripping seven fences; codefix/human translation
stay unscored. Normal Continue opens65.031s with the own model/client/tool setup,
but paired native admission rejects RAM8.490509GiB<8.5 before launch; no prompt.
The initial FIM-a rejects8.06744GiB<8.5 before launch
([capacity record](../reports/2026-12-04-qwen25-coder7-ui-fim-capacity.json)).
Later4December [raw native FIM-b](../reports/2026-12-04-qwen25-coder7-fim.json)
proves PSM special-token roles and full-prompt round-trip under its31-source
closure. One unchanged insertion imports/has valid literal format but passes
6/11isolated behavior groups: a set rejects required unhashable list/dictionary
inputs.83in/36out,11.875s worker/12.516s controller; nonstream first-token time
unmeasured. This is a behavior defect, not syntax or an editor completion pass.
The [02:51UTC forced-single-tool follow-up](../reports/2026-12-04-qwen25-coder7-required-tool-capacity.json)
then refuses RAM7.938961GiB<8.5 before
load; no request/read/result, routing and quality null rather than unsupported.
Larger context/useful GPU16/Q6 arms remain unrun;
no floors are lowered. No precision-cause, promotion, retirement,
expanded-completion or campaign composite claim follows.
That historical three-row FIM/refusal append has98groups/506configs/373seals;
51targets and0expanded-complete remain distinct. All503previous rows and
370previous seals remain unchanged.

**Newest M28, partial measured result:** [Qwen3.5-2B Q6](tasks/2026-12-04-qwen35-2b/2026-12-04-qwen35-2b-v0.13.8.md)
is response-observed identity23,0expanded-complete. The
[sealed qualifier](../reports/2026-12-04-qwen35-2b-q6-gpu25-cpukv16k-qualification.json)
uses16K/OFF/GPU25/CPUq8KV: hi0.266s stream/1.047s controller; three supplied1K
variants7/7facts but0/6literal citations each; edit/UNKNOWN pass,cache0.
NativeCPUKV102MiB/RS19.27MiB are fixed capacities; qualifierWS/private peaks
2.062/2.532GiB and minimumfreeVRAM4919MiB do not measure physical KVgrowth.
The [API file attempt](../reports/2026-12-04-qwen35-2b-q6-file.json)
reads all6sources in10.953s but fails strict format/schema: forbidden fences,
7/9inner facts,0/8positive/grounded citations, honest unsorted inventory.
The [sealed nativeON hi/file contrast](../reports/2026-12-04-qwen35-2b-q6-nativeon-hi-file.json)
uses the same16K/GPU25/CPUq8KV placement and its own verified open-thinking
suffix; no trained high/ultra effort exists in this control. Cold/repeat hi
takes4.969/2.281s with109output tokens each/cache0. File results remain separate:

|Own2B Q6 mode|Actual file delivery|Whole file time|Literal answer and inner diagnostics|
|---|---|---:|---|
|OFF|4turns/6read calls/6distinct sources|10.953s|Forbidden fence;7/9facts,0/8citations; wrong cache/Hindi, honest unsorted inventory|
|NativeON|5turns/7read calls/6distinct sources|50.141s|Same7/9facts and0/8citations; cache wrong, Hindi `active`, forbidden fence/list-shaped sources/honest unsorted inventory|

The2048token limit is per request/tool turn;600seconds covers the whole file
workflow. More thinking did not repair these measured file defects. This is
not an ON coding aggregate or an intervention in the earlier normal GUI run.
The [sealed normal GUI](../reports/2026-12-04-qwen35-2b-q6-gpu25-normal-live-ide.json)
is separate: READY(wire1.5s/UTC1.506135s,not exact UIlatency);48toolcalls,
41same-host repeats,only4/6required distinct returned bodies, missing `.github`/
`.claude`, then native500/no final. Wires49–53user counts2,1,0,0,0 precede
identical errors51–53; cause unresolved, not physicalKVforgetting proof.
FreshI03Poutside-workspace permission is not granted/no returned tool source
(no Reject click). Native stops03:39:46.305454UTC,frontend03:40:28.256438UTC;
no I02cancellation/edit/freshness pass. [Full12](../reports/2026-12-04-qwen35-2b-q6-full12.json) seals ten numeric
whole-task failures/zero passes from12attempted/11complete: DAG53/64,
inventory9/10,TS20/26(including strict compiler failure),SQL0/20each.
TTLsource screening and moneylength stay null; full12 total is null.
[Indic](../reports/2026-12-04-qwen35-2b-q6-indic-strict.json) is1/6strict and
3/8literal JSON objects; [unchanged response evidence](../reports/2026-12-04-qwen35-2b-q6-indic-evidence.json)
shows0.797–1.437s independent API requests, not IDE latency. Four JSONfences and
one Pythonfence remain literal-format violations; code behavior/human translation pending,
no all8score. [12Kcontext](../reports/2026-12-04-qwen35-2b-q6-gpu25-cpukv16k-context12.json)
measures12256input,7/7facts and0/6literal citations on all3JSONvariants, correct
edit/UNKNOWN;25.078/23.578/23.063s controller,allcache0/two full reprocess logs.
Append-only API file turns separately reuse658/927/1301tokens. Fixed102MiBCPUKV/
19.27MiBRS do not prove physical growth. Q8 and the two-checkpoint replay
control are now measured in the finite follow-up above; neither fixes quality.
Vision/further placements remain pending; nativeON does not fix the GUI failure.
Fresh gates stay RAM7.5/commit6/freeGPU4096;
no recommendation, precision-cause claim or completed model checklist. All51targets retained.

**Earlier live VS Code result:** the [Instruct2507 Q6 record](tasks/2026-12-03-qwen3-dense/qwen3-4b-instruct2507-q6.md)
now includes a separately admitted GPU10/CPU q8KV 16K profile. Actual Continue
returns READY in 19.657 seconds, then answers the six-file question in 229.628
seconds: root reviews nine correct typed facts and eight supporting paths, but
the required sorted inventory is unsorted. The [stopped editor report](../reports/2026-12-04-qwen3-instruct2507-q6-gpu10-live-ide.json)
verifies 6/6 exact returned source bodies and 8/8 grounded pairs. Its 202.823-second coding plan reads
only implementation/probe, skips the linked router/rules/host/contract and
contradicts itself on falsy overrides. Saved edits and changed-file follow-up
remain not-tried after that failed prerequisite, not successful coding results.
The owner and dedicated editor stop normally; no new monitored event. The
[separate stopped qualifier](../reports/2026-12-04-qwen3-instruct2507-q6-gpu10-cpukv16k-qualification.json)
records all four 1K inline controls and fixed 1,224 MiB CPU KV capacity. Physical
occupied-KV growth is unmeasured. No promotion; 21 observed identities and zero
complete expanded checklists. Next distinct candidate is coding-trained
Qwen2.5-Coder-7B-Instruct, with its own memory budget and native qualification.

**Current thinking comparison:** [Qwen3-4B-Thinking-2507 Q6](tasks/2026-12-04-qwen3-thinking2507/2026-12-04-qwen3-thinking2507-v0.13.6.md)
adds observed identity21, with no promotion. Same-size trained thinking does not
repair the measured code: capped TTL4/34 and merge5/8 both fail; uncapped2048 and
8192 provide no final implementation and stay unscored. FullGPU T0.6 is
capacity-rejected. A separateGPU10/CPUq8KV publisher-recipe context run completes
one cold1K supplied-source answer in288.813s, then repeat deadlines601.906s;
edit/omission unrun, own UI prerequisite rejected. No coding-recipe score,
complete context qualification or physical KV growth claim follows. The separate Instruct CPU16K run
correctly handles supplied1K facts/citations/reuse/edit/omission with1224MiB CPUKV;
actual normal editor settles but native admission rejects8.857GiB RAM<9.25.
API results are not live coding evidence. Counts21observed/0expanded-complete.

**Latest instruction candidate:** [4B-Instruct2507 Q6](tasks/2026-12-03-qwen3-dense/qwen3-4b-instruct2507-q6.md)
adds observed identity20. GPU37/q8KV16K gives7/7facts+6/6exact citations at1K/12K,
including edited middle, but actual source discovery stops at3/6files:4/9facts,
1/8grounded. All12code answers complete, all12fail whole contracts; DAG63/64,
intervals98/105 andTS25/26 still fail. Indic3/6strict, unchangedcodefix5/9.
Useful for verifiable supplied-document questions, not autonomous coding on
present evidence. Actual normal VS Code opens and settles64.750s, then native
start rejects6.192GiBcommit<7.5 before any prompt; no UIqualityscore.
20observed/0expanded-complete.

**Latest cap diagnostic:** original1.7B/Q6/GPU29/f16/16K/ON with request512
delivers10complete final answers;9numeric isolated tasks allfail. Intervals and
multi-file length-limit, pool missing grader output remainnull. Native traces
verify all12 forced block closures; no trained high/ultra effort claim or full12
score. [Exact report](../reports/2026-12-03-qwen3-17b-q6-gpu16k-nativeon-cap512-full12.json).
The model's baseline/control checklist is reported with explicit remaining arms;
it is unsuitable for autonomous coding on present evidence. Next distinct test
is4B-Instruct2507 with its own GPU37/q8KV16K contract, subject to fresh capacity.

**Latest dense control:** original[Qwen3-1.7B Q6](tasks/2026-12-03-qwen3-dense/qwen3-17b-q6.md)
GPU29/16K/f16/thinkingOFF completes all12frozen tasks in seconds each, but
passes0whole tasks after unchanged-source isolation. It reads every required
file yet misses precedence and most citations:4/9facts,1/8grounded pairs. Seven
inline facts survive12302input tokens; exact citations vary by cold/repeat/edit.
Native thinking now reaches2048output without any final code in all12tasks,
qualitynull; normal VSCode native admission rejects6.182GiBcommit<7 before
prompt. Request512cap is next before final rejection. Its operator/GPU-KV placement
differs from prior4B controls; speed is not an architecture-only comparison.
19observed identities/0expanded-complete. No promotion.

**Latest stopped full-GPU screen:** Qwen3.5-4B Q6, GPU33/CPU f16KV4K,
native thinking OFF: intervals19.610s/67of105checks; TTL14.640s/34of34
(whole-task pass); merge12.250s/4of8; pool71.094s/length2048/unscored.
Decode for the complete tasks is32.27–33.43tokens/s. GPU placement changes
the numerical execution path as well as speed; this is an observed result,
not proof of equal outputs or universally better accuracy. The separate
[full12](../reports/2026-12-03-qwen35-4b-q6-gpu33-cpu4-full12.json) now has
one complete pass, nine failures and two output-limit nulls; no full score.

Actual normal Continue CPU0/16K/OFF returns READY (wire17.719s, separate API
2.547s). Both realistic file/preparation workflows repeatedly generate `.clau`
and are root-cancelled early. Successful returns include AGENTS and the Copilot
root instructions; no final plan, edit or freshness result follows. Short
same-instance literal-copy and forced-read controls preserve full paths. This
rules out a universal copying failure, not the observed workflow failure.
All incomplete qualities stay null. See the [standalone record](tasks/2026-12-03-qwen4/2026-12-03-qwen35-4b-v0.13.2.md),
[live evidence](../reports/2026-12-03-qwen35-4b-q6-cpu16-live-ide.json)
and [GPU screen](../reports/2026-12-03-qwen35-4b-q6-gpu33-cpu4-qualification-coding.json).

**Latest stopped native-thinking comparison:** Qwen3.5-4B Q6 CPU4K ON/request512
completes TTL201.328s/13of34checks and merge182.234s/3of8,0of2whole-task passes.
Uncapped completes TTL258.500s/13of34; merge451.734s reaches2048output without
final text and remains unscored, with null subset total. Both retain the same
2048total/1200s task limits. The two independent greetings are uncapped1024
controls83.391/86.297s, not matched to historical OFF64-output greetings.
[512 evidence](../reports/2026-12-03-qwen35-4b-q6-cpu4-thinking-cap512-ttlmerge.json),
[uncapped evidence](../reports/2026-12-03-qwen35-4b-q6-cpu4-thinking-uncapped-ttlmerge.json).
The stopped log verifies two512 activations/exhaustions/forced endings, not a
trained ultra-effort level or measured per-task reasoning count. All three
complete unchanged implementations receive isolated checks after full source
review; no hidden reasoning or incomplete answer executes. No broad ranking,
expanded checklist or editor pass follows. Current-source CPU16K target1024-only
qualification is collecting before the actual dedicated VS Code workflow.

**Latest stopped context continuation:** [Qwen3.5-4B Q6 CPU16K](../reports/2026-12-03-qwen35-4b-q6-cpu16-context.json)
completes nine cases;8Krepeat reaches600s and six later variants remain unrun.
Seven JSON answers each return7/7typed facts but0/6exact citations due to
literal`File: `prefixes. Both1K/4K edits and omitted-history UNKNOWN pass.
8Kcold takes592.453s (526.325s prefill); every cached-token counter is0.
Static CPUattentionKV512MiB plus recurrent50.25MiB do not measure physical
occupied growth. Native explicitly reprocesses hybrid prefixes with checkpoints
disabled. Separate GPU2/4K cold/repeat greetings6.547/5.235s complete normally,
but are slower than CPU4K;581.43MiB CUDAweights are one block plus output.
Selected GPU2 coding completes205.218s TTL and70.891s merge; isolated checks
return14/34and4/8,0/2whole-task passes. Both namespace probes pass; source-only
format separately fails on the fenced Python answer. Fuller placement, checkpoint reuse and
actual VS Code source/edit/freshness are pending. No16K retention/IDE promotion;
the partial CPU ladder does not meet the existing complete IDE qualifier.

**New candidate admission only:** Qwen3-0.6BQ8,1.7BQ6 and4B-Instruct2507Q6
are downloaded/full-hash-verified and separately source-qualified, but all
reject before native load on Windows commit. Observed2.135/2.403/2.195GiB
versus respective gates2.875/3.125/3.5GiB. These are unscored candidates,
not three additional inference-tested models. See their
[initial records](models.md) and [sealed preflight table](../reports/2026-12-03-qwen3-dense-admissions.json).

**Latest stopped4B full12 attempt:** the
[reviewed original-order report](../reports/2026-12-03-qwen35-4b-q6-cpu4-full12.json)
contains10complete, isolated whole-task failures and two2048-output limits
(CSV/pool). No full12/weighted score. Checks: intervals72/105,TTL5/34,DAG1/64,
schedule39/61,inventory9/10,multi-file0/1JSONload,SQLreport0/20,islands0/20,
strictTS23/26,merge4/8. These are not pooled. Barehi3.813s, WS peak3.834GiB,
private0.979GiB, minimumcommit1.666GiB; normal stop/no new monitored event.
The new native-on CPU4K admission rejects before loading at3.014GiB available
commit versus3.25required. Its10harness tests pass; model-mode quality unrun.
Current recommendation: supervised short assistance only; no autonomous coding
promotion. Expanded checklist remains incomplete; unfinished weights retained.

**Latest4B continuation:** [Qwen3.5-4B Q6](tasks/2026-12-03-qwen4/2026-12-03-qwen35-4b-v0.13.2.md)
actually answers CPU4K hi in3.406/3.438s. File reads6/6coexist with wrong
timeout precedence and Hindi literal:7/9facts,7/8source-path matches,
6/8correct grounded fact/citation pairs. Indic4/6strict,JSON6/8, isolated
codefix7/9. Common coding: intervals72/105, TTL5/34 and merge4/8; pool is
output-limited/unscored. Full12/editor coverage remains open. This adds one observed trained
identity (18total), with0expanded checklists complete. The canonical ledger
totals now include its greeting/file/Indic and common-four rows. The later
original-order full12 attempt retains its distinct cohort within the ledger.

**3 December2026:** see the [evolving configuration matrix](experiment-matrix.md)
for actual settings, evidence and explicit missing coverage. No new production
winner is selected. Larger parameter count, higher precision and more allocated
KV are hypotheses to test, not guarantees of better file-grounded code.
The published ledger currently has96candidate groups,329configurations,
213sealed snapshots,153metrics and32dimensions across227table columns. Its
latest increment preserves194prior seals,309prior configuration/cell records,
93prior candidate headers,80historical references and the frozen CSV. Snapshots
include read-only observations and rejected admissions, not just native runs.
The three added groups have no local response and add no tested identities.
Earlier counts remain historical.
The separate Qwen9 reasoning-cap reports show512:TTL34/34,merge4/8 and
1024:TTL34/34,merge5/8. Both selected-two whole-task subtotals are1/2;
the1024 arm takes longer, with a documented incidental desktop CPU confound.
These cap reports and the earlier4B common-four tasks are now included in the
ledger. The later9B unrestricted report,4B full12 attempt and separate
logical-sequence sidecar are now included, preserving their separate scope/nulls.
The matched unrestricted4096 arm now reaches the TTL1200.031s deadline with no
delivered implementation; merge remains unrun and all behavior totals null.
Its [reviewed receipt](../reports/2026-12-03-qwen35-9b-q4-cpu16-unrestricted4096-ttlmerge.json)
preserves normal owned stop/no new monitored event. Bounded thinking recovers
useful TTL code in this development sample; no general optimal-effort claim.
For4B, fresh CPU16K/GPU2 controls reject before load at3.382/3.336GiB available
commit versus4.0/4.5required. A separately admitted CPU4K full12 collection is
now stopped and isolated-graded as described above; no live-editor success or
completed expanded checklist is claimed.
The campaign now has18distinct
inference-observed trained identities and0completed expanded checklists.

**Further CPU admission and next research:** the private384MiB process/job
control rejects before load at1.736881GiB commit versus1.875required;
[report](../reports/2026-12-03-qwen3-hard384-preflight.json). Neither enforcement
nor an OOM/model answer is observed. [Granite4H-Tiny](model-research/2026-12-03/granite4-h-tiny-plan.md)
is source-researched for its smaller hybrid attention cache and instruction/tool
focus; local fit, coding quality and actual VS Code workflow remain untried.

| Model / latest measured configuration | Useful evidence | Defects / limits / decision |
|---|---|---|
| Qwen3.5-4B Q6, CPU0/4K f16KV/no-repack/native-off | Greeting3.406/3.438s; actual files6/6reads,7/9facts,6/8grounded pairs; Indic4/6strict,JSON6/8, codefix7/9 | Common intervals72/105,TTL5/34,merge4/8: three observed whole-task failures. Pool length2048 remains null. CPU/GPU/context/thinking and live editor controls pending; no recommendation for autonomous repository work |
| Qwen3.5-9B Q4, separate normal production Continue GUI/CPU16K | Rendered READY31.797s after550input tokens; Plan selects and returns AGENTS in the later source task | Resource guard stops native service at0.395GiB available commit before a final source answer. Automatic retries refused; I03/I04unrun. Different client prefix from older1088-token cohort; no full editor pass or GPU cause established |
| Qwen3.5-9B Q4, ngl2/CPU4K f16KV/no-repack, thinking disabled | Physical-E verified; hi3.953/4.250s. Actual files6/6reads,9/9facts,7/8citations in346.110s; honest inventory/absent key. Indic4/6strict,JSON7/8; code fix9/9isolated, translation6/6AI | Wrong deletion-rule citation; null-default and JSON-delivery defects; one frozen command-copy miss has ambiguous prompt punctuation. Append-only tool prefix reuse works although standalone repeat has0cached tokens. Common coding, CPU16first1K and native-on diagnostics reported separately below; coding-a and GPU16 N01 rejections retained. Q5/broader completed coding/larger actual inputs and full editor workflow pending; no promotion |
| Qwen3.5-9B Q4, sameGPU2/CPU4K f16KV, diagnostic common-four questions |3/4answers complete; unchanged TTL passes34/34isolated checks. Load11.360s. Whole request TTL216.453s/pool308.391s/merge279.266s | Merge4/8failure; intervals2048output limit at818.360s; frozen pool exits0without grade JSON and staysnull. TTL source-only format fails. Separate pool diagnostic confirms sync/async defects.2/4behavior-graded; no subset/full12/composite total |
| Qwen3.5-9B Q4, separateCPU0/16K f16KV, first1K inline context | All4variants complete; three source cases strictJSON/schema,7/7facts,6/6source mappings; correct middle edit and UNKNOWN. Cold/repeat/edit109.704/107.796/112.766s | Actual1029input tokens,57on omission; no file-read credit or16K retention proof. Repeat/edit0cached tokens. CPUKV512MiB+state50.25MiB are reservations, physical occupied growthnull. Sampled private peak1.368GiB/RSS5.5GiB; larger inputs/thinking-context/quant/fullIDEpending |
| Qwen3.5-9B Q4, proposedGPU2/CPU16K f16KV N01 | Source/profile identity retained; no model answers | Capacity-rejected before authorization: available commit4.391GiB below unchanged5.5GiB gate despite RAM11.398GiB and5475MiB freeVRAM. No quality score, no OOM or newmodelcount |
| Qwen3.5-9B Q4, CPU0/16K actual Continue2.0.0 GUI I01 | Visible READY confirmed; wire1088input/2output, native prefill61.515s, whole62.437s, first content-bearing chunk61.640s | Greeting only. First body30.296s is keepalive, not text. Automatic title request separate. I02files/I03edit/I04freshness not tried due ambiguous tool settings; isolated CDP GUI route pending. Owned normal stop; no production/Copilot/SSH claim |
| Qwen3.5-9B Q4, separateCPU0/16K nonthinking O0 TTL/merge |2/2answers complete; reviewed isolated TTL4/34 and merge4/8, valid selected-two subtotal0/2; whole requests652.406/152.515s. Sampled private peak1.368GiB | Both whole tasks fail. OriginalGPU2/4K TTL34/34 remains a separate pass; new TTL source differs. Context, placement, desktop/cache history differ, so no causal placement conclusion. Native-on pair below delivers no final code; full12/weighted scores null |
| Qwen3.5-9B Q4, CPU0/16K native-on, separate256cap greeting |11input/256output tokens in107.156s; actual open thinking suffix verified; owned normal stop | No final text, finish=length; collector fails closed before repeat. Qualitynull. Output-budget exhaustion is not a semantic failure or hardware crash; no trained high/ultra effort level |
| Qwen3.5-9B Q4, CPU0/16K native-on, separate1024cap greeting pair | Both final greetings delivered,369output tokens each; cold/repeat149.937/172.906s, first final146.750/169.391s. Sampled private1.361866GiB/RSS5.5GiB; minimum RAM4.821117GiB/commit3.371449GiB/freeVRAM4732MiB | Greeting diagnostics only; cache requested on repeat but0cached. CPU KV512MiB and recurrent50.25MiB are capacities, physical occupied growthnull. Different caps are separate runs; native-on coding unscored and no mode-only latency/quality conclusion |
| Qwen3.5-9B Q4, CPU0/16K native-on TTL/merge,1024greeting qualification/2048coding cap | TTL931.859s at2.218tok/s; merge867.312s at2.375tok/s. Each generates2048tokens and finishes length. Sampled private peak1.368828GiB; normal owned stop/no new monitored event |0/2finals: reasoning present, empty final text.0/2behavior-graded, all task/subset/full12/weighted scoresnull; metadata-only review executes no generated code. Output limits are not observed semantic/syntax failures. Coding payloads match OFF, but greeting budget and desktop/cache histories differ; no general mode-only claim |
| Dhir2B Q4, CPU4K f16KV, native nothink | Bare hi0.703s; eight short Indic answers delivered; numeral/inline-priority contracts pass; translation6/6 Codex-reviewed meaning criteria | Strict deterministic2/6; strict JSON5/8; code5/9 independent vectors; exact paths/default handling fail. Native16K; actual inputs79–190tokens. Separate file/context/common diagnostics below; matched16K precision,GPU and no-repack controls pending; not promoted |
| Dhir2B Q8, matched CPU4K f16KV/native nothink | Bare hi1.219s; eight answers delivered; strict deterministic3/6; fixes numeric zero and the health path | Strict JSON4/8; code remains5/9 with different failures, including None and bool type; merge loses false/zero/empty values. Translation meaning6/6 Codex, format fail. Separate file/common results below; human review and matched16K/GPU controls pending; no uniform quant improvement or promotion |
| Dhir2B Q4, separate CPU4K file-probe/telemetry twin | Native tools work;23successful read responses,5/6required paths; starts AGENTS;178.344s complete | Missing host; ignores active overrides already read;3/9semantic facts, invalid JSON and no per-field citation map. Repeated reads consume context. Later inline context/edit results below give no actual-file-reread credit; larger-context file-tool and GPU controls remain pending |
| Dhir2B Q8, separate CPU4K file-probe/telemetry twin | Native tools return6/6required files across25reads; starts AGENTS | Context-limit incomplete at219.078s:4007input+89output reaches4096. No complete final answer, no semantic/format/citation score; read coverage does not prove correct use |
| Dhir2B Q4, CPU4K/f16 controlled1Kinline context | Cold/repeat/edit each6/7facts; correct region edit; UNKNOWN when source history omitted;448MiB KV allocated at load |3/6exact source mappings each; null instead of zero, schema fails. Inline delivery gives no actual-file-tool credit |
| Dhir2B Q4, CPU16K/q8 controlled input ladder |1K/4K/8Kvariants complete;952MiB CPU KV;8Kreuse8198/8199tokens, first text459.875→0.344s |At4Kfacts7/7but source mappings0/6;8KJSON fences fail strict format.12Kcold times out600s, later variants unrun; no full-ladder total or isolated KV-precision conclusion |
| Dhir2B Q4, CPU4K/f16 common coding subset | All4 answers complete; isolated checks: intervals11/105, TTL4/34, pool9/11, merge3/8 |0/4whole-task passes. Incorrect subtraction, callable-clock rejection, incomplete scheduling and cloning/filtering defects. Diagnostic2048output cap; no coding/12 score |
| Dhir2B Q8, matched CPU4K/f16 common coding subset | All4 answers complete; isolated checks: intervals39/105, TTL4/34, pool6/11, merge2/8 |0/4whole-task passes. Improvement on intervals does not offset pool/merge regressions; no uniform precision gain. Same small-task diagnostic, no full composite |
| Dhir2B Q4, GPU4K/f16,29/29layers | Cold/repeat hi0.109/0.078s; Indic8/8complete in0.422–0.531s; common coding4/4answers in0.500–1.750s | Strict Indic2/6,JSON5/8; coding0/4whole tasks, checks5/105,4/34,7/11,3/8. Code speed does not establish correctness. Normal owned stops; no new monitored event |
| Dhir2B Q8, GPU4K/f16 greeting qualification | Both answers complete in0.234/0.156s | Resource-stopped when available commit reaches0.995GiB. Unqualified, no GPU quality score. This is not a measured VRAM OOM or hardware crash; revised6GiB admission clone is unrun |
| Dhir5B MoE Q4, CPU4K/f16, native nothink | Cold/repeat hi0.766/0.922s; Indic8/8 delivered, code8/9 isolated vectors; inline1K cold/repeat/edit each7/7facts and6/6source mappings, correct changed value and omitted-context UNKNOWN | Strict Indic2/6 and JSON5/8; translation4/6 Codex criteria. Actual file task only1/6sources,1/9facts,0/8grounded positive citations. Three common coding failures plus one screened/unscored; no subset aggregate. Native16K, no128K claim; no promotion |
| Dhir5B Q4, separate CPU4K no-repack greeting control | Same eight-token greetings; sampled private peak2.134→0.399GiB, working set4.753→2.086GiB; CPU_REPACK1771.88MiB disappears, KV280MiB unchanged | Nine/six samples, apps open; cold slower and repeat faster in one pair, no general speedup or coding parity |
| Dhir5B Q4, CPU16K/f16 no-repack input ladder |12/12variants through8199actual input tokens; each JSON7/7facts and6/6mappings; correct edits/UNKNOWN.8Kcold181.281s vs repeat42.391s;8198cached tokens | Static1120MiB CPUKV; sampled private1.231GiB/resident3.627GiB are not occupied-KV bytes. Inline fixture gives no actual file-read or full coding credit; no promotion |
| Same Dhir5B Q4 weights, CPU16K/q8_0 KV no-repack |595MiB allocatedKV,525MiB below f16. Eight completed1K/4Kvariants retain facts/citations/edit/omission; sampled private0.719GiB/resident3.088GiB |4Kcold189.922s vs f1676.781s.8Kcold600s deadline; that partial answer and three later unrun variants have null quality. One serial pair, no general quant-speed or full12-case claim |
| Flint Q3XL native72K, b11838 isolated mmap build | Retained private31/36; newly graded TS6/6,SQL6/6,history8/8;10 passing completed coding implementations | Router and CSV incomplete; async-pool bug; separate NaN-TTL/sparse-array defects. No complete new composite. Weights retired with reproducible pins |
| Gemma12 QAT native-off72K | Existing complete extended configuration: private13/36,public42/60,coding5/12 | False read claims and multiple code defects; descriptive47.39% composite is not frozen1200 ranking. Weights retired; higher quant remains pending |
| Qwen3.6 Q4 mapped reference | Historical frozen private31/36,public52/60; earlier editor probes exist with limitations | Incomplete compatible three-suite total, coding/freshness defects; no current editor pass. Exact weights retired per owner's storage policy |

[Qwen9 standalone record](tasks/2026-12-03-qwen9/2026-12-03-qwen35-9b-v0.13.1.md),
[Qwen9 greeting qualification](../reports/2026-12-03-qwen35-9b-q4-greetings.json),
[Qwen9 actual-file result](../reports/2026-12-03-qwen35-9b-q4-file-probe.json),
[Qwen9 Indic/code-fix result](../reports/2026-12-03-qwen35-9b-q4-indic.json),
[Qwen9 common-four](../reports/2026-12-03-qwen35-9b-q4-common-coding.json),
[Qwen9 CPU16 first1K](../reports/2026-12-03-qwen35-9b-q4-context16k-cpu0.json),
[Qwen9 pool diagnostic](../reports/2026-12-03-qwen35-9b-q4-pool-post-review.json),
[Qwen9 GPU16 admission](../reports/2026-12-03-qwen35-9b-q4-n01-admission.json),
[Qwen9 CPU16 off TTL/merge](../reports/2026-12-03-qwen35-9b-q4-cpu16-off-ttlmerge.json),
[Qwen9 actual GUI smoke](../reports/2026-12-03-qwen35-9b-q4-live-ide-smoke.json),
[Qwen9 native-on256cap](../reports/2026-12-03-qwen35-9b-q4-thinking-hi256.json),
[Qwen9 native-on1024cap](../reports/2026-12-03-qwen35-9b-q4-thinking-hi1024.json),
[Qwen9 native-on coding pair](../reports/2026-12-03-qwen35-9b-q4-cpu16-on-ttlmerge.json),
[Dhir Q4/Q8 standalone comparison](tasks/2026-12-02-dhir/2026-12-02-dhir-v0.13.0.md),
[Q4 evidence](../reports/2026-12-02-dhir-q4-indic.json),
[Q8 evidence](../reports/2026-12-02-dhir-q8-indic.json),
[Q4 actual-file evidence](../reports/2026-12-02-dhir-q4-file-probe.json),
[Q8 incomplete-file evidence](../reports/2026-12-02-dhir-q8-file-probe.json),
[CPU/GPU greeting evidence](../reports/2026-12-03-dhir-cpu-gpu-greetings.json),
[GPU common coding evidence](../reports/2026-12-03-dhir-q4-gpu-common-coding.json),
[GPU Indic evidence](../reports/2026-12-03-dhir-q4-gpu-indic.json),
[Dhir5 standalone assessment](tasks/2026-12-03-dhir5/2026-12-03-dhir5-v0.13.0.md),
[Dhir5 Indic evidence](../reports/2026-12-03-dhir5-q4-indic.json),
[Dhir5 actual-file evidence](../reports/2026-12-03-dhir5-q4-file-probe.json),
[Dhir5 inline context evidence](../reports/2026-12-03-dhir5-q4-context-cpu4k.json),
[Dhir5 coding and separate syntax evidence](../reports/2026-12-03-dhir5-q4-common-coding.json),
[Dhir5 repack memory control](../reports/2026-12-03-dhir5-q4-repack-greetings.json),
[Dhir5 reviewed16K/f16 input ladder](../reports/2026-12-03-dhir5-q4-context16k-f16-no-repack.json),
[Dhir5 reviewed16K/q8KV partial ladder](../reports/2026-12-03-dhir5-q4-context16k-q8-no-repack.json),
[Flint completion](../reports/2026-11-10-flint-native72-completion.json),
[release/quant verification](../research/releases/2026-12-02-candidate-verification.md),
and [retirement receipt](../reports/2026-12-02-model-retirement.json).
New candidates are research priorities, not ranked above measured models.
The [Flint1.1 refresh](model-research/2026-12-02/flint-release-refresh.md) pins
new Q4/Q6/Q8 and publisher variants; no local1.1 score exists. Its
[feasibility review](model-research/2026-12-02/flint-v11-feasibility.md) separates
a small4K qualification from later long-context expansion. Current commit
availability and measured allocation govern admission, not installed RAM alone.

Historical10November collection checkpoint (superseded by the grading above):
Flint native72K continuation: router incomplete at16,384output/3049.297s;
TS/SQL delivered in2975.391s and fully source-reviewed, isolated grading pending.
Its six claimed source reads are genuine; eight unavailable exploratory reads
are not claimed. First visible answer2707.781s. History completes908.469s with
the correct120count, retained markers and an actual changed-runtime reread;
review saved, final tally pending. Public stops normally/no new hardware event.
The twelve coding tasks are collecting. No full public score or native composite exists yet.

**10 November14:40IST: completed Gemma12 QAT72K/native-off profile:**
public **42/60**, private **13/36**, coding **5/12**. All suites finished and
were reviewed before isolated grading. This is one complete **extended**
configuration (descriptive composite47.39%), not a frozen1200 ranking or promotion.
The private answer called no file tools and falsely claimed linked sources read.
The code failures include nested merge, money rounding, both SQL tasks,
TypeScript and async scheduling. CSV passes the frozen120checks but fails three
separately recorded quoted-empty-field diagnostics. Existing32K off/on/capped
results remain separate. Flint's missing native72K public/coding collection is
now active on its previously measured private31/36 profile. GPU diagnosis remains
assigned to other agents; no hardware settings were changed.
[Complete evidence](../reports/2026-11-10-gemma12-complete-off72.json).

10November daytime, owner-directed continuation: **Gemma12 official QATq4,
native thinking off, completes47/60public points**: router39/40,TS4/6,
SQL0/6,history4/8. Whole workflows273.609/299.859/132.813seconds. It is an
extended-cohort single sample; no private/12-task composite or promotion.
The history miss occurs below10Kinput: unchanged archive facts are recalled,
but the changed runtime is not read and a read is falsely claimed. This is
not measured KV exhaustion. Native-on router reaches16K output in2723.766s
without a visible answer, despite only1873input tokens in the final request;
it remains unscored. Native-on finishes TS5/6, SQL0/6 and history5/8, with
834.562s and490.375s whole-workflow times. Both modes miss the changed-file
refresh and fail the SQL migration. No native-on /60 total exists because
the router is incomplete. The separate4096-token reasoning-budget run finishes
49/60 in2472.140s:router39,TS5,SQL0,history5. It restores router completion;
the small gain over off still leaves changed-file and migration failures.
TS/SQL grading is reused explicitly for a byte-identical native-on answer,
not another execution. Fresh72K CPU-KV/off collection is now complete across all
three suites (above); previous32K scores are not transferred.
[Reviewed evidence](../reports/2026-11-10-gemma12-public-off.json) and
[model analysis](tasks/2026-11-10-gemma12/2026-11-10-gemma12-v0.12.0.md).
GPU diagnosis is assigned elsewhere; historical incidents below are preserved.

10 November early checkpoint: Gemma12's five residency/KV runs are recorded; four
merge implementations pass 5/5 independent groups, but assertion-count misses
and one wrong model-written test remain. Flash Q2's resident3 control logs a
new NVIDIA FECS error during hi at 02:27 IST; the owned tree and queue stop.
No new reboot and no later GPU trial. The campaign is partial, not complete.
See [measured tuning and remaining coverage](tasks/2026-11-10-tuning/2026-11-10-tuning-v0.12.0.md)
and [incident](../reports/2026-11-10-flash-fecs-stop.md).

**9 November restart update:** Flash-Next Q2 / Strata 0.1.50's 64K
GPU-KV growth trial ended in a confirmed 0x116 NVIDIA timeout-recovery crash
at 10:10:57 IST. Its 8K/17K fact answers and allocation growth are observations;
the interrupted 33K case and unrun shrink/private audit have no score. The exact
configuration is quarantined, no engine is running, and production remains off.
See the [incident and configuration](../reports/2026-11-09-flash-q2-gpu-restart.md).
This records workload association, not a proven parameter-level cause.

**9 November08:25IST:** tuned native Flint Q3XL72K finishes **31/36** in
6,386.703s, with6/6isolated merge groups, versus the earlier capped25/36 in
10,380.106s. Both are extended, different multi-setting profiles; no causal
reasoning-only claim. Required-reading/adapter/installer omissions remain.
All15sources read, normal stop/no new hardware event.
[Evidence](../reports/2026-11-09-flint-native-private72k.json).
This private result alone does not promote Flint or fill missing public/coding
components. Historical Qwen's31/36 remains in its own1200second cohort.

**9 November status correction:** [all model records](models.md) and the
[merged review](tasks/2026-11-09-merged-research/2026-11-09-merged-models-articles-and-experiments-v0.11.0.md)
are the current navigation. Flash Q2 shards were fully verified and packed on
3 November; the older “not yet downloaded” row below is historical. The new
engine completed static greetings; the later dynamic64K trial ended in0x116, unscored. b12069 now passes six tiny-model controls, not a
full-model comparison. Flint72K/cap1024 now completes the extended private
audit in10,380.106s with25/36 (18semantic/3citation/4behavior), all15sources
read and all8continuations fully reused. Null handling and mutable aliasing
fail isolated checks. [Receipt](../reports/2026-11-09-flint-q3xl-private72k.json).
No earlier router score transfers. Production remains capacity-gated and off.
Groot's two stops establish those two profiles' failure under their measured
headroom, not that every future apps-open profile requires closing apps.
The native Flint RAM stop does not by itself attribute growth to desktop apps.


Updated 3 November 2026. Components and completion gates matter more than a
single leaderboard number. Claude's newer campaign was private; this table
brings its reviewed summary into the public lab. Results are agent-assessed,
not independently human-reviewed. It is not a controlled universal ranking.

3 November: Flint Q3_K_XL run C is graded (see the dated note just above the
table), and Claude's 20-21 October runs now have standalone records
([audit addendum](#audit-of-claudes-20-21-october-runs-3-november)). Capacity
note: on this WDDM host, GPU buffers are charged to Windows commit at about
their own size; see
[VRAM allocations also consume Windows commit](memory-and-context.md#vram-allocations-also-consume-windows-commit).
Commit-floor stops and capacity rejections are host-capacity events, not
model-quality results. No score changes.

26October clarification: the table retains its frozen1200second cohort.
The owner now permits separately labelled longer accurate coding diagnostics;
a plain greeting taking600seconds remains a practical failure. New
[Flash-Next](tasks/2026-10-26-flash-next/2026-10-26-flash-next-v0.10.0.md) and
[dense27B](tasks/2026-10-26-qwen38-dense/2026-10-26-qwen38-dense-v0.10.0.md)
article reviews reopen concrete engine/quant work, without new scores yet.
Gemma's new CPU28/resident4/64K calibration passes plain native-thinking API
greetings in12.77/8.20seconds and two completed coding cases. A separate NaN TTL
diagnostic fails. Its6GiB residency control completes all12answers with10frozen
task passes, median710.843seconds. CSV and TypeScript fail; extra TTL/pool checks
also fail. The additional array-replacement merge check passes.
Neither profile inherits earlier public/private scores or proves editor use.
[Qualification evidence](../reports/2026-10-26-article-qualification.json).

Gemma's separate 128K/640-record history run is resource-stopped at 23:05 IST:
available commit falls below 1 GiB during input processing, with no new hardware
event. It reaches 28,464 cached tokens but no history answer, so it has no recall
score. [Interruption record](../reports/2026-10-26-gemma128-history-resource-stop.json).
Flint Q3 XL's smaller 32K/cache512/resident4 profile completes greetings in
48.375/31.141 seconds with peak private commit 3.440 GiB. A measured-memory
64K follow-up rejects current RAM/commit before loading. A separate measured
32K admission profile loads18.469seconds, completes greetings50.328/38.000s
and the router exhausts16384output tokens after4095.422seconds with no visible
answer despite all7source reads. TS/SQL also ends at5039.500seconds with a
16384-token final-turn output limit, zero visible text in all six turns,
six required files read and eight unavailable extra reads. Both are unscored;
history completes8/8 in3380.750seconds, extended-only and120records, with no
new hardware error. The owned engine is stopped; no complete public total.
[Collection and history review](../reports/2026-10-27-flint-q3xl-file-workflows.json).
[Router receipt](../reports/2026-10-27-flint-q3xl-router-limit.json),
[TS/SQL receipt](../reports/2026-10-27-flint-q3xl-ts-limit.json).
The separate resident1/40K/output32K control passes greetings75/67seconds and
completes the1024-capped router in2268.531seconds. Source review finds an
incorrect empty-dictionary self-test and a claimed read-order mismatch;
isolated execution is pending while8192/native controls continue. No completed
quality score is implied. [Capped-case evidence](../reports/2026-10-27-flint-router-budget1024.json).
The admission
[rejections](../reports/2026-10-26-flint-admission-rejections.json) are retained.
Gemma and Qwen IQ3 weights are exact-file retired at 23:25 IST after full hashes,
recovering 26.19 GiB. All evidence remains; selected Qwen Q4 and Flint/K2 weights
are preserved. [Retirement receipt](../reports/2026-10-26-reviewed-weight-retirement.json).

3 November: run C grading is complete. In the extended cohort, the 1024-capped
router scores 38/40 (26 non-code + 12 behavior; 2268.531 s) and the 8192-capped
router 37/40 (25 + 12; 5438.078 s). Both pass all six frozen behavior groups in
WSL bubblewrap, and each answer's own tests contain one wrong assertion (6/7).
The one-point gap lies within reviewer judgment, so the 8192 cap adds 2.4 times
the time for no measured gain. Native 32K-output reasoning is unscored: the RAM
guard stopped the server at 6136.2 s after outside desktop memory growth, with
no visible text and no hardware event. These are extended-diagnostic router
scores only, not frozen-cohort or full-public results; Flint stays unpromoted.
[Run C grades](../reports/2026-11-03-flint-runC-grades.json).

| Candidate | Private /36 | Public /60 | Coding /12 | Practical result |
|---|---:|---:|---:|---|
| Qwen3.6 35B-A3B UD-Q4_K_M, mapped64 | 31 | 52 | Not collected | Retained leader on available components; private 699.7 s; SQL failure and aliasing diagnostics remain |
| Qwen3.6 Q4 CPU37/native64K,24October |Unrun |Unrun |9 frozen task passes;2 failures;1 output limit |All12 attempted across original+JSresume. Original RAM stop preserved. Interval/CSV failures; separate checks expose JS scheduling/replacement bugs despite frozen passes. No historical scores transferred |
| Qwen3.6 Q4 CPU40/cache2GiB/resident7/general32K |Unrun |Unrun |Interval1200.016s deadline; TTL unrun |Separate smaller-memory calibration loads, but no visible code by deadline. RAM/VRAM/hardware guards clear; last intermediate decode6.69tok/s. No quality score |
| Qwen3.6 Q4, historical2GiB expert cache |27 |Separate historical cases |Not collected |Private402.703s; strict TypeScript and SQL defects; different placement/non-mapped profile, not evidence that expert caching intrinsically lowers intelligence |
| Qwen3.6 Q5 | 28 | Separate historical cases | Not comparable | Lower private score; retired |
| Qwen3.6 UD-Q6_K_XL | 28 | Historical completed cases | Not comparable | Private 2099.7 s, exceeds current gate; retired. Plain UD-Q6_K below is a different artifact |
| Qwen3.6 plain UD-Q6_K, CPU40/cache2GiB/resident7 |Unrun after gate failure |Router1200.016s deadline |Unrun after gate failure |Seven successful reads; first visible answer1080.828s, incomplete at deadline. Resource/hardware checks clear; no correctness grade. Exact artifact retired after the follow-up below |
| Qwen3.6 plain UD-Q6_K, CPU40/cache2GiB/resident10 |Unrun after gate failure |Router1200.031s deadline |Unrun after gate failure |Seven successful reads; first visible824.609s and6989partial characters. Earlier visible output is not completion or a pure residency speed comparison. Original18GiB profile capacity-rejected; exact file retired22:46IST |
| GLM-4.7-Flash UD-Q4_K_XL, f16 KV | 27 | Separate historical cases | Not comparable | Private 942 s, below Qwen on this audit; retired |
| Gemma 4 26B-A4B QAT Q4_0 | 19 | Separate historical cases | Not comparable | Historical lower-memory fallback; private 400 s. Exact weights retired26October after the expanded tests below |
| Gemma 4 26B-A4B QAT, CPU28/resident8,24October |Unrun on new profile |Router38/40; TS5/6; SQL0/6; history incomplete |Unrun on new profile |Router1031.860s,TS/SQL1142.469s. Python groups6/6 andself-tests8/8 pass; TS prototype validation and SQLite FK error remain. History4096-token reasoning-only limit789.282s; no full total |
| Gemma 4 26B-A4B QAT, CPU26/resident8 |23 |57 |Unrun; current capacity rejection |Private798.6s: semantics15/citations2/code6. Public uses topK64; private explicitly20. Conflicting fact ownership, unread citations and missed closeout remain despite correct merge. Public skips linked TS/SQL rule; prototype-validation/self-test defects. No full composite or promotion |
| Gemma 4 26B-A4B QAT, CPU28/resident4, extended64K |Unrun |Unrun |Two completed frozen passes; partial suite |Intervals105/105 in1105.766s; TTL34/34 in964.140s. Separate NaN TTL fails. Intentional stop interrupts DAG; nine later cases unrun. No hardware event |
| Gemma 4 26B-A4B QAT, CPU28/resident6, extended64K |Unrun |Unrun |10/12 frozen passes; all12 complete |CSV104/120, TS syntax/compile failure; separate NaN TTL and synchronous worker-failure defects. Merge extra passes. Median710.843s; CSV2135.172s. Greetings10.891/6.656s; no hardware event or transferred workflow scores |
| Gemma 4 26B-A4B QAT, CPU30/cache448/resident5, extended128K |Unrun |Large history interrupted, unscored |Unrun on this profile |Commit guard after 3637.469 s; 56% of long input processed, no phase answer. Plain greetings24.406/11.172 s. No new hardware event; changed desktop commit is recorded |
| Gemma 4 31B dense QAT Q4_0 | 26 | Historical completed cases | Not comparable | Private 7234 s; fails current latency gate; retired |
| Qwen3-Coder-Next 80B Q4 | Unscored | Separate historical cases | Not comparable | Private tool-loop limit after 4075 s; retired |
| Qwen3-Coder-30B UD-Q4_K_XL | Deadline | Separate historical cases | Not comparable | Public cases complete, private 1200 s deadline |
| Kimi-Linear 48B Q4 | Capacity rejection | Separate historical cases | Not comparable | Not evidence of poor answer quality; retired |
| Qwen3.8 27B dense Q6 / TQ3 | Unscored | Interrupted | Not collected | Roughly 1.4-2.1 decode tok/s; long requests/restart, not promoted |
| Qwen3.8-Flash-Next 125B, Strata IQ3_XXS | Not completed | Coding deadlines; empty history final | Not collected | Separate replays recover facts; not a retroactive workflow pass; retired |
| Qwen3.8-Flash-Next GSQ-RCO Q2_0, Strata0.1.50 |Not run |Not run |Not run |New engine staged and verified, source frontend pinned; Q2 shards not yet downloaded. Requires61.86GiB plus packing/headroom; volume has about60.58GiB free after reviewed retirement. Complete current candidates before more exact-file retirement. Smaller quant is a capacity control, not an assumed quality upgrade |
| Bonsai 2 27B PQ2_0 | Not run | Stopped | Not run | Partial CPU placement only 2.3 tok/s; retired |
| Bonsai 2 27B PTQ1_0 | Not run | Deadline | Not run | Full GPU, router exceeds 1200 s after one tool turn; retired |
| LFM2.5 24B-A2B QAD Q4_0 | Deadline | 48 | 6 completed passes of 12 | Private reasoning loop; coding includes deadline/truncation, so 6/12 is task completion, not twelve completed correctness grades; retired 23 October |
| Qwen3.6 UD-IQ4_XS | Not run | Router 39/40 only | Not run | TS/SQL interrupted by RAM guard; not a complete public score |
| Qwen3.6 UD-IQ4_XS, CPU34 placement, 21 October | Not run | Not run | Not run | Loaded in 5.72 s; about 1.25 GiB of weights moved from CPU to GPU. Commit floor stop at 23.7 s during the first smoke; no answer. Placement evidence only |
| Qwen3.6 UD-IQ3_S, CPU34, 21 October | Not run | Router interrupted | Not run | Load test decoded at 12.01 tok/s with 1.9 GiB VRAM free. Run a was capacity-rejected. Run b read all 7 files, produced reasoning only, and stopped at 382.7 s on an nvidia-smi read failure (fail-closed; lowest VRAM 1,152 MiB). Unscored |
| Qwen3.6 Q4 core-0 baseline, 20 October | Not run | RAM floor stop | Not run | Owner-approved 5 GiB gates. Working set 19.07 GiB, decode 0.3-0.6 chunks/s, RAM floor at 193.0 s. Paging evidence, not a quality result |
| Strata Qwen Q4, file-backed expert arena (fork c451fbe8), 21 October | Not run | Not run | Not run | 18.23 GiB arena with no commit charge, but engine memory reached 15.98 GiB and the RAM floor (0.364 GiB) tripped at 35.6 s before readiness. Expert pack (b5211998) built, never loaded. [Strata section](tasks/2026-10-18-strata/2026-10-18-strata-on-10gb-v0.6.0.md#windows-expert-arena-experiments-21-october-audited-3-november-2026) |
| Qwen3.6 UD-IQ4_XS,CPU35 bounded64K,24October |29 |55 |First task1200s deadline; eleven unrun |Private725.4s,code6/6 plus extra4/4. Instruction omissions/path contradiction/control-flow misexplanation remain. Native interval problem delivers no code; public SQL/TS bugs and prior RAM stop preserved |
| Qwen3.6 UD-IQ3_S,38 CPU expert blocks |29 |52 |Two reasoning-only16K output limits; later cases interrupted/unrun |24October: private638.6s, all public workflows complete; alias, TS validation and SQL migration bugs; exact smoke punctuation fails. Separate capped controls appear below |
| Qwen3.6 UD-IQ3_S,4096 reasoning ceiling |Not collected on this variant |Not collected on this variant |Two completed passes; deliberately stopped before full suite |Intervals105/105 and TTL34/34; native scores above cannot be transferred. Redundant interval work and extra NaN TTL finding remain |
| Qwen3.6 UD-IQ3_S,4096 ceiling plus1536MiB GPU expert cache |Not collected on this variant |Not collected on this variant |6/12; all twelve complete |Median134s,31–37tok/s. Interval,CSV,money,strictTS,worker-pool and deep-merge defects. Worker-pool lexical false alarm corrected by hash-scoped unchanged-source recheck; six task passes unchanged. Extra NaN TTL fails |
| K2 Horizon MoVA 36B-A4B Q4 | Not run | Not run | Not run | Downloaded, queued; no demonstrated apps-open fit. [Qualification report](tasks/2026-10-24-k2-mova/2026-10-24-k2-mova-v0.9.0.md) |
| Nemotron 3.5 Bolt 74B-A9B 24GB | Not run | Not run | Not run |Verified file rotated off disk24October for Flint Q4; quality still queued |
| Recursive Flint UD-IQ3_XXS, uncapped reasoning | Not run after gate failure | Router deadline | Not run after gate failure | 1200.031 s, seven reads, zero final text; clean shutdown, unscored |
| Recursive Flint UD-IQ3_XXS, CPU KV, 2048 cap | Not run after gate failure | Router deadline | Not run after gate failure | 1200.016 s; visible planning after cap, no finished answer |
| Recursive Flint UD-IQ3_XXS, GPU KV | 29 | Router 39/40; TS/SQL tool limit; history output limit | **11 completed passes of 12** | All 374 frozen checks on eleven complete answers pass; CSV produces no code before output limit. Private 692.5 s; separate NaN TTL bug; no full public total or promotion |
| Recursive Flint UD-Q4_K_XL, CPU44/GPU KV |Not run after gate failure |Router1200.031s deadline |Not run after gate failure |Seven valid reads, no final answer; resource/hardware guards clear |
| Recursive Flint UD-Q4_K_XL, CPU48/cache1536 |Not run after gate failure |Router1200.031s deadline |Not run after gate failure |Seven valid reads, partial visible answer starts1137s but remains unfinished; memory guards clear |
| Recursive Flint UD-Q3_K_XL, CPU49/cache512/resident4/32K |Not run |Not run |Not run |Load21s; plain greetings48.375/31.141s, both complete. Peak private3.440GiB; no hardware/resource stop.64K follow-up prepared;32K greetings are not file-quality or long-context validation |
| Recursive Flint UD-Q3_K_XL, measured32K file-workflow B |Not run |Router/TS output limits; history8/8 extended-only |Not run |History3380.750s,120records; router4095.422s and TS/SQL5039.500s exhaust16384 output tokens with zero visible answer. Required sources delivered;8extra unavailable TS/SQL reads. No full public score; greetings50.328/38.000s. Clean stop/no hardware event. Settings differ from IQ3XXS |
| Recursive Flint UD-Q3_K_XL, resident1/40K/output32K run C (extended cohort) | Not run | Router 38/40 with 1024 cap, 37/40 with 8192 cap (extended-only); native 32K unscored; no TS/SQL/history in C | Not run | 1024 cap 2268.531 s, 8192 cap 5438.078 s; both pass 6/6 frozen behavior groups, one wrong self-test each (6/7). Native RAM-guard stop at 6136.2 s, 11,221 reasoning tokens, no visible text, no hardware event. Not the 1200 s cohort; no full public total |
| Groot-19B-A3B-261023 Q4_K_M (bartowski), apps open, 3 November | Not run | Router interrupted twice (RAM guard); TS/SQL and history not run | Not run | Capacity-limited apps-open; no quality score. Uncapped CPU36 run: smoke READY., RAM guard (0.5 GiB floor) 5.1 s into router prefill at 0.42 GiB available. 3.31 GiB working-set cap plus 512 MiB expert cache (diagnostic): prefill 6.07 tok/s, decode 2.33 tok/s, two correct first reads, then the 2.0 GiB RAM guard at 227.6 s. About 8 GiB of CPU experts do not fit the about 6 GiB apps-open budget; needs an apps-closed window. [Model record](tasks/2026-11-03-groot/2026-11-03-groot-19b-a3b-apps-open-v1.0.md) |

## What changed in Claude's work

The active [precision and coverage campaign](tasks/2026-10-24-precision-and-gaps/2026-10-24-precision-and-coverage-v0.9.0.md)
reopens the unfinished candidates. IQ3_S's earlier capacity/VRAM failures remain
valid historical trials; its new38-CPU-expert profile completes public/private
collection with conservative guards. Higher Flint Q4 is verified; its uncached
CPU44 profile and CPU48/1536MiB expert-cache variant both miss the router
deadline. No higher-Flint-precision quality score exists yet. IQ3 capped/cached
coding completes6/12 passes; its native settings remain a separate experiment.
IQ4's bounded-memory workflows score55/60 and private audit29/36 after source
review and isolated checks. Its native direct-coding interval task then reaches
1200seconds with no delivered code; eleven later tasks are unrun. A separate
presence1.5 control also exhausts16K reasoning tokens without code; later
cases are interrupted/unrun. Native thinking is retained in both controls. Missing
compatible components still prevent a composite.

At21:07IST the exact tested IQ4_XS file is hash-verified and retired; its scores
remain above. Qwen plainQ6 subsequently finishes download/full SHA and loads
at21:58; its public workflow then reaches the deadline without a complete answer. FlintQ3XL remains partial and is
paused during inference. Reduced-residency Q4/Q6 profiles preserve the original
larger profiles: the7GiB Q4 coding calibration hits its deadline without code,
while the7GiB Q6 smoke succeeds. The earlier13.213GiB capacity rejection remains
historical; Q6's fresh launch has16.98GiB available RAM. All runtime stop floors
remain unchanged.

At22:46IST the exact plainQ6 file and its completed download checkpoint are
retired after a fresh full SHA check. The second10GiB-resident router attempt
also misses1200seconds. Neither attempt has a correctness score; remaining
suites are explicitly unrun after the principal workflow fails qualification.
Gemma26's separate smaller-residency public trial starts22:48IST. Full details
and limitations are in its [report](tasks/2026-10-24-gemma26-coverage/2026-10-24-gemma26-v0.9.0.md).

The separate CPU26/publisher-sampling trial finishes25October00:24IST with
all public workflows complete:57/60 after source review and isolated checks.
The Python implementation passes6/6 groups; one of its own seven tests has
an incorrect assertion after explicitly mutating an input. Its SQL migration
now passes6/6, while TypeScript still accepts nonplain objects. The model
honestly lists five TS/SQL file reads but omits a required linked v2 rule.
History passes the original4K-output two-turn case; its prose read inventory
is correct even though the old grader only extracts bullets. Both original
grader outputs and documented assembly/semantic corrections are preserved.
Minimum freeRAM3.916GiB, commit1.253GiB, VRAM1320MiB; no hardware event.
Fresh13.115GiB RAM subsequently rejects the next Gemma/Qwen/K2/Bolt/NVFP4
profiles. These remain capacity dispositions, not quality scores. The paused
FlintQ3XL download resumes only with inference stopped.

The subsequent Gemma private audit completes25October00:46IST in798.6seconds;
source review and isolated grading finish26October:23/36 (15/24 semantic,
2/6 citations,6/6 code). Seven documents delivered; one oversized logging read
fails and is not recovered. The final inventory omits one actual source, and
the answer includes unsupported citations, wrong machine-fact ownership and
local-validation/closeout advice. The final explicitly corrected Python fence
passes all six checks unchanged. This is a weaker result than historical Qwen
Q4's31/36 on this audit, but not a matched-sampler causal model ranking.
Record: [private evidence](../reports/2026-10-25-gemma26-cpu26-private.json).

On26October08:07IST, no engine is running and only2.169GiB RAM is available
(7.747GiB commit/5347MiB VRAM). All six queued profiles reject before loading;
even the bounded download is deferred below its desktop reserve. No new boot
or hardware event is observed since the last run. This is changed application
pressure, not a new failed model test; apps stay open and production is not
silently restarted below its admission checks.

- Added the twelve-task executable suite and a consistent 50/30/20 scorecard;
  regraded the public baseline as 52/60 and LFM as 48/60.
- Returned to a strict 1200-second gate. Earlier two-hour or six-hour runs
  remain useful diagnostics but cannot rank as usable everyday completions.
- Demonstrated paging/thrashing with apps occupying about 56 GiB: a roughly
  20 GiB model slowed to 0.3-2 tok/s. Commit capacity did not establish RAM fit.
- Used CPU affinity excluding logical CPUs 0/1 after core-0 machine-check
  records. This is a precaution, not proof of the faulty component or a cure.
- Added candidate/runtime pins and exact-file retirement receipts. These
  unpublished changes are preserved; report coverage is still incomplete.

### Audit of Claude's 20-21 October runs (3 November)

Every 20-21 October candidate now has a standalone record:
- LFM2.5 and Bonsai 2 have new task folders:
  [LFM2.5 record](tasks/2026-10-20-lfm25/2026-10-20-lfm25-24b-a2b-qad-q4-v0.10.0.md)
  and [Bonsai 2 record](tasks/2026-10-20-bonsai2/2026-10-20-ternary-bonsai2-27b-pq2-ptq1-v0.10.0.md).
- The Qwen attempts are appended to the
  [Qwen record](tasks/2026-10-24-qwen-coverage/2026-10-24-qwen36-v0.9.0.md#2021-october-claude-campaign-runs-audited-3-november-2026).
- The Strata Windows arena work is appended to the
  [Strata report](tasks/2026-10-18-strata/2026-10-18-strata-on-10gb-v0.6.0.md#windows-expert-arena-experiments-21-october-audited-3-november-2026).

The table rows for Bonsai 2 PQ2_0/PTQ1_0, LFM2.5 and Qwen3.6 UD-IQ4_XS keep
their 23 October wording. The new 20-21 October rows (IQ4_XS CPU34 placement,
IQ3_S CPU34, Q4 core-0 baseline and the Strata file arena) sit below the IQ4_XS
row. No score changed. The saved evidence corrects five earlier statements:
1. LFM's private loop ran with request overrides top_k 20, min_p 0 and repeat
   penalty 1.0, not the publisher sampling stated in the private review. Each
   of the three LFM suites used a different sampler.
2. LFM coding was graded automatically in WSL bubblewrap before any source
   review. On review, js_pool's 0/1 comes from a promise that never settles
   and sql_report's 0/20 from one wrong column.
3. LFM's intervals deadline happened while the desktop was paging: about
   4-5 tok/s, against about 23 tok/s on later tasks.
4. The 21 October IQ3_S run b stopped on a telemetry read failure, not on VRAM
   below 400 MiB.
5. Strata's file-backed arena trades commit charge for physical residency. The
   read-only pack is unmeasured.

Bonsai 2 details from the new record: PQ2_0 cannot load on mainline b11669
(ggml type 142). On the Prism fork (b10787, 52/65 GPU layers) it decoded at
2.3-2.7 tok/s and was stopped by hand at about 82 s. PTQ1_0 ran fully on the
GPU with CPU KV at xhigh effort and delivered all 7 router reads in turn 0 at
13.1 tok/s; its visible answer starts at 998 s and is unfinished at 1200.016 s.
Both are unscored and were retired on 21 October. Medium effort and the
stock-llama.cpp Q2_0 file added upstream on 30 October are untested.

Derivations with source hashes are in the ignored
`local-data/2026-11-03-campaign-audit/`.

## Our assessment

Qwen Q4 remains the retained quality reference, not a guarantee of fit under
today's application load. More quantization bits have not consistently improved
these tasks. Fast generation did not rescue Bonsai's incomplete workflow; LFM's
good public router score did not predict private instruction reliability. Test
the actual file-reading and code contracts, not a greeting or tokens/second alone.

Claude's displayed 86.3 for Qwen combines only private and public components
after renormalization. No complete three-suite leader exists. Keep component
scores visible and collect comparable missing components before declaring a
new composite winner. Current driver 621.01 differs from the earlier 617.42;
timing comparisons across those conditions are observational.

On this desktop,10GiB GPU memory is not all available to inference: applications
already occupy roughly3GiB. Flint's short probe uses5.097GiB dedicated GPU memory
and10.377GiB peak process RAM, leaving about1.4GiB device VRAM at its lowest
sample. Filling the remaining VRAM is not itself an optimization target; the
profile must retain scratch/headroom under real prompts. Its13.537GiB mixed
GGUF is a constrained experiment, not the publisher's distilled NVFP4 artifact.
No conclusion about higher Flint quantizations follows from this one profile.

Flint's GPU-KV profile is more promising than its CPU-KV variants: the router
finishes in 523 seconds and its private audit in 693 seconds. The latter scores
29/36 versus Qwen Q4's 31/36. Its deep merge passes the frozen checks and all four
extra nested-alias/local-only-key diagnostics. The lost audit points concern
instruction omissions, incomplete platform guidance and unsupported citations.
However, the public TypeScript/SQLite tool loop and history output limit prevent
a complete public score. Good code on the finished merge tasks is not sufficient
evidence for replacing the owner's instruction-heavy coding assistant.

The twelve direct coding prompts show a different strength: Flint completes
and passes eleven, including both SQLite queries, strict TypeScript, exact-money
changes across two files, and JavaScript concurrency/deep cloning. CSV uses its
16,384-token allowance without delivering code. Median completed-task time is
225.6 seconds; the worker pool takes 688.1 seconds. All 374 frozen behavior and
compiler checks on the eleven complete answers pass, but a separate positive-TTL
diagnostic exposes acceptance of NaN and non-expiring entries. This is not
bug-free certification. It is 11 completed passes versus LFM's 6 on the same
questions, under different recorded sampling/runtime/desktop conditions; Qwen
still lacks this component, so there is no matched all-model coding ranking.

Flint's direct SQL and TypeScript success does not erase the file-driven
TS/SQL tool-loop failure. The distinction is important for this owner's work:
being given a precise function contract is easier to use reliably than having
to discover files, recover from missing paths and maintain project instructions.

A separate fresh-server history diagnostic raises the output allowance to
8,192 tokens and passes 8/8 in 328.016 seconds. It does not replace the original
4K-output failure or establish tool-error recovery/maximum context. Flint's
tested weights were retired after a fresh full hash, while its installer,
runtime and evidence remain. Qwen Q4 stays selected for the owner's workflow.

## Reports and provenance

- [Qwen3.6 model record and active coverage](tasks/2026-10-24-qwen-coverage/2026-10-24-qwen36-v0.9.0.md)
- [Higher precision and offload research](../research/reviews/2026-10-24-precision-and-offload.md)
- [Flint standalone record](tasks/2026-10-23-flint/2026-10-23-recursive-flint-v0.8.0.md)
  and its [run C grades](../reports/2026-11-03-flint-runC-grades.json) (3 November)
- [Groot-19B-A3B Q4_K_M apps-open record](tasks/2026-11-03-groot/2026-11-03-groot-19b-a3b-apps-open-v1.0.md) (3 November; capacity-limited, no quality score)
- [LFM2.5 24B-A2B QAD Q4_0 record](tasks/2026-10-20-lfm25/2026-10-20-lfm25-24b-a2b-qad-q4-v0.10.0.md) (Claude campaign, audited 3 November)
- [Ternary Bonsai 2 27B record](tasks/2026-10-20-bonsai2/2026-10-20-ternary-bonsai2-27b-pq2-ptq1-v0.10.0.md) (Claude campaign, audited 3 November)
- [All-model inventory through 17 October](tasks/2026-10-17-complete-model-inventory/2026-10-17-all-models-gemini-and-availability-v0.4.1.md)
- [Matched Q4/Q6 and expanded candidates](tasks/2026-10-16-memory-and-candidate-expansion/2026-10-16-memory-context-and-expanded-model-tests-v0.4.0.md)
- [Strata](tasks/2026-10-18-strata/2026-10-18-strata-on-10gb-v0.6.0.md)
- [TurboQuant](tasks/2026-10-19-azllm/2026-10-19-azllm-and-turboquant-v0.7.0.md)

Private source records reviewed: the 20 October local-LLM campaign v1.0,
local-llm skill evaluation/runtime/hardware/leaderboard references, 21 October
IQ3_S attempt/stop receipts and Claude's current catalog/profile changes.
Private instructions and raw answers are intentionally not copied here.
# 2 December 2026 addendum

The[expanded campaign](tasks/2026-12-02-expanded-campaign/2026-12-02-expanded-campaign-v0.13.0.md)
continues the Nov10 checklist. Flint native72K now has isolated TS6/6,SQL6/6,
history8/8 and10completed coding passes across12attempts (11complete,CSV
incomplete). Router also remains output-limited. No full suite total or composite
is assigned. Separate diagnostics confirm unsettled async work, NaN TTL and sparse
tags defects. See the[export](../reports/2026-11-10-flint-native72-completion.json)
and[model report](tasks/2026-10-23-flint/2026-10-23-recursive-flint-v0.8.0.md).
No new editor pass or model promotion follows from offline grading.
