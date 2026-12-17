# Qwen3-0.6B Q8: fast CPU control, observed coding failures

**18 December · [22 recorded Continue conversations](../../../reports/2026-12-18-lantern-read-repetition.md).**
All three Q8 conversations finished within 22 seconds. No source returned through a file tool. Leaving the file alone without verifying the rule failed the joint test. No new model requests or grade changes.

**17 December · live instruction checks.** The Q8 model finished all
three Lantern replies in about 19–22 seconds. No read tool returned
a file. Leaving the code untouched without checking the policy does
not verify the repository state.
[Compare final answers and actual file reads](../../../reports/2026-12-17-lantern-live-comparison.md)

**17 December · protected Hindi filename.** 0 exact, 1 other completed, 0 ungraded. The Q4 run stopped after 2.05 s without the correct path. Keep it separate from the Q8 translation suite.
[Matched user message and per-attempt evidence](../../../reports/2026-12-17-exact-hindi-path-across-models.md)

**17 December · four-source frozen merge.** The 16K Q8 CPU control
verified all four supplied source bytes, then returned the unchanged
starter function body in a Python fence. It began in 3.98 seconds and
finished in 6.85 seconds. The exact inner block parsed and failed all
six isolated behavior groups. Live source traversal and saved edits
remain open. [Native and isolated comparison](../../../reports/2026-12-17-qwen3-q8-four-attachment.md)

**16 December · compare the six-file prompt with two CPU cache formats.**
Both the F16 and Q8 cache pairs reported 3/9 facts, with 0/8 free-form and
1/8 schema-constrained citations. The 2K arena used 224 versus 119 MiB.
The workload held the Q8_0 weights and 1,605-token inputs steady.
[Matched file grounding comparison](../../../reports/2026-12-16-qwen3-q8-six-supplied-f16-native.md)

**16 December. Compare F16 and Q8 CPU KV on the same Q8 weight file.**
Changing both cache formats increased the allocated 2K slot from 119 to
224 MiB. The five-request median rose from 2/10 to 6/10 on frozen
inventory behavior, while every carried-stock result stayed at 3/18.
The F16 seed-75 repeat matched its first reply byte for byte.
[Matched native evidence](../../../reports/2026-12-16-qwen3-q8-inventory-f16-kv-native.md)

**16 December. Match Q4 and Q8 on five inventory requests.** Q4's seed
73 reached 9/18 carried cases. All other responses in both precision
cohorts scored 3/18. Q8 still beat Q4 on the single frozen greedy reply
at 6/10 versus 2/10. Every reply was fenced. The captured seed-75
repeats were exact within each run.
[Matched precision and sample-level results](../../../reports/2026-12-16-qwen3-q4-inventory-matched-seeds-native.md)

**16 December. The single-read cue fixes the first tool turn but no code
changes follow.** Under the same 16K Q8 slot and one-tool catalog, a
single opening instruction reduced the model's two conflicting calls to
one legitimate `CLAUDE.md` read. Both phases read only that root, failed
the strict JSON reply format and saved zero code changes. The refreshed
documents never reached the model.
[Exact two-phase behavior and tool receipts](../../../reports/2026-12-16-qwen3-q8-sixteen-k-single-read-cue.md)

**16 December. Measure the same opening on the smaller CPU slot.** The
2K stock arm matched the 16K render and token vector at 393 tokens.
Five fragments arrived. The server then stopped at 2.404 GiB available
host RAM with a 0.779 GiB peak sampled model working set. Neither arm
produced a complete result and the read-only request remains open at 16K.
[Resource stop and timings](../../../reports/2026-12-16-qwen3-q8-sync-opening-2k-pair.json)

**16 December. Run the native sync-planner opener at 16K.** With thinking
off, Qwen3 produced two calls from the 393-token opening prompt. One read
`CLAUDE.md` and the other tried to write to it. The collector rejected both
before execution. The 16K CPU q8 K/V run peaked at 1.59 GiB resident.
Test a second arm that exposes only the read tool on the opening request.
This fixture still needs actual file deliveries, the changed-rule reread
and verified code saves.
[Exact model response and settings](../../../reports/2026-12-16-qwen3-q8-native-sync-16k-stock.json)

**16 December. Restrict Lantern citations to delivered paths.**
Both typed Q8 answers stayed byte identical with the source-and-arithmetic
cue held fixed. The enum excluded failed reads and retained all successful
files. The model still cited `AGENTS.md` for both cases, and kept 4/5
primary-rule delays and 0/5 fallback delays.
[Matched CPU trial](../../../reports/2026-12-16-qwen3-q8-lantern-grounded-enum.md)

**16 December. Complete a three-seed Python inventory test.** Five
native replies finished within 9.85 seconds. Greedy scored 6/10 and
the sampled replies scored 2/10 on the frozen checks. Carrying stock
through the held-out sequences exposed failures in all five replies.
Seed 75 reproduced its output byte for byte and every reply used a
fence despite the bare-source instruction. The expanded checklist
remains open.
[Settings, source contract and exact scores](../../../reports/2026-12-16-qwen3-q8-inventory-seeds-native.md)

**16 December. Test a source and calculation reminder.** The direct
Lantern case improved from 0/5 to 4/5 correct delays. The model still cited
the wrong file, gave no correct fallback delays and invented delays after
the absent-rule input. All three calls completed under the same 2K CPU
profile as the earlier comparison.
[Matched native evidence](../../../reports/2026-12-16-qwen3-q8-lantern-read-and-calculate-native.md)

**16 December. Complete the b11838 Lantern replay.** The two typed
replies met the schema and returned no correct delays. The recovered
reply cited the missing file, and the no-rule reply fenced its refusal.
All five visible replies matched b13016 byte for byte.
[Exact run and comparison](../../../reports/2026-12-16-qwen3-q8-lantern-nested-schema-native.md)

