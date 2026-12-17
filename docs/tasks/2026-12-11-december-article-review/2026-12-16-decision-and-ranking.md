# December 16 article decisions and local model ranking

## Latest coverage and decision

The checked matrix has **58 distinct trained checkpoints with a native
response**, **2,796 attempts** and **2,232 configurations**. The expanded
checklist remains open for every checkpoint. Qwen4-35B-A3B Q4 high/512
still leads the instruction-heavy editor category. LFM3 QAD is a compact
fallback with one verified 5/5 Apply save. Its 8K Agent retained the
original user request through 12 calls and cited the right rule, while
the final accepted Python kept an obsolete cap and scored 4/5.
[Latest execution and ranking](2026-12-17-recheck-and-execution.md) ·
[Separate Apply control](../../../reports/2026-12-17-lfm3-qad-lantern-apply-role-control.md) ·
[8K saved-code recheck](../../../reports/2026-12-17-lfm3-qad-lantern-apply-role-8k.md)

Stock Q2_0 and PTQ1_0 returned the same independently tested 6/6 raw
Python. Stock Q2_0 started earlier. The tested PTQ1_0 configuration with
one draft proposal completed sooner. The 8K test then demonstrated
153 of 157 tokens reused with two checkpoints. All three Bonsai packs
qualified on Prism with identical settings. PQ2_0 led the simple greeting
and reached the main coding deadline before a terminal reply. Qwen4's changed-policy editor
test keeps the first qualifying slot.
[Closed four-file packing comparison](../../../reports/2026-12-17-bonsai-stockq2-four-source.md) ·
[Exact prefix reuse](../../../reports/2026-12-17-bonsai-stockq2-context-reuse.md) ·
[Matched Prism packing results](../../../reports/2026-12-17-bonsai-prism-three-packing.md) ·
[Frozen PQ2 coding attempt](../../../reports/2026-12-17-bonsai-pq2-four-source.md) ·
[Stock Q2_0 and PQ2_0 plan](2026-12-17-bonsai-packing-rotation.md)

## Settings for this workstation

The measured editor baseline is **Qwen4-35B-A3B Q4_K_M, high effort,
512 reasoning tokens**, with a single 8K CPU slot for the live changed-rule
check. Favor verified accepted changes and grounded citations when deciding
whether Q5, Q6 or another model improves that workflow. Compare `xhigh`
under the same output allowance. Greeting scores only confirm the template
switch. The latest compact trials show cases where more thinking increased
wait time while the coding grade stayed the same.
[Qwen4 editor and effort results](../2026-12-05-qwen4-35b-plan/qwen4-35b-q4.md) ·
[Bonsai matched effort results](../../../reports/2026-12-17-bonsai-four-file-xhigh-cap32.md)

For a compact CPU deployment, keep cached prompt time and native
completion time separate. The stock Bonsai CPU command uses
`--no-kv-offload` and measured F16 KV in RAM. At 8K, two context
checkpoints reused 153 of 157 prompt tokens. The exact follow-up took
21.13 instead of 67.20 seconds, with about 299 MiB more process-private
memory. Keep both settings available while measuring longer edited prompts
and the real Continue or Copilot workflow. Use the separate thinking-off
Apply role for the proven QAD save behavior.
[Stock Bonsai memory and prefix reuse](../../../reports/2026-12-17-bonsai-stockq2-context-reuse.md) ·
[QAD saved-file Apply control](../../../reports/2026-12-17-lfm3-qad-lantern-apply-role-control.md)

## December 17 coverage checkpoint