**16 December. Correct the JSON schema request and measure citations.**
In the 1,111-token test, required keys restored the missing archive
citation. Shape-only and path-constrained requests both scored 5/6.
All facts were correct, including the edited region. The disabled setting
still cited the wrong file. The 2K CPU slot reserved 119 MiB for q8_0 K/V.
[Two native Jobs and exact results](../../../reports/2026-12-16-qwen3-context-citation-attribution.md)

**16 December. Verify the citation failure across the context ladder.**
All nine source-backed replies supplied the right `archiveTag` value and
omitted its citation. The `enabled` citation changed from the correct
region policy at 4K to the end policy at 8K and the start policy at 12K.
The new format checks require citation keys and optionally constrain the
candidate paths. Each field receives the same choices.
[Exact audit and follow-up](../../../reports/2026-12-16-qwen3-context-citation-attribution.md)

**16 December. Complete the 12,249-token context rung.** The cold
request took 911.03 seconds. The exact repeat reused 12,248 tokens and
finished in 37.88 seconds. The changed-rule turn restored 6,028 tokens
and used the new rule. Each source answer had 7/7 facts and 4/6 citations.
The omission reply was exact. The 952 MiB CPU KV allocation stayed fixed.
[12K timings and grades](../../../reports/2026-12-16-qwen3-q8-occupied-12k-context.md)

**16 December. Complete the 8,201-token occupied-context cases.** The cold,
repeated and primed edit answers finished with 7/7 facts and 4/6 citations.
The repeat reused 8,200 tokens. The first edit reached its deadline with
1,125 fresh tokens left. The focused edit reused 4,004 tokens and returned
the changed rule in 272.45 seconds after priming. Both omission requests
returned exact `UNKNOWN`. The 952 MiB KV allocation stayed the same.
[8K context evidence](../../../reports/2026-12-16-qwen3-q8-occupied-8k-context.md)

**16 December. Complete the 4K occupied-context diagnostic.** A 16K CPU
slot retained all seven facts after a middle edit and withheld a value
when the source was absent. Five of six citations were exact in each
source-backed answer. The cold request took 111.73 seconds and the exact
repeat took 15.03. See the newer 8K result above.
[Four native results](../../../reports/2026-12-16-qwen3-q8-occupied-4k-context.md)

**16 December.** Both exact Q8 1,536-token retries exhausted the
output limit. Unrestricted reasoning emitted zero visible characters.
The 384-token cap first yielded visible text at 21.06 s and ended with
an open Python fence. The two Jobs closed cleanly with unchanged
Windows event inventories.
[Matched retry results](../../../reports/2026-12-16-qwen3-q8-1536-matched-reasoning-retries.md)

**15 December. Run the remaining 1,536-token unrestricted arm.**
The CPU server reached 1,166 generated tokens before the existing
physical RAM stop. The prior capped stream's 1,022 reasoning fragments
matched the start of the longer stream. It contained zero visible answer
characters and remains ungraded. [Native evidence](../../../reports/2026-12-15-qwen3-q8-unrestricted-1536-ram-stop.md)

**15 December. Try Q4 with the exact event task and explicit code-only wording.**
Q4 still used an opening fence and reached 1,024 tokens in repetitive
validation logic. The original Q8 result remains 1/12 on this one case.
[Matched Q4 wording comparison](../../../reports/2026-12-15-qwen3-q4-event-direct-source.md)

**15 December. Match Q4 and Q8 on actual event input.** Both used the same
341-token request, b13016 CPU runtime, q8_0 K/V cache and resident cap.
Q4 reached 1,024 tokens inside its unfinished function. Q8 naturally
stopped after 425 tokens and reproduced the earlier WASI-graded source
byte for byte. Its exact grade remains 1/12.
[Matched quant comparison](../../../reports/2026-12-15-qwen3-event-q4-q8-matched-b13016.md)

**15 December · run both reasoning budgets at the 1 GiB cap.** Both
requests hit 1,024 generated tokens. The 384 cap showed partial Python
after 29.88 s, and the unrestricted request returned reasoning only.
Peak resident memory was 0.781 GiB. A separate 1,536-token diagnostic
reached 1,114 generated tokens before the host RAM guard stopped it.
[Native reply and output-limit evidence](../../../reports/2026-12-15-qwen3-q8-resident1-native-pair.md)

**15 December · observe the 384-token reasoning run.** The request
reached generation. Windows available RAM fell to 2.406 GiB and stopped
the Job before a complete answer. Leave the coding grade open.
[Native run and memory evidence](../../../reports/2026-12-15-qwen3-q8-reasoning-384-ram-stop.md)

**15 December · queue a separate 1 GiB working-set comparison.** Six
historical RAM stretches qualify at the smaller profile's preflight
threshold. The two native reasoning requests remain queued behind the
existing reservations. [Exact replay and settings](../../../reports/2026-12-15-qwen3-q8-resident1-admission.md)

**15 December · advance the compact event queue to Q8.**
Q4 closed at 4.744 GiB available RAM against a 4.75 GiB launch minimum.
The Q8 event window now uses the proven b11838 CPU profile and retains
its 4.4375 GiB RAM and 13 GiB available commit checks. A standalone successor
waits for both earlier zero-load terminals, then uses the original 4.25 GiB
RAM and 2.25 GiB commit checks. The earlier matching
prompt remains frozen across quants. Native event grades are pending.
[Exact wait and active successor](../../../reports/2026-12-15-js-merge-reapplication.md)

**15 December · match the Q4 and Q8 event-reconciliation input.**
The exact 341-token event input matched across both weight files under the
b11838 CPU tokenizer. The Q4 case is queued using the previously measured
b13016 CPU profile. Grade the twelve frozen behavior groups after a complete
reply. Compare Q8 coding on the same generation runtime when it fits.
[Quantization and admission record](../../../reports/2026-12-15-qwen3-q4-event-ready.md)

**14 December · replay the seven targeted Indic cases.** JSON object mode
made all five previously fenced replies valid objects. Two were fully
correct and three still missed facts. A 192-token cap completed both
clipped cases. Both still failed JSON, and the code retained the wrong
`None` fallback. These are two separate matched controls.
[Format and cap report](../../../reports/2026-12-14-qwen3-q8-indic-format-and-length.md)

**14 December · run all eight frozen Indic requests on CPU.** Six finished
and two hit 64 tokens. Five completed deterministic answers used fences;
two of those contain the right values. The translation preserved the two
names and missed the actual instruction. Translation, coding and real-file
scores retain their separate rubrics.
[Exact Hindi and Hinglish results](../../../reports/2026-12-14-qwen3-q8-indic-during-bolt-vision.md)

**14 December · stage the frozen Hindi and Hinglish prompts.**
The 2K CPU profile measured 113–212 input tokens across all eight
questions and reproduced the 13-token greeting. The first weighted trial
deferred at the worker recheck before loading. The retry reached the final
launch check at 4.206 GiB against 4.25 GiB. Its 64-token cap and 12-second
deadline define a distinct short-output cohort.
[Exact prompt hashes and admission evidence](../../../reports/2026-12-14-qwen3-q8-indic-native-token-preflight.md)

**14 December · constrain the Lantern output.** Both Q8 and both Q4
replies passed the five-integer JSON schema. Q8 took 4.375–5.140 s
compared with 3.140–4.016 s for Q4. All four missed the active paths
and all 20 required delays. The Q8 recovery still cited the missing
primary file. This supports using constrained output for parsing,
with a separate source and policy check. [Matched native results](../../../reports/2026-12-14-compact-qwen3-lantern-schema.md)

**14 December · compare Q4 and Q8 on three native Lantern retry-rule cases.**
Both quants finished three requests and failed every exact grade. Q8
cited the explicitly missing file in recovery and took 3.875 to 5.484 s
per request. Q4 took 2.890 to 4.140 s. Both recognized when no current
rule existed and wrapped their abstention in fenced JSON. The Q8 Job
ran in the third admission window and closed cleanly.
[Native replies and grading](../../../reports/2026-12-14-compact-qwen3-lantern-retry-native.md)

**13 December · matched Q4 and Q8 final-answer test.** All four
answers carried the same six file bodies and resolved **3/9 facts**.
Only Q8 with a requested schema earned a grounded citation, **1/8**
for the cache-deletion rule. It still failed the exact inventory and
absent-source citation. Q8 ran both cases in a single 2K CPU Job with
119 MiB allocated KV. The Job closed and the compact queue resumed.
[Exact settings, timings and grades](../../../reports/2026-12-13-qwen3-q8-2k-matched-final-native.md)

**13 December · reproduce the Q8 TTL/LRU load failure.** Its fenced
answer declared `class TTLCache(capacity, ttl, clock)` with `capacity`
undefined at class definition. The exact original answer reached no
behavior checks. This confirms a load error independently from the
Q4 file and response-format tests below.
[Verified archive replay](../../../reports/2026-12-13-wasi-archived-ttl-screen-diagnostics.json)

**13 December · replay the compact Q4 final with a typed response.**
One `response_format` field changed. The original prompt, six source
bodies and 384-token allowance were identical. The new response passed
the submitted schema and still applied the same wrong values. It
finished in **31.91 s**, with **3/9 facts and 0/8 grounded citations**.
The file inventory and absent-source citation still failed.
[Native response and original comparison](../../../reports/2026-12-13-qwen3-0p6b-q4-typed-final-native.json)

**13 December · compare two closing instructions on compact Q4.**
Replacing only the final user message with a cue about policy order
and citations changed input from **1,605 to 1,609 tokens**. Both cold
replies preserved the same three correct facts and zero grounded
citations. Neither met the strict schema, and the modified cue used
**230 output tokens versus 200**. The matched original exactly
reproduced the earlier control, including its five wrong defaults.
[Native pair and per-field evidence](../../../reports/2026-12-13-qwen3-precedence-cue-native-pair.json)

**13 December ? identify the Q4 closing-cue substitutions.** With six
supplied file returns, the parseable Q4 answer used the runtime defaults
for endpoint, retries, enabled, timeout and cache directory. It scored
**3/9 facts and 0/8 grounded citations**. Keep this Q4 final-only replay
separate from the Q8 file-retrieval comparison below.
[Per-field archive outcomes](../../../reports/2026-12-13-six-file-archived-fact-and-citation-errors.md)

**13 December · matched Q4 replay returned to the live queue.** The
observer follows LFM3 and retains the original **2,698** and **1,460**
token control requests. The Q4 comparison uses the same CPU 4K profile
as the Q8 trial and changes only the artifact and alias. Admission needs
**6 GiB** available RAM and **8 GiB** available commit. This measures
whether the speed-versus-final-delivery pattern survives the quant
change. New Q4 replies remain pending.
[Verified handoff and gates](../../../reports/2026-12-13-priority-checks-after-lfm3-queue.json)

**13 December · verify the original file route.** The opening response
requested all five valid paths before receiving the root. It included
a separate unsuccessful router lookup. Five exact sources reached the
terminal response. The exact `.claude/CLAUDE.md` never reached the model
in this run. [Wire evidence](../../../reports/2026-12-13-file-probe-archived-route-order.json)