All eleven article summaries and decisions are linked in the
[article index](../../../articles.md#december-article-by-article-review).
The canonical matrix now has **2,759 attempts across 2,195 configurations**
for **58 response-observed trained checkpoints**. All expanded checklists
remain open. Bonsai's four matched residency and draft cells independently
passed 34/34. Bolt's screenshot replay finished with 11/12 fields and a
failed omission. Qwen3.5 Q6/Q8 still lead the typed screenshot pair with
12/12 fields and exact omission. [Bonsai four-arm result](../../../reports/2026-12-17-bonsai-ws35-one-proposal.md) ·
[Bolt screenshot replay](../../../reports/2026-12-17-bolt-e4b-screenshot-retry.md) ·
[Live matrix](../../experiment-matrix.md)

The recheck updates the source for the Flash-Next 731-item experiment,
and sets the matched Tandem, Strata and precision order. Compact32's
32-token retry completed in 311.70 s and passed 6/6. This improves its
evidence on supplied-source coding. Qwen4 still leads the editor workflow.
[Eleven article reviews](../../../research/reviews/2026-12-17-december-article-recheck.md) ·
[Current cursor](2026-12-17-recheck-and-execution.md)

Qwen4's fresh 8K editor window peaked at **11.636 GiB available commit**
against a **12 GiB** entry floor and sent zero requests. Preserve the
changed-rule editor check and the separate 16K two-save workflow. The
stock LFM3 Q6 four-attachment implementation entered at **7.970 GiB**
available RAM and reached its 1,024-token cap in **84.80 s**. The
unchanged **1.50 GiB resident**, **4K CPU f16 K/V** profile reproduced the
3,542-character prefix of the interrupted reference. Doubling only the
reply limit took 168.03 s and yielded 8,932 characters without a usable
source file. Bonsai PTQ1_0 gets the identical source and 2,048-token cap
with its one-proposal CPU profile. [Paired output comparison](../../../reports/2026-12-17-lfm3-q6-implementation-output2048.md)

The Bonsai CPU comparison returned valid raw Python and passed all six
isolated merge checks in **789.98 s**. Its exact render used **501 input
tokens**, thinking off, a **2,048-token** reply cap and the **1,200 s**
deadline. It first replied after **368.91 s** and accepted 104/109 draft
tokens. The closed Job retained all tracked event records. The two earlier
setup-only checks sent zero requests. A fresh Qwen4 editor profile keeps
priority, followed by Compact32 Inkling on the same four-file task.
[Bonsai result](../../../reports/2026-12-17-bonsai-four-attachment-implementation.md)

Compact32 Inkling then returned raw Python with **6/6** verified checks in
**315.09 s** from the same four source messages, using a 3K CPU slot,
128 reasoning tokens and 1.50 GiB resident. It finished this task **2.51
times faster** than Bonsai with a different runtime profile. The next
one-factor arm used 32 reasoning tokens and began writing 41.08 seconds
earlier. The 3 GiB available-RAM guard stopped the run before a complete
response. The 128-token arm's grade remains the measured coding result.
[Completed Inkling result](../../../reports/2026-12-17-inkling32-four-attachment-implementation.md) ·
[Shorter reasoning arm](../../../reports/2026-12-17-inkling32-four-attachment-cap32.md)

One measured trim of the idle Ollama app left its server and desktop
process open. A later admission sample reached **8.05 GiB RAM** and
**11.35 GiB commit**. Qwen4 remained below its 12 GiB commit entry floor.
Bolt E4B completed the four-file coding task at the existing 4K CPU
profile, with **539 input tokens**, thinking off and the same 2,048-token
reply allowance and 1,200 s deadline. Its exact raw Python passed 6/6 in
379.70 seconds. The first visible token took 10.73 seconds. A separate
audit recovered the valid terminal reply after the owner closed the idle
benchmark server because its launcher omitted the worker stop signal.
[Safe memory observation](../../../reports/2026-12-17-idle-ollama-working-set-trim.json) ·
[Bolt coding result](../../../reports/2026-12-17-bolt-e4b-four-attachment-implementation.md)

The Tandem maintainer documents that automatic CPU/GPU expert placement
can change greedy output across repeats as cache timing and arithmetic
change. Add one fixed CPU-share arm and repeats per arm before treating a
single changed code answer as a quality difference. The maintainer's
published comparison uses an MTP head. Start with drafting disabled and
measure the drafter separately on identical inputs. [Tandem maintainer notes](https://github.com/ewhacc/tandem.cpp#limitations)

## December 17 experiment order

Strata's seven-minute build admission collected 105 samples. Available
physical RAM ranged from 7.356 to 7.885 GiB and available commit ranged
from 11.176 to 11.678 GiB. The 12 GiB commit floor held. Disk free space
remained 15.517 GiB. The compiler stayed idle and the dependent GPU
probe closed with zero requests. The 8K Qwen4 editor observer verified
that handoff and later closed with zero requests after 35 readings
peaked at 11.747 GiB available commit. The Bonsai 3.5 GiB replay
qualified and completed the same 788-token answer **6m 15s** sooner
than the 2.75 GiB plain run. Both independently passed all 34 behavior
checks. The Strata telemetry remains staged for the next eligible
build window.
[Handoff and live measurements](../../../reports/2026-12-17-bonsai-residency-launch-and-editor-handoff.md)

| Step | Evidence required | What the result decides |
|---|---|---|
| 1. Strata expert allocation | Build the staged Windows SM86 telemetry source once the registered commit floor clears. On a clean build, run the exact four-token request and save the expert allocation counters. | Identify the failing allocation before changing placement. Keep the SSD expert path and same-GGUF coding comparison pending until a full smoke passes. |
| 2. Qwen4 live Continue reread | Verify that the editor reads the changed rule, preserve the actual tool return and check the resulting behavior. The 8K retry and the full 16K two-save workflow each have their own fixture and allowance. | Establish whether the leading profile can refresh file content during a working session. The authored two-save history needs 11,797 tokens including reply reserve, which makes 16K the next full-workflow size to validate. [Exact budget and registrations](../../../reports/2026-12-17-qwen4-reread-and-two-save-budget.md) |
| 3. Bonsai CPU residency | Replay the exact 164-token input with the 3.5 GiB working-set ceiling and compare first answer, fixed token boundaries, fault counters, and the original output. Keep the 2.75 GiB plain and MTP outputs as controls. | Measure whether additional physical residency helps the same workload before giving the bigger ceiling to other Bonsai tasks. [Registered comparison](../../../reports/2026-12-17-bonsai-plain-residency-and-page-faults.md) |
| 4. Matched runtime and model comparisons | On the same Qwen4 weights, compare stock expert cache off/on, then Tandem on Windows at the matched cache budget. Run Flash-Next and its loop variant on the same file and coding workload at supported efforts. | Compare time to a correct saved edit, including cold turns and a middle edit. Match prompt, reply limit and deadline. Count an engine or model as scored only after generation and grading. [Article decisions](../../../articles.md#december-article-by-article-review) |

The two highest-value settings for the editor are the context actually
occupied across turns and the budget available for final output after
reasoning. Start with Qwen4's measured high/512 profile for the six-file
question. Test high versus xhigh on the saved-edit fixture before
choosing a daily default. Keep the larger history tests at matched
content size and measure cold, repeated and changed-source replies.
Qwen's publisher lists `off`, `low`, `high` and `xhigh` for Qwen4.
Verify which setting the installed template rendered for each editor
request. A longer reasoning budget can reduce room for the final.
[The publisher's thinking controls](https://huggingface.co/Qwen/Qwen4-35B-A3B#thinking-control)

On the small 32K control the engine reserved 108 MiB for the CPU
attention cache while reusable content changed with the prefix. The
30,724-token cold and repeated requests took 991.50 and 15.09 seconds.
The middle edit reused 15,248 tokens. That is a measurement of the
small model and its cache policy. The larger Qwen4 and Flash-Next
need the same occupied-context measurement.
[Measured context ladder](../../../reports/2026-12-17-qwen35-q4-30724-b16-context-ladder.md)

For the Qwen4 128K CPU plan, Q8 K/V reserves 1,763 MiB and Q8 keys
with Q4 values reserve 1,443 MiB including the index and recurrent
state. Those dry-run figures exclude weights, compute workspace and
saved checkpoints. Keep Q8 K/V as the baseline and grade long-file
recall before choosing the smaller cache. A host short on commit can
still defer the larger slot even when the KV estimate looks small.
[Qwen4 cache precision matrix](../../../reports/2026-12-15-qwen4-cpu-cache-precision-matrix.md)

**17 December · close the extended Bonsai draft comparison.** Plain
decoding and one-proposal MTP ended with identical 788-token answers
and separately passed 34/34 cache checks. Drafting saved 12m 50s on
this task. Both replies were fenced and retained the same constructor
defects. The editor rankings remain unchanged.
[Matched native and isolated results](../../../reports/2026-12-17-bonsai-plain-extended-frozen-ttl-lru.md)

**17 December · the low-effort Inkling final now has a grade.** A
32-token reasoning budget completed the supplied-file fixture at 7/9
facts and 6/8 citations. The 128-token arm with twice the output still
ended mid-answer. Bonsai and the two leading Qwen profiles retain their
grounding positions. [Matched reasoning and output controls](../../../reports/2026-12-17-inkling32-linked-budget-output-controls.md)

**17 December · follow through on the Inkling and Strata articles.**
The smaller Compact32 pack passed 34/34 frozen TTL/LRU checks, then
exhausted its 384-token reply allowance in both matched six-file
requests. The schema change made no difference. The patched Strata
runner reached a later allocation stage and returned zero tokens.
Qwen4 retains its lead for the user's instruction-heavy editor work.
Inkling's two single-field budget controls and Strata's separate
native SSD expert path remain follow-up tests.
[Six-file comparison](../../../reports/2026-12-17-inkling32-cpu3k-six-supplied-instructions.md) ·
[Strata CUDA receipt](../../../reports/2026-12-17-strata-inkling-borrow-expert-allocation-stop.md)

The renewed Bonsai TTL/LRU window sent zero requests. Only one of 174
samples met the 9.5 GiB commit floor. The older GPT-OSS 20B MXFP4 weight
was verified and rotated to fit the 32K Inkling pack. GPT-OSS retains its
SQL scores and restore pin. Inkling's first test compares both packs under
the same 2K CPU literal profile. The new Inkling GGUF passed its full hash
check. The matched 1,605-token Qwen3 F16/Q8 K/V trials left the fact and
citation grades unchanged. [Admission and storage evidence](../../../reports/2026-12-16-inkling32-storage-and-bonsai-admission.md) · [Six-file cache comparison](../../../reports/2026-12-16-qwen3-q8-six-supplied-f16-native.md)

**Qwen4-35B-A3B Q4_K_M is the current quality choice for instruction-heavy coding.** It read the six required files, recovered 9/9 facts and cited 8/8 sources. In a separate live Continue task it saved a change and passed all six behavior groups. It still owes a changed-rule reread and a second verified save, and its results include misses on CSV and asynchronous JavaScript. The historical Flash-Next checks make it a useful challenger for a longer workflow. The exact same saved-edit sequence across both remains open. [Raw editor and model evidence](2026-12-13-article-decisions-and-current-ranks.md#best-measured-model-by-task)

## Where the plan stands

| Work | Evidence in hand | Remaining decision or test |
|---|---|---|
| Article intake | All eleven supplied entries have a summary, a local assessment and a test decision in the [article index](../../../articles.md#december-article-by-article-review). The two 35B spellings refer to the same open release. | Keep corrections tied to their original claims and identify the actual artifact when a new title appears. |
| Local coverage | 58 distinct trained checkpoints have native replies. The expanded per-model checklist is still open for all 58. The ledger has 2,759 attempts and 2,195 configurations. All four matched Bonsai extended TTL/LRU settings have their own frozen grade. | Finish the source, code, save and model-specific capability rows. [Configuration matrix](../../experiment-matrix.md) |
| Visual diagnostics | Bolt E4B decoded the image before a RAM stop. Qwen3.5 Q6 and Q8 copied 10/12 fields inside fenced arrays and omitted the requested top-level object. Their no-image controls invented diagnostics. | With schema and cue, Q6 and Q8 returned identical finals, passed omission and scored 10/12 fields. Q6 with the severity enum reached 12/12. [Exact enum control](../../../reports/2026-12-16-qwen35-q6-4k-typed-severity.md) Bolt audio deferred at 6.838 GiB peak available against a 7 GiB entry floor. The Q4/Q6/Q8 severity arms all scored 12/12 with the image. Q4 invented one warning without an image, while both higher quants passed exact omission. [Three-quant vision comparison](../../../reports/2026-12-16-qwen35-q4-4k-typed-severity.md) [Audio admission](../../../reports/2026-12-16-bolt-e4b-4k-audio-admission.json) [Bolt image decode](../../../reports/2026-12-16-bolt-e4b-4k-screenshot.md) · [Matched Qwen controls](../../../reports/2026-12-16-qwen35-q8-4k-typed-abstention.md) |
| Qwen4 editor | Real source reads, exact citations and an initial saved edit have local evidence. The held-out Canvas workspace and both revision grades are prepared. | Verify the changed rule in a fresh read, the second saved patch and the current behavior in the browser. Repeat in Copilot and compare Flash-Next with the same fixture and request budget. |
| Qwen4 scheduler | The installed CPU build, candidate default and candidate compact each returned exact READY with thinking off and high. The compact build logged its active scheduler. Its reply times were 11.00 and 42.52 s, compared with 11.43 and 43.80 s on stock. | Use one exact coding workload with each runtime before deciding whether the compact scheduler helps beyond greetings. [Native runtime comparison](../../../reports/2026-12-16-qwen4-compact-scheduler-native-comparison.md) |
| Context and KV | At 30,724 tokens the matched batch-16 cold result took 991.50 s and batch-32 took 1,100.67 s. Both parsed to the same answer. Batch-16 exact repeat took 15.09 s with 30,720 cached tokens. The middle edit restored 15,248 tokens and gave the updated fact with its correct citation. The omission returned exact UNKNOWN. | Repeat the matched context checks on the stronger models and verify citations after a live editor change. [Four-case context ladder](../../../reports/2026-12-17-qwen35-q4-30724-b16-context-ladder.md) · [Matched 18K batch](../../../reports/2026-12-16-qwen35-q4-18421-batch32.md) |
| Runtime comparison | Tandem v0.7.2 passed the Windows header check and staged 4,858 verified files. Strata Control 0.1.82 passed eight routing tests for the signed Qwen4 CUDA package. | Tandem build entry requires 12.25 GiB available commit. The verified Strata Compact storage route requires 38.87 GiB free. Neither has a matched Qwen4 coding score. [Tandem](../../../reports/2026-12-16-tandem-v072-windows-source-stage.md) · [Strata](../../../reports/2026-12-16-strata-232-windows-route-and-storage.md) |
| Bonsai MTP | All four matched short controls reached 32 tokens with identical visible bytes. On the longer TTL/LRU task all four residency and drafting arms passed 34/34. The 3.5 GiB one-proposal run was 8.08 s slower than the 2.75 GiB one-proposal run. | Keep a one-proposal comparison on the four attachments. Tool recovery, exact Hindi paths and saved edits remain open. [Short controls](../../../reports/2026-12-16-bonsai-four-short-streams.md) · [Long coding controls](../../../reports/2026-12-17-bonsai-ws35-one-proposal.md) |
| Small and alternate models | Inkling Mini generated English/Hindi literals and read all six files, then timed out before its final. Bonsai completed the isolated TTL/LRU behavior groups. Typed LFM3 Q6 finished in 67.74 s and scored 3/9 facts and 1/8 citations. Untyped Q6 hit the output limit. On the separate four-attachment packet LFM3 QAD scored 4/6 and Qwen3.5 Q6 scored 2/6. Stock LFM3 Q6 scored 5/6 at 1.25 GiB and stopped on host RAM at 1.50 GiB. Stock Q4 scored 3/6. Qwen3.5 Q4/Q6/Q8 scored 0/6, 2/6 and 1/6. [Matched compact quants](../../../reports/2026-12-16-qwen35-four-attachment-precision.md) [Precision and residency](../../../reports/2026-12-16-lfm3-continue-precision-and-residency.md) [Matched API replay](../../../reports/2026-12-16-qwen35-q6-continue-read-only.md) | Compare precedence wording before giving LFM3 source-sensitive edits. Try the 32K compact Inkling artifact with its released three-pass behavior. Run Bonsai across the three verified packings and rerun its failed read and exact Hindi path. [Inkling](../../model-research/2026-12-02/inkling.md) · [LFM3](../../../reports/2026-12-16-lfm3-q6-literal-typed-no-tools-pair.md) |

## Rank by the task you care about

| Metric | Current best observed | Where it breaks or needs review |
|---|---|---|
| Instruction-heavy coding, #1 | **Qwen4-35B-A3B Q4_K_M, high/512.** 9/9 facts and 8/8 citations in 832.02 s. The separate Continue patch passed 6/6 groups in 19m 03s. | Latest rule reread, second save and Copilot still open. |
| Grounded answers, #2 for this workflow | **Qwen3.5-9B Q4, thinking off.** 9/9 facts and 7/8 citations in 346.11 s. | Cited the wrong source for the cache deletion rule. |
| Compact instruction/coding, #3 for this workflow | **Bonsai 2.5 27B PTQ1_0.** 8/9 facts, 7/8 citations and 34/34 evaluated TTL/LRU behaviors. | A separate NaN case failed, one Devanagari path changed, and the raw code was fenced. |
| Broad frozen coding | **Original Recursive Flint UD-IQ3_XXS.** 11/12 tasks and 374 passing checks. | One cap. Flint 1.1 and Max have separate results. |
| Two-turn history around 52K | **Qwen3.6-35B Q4, 2 GiB expert cache.** Passed at 52,030 peak input tokens in 365.38 s. **Gemma 4 26B A4B QAT** also passed at 52,231 tokens in 631.56 s. | The shared fixture measures supplied history. Full live editor workflow remains its own test. |
| Transactional SQLite inventory | **Qwen4 Q4 high and Qwen2.5-Coder 14B Q4.** Both 18/18 carried-stock checks. | Raw code formatting and task scope still matter independently of behavior. |
| Defensive cache constructors | **Qwen4 Q4 high/512** alone rejected both Boolean capacity and a NaN lifetime across 15 previously perfect frozen deployments. | It still failed two large-integer expiry tests. All 15 handled fractional expiry correctly. [Archived constructor grades](../../../reports/2026-12-16-ttl-constructors-across-archive.md) |
| Strict SQLite interval output | **GPT-OSS 20B MXFP4 medium.** 20/20 frozen and 5/5 held-out, raw SQL. | Qwen4 passes additional held-out SQL behaviors but uses fences. |
| Fast file scan and short reply | **Bolt E4B Q4** answered 7/9 facts and 6/8 citations in 98.66 s. **LFM3 Q4** returned the warm exact greeting in 0.406 s. | Bolt missed inventory and absence cases. LFM3's bigger output budgets still failed to produce a usable file answer in the Q6 replays. |

The third matched Bonsai plain-stream admission reached **9.322 GiB**
available commit across 173 samples. The 9.5 GiB entry requirement kept
the native comparison pending. The next capture showed **3.26 GiB**
available physical memory, including **3.06 GiB** in reclaimable standby,
and **6.09 GiB** of commit headroom with no loaded model. This keeps
application memory, allocation reservations and weight file size separate
when evaluating the compact model claims.
[Bonsai admission](../../../reports/2026-12-16-bonsai-plain-after-q4-inventory-admission.json) · [Windows counters](../../../reports/2026-12-16-available-ram-standby-sample.json)

[Full metric table and evidence links](2026-12-13-article-decisions-and-current-ranks.md#best-measured-model-by-task) · [Continuing status](2026-12-14-post-article-status.md)

The four-attachment implementation shows why read-only scores need a
separate saved-code check. Qwen3.5 0.8B Q4, Q6 and Q8 all passed 0/6
behavior groups. Putting the instruction root first reproduced the buggy
file exactly on Q4. LFM3 stock Q6's 1.50 GiB resident arm delivered the same
partial opening as 1.25 GiB about 4.31 times sooner. Both LFM3 replies
stopped on available RAM before a complete answer. This evidence leaves
the current ranking in place.
[Matched four-file implementation](../../../reports/2026-12-16-qwen35-attachment-implementation.md)

The three-seed inventory audit puts the compact results in context.
Qwen3.5 Q4's 8/18 carried-stock score occurred once in three samples.
Qwen3 Q8 scored 3/18 on all three. Under its separate 128-token reasoning
cap, LFM3 QAD reached 13/18 on two seeds and 9/18 on the third. The
three-seed result supports trying QAD on other held-out coding tasks.
[Verified sampled inventory comparison](../../../reports/2026-12-16-inventory-matched-seed-cohorts-audit.md)
· [QAD follow-up](../../../reports/2026-12-16-lfm3-qad-inventory-matched-seeds-native.md)

QAD's four-source replay repeated the same opening at two output limits.
Both replies reached the cap. The block closed in the longer reply and
passed 6/6 checks, while the whole reply included extra discussion. The
engine's 128-token thinking cutoff did not constrain that discussion.
[Paired QAD implementation evidence](../../../reports/2026-12-16-lfm3-qad-attachment-implementation.md)

Sarvam 30B Indic's sole closed cache draft passed 34/34 frozen checks.
Its held-out NaN TTL and Boolean capacity constructors still failed,
and NaN retained the cached value after a large clock advance. Its
separate Hindi trial translated the protected filename. This is evidence
for strengthening the acceptance checks before using it for repository
operations. [Sarvam model results](../../model-research/2026-12-11/sarvam-30b-iq2-m-indic.md)

QAD's constrained source replies completed faster. Both copied the
buggy file with its filename and failed exact Python module load. The
source-only prompt cue made no difference. This leaves the measured
Qwen4 instruction-heavy lead in place.
[QAD schema and cue control](../../../reports/2026-12-16-lfm3-qad-four-source-schema.md)

The Q4 image-omission follow-up passed with the host's absence sentence
and also with an empty-array grammar on the original prompt. Q6 and Q8
had already passed the original omission. For text coding, LFM3 QAD's
Q8 K/V preserved the F16 seed-74 scores at **9/10** frozen and **13/18**
carried-stock. Qwen3 Q8 with F16 KV improved the frozen median to **6/10**
while every carried-stock score remained **3/18**. All three new controls
retain their own baseline and test scope.
[Q4 omission pair](../../../reports/2026-12-16-qwen35-q4-omission-prompt-and-schema-native.json) · [LFM3 cache comparison](../../../reports/2026-12-16-lfm3-qad-inventory-q8-kv-native.md) · [Qwen3 cache comparison](../../../reports/2026-12-16-qwen3-q8-inventory-f16-kv-native.md)

The stock LFM3 Q6 8K replay independently verified six real tool returns
from the frozen source fixture. On the final turn it used the complete
1,024-token allowance and gave zero answer text. It took 19m 13s overall.
This leaves the instruction-heavy rank unchanged and keeps LFM3's source
retrieval result separate from answer quality. [Native retrieval and final](../../../reports/2026-12-16-lfm3-q6-eager-grounding-review.md)

The cold Bonsai CPU coding case accepted 250/261 draft tokens and
reached 512 output tokens in 19m 39s. Its response stopped inside
`put`. Keep the earlier complete GPU30 frozen TTL/LRU score and the
new CPU stream as separate entries. [Exact native coding stream](../../../reports/2026-12-17-bonsai-one-proposal-frozen-ttl-lru.md)

The compact Inkling SQL answer completed in 125.02 s. The portable
pack had needed 282.94 s. Both passed 0/20 interval-merge checks, so
the strict SQL ranking stays with GPT-OSS 20B medium. The matched
512-token reasoning arm follows the 128-token control.
[Paired SQL experiment](../../../reports/2026-12-17-inkling32-compact-frozen-sql.md)
The lower-memory 2K case returned the exact same SQL and scored 0/20.
Its 264 MiB F16 attention allocation was 64 MiB smaller. The 512-token
case deferred in the final memory check. [2K fallback](../../../reports/2026-12-17-inkling32-compact-2k-frozen-sql-cap128.md)
The admitted 512-token retry later finished in 331.66 s and passed
0/20. This matched 4K reasoning-budget change did not alter the SQL
rank. [Matched 512-token arm](../../../reports/2026-12-17-inkling32-compact-4k-frozen-sql-cap512.md)

## What changes on the RTX 3080

- **Choose cache precision after testing a changed source.** The CPU Qwen3.5 0.8B arena in the 32K slot stayed at its configured allocation while the prompt filled 18,421 positions. In the Q4-key/Q8-value run the same input took 317.68 s cold and 10.94 s when repeated. A middle edit reduced reuse to 9,097 tokens and took 219.25 s. Compare all four formats on the same files and verify that the changed rule drives the resulting patch. This compact fixture cannot select a Qwen4 cache format by itself. [Matched cache and prefix evidence](../../../reports/2026-12-16-qwen35-q4-18421-slot32k-reverse-kv-extended-600.md)
- **Measure prompt ingestion before chasing decode.** Put real source reads and tool schemas on the wire. For the same task, record actual uncached input, native prefill, time to first visible reply, time to correct saved code and event/commit headroom. Run cold, unchanged, middle-edited, omitted and restarted cases. Use one slot. Count correct completions separately from truncated or failed ones. The 64 GB of system RAM and 10 GB of dedicated VRAM are distinct pools. File-backed lookup and expert pages, allocated K/V, recurrent state and app usage compete differently.
- **Test lookup and expert reads together before adopting a Mac-derived setting.** The Windows reader witness on 49,510 input tokens took 11.84 seconds with prefetched mapping versus 129.45 seconds direct across three standalone phases. In a separate Windows test, mapping the same shard slowed concurrent direct expert reads by 2.16–2.34× at queue depth 48. Both motivate a native paired test with the expert route fixed and the existing file cache recorded. [Mapped lookup witness](../../../reports/2026-12-14-hotrod-qwen4-mapped-lookup.md) · [Same-shard expert read controls](../../../reports/2026-12-14-hotrod-windows-expert-shard-overlap.md)
- **Keep Qwen4 Q4 as the control.** Fix the n-gram lookup, drafter off and one slot while comparing Q4/Q5/Q6 trunk builds. Compare supported effort levels on the same request, token cap and deadline. Record the rendered prompt and amount of usable output. Use the exact saved-patch/reread checks to decide whether high or xhigh helps. The publisher lists a 35B trunk, 20B n-gram lookup, optional 2B draft component and a one-million-token native context. Local capacity and source-grounded recall are separate measurements. The headline “Qwen 435B” refers to Qwen4 35B in the article body. [Alibaba model card](https://huggingface.co/Qwen/Qwen4-35B-A3B) · [Alibaba release list](https://github.com/QwenLM/Qwen4#news)
- **Use Qwen4's actual effort values.** The publisher lists `off`, `low`, `high` and `xhigh`, with `high` and preserved thinking as defaults. The local short `READY` sequence has already measured all four rendered settings. The grounded reference used high with a 512-token reasoning ceiling. Keep that ceiling distinct from the requested effort and total output cap. Change only one at a time. [Publisher thinking control](https://huggingface.co/Qwen/Qwen4-35B-A3B#thinking-control) · [Local effort requests](../../../reports/2026-12-06-qwen4-35b-q4-experts4-effort-greetings.json)
- **Keep the engine comparison reproducible.** Tandem combines VRAM expert caching, CPU computation for a share of the misses and RAM/SSD reads for the others. Run upstream cache off/on and then Tandem on identical GGUF bytes and OS first. Compare Strata exact routing next with weight/layout provenance identical where the engines allow it. Disable drafting and approximate routes first. Log input prefill, cache hits, reads, peak headroom and correct output. Repeat MTP depths and snapshot controls independently. The published 5070 Ti ordering reverses with RAM, which makes a 3080 result worth measuring. [Tandem results](https://github.com/ewhacc/tandem.cpp/blob/main/docs/results.md) · [Upstream expert-cache guide](https://github.com/ggml-org/llama.cpp/blob/master/docs/moe-cache.md) · [Strata](https://github.com/Niko1221/Strata)
- **Treat the loop adapter as a quality hypothesis.** The Flash-Next article's 34% reasoning reduction came with a 2.1% total-time gain. Run stock versus two passes on the same exact weights, effort and total cap, with drafting off. Include easy and hard tasks, and count correct completions and elapsed time. Try a third pass only after the two-pass comparison. The adapter is specific to its model. [Publisher adapter and evaluation](https://huggingface.co/sliderforthewin/Looped-Qwen3.8-Flash-Next)
- **Test packings before deciding on training.** For Bonsai, compare PTQ1_0 and PQ2_0 on the Prism runtime and Q2_0 on upstream. Verify `medium` versus `xhigh` explicitly. The vendor documents `low` behaving close to `xhigh`. For Inkling, keep the compact pack, the portable conventional precision and Strata variants distinct. Run failed-read recovery, executable code, exact Hindi and the verified save before contemplating fine-tuning. Fine-tuning needs a repeated error and a disjoint held-out test. [Prism model and packings](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF) · [Inkling release](https://huggingface.co/thinkingmachines/Inkling-2-Mini) · [Compact pack](https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB)

On the matched Bonsai CPU coding run, one proposal reached
the exact same 383-token TTL/LRU prefix at 924.44 s versus 1,199.02 s
plain. The frozen behavior grade remains open. The result adds
latency evidence to the CPU draft comparison.
[Matched Bonsai coding prefix](../../../reports/2026-12-17-bonsai-plain-frozen-ttl-lru.md)

The longer Bonsai CPU stream matched the bounded one-proposal arm
byte for byte through the observed 501-token boundary. It then finished
in 26m 26s with 34/34 frozen checks and a fenced answer. It accepted
Boolean capacity and retained the NaN-expiry entry. The queue
tries Qwen4's changed-rule case first when its memory checks pass, with
the four-token Strata Inkling qualification as the fallback.
[Extended Bonsai result](../../../reports/2026-12-17-bonsai-extended-frozen-ttl-lru.md) ·
[Strata Inkling queue](../../../reports/2026-12-17-strata-233-inkling-exact-prefix-registration.md)

The Compact32 Inkling CPU case subsequently passed 34/34 TTL/LRU
checks at 2K with a 128-token reasoning cap in 364.17 s. The
portable 4K arm took 1,017.47 s and scored 4/34 on the same rendered
prompt. Keep the differing weight packs and reasoning limits visible.
This adds a bounded Python result. Qwen4 still has the stronger
verified instruction-heavy workflow, and Inkling's SQL score is 0/20.
[Compact32 scored CPU reply](../../../reports/2026-12-17-inkling32-cpu2k-frozen-ttl-cap128.md)

The follow-on Strata 0.2.33 source check verified the Windows SM86
package pins. Its new expert-order default adds a comparison with
drafting off. The DFlash2 fix adds a backend activation check before
any speed claim. No new runtime score is assigned.
[Strata 0.2.33 follow-on](../../../reports/2026-12-17-strata-233-qwen4-release-pins.md)

[Live serial cursor and next admissions](2026-12-14-article-followup-and-resume.md) · [Full experiment plan](2026-12-11-december-article-review-v0.13.1.md)