**13 December · Qwen3 Q8 deduplication saves prefill and loses final delivery.** Removing seven byte-identical successful read returns reduced the cold request from **2,698 to 1,460** tokens and prefill from **24.612 to 11.373 s**. Five distinct file bodies and the same incorrect Claude-router lookup stayed in both inputs. The original closed in **38.610 s** with parseable JSON, a failed schema, **3/9 facts**, and **0/8 citations**. The shortened request closed its stream in **15.640 s** with three requests for files already present and no visible final. No returned call executed. Both runs reused zero cached tokens and the owned Job closed with unchanged Windows stopping records. Test source compaction against final delivery and grounding as well as prefill. [Native pair and grade](../../../reports/2026-12-13-qwen3-q8-tool-history-dedup-native.json)

**13 December · Qwen3 Q4 native final-delivery controls finish.** At 2K CPU q8_0 and a 384-token output cap, `tool_choice: none` kept the original 1,573-token prompt and converted three repeated structured reads into three literal tool tags in **22.313 s**. Removing the catalog returned fenced JSON in **25.391 s**. Adding the final user cue returned parseable JSON in **29.297 s**. Both JSON bodies failed the strict schema, scored **3/9 facts and 0/8 citations**, and made five wrong default substitutions. All three received the same six files and executed zero new reads. The owned Job closed and restored the admission observer. [Native receipts](../../../reports/2026-12-13-six-file-final-delivery-native-qwen3-q4.json)

**13 December · separate final delivery from tool schema and instruction wording.** With `tool_choice: none`, Qwen3 Q4, Qwen4 Q4 and LFM3 Q6 render the exact `auto` prompt bytes and preserve all six tool bodies. Deleting the tool catalog saves **141, 151 and 56 tokens**, respectively, while changing the prefix. Adding a final user cue costs **32 tokens**. At a 384-token output cap, the cue arm fits Qwen3's 2K slot with **59 tokens** left and exceeds 2K on Qwen4 by **nine tokens**. Three Qwen3 native controls are registered after the LFM3 lease. Visible output, format and grounding still need measurement. [Exact template inputs and queue](../../../reports/2026-12-13-six-file-final-delivery-render-and-queue.json)

**12 December · corrected router replay repeats the same three reads.** With the exact Claude router supplied, Qwen3 Q4 received **1,573 input tokens** versus **1,460** in the archived-error arm. Both issued the same three calls for files they already had and produced zero visible final text, in **19.86 and 19.20 s** respectively. Both Jobs closed cleanly. The tool calls stayed unexecuted and no final-answer grade was assigned. [Matched terminal receipts](../../../reports/2026-12-12-qwen3-06b-q4-matched-native-router-reads.json)

**12 December · cold router-error replay returns three repeated reads.** The compact Qwen3 Q4 consumed **1,460 tokens** and stopped after **19.20 s** with three calls for files already in its supplied history. It returned no visible answer and the replay executed none of the calls. The first Job closed cleanly. The corrected **1,573-token** arm is separately queued at the same **384-token** answer limit and native profile. [Tool-only response and restored queue](../../../reports/2026-12-12-qwen3-06b-q4-router-replay-tool-only.json)

**12 December · compact Qwen3 Q4 finishes three guarded CPU cases.** The verified 2K q8_0 run reserved **119 MiB** cache and sampled a peak **0.569 GiB** resident. The six supplied files rendered as **990 input tokens**. The reply closed in **17.36 s** at **23.60 tok/s** decode. It failed raw JSON. The unchanged fenced body got **4/9 facts and 0/8 citations** and used defaults for five fields governed by current host or local rules. The two literal prompts finished in **0.297 s and 2.047 s**, with both exact checks failing. The Job closed with unchanged monitored events and the same parked observer resumed. The early matched router pair now uses the same launch profile when RAM admits it, with the lighter scan used only before taking the slot. [Native timing, receipt and grade](../../../reports/2026-12-12-qwen3-06b-q4-compact-native-three-cases.json)

**12 December · isolate the missed Claude router read.** Replacing only the failed Claude router call and result adds **113 tokens** on Qwen3 0.6B Q4/Q8 and **114** on Qwen4 Q4. All five other numbered responses, their IDs and the question stay byte-identical. The compact 2K Qwen3 pair with a **384-token** answer limit leaves **91** tokens of headroom. The same limit leaves **23** for Qwen4. The old 768-token allowance would require a larger slot in both. The cold Qwen3 pair waits for the existing compact runs with the same **4.75 GiB** RAM admission. Both arms contain supplied histories. Grounding and completion remain unmeasured. [Exact input and queue evidence](../../../reports/2026-12-12-six-file-claude-router-replay-controls.json)

**12 December · preserve the published previews and stage a compact Q4 control.** Recovered **178 MiB** on E: from **383** independently verified copies of already published files. The raw answers and weights stayed in place. The **396,705,472-byte Qwen3 0.6B Q4_K_M** now matches its publisher SHA-256. Its nine tokenizer entries, chat template and all tensor shapes match the installed same-revision Q8. E: retained **12.545 GiB** free after transfer. The queued CPU 2K q8 pilot reserves **768** output tokens after **990** measured input tokens and needs **4.75 GiB** available RAM. It tests bare greetings and the supplied six-file rubric. The native Q4 score and the matched Q4/Q8 comparison remain open. [Exact artifact and input evidence](../../../reports/2026-12-12-qwen3-06b-q4-stock-artifact-and-compact-preflight.json)


**12 December · calibrate a replay before retesting file quality.** The 4K native request had 2,698 input tokens. Removing only seven byte-identical successful tool returns reduces the replay to 1,460. The same five file bodies and the failed `claude/CLAUDE.md` lookup remain. The full six-file control costs 1,613 with numbered tool replies, 1,408 with raw tool replies and 1,003 with inline files. A native replay still needs the original CPU 4K f16 admission and separate grading for source delivery and correctness. [Measured formatting variants](../../../reports/2026-12-12-six-file-token-cost-and-repeat-control.json)


## 10 December actual six-file workflow

The b13016 CPU 4K f16 profile completed the frozen tool workflow in **51.45 s** at **1.12 GiB** peak working set. It made **13** read calls with **12** successful returns covering **five** distinct files. Seven successful calls repeated paths. It requested `claude/CLAUDE.md` without the leading dot and never retrieved the actual `.claude/CLAUDE.md`. The last request prefills those five exact source bodies across a 2,698-token prompt. Its final parses as JSON, misses the strict schema, and scores **3/9 facts** and **0/8 grounded citations**. [Exact tool and grade receipt](../../../reports/2026-12-10-qwen3-06b-q8-cpu4k-six-file-grounding.json)

Use this model for quick integration controls. The result demonstrates the cost of repeated reads and a missing leading dot even when memory and response time are comfortable. The next paired file check supplies the exact six original bodies and holds the question and rubric fixed. That will measure how much of the failure comes from source selection and how much remains in the answer itself.

## 7 December physical CPU KV measurement

The verified 4K q8_0 runtime allocates **249,561,088 bytes** for CPU KV. Windows reports all **60,929** overlapping 4 KiB pages resident before any prompt. The range includes one boundary page beyond the arena's byte count. The process working set starts at **0.893 GiB** and reaches **0.900 GiB** in these snapshots. Windows sees **63.91 GiB** of total physical RAM, with **14.14 GiB** available at readiness and **13.92 GiB** available after the 3K prompt. These host and process counters include memory outside the cache. [Original trace and page measurements](../../../reports/2026-12-07-qwen3-06b-kv-residency-4096-q8-0-trace-extended.json)

| Scope | Actual input | Reused input | Resident cache-overlapping pages |
|---|---:|---:|---:|
| Ready, before any input | 0 | 0 | 60,929 |
| Cold 1K | 1,024 | 0 | 60,929 |
| Exact repeat | 1,024 | 1,023 | 60,929 |
| Middle edit | 1,025 | 513 | 60,929 |
| Cold 3K | 3,072 | 0 | 60,929 |
| Omitted previous prompt | 10 | 0 | 60,929 |

On this build and profile, the allocated and resident cache stays fixed as valid token occupancy changes. Resending an exact prefix recovers it for the repeat. Omitting earlier input gives zero reuse even with the same physical pages resident. The original uninstrumented control times out immediately after the native 3K prefill. The longer control uses an 80-second 3K allowance and completes all five requests. Its five request bodies and server arguments match the traced run, with a separate executable path for the original runtime. The two runs record identical occupied and reused token counts. The uninstrumented server reports no page-level counters. Larger allocations and f16 are separate comparisons. [Original shorter control](../../../reports/2026-12-07-qwen3-06b-kv-residency-4096-q8-0-control.json) · [Matched uninstrumented control](../../../reports/2026-12-07-qwen3-06b-kv-residency-4096-q8-0-control-extended.json) · [Windows working set API](https://learn.microsoft.com/en-us/windows/win32/api/psapi/nf-psapi-queryworkingsetex)

## 8 December 4K f16 physical cache trace

A separate CPU-only scope after the second Windows watchdog qualified the same runtime and retained all 15 stopping records. The f16 trace allocates **448 MiB**, compared with **238 MiB** for the initial q8_0 trace at the same 4K capacity. Windows measures all **114,689** overlapping pages resident before input and after every case through the 3K prompt. Cold, repeat, edit, long and omission retain input occupancies of **1,024 / 1,024 / 1,025 / 3,072 / 10**, with **0 / 1,023 / 513 / 0 / 0** reused tokens. The tagged f16 cache allocation is unchanged as those counts vary. The original runtime completes the same five byte-identical requests and returns identical occupied and reused counts. Its native arguments differ only by executable. [4K f16 trace](../../../reports/2026-12-08-qwen3-06b-kv-residency-4096-f16-trace.json) · [Original-runtime control](../../../reports/2026-12-08-qwen3-06b-kv-residency-4096-f16-control.json) · [Fresh bounded CPU qualification](../../../reports/2026-12-08-param1-q4-post-second-watchdog-cpu-short.json)

## Matched 4K and 8K cache matrix

All four traced combinations have matching original-runtime peers. Each pair completes the same five byte-identical requests with identical occupied and reused token counts. The page counter samples readiness and each request's completion. [Four paired runs and exact report hashes](../../../reports/2026-12-08-qwen3-06b-cpu-kv-residency-matrix.json)

| Configured capacity | Cache type | Allocated CPU KV | Overlapping pages resident from readiness | Peak sampled process working set |
|---|---|---:|---:|---:|
| 4K | f16 | 448 MiB | 114,689 | 1.105 GiB |
| 4K | q8_0 | 238 MiB | 60,929 | 0.900 GiB |
| 8K | f16 | 896 MiB | 229,377 | 1.542 GiB |
| 8K | q8_0 | 476 MiB | 121,857 | 1.132 GiB |

Doubling the configured capacity doubles the allocated arena. q8_0 reduces that allocation by **46.875%** at both capacities. Every overlapping page is already resident at readiness and stays resident through the measured occupancies up to 3,072 tokens. Sending fewer tokens or omitting history changes token use without releasing those pages. The allocated bytes describe the KV arena. The working set includes other process memory and has a separate accounting scope. The results cover this CPU runtime, one compact dense checkpoint and two configured capacities.

## 4 December 16K continuation

The separately admitted CPU-only16K condition
now has a [sealed four-way1K qualifier](../../../reports/2026-12-04-qwen3-06b-q8-cpu-subset16k-context1k.json),
SHA`f15296212c9c6404371c0d490e725fc3474e89b3cdd067a400908b02c707c890`.
It stops normally at07:27:58.490494UTC with no new monitored event. Its16K slot
is allocated capacity; actual long input is1022tokens, not16K retention.

|CPU16K observed control|Result and limitation|
|---|---|
|Cold/repeat/middle edit|Controller18.063/8.062/18.062s; cached0/1021/415tokens; newly evaluated1022/1/607|
|Omitted history|57input/2output,1.047s controller; literal UNKNOWN; no persistent hidden chat-memory claim|
|Literal context quality|All three supplied-source finals have outer JSON fences; strict JSON/schema fail. Separate unchanged inner-body diagnostics recover7/7facts each, literal paths3/6,3/6,5/6; no repaired strict score|
|CPU allocations|Mapped weights604.15MiB, q8K+V952MiB, compute1.45MiB; capacity differs from physical KV occupancy|
|Whole-run memory|87samples; WS peak1.594681GiB/private1.043987GiB, minimum available RAM9.618664GiB/commit2.676357GiB; physical KV growth remains unknown|
|Own runtime proof|Seven owned Haswell CPU module snapshots, no accelerator observed; bounded observations, not continuous proof|
|Independent admission|RAM5.25/commit3.5/WS2.75/reserve2.5/freeGPU1024; every live stop retained. Earlier3.428GiB commit refusal remains evidence|

Separate frozen-question coding diagnostics complete in separately admitted
lifetimes: TTL164in/299out in16.547s; JS130in/164out in11.047s. Root whole-reads
both delivered fence0 sources before unchanged isolated WSL grading. TTL fails
the sole compile/load check with `NameError: capacity`; the remaining34-check
contract is not reached. This is a definition-time name error, not an observed
parser syntax error. JS fails0/8checks with call-stack overflow from recursion
on unchanged operands. No source repair, host execution, pair/full12score or
quality transfer is performed. The [separate coding report](../../../reports/2026-12-04-qwen3-06b-q8-cpu-subset16k-coding-pair.json)
is sealed as `5ae57d0d0a8c171fc88cd5f14d54a4a9df91174e2188d41ec737281abfc5819f`.
The two whole native lifetimes have 42 and 39 memory samples respectively;
sampled private peaks are 1.043587 and 1.043217 GiB, with working-set peaks
1.594223 and 1.593815 GiB. These are process counters, not isolated KV usage.
Each run has its own four CPU module observations and normal stop. The earlier
1K context run and its seven observations remain a separate condition.

|Updated nine-area checklist|Disposition|
|---|---|
|1Identity/provenance|Own artifact/header/CPU runtime/OFF calibration observed; prior provenance limits retained|
|2Short requests|2K and16K bare greetings complete; actual native/module/stop evidence retained|
|3Instructions/actual files|Inline1K facts diagnostic only; actual file tools not-tried|
|4Executable coding|TTL definition/load failure and JS0/8 observed; other ten tasks not-tried|
|5Context/memory|16K capacity/four1K reuse/edit/omission observed. Separate 4K q8 physical snapshots at 0, 1K and 3K input are measured above. Longer retrieval and other measured physical capacities remain open.|
|6Precision/useful tuning|Q8 CPU-only/OFF;2K and16K are distinct profiles; trained nativeON/GPU alternatives not qualified|
|7Advertised strengths|Tools/Hindi/identifiers not-tried; text checkpoint lacks vision/native image generation|
|8Normal liveVSCode|Official normal frontend qualified/closed; native commit admission refused; model greeting/files/edit/freshness not-run|
|9Decision/reproducibility|Retain weights for pending integration; no recommendation or expanded completion|

**Current assessment:** useful for low-memory integration diagnostics, unsuitable
as the intelligence-first coding upgrade based on these two observed failures.
These results do not increase distinct-model coverage beyond its earlier M52
response observation. Older dated sections below remain historical evidence.

## 4December normal frontend trial: commit capacity refusal

The separately owned official VS Code1.149.0 window with normal Continue2.0.0
qualified for67.047s, then closed normally at08:34:05.644496UTC. It did not start
the native model or send a model prompt. The actual inspection captured the
workbench only; it does not establish that Continue selected or used this model.
The [frontend capacity report](../../../reports/2026-12-04-qwen3-06b-q8-cpu-subset16k-frontend-capacity.json)
keeps this disposition separate from the earlier native1K/coding runs.

|Frontend-only observation|Result and limit|
|---|---|
|Settled system memory|Available RAM9.515629GiB, available commit1.584221GiB, freeGPU6363MiB|
|Unchanged native load gates|RAM5.25GiB/commit3.5GiB/freeGPU1024MiB; commit fails before native launch|
|Owned13-process tree|Private-byte sum1,504,935,936B, working-set sum1,818,992,640B; sums are not unique physical residency|
|Concurrent system change|Available commit decreases0.965778GiB from the sampled prefrontend counter; owner desktop activity confounds attribution|
|Source/controls|Exact247-source review, four operative substitutions plus one exact nonoperative dense-test pin; nine UI/five pin infrastructure controls pass|
|Infrastructure recovery|Initial isolated import-path bootstrap failure and empty claim/run retained; explicit checkout+packet paths succeed without changing sealed sources|
|Actual model UI|I01/I02/I03P/edit/I04 remain unrun; quality/answer latency/physical KV growth remain null; false IDE admission retained|

Free physical RAM alone does not describe the available Windows commit budget.
Here the native commit floor was the blocking condition despite adequate RAM and
free VRAM. The measured frontend tree belongs in end-to-end resource planning;
its private-byte sum and the simultaneous system delta cannot be used as a
precise causal charge or added twice after the frontend already runs. No gate
was lowered and no owner apps were closed. The existing coding failures remain
unchanged; this capacity refusal adds no model-quality failure or trained-model
credit. Expanded checklist completion remains false, with actual file tools,
normal code edits and changed-file/history checks still pending.

## Earlier CPU2K greeting checkpoint


**4December continuation:** the unchanged CPU-only2K profile now completes
two greetings and stops normally at06:49:25.927346UTC. This is an extra trained
checkpoint outside the original51-target roster; it must not erase an untried
roster target. Its [stopped report](../../../reports/2026-12-04-qwen3-06b-q8-cpu-subset-hi.json)
is sealed as`1511cfa81aadf87222b7afcb959528802cdbe531a2e451e457c263e86f063ec7`;
root now records response-observed identity25,with all24prior records and the
whole51-target roster preserved. No instruction/file/coding/editor score exists.

The new source renewal preserves the original2.25GiB commit/4.25GiB RAM/
WS1.75GiB/reserve2.5GiB/freeGPU1024MiB admission and every stop floor.
It pins36review files/24engine sources, exact own310-tensor header, original
CPU manifest and unchanged two event histories. Fifteen focused controls
pass0.155s; fresh final authorization has11.184895GiB availableRAM,
3.661739GiB availablecommit and6241MiB freeGPU. Apps stay open.

|Measured CPU-only2K control|Observation|
|---|---|
|Load|7.063s|
|Cold hi /repeat|0.594s /0.438s stream;first text0.141s /0.078s|
|Actual native input/output|13input/10output tokens each;both final answers complete|
|Cold/repeat reuse|0cached /12cached;repeat evaluates1new prompt token|
|Native decode|20.468 /25.508tok/s;not a randomized causal performance comparison|
|Actual backend|Three owned PID/parent/FILETIME/module observations show CPU-only,ggml-cpu-haswell.dll;no accelerator modules observed at those points|
|Native buffer capacities|CPU mapped604.15MiB,CPUq8KV119MiB,CPUcompute1.03MiB;no CUDA buffer logged|
|22sample process peaks|WS0.778091GiB/private0.225887GiB;not model-only physical occupancy|
|Whole-run minima|AvailableRAM10.066330GiB/commit3.134365GiB/freeGPU6193MiB;max48.16C|
|Lifecycle|Owned native35212/launcher127420,requestedstop/exit0,no new monitored event;not a hardware-stability certification|

The actual embedded OFF template and13-token rendering are calibrated against
generation usage. CPU-only observations are bounded snapshots, not proof of
all possible future DLL loads. Dense q8KV is119MiB at2K and a source forecast
of952MiB at16K: this dense0.6B model has more KV capacity per token than the
hybrid0.8B. Weight size alone cannot select the long-context winner. A repeat
with12cached tokens does not establish persistent chat memory or12K retention.

|Current nine-item checklist|Disposition|
|---|---|
|1Identity/provenance|Own artifact/runtime/310-tensor header/OFF render/token calibration done;conversion-input provenance remains limited|
|2Short requests|Cold/repeat greetings complete with actual CPU module proof and normal stop|
|3Instructions/actual files|not-tried;no source-grounded result|
|4Executable coding|not-tried;2K/two64-token greeting budget does not qualify2048-output frozen coding|
|5Context/memory|2K capacity and greeting reuse observed;larger retrieval/edit/omission/physical KV growth not-tried|
|6Precision/useful tuning|Q8/CPU-only/OFF observed;older CUDA and hard384 capacity refusals remain;16K is a separate calibrated proposal,not tried|
|7Advertised strengths|Tools/think switch/Hindi and literal identifiers not-tried;vision/native image generation unsupported for this text checkpoint|
|8Normal liveVSCode|not-tried;no API substitute for files,edits,freshness|
|9Decision/reproducibility|Partial measured report;do not promote or retire;retain exact weights and unfinished controls|

**Assessment:** useful as a small capacity/runtime control, with fast observed
greetings and a modest CPU footprint. No appropriate coding workload or coding
bug can yet be established. It is not the recommendation for intelligence and
many instruction files. Expanded checklist and all composite scores remain
incomplete/null. A separately budgeted16K/2048-output CPU condition must retain
the old2K profile and obtain its own source,admission and native qualification.

## Historical3December capacity attempts (unchanged evidence)

3December2026. This is a separately trained original Qwen3 checkpoint, not a
quantization of Qwen3.5-4B. At that historical point it had no observed response.

The model tests the smallest practical source-qualified dense path while the
owner keeps applications open. It is a runtime/capacity control, not the proposed
intelligence winner. Q8 avoids adding a very-low-bit weight confound to that
first question. No local answer, coding bug or model-quality claim is available.

| Item | Verified artifact or proposed condition |
|---|---|
| Publisher |[Qwen/Qwen3-0.6B](https://huggingface.co/Qwen/Qwen3-0.6B/tree/c1899de289a04d12100db370d81485cdf75e47ca), Apache2 |
| Quantizer |[unsloth pinned revision](https://huggingface.co/unsloth/Qwen3-0.6B-GGUF/tree/50968a4468ef4233ed78cd7c3de230dd1d61a56b) |
| Artifact |Qwen3-0.6B-Q8_0.gguf;639,447,744B; SHA256`e150ed544dfe6016930c026a93913a5e3184181ebfe6ab2223ae01dd0491784c` |
| Local verification |Physical E, full expected file hash verified09:24:52UTC; actual310-tensor tied header, Q8weights/F32norms reviewed |
| Graph |28dense attention layers,hidden1024/FFN3072,16query/8KVheads,head128; source context metadata40960 |
| Initial profile |[CPU2K q8KV OFF/no-repack](../../../profiles/qwen3-0.6b-q8-cpu0-cpukv2k-off-no-repack.json), SHA78f98c5a... |
| Proposed execution |CPU0,mmap/no-prefetch/no-repack,t4/b16/u16,CPUq8K/V,one2Kslot,thinkingfalse/off; WS1.75GiB/reserve2.5GiB |
| Runtime |Existing isolatedb11838-noprefetch-v1, source4231b23dc2c46661d01157aac5245bdcf03ce4b1; no new build |
| Required admission |AvailableRAM4.25GiB/commit2.875GiB/freeVRAM1024MiB; unchanged live stops2.5GiB/1GiB/400MiB/84C |
| Actual admission |09:38:32UTC rejects before load: RAM9.739819GiB,commit2.134514GiB,freeVRAM5507MiB |

The [sealed admission record](../../../reports/2026-12-03-qwen3-dense-admissions.json)
keeps artifact verification separate from this failed fresh admission. No native
model allocation or OOM occurs. Ollama has no loaded models; no other inference
engine is observed at the check. Memory forecasts remain unqualified. The earlier
reserve2.25GiB proposal is corrected before adoption because it violated the
existing RAM-stop invariant; neither known gates nor live stops are lowered.

Template/publisher-supported advantages are small weights, tools/think switch and a
same-family comparison with1.7B. Limitations are unmeasured coding/file accuracy,
unqualified cache/kernel behavior, and the same KV geometry as1.7B despite much
smaller weights.2Kq8 KV is estimated119MiB, not an observed allocation. The exact
embedded template differs from the current publisher's template; its bytes are
bound independently. Tokenizer metadata does not qualify128K or vision.

| Checklist | Status |
|---|---|
| Artifact/header/source contract |Done;12offline three-model contract tests pass, not native quality tests |
| Native load/greetings |Capacity-rejected; no answer/tok/s |
| Instructions and actual files |Not tried |
| Coding/syntax/behavior |Not tried; no score |
| Context growth/reuse/edit/omission |Not tried |
| Thinking/precision/GPU tuning |Not tried |
| Hindi, advertised strengths, supported modalities |Not tried; no vision/projector qualified; no native image generation claim |
| Live VS Code normal coding |Not tried; separate source/edit/freshness workflow required |
| Report/retirement |Initial disposition recorded; expanded checklist false, weights retained |

Continue the [finite family plan](../../model-research/2026-12-03/qwen3-next-controls.md)
when the exact fresh gate admits.2K greetings do not qualify2048-output frozen
coding or long-context work; those need later separately admitted profiles.

## Separate same-source CPU-only runtime control

The installed CPU-only subset retains the exact4231b23 source and10331e86
llama.dll but excludes CUDA and other accelerator backend libraries and uses a minimal native child
environment. Root's actual static check09:56:29UTC passes all25binary hashes,
normal/delay PE closure and the exactc8287c5a... manifest. This does not qualify
native execution. The private parent requires actual owned PID/parent/FILETIME,
listener and loaded-module proofs at readiness and after each greeting.

The [separate CPU2K profile](../../../profiles/qwen3-0.6b-q8-cpu-subset-cpukv2k-off-no-repack.json)
adds device none and a new2.25GiB commit forecast derived from a prior CPU-only
no-repack measurement plus cache, uncertainty, stop and desktop margins. The
original CUDA2.875GiB gate remains unchanged. Nine focused mocked controls pass
0.123s and354public tests pass31.001s after adoption.

Actual admission10:01:17UTC rejects before weights/native at9.265903GiB RAM,
**1.961208GiB commit**,5467MiB freeVRAM and48.5C. No engine or loaded Ollama
model is observed. See the [sealed preflight report](../../../reports/2026-12-03-qwen3-cpu-subset-preflight.json).
All native timings, model scores and added tested identities remain null/zero;
this is a separately recorded resource rejection, not an OOM or a memory-saving
measurement. The separate hard-commit-bounded diagnostic's admission is also
rejected as recorded below; native execution and live VS Code remain pending.

## Hard384 diagnostic: source reviewed, admission rejected

A separate private-only Windows Job controller requires384MiB process and
whole-job commit ceilings before resuming its owned native child. Its proposed
1.875GiB load gate is0.375GiB cap plus the unchanged1GiB running stop and0.5GiB
desktop allowance. This policy is deliberately absent from public profiles:
the ordinary launcher does not enforce that Job cap. Earlier2.25/2.875GiB
conditions remain unchanged. Resident/mapped pages and the frontend are not
bounded by this private-commit ceiling.

Root's13tests pass0.128s, then source review finds stale final module proof
could be accepted after a transient read failure. Immutable v2 fixes that before
execution;15tests pass0.107s. Original-handle identity, current CPU module proof,
token calibration, exact limits/peaks and owned cleanup are required. The finite
cohort is one64-token hi,120s request inside480s native allowance; successful
cleanup would use an intentional owned Job stop, not normal llama exit0.

Actual admission10:16:41UTC rejects at8.851727GiB availableRAM,
**1.736881GiB availablecommit**,5476MiB freeVRAM and48.41C. Neither version starts
a native child or re-verifies the full weights in this failed admission.
The [sealed hard384 preflight](../../../reports/2026-12-03-qwen3-hard384-preflight.json)
retains all native timings, allocation, quality and editor results as null.
Only a fresh changed-capacity admission can execute this prepared condition.

## December 17 live Continue retrieval control

The qualified Q8_0 CPU profile with one 16K slot and Q8_0 K/V served all
three frozen Lantern workspaces from separate ordinary Continue Agent
windows. Each request carried the exact `AGENTS.md` attachment and two tool
definitions. All three finished in 19.05–21.63 seconds. The model repeated
the prompt, read zero linked files, issued zero mutations and failed the
omission response. The recovered arm saved no change. All three owned
backend Jobs closed with matching event snapshots. No candidate code received
an isolated grade for these editor requests. The separate supplied-source
merge answer passed 0/6 isolated behavior groups. Keep these results as the
compact control and leave the other runtime, precision and context arms in the
model checklist. [Three-workspace comparison](../../../reports/2026-12-17-qwen3-lantern-live-continue.md) ·
[Supplied-source merge](../../../reports/2026-12-17-qwen3-q8-four-attachment.md)
