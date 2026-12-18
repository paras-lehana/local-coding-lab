# Models: results, configurations and individual records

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

[Seven-task results](../reports/2026-12-18-seven-coding-tasks.md) · [Customer and booking queries](../reports/2026-12-18-sqlite-scale.md) · [Current export](../reports/2026-12-18-experiment-tables-sql-scale-v1/index.md)

The thirty linked model reports now include 61 SQL observations from
55 configurations. The [Qwen4 review](../reports/2026-12-18-qwen4-sql-review.md) separates the
generated query from three authored changes.

[Five-task comparison](../reports/2026-12-18-five-coding-tasks.md) ·
[Build and scheduling detail](../reports/2026-12-18-builds-and-schedules.md) · [Current export](../reports/2026-12-18-experiment-tables-builds-v1/index.md)

The per-model notes cover each tested graph setting. Across
23 replies, seven passed every case twice. Three changed verdicts
in fresh processes.

[Interval subtraction](../reports/2026-12-18-interval-output-and-mutation.md) and [unsaved policy reads](../reports/2026-12-18-editor-drafts.md)
extend the per-model evidence. The broader ranking is unchanged.
[Current settings and grades](../reports/2026-12-18-experiment-tables-interval-review-v1/index.md)

**18 December · [Stock and two-file changes](../reports/2026-12-18-archived-invoices-and-stock.md).**
Flint UD-IQ3_XXS met the raw output requirements and both sets of
behavior checks under the original deadline. Qwen3.6 Q4 and Gemma 26B
passed the behavior checks with at least one fenced answer.
[Updated table](../reports/2026-12-18-experiment-tables-archived-invoices-v1/index.md).

**18 December · [Sixteen CSV answers compared](../reports/2026-12-18-csv-factorial.md).**
Gemma 4 12B QAT led both new groups. Qwen4 joined rows separated by
CRLF, while Gemma 26B lost data after an unquoted LF. Verify import
code with both types of line endings. [New settings table](../reports/2026-12-18-experiment-tables-csv-factorial-v1/index.md).

**18 December · [CSV results for 16 recorded requests](../reports/2026-12-18-csv-retention.md).**
Gemma 4 12B QAT led the original and long-input checks, but buffered
the whole sample as characters. Gemma 26B passed 6/8 long inputs.
The leading Qwen4 result for file-grounded work is unchanged.
[All settings](../reports/2026-12-18-experiment-tables-csv-retention-v1/index.md).

**18 December · [Matched editor comparison for 58 models](../reports/2026-12-18-matched-editors.md).**
Qwen4's tested 16K slot fits the smaller Continue traffic. Copilot
delivered the same work at a 32K client setting. The [Strata effort
controls](../reports/2026-12-18-strata-083-effort.md) leave the measured
coding grades unchanged.

**18 December · [Tool selection and context](../reports/2026-12-18-copilot-tool-picker.md).**
Original Flint and Gemma 4 12B profiles fit 44/44 recorded workflow
requests with 16K reserved. Those are capacity results. Qwen4 still
leads the source and edit checks. [Flash-Next runtime comparison](../reports/2026-12-18-flash-strata-editor.md).

**18 December · [Per-model context and delivery](../reports/2026-12-18-editor-slot-budget.md#all-58-checkpoints).**
Includes each recorded reference slot, both reply budgets, control
counts and links back to the underlying reports. Four models failed
the tool-description checks, five rejected requests, two needed
isolated vocabulary tests and one had no embedded template.

**18 December · [Remote request budgets](../reports/2026-12-18-copilot-catalog-cost.md).**
With the Qwen4 counter, one real remote conversation grew from 36,846
to 73,663 input tokens. Verify budget and delivery on the selected
backend before scoring. The [saved edits](../reports/2026-12-18-copilot-remote-editor.md)
used supplied replacements and add no model score.

**18 December · [Copilot controls](../reports/2026-12-18-copilot-project-edit.md).**
The instrumented caller saved a known three-line correction and reread
it. A model must independently select the files, derive the change and
save its own solution to earn a grade. The next Qwen4 trial should
capture the [actual input budget](../reports/2026-12-18-copilot-local-delivery.md).

**18 December · Check file identity before ranking a model.**
The [workspace tests](../reports/2026-12-18-continue-multi-root.md)
found mixed-project results even when each request returned a file.
The [late-section tests](../reports/2026-12-18-continue-locate-policy.md)
showed identical Qwen4 input vectors across paired 4K and 128K slots.
Neither scripted result earns a model grade.

**18 December · [Efficiency of returned merge code](../reports/2026-12-18-merge-copy-work.md).**
Seven complete raw answers shared five distinct implementations.
All passed 12/12 additional cases. At depth 96, both Inkling programs
used fewer than 300 candidate calls, while Bonsai and Bolt used over
14,000. Their original grades remain intact. [Current export](../reports/2026-12-18-experiment-tables-merge-copy-work-v1/index.md).

[RTX 3080 shortlist by task](../reports/2026-12-18-rtx3080-decision.md) · [Automatic rule freshness](../reports/2026-12-18-continue-instruction-refresh.md).
Keep these client checks separate from the saved-code rankings.

**18 December · What the agent actually receives.**
[25 Windows client checks](../reports/2026-12-18-continue-linked-rules.md) verified automatic
instructions, linked reads, late policies and repetition warnings.
[Two further sessions](../reports/2026-12-18-continue-title-and-fresh-read.md) isolated the title
request. The Qwen4 renderer matched three earlier native token
vectors and the warning tool recognized five archived compact
Qwen loops. No model rank or native configuration changed.

**18 December · Flash-Next two-pass adapter.**
The [published FP8 results](../reports/2026-12-18-flash-loop-output-limits.md) include 18
newly correct LiveCodeBench answers, of which 17 followed a stock
length stop. Direct HumanEval+ lost seven net. The local rank is
unchanged. Test completion at matched output limits on this host.

**18 December · Real model behavior and client delivery.**
The [four-model table](../reports/2026-12-18-lantern-read-repetition.md#expanded-comparison)
covers 22 recorded conversations. LFM3 QAD made the best assisted
save, Inkling followed two routes without finishing, Qwen3-0.6B
answered without reading and Qwen3.5-0.8B Q6 made 66 identical-path reads
across five sequences. No full pass. A separate [22-session client
comparison](../reports/2026-12-18-continue-search-and-read.md) found false
negative search results in Windows Continue. It makes no change
to the native rankings.

**18 December · Verify line numbers separately from the model.**
In [12 isolated Continue sessions](../reports/2026-12-18-continue-line-ranges.md)
a requested line beyond the end of the file reproduced the last
line. All four valid multi-line spans matched. Add source bounds
and byte verification to live citation grading. Four client-only
experiments now comprise 37 sessions. Zero model scores changed.

**18 December · Unsaved source versions in the client.**
In [six more editor controls](../reports/2026-12-18-continue-unsaved-sources.md)
both nonempty unsaved changes reached the tool intact. No marker
was present in the first request. These controls bring the total to
25 client-only sessions across three experiments. They add zero
native requests. The editor rankings still rely on separate live runs.

**18 December · Behavior after a perfect initial grade.**
[20 cache answers from ten models](../reports/2026-12-18-ttl-translated-clock.md) contained
15 implementations. Fourteen passed every translated clock trace.
Qwen4 Q4 failed both large-integer examples and alone rejected both
invalid inputs. Dory, Bolt and GPU30 Bonsai passed all traces and
rejected Boolean capacity. Each accepted a NaN lifetime.
Inkling Compact32 and all four extended Bonsai CPU answers passed
the traces. Qwen4 still leads the separate editor comparison.
No other coding task or inference speed was regraded.

**18 December · Source delivery is a separate metric.**
[15 Continue controls](../reports/2026-12-18-continue-read-boundaries.md) found different
results for the same file when open and closed. The four earlier
display controls plus these 15 are client sessions with zero new
inference attempts. Do not combine them with live model ranks.

**18 December · Continue displayed the obsolete file value.**
In [four real editor sessions](../reports/2026-12-18-continue-provisional-file-answer.md) using recorded
Q8 responses, forwarding text beside a read left the old value
visible and sent it back in both follow-ups. Withholding that text
removed it in both sessions. A failed read also conflated an
absent file with an inaccessible one. No model score was added.

**18 December. Inkling-2-Mini Compact32.** The second frozen
128-token trial stopped during a system restart. The first had
stopped at a RAM guard. Both have zero scored answers. Preserve
the earlier live tests separately. [Timeline](../reports/2026-12-18-inkling32-whea124-stop.md)

**17 December. Qwen3.5-0.8B on changed or missing files.**
Across Q4, Q6 and Q8, requiring a read before a structured final
improved 4/24 to 24/24. The old answer appeared alongside a tool
call in 20 cases. This is a single-file diagnostic with constructed
history. The live instruction-heavy reference remains Qwen4.
[Three quants, two prior values and exact matches](../reports/2026-12-17-qwen35-0p8b-prior-answer-format.md)

**17 December. A previous answer can mislead the next file check.**
With identical prior JSON, a code fence changed both Q4 file
decisions. Q6 copied the stale marker with and without a fence.
One Q6 case stopped before a response arrived and has no score. Inkling's
separate 128-token replay stopped during prompt processing.
[Qwen3.5-0.8B initial cases](../reports/2026-12-17-qwen35-0p8b-prior-answer-format-initial.md) ·
[Inkling replay](../reports/2026-12-17-inkling32-lantern-final-request-cap128.md)

**17 December. Inkling-2-Mini Compact32.** The three new Continue
workflows each followed linked instructions but produced no final
answer in 20 minutes. Two checkpoints cut three matched follow-ups
from 914.44 s to 179.08 s. A 4K slot kept the question where 3K lost
it. Its last request still restarted the reasoning budget 26 times.
[Per-turn timings, RAM and decision](../reports/2026-12-17-inkling32-lantern-live-cache.md)

**17 December. The same project in Continue.**
Five of 19 runs found both linked instructions in order and followed
the policy route. LFM3 QAD produced the best assisted save. Qwen3
0.6B replied quickly without a verified tool return. Qwen3.5 0.8B Q6
missed the Copilot file at both context sizes.
[Live worktree comparison](../reports/2026-12-17-lantern-live-comparison.md)

The [58-model evidence index](model-coverage.md) links the verified native
response and recorded coding, file-grounding and editor evidence for each
tracked checkpoint. Follow a model's card for configurations and open tests.

**17 December. Bonsai stock Q2_0 qualifies on the same trained identity.**
The 2.5 GiB CPU profile at 4K replied exactly in 9.67 seconds. Use the
model's experiment card to compare the upstream Q2_0 and Prism PTQ1_0
packing results, with separate runtime and drafting settings.
[Exact stock greeting](../reports/2026-12-17-bonsai-stockq2-greeting.md) ·
[Bonsai experiment card](tasks/2026-12-05-qwen4-35b-plan/bonsai-2.5.md)

**17 December.** Fourteen coding checklist entries now state their
verified historical results or their untried status. This preserves
the different task suites and limits. The number of response-observed
checkpoints and completed checklists stays unchanged.
[Reconciled coding evidence](../reports/2026-12-17-archived-coding-checklist-reconciliation.md)

**17 December.** The lab has native replies for **58 trained
checkpoints**, with every expanded checklist still open. Qwen4 Q4_K_M
leads on instruction-heavy coding and a verified Continue edit.
Original Recursive Flint leads the broad frozen coding suite. Start
with the task ranks, then follow the links to the standalone reports
and exact configuration evidence.
[Current task ranks](tasks/2026-12-11-december-article-review/2026-12-16-decision-and-ranking.md#rank-by-the-task-you-care-about) ·
[58 checkpoint checklists](../catalog/candidate-roster-50.json) ·
[Full experiment matrix](experiment-matrix.md)

**16 December. LiquidAI LFM2.5 24B QAD Q2 candidate.**
Verified the publisher's 8.88 GiB artifact and replayed its tokenizer
beside QAD Q4 and Q8. Control automatic BOS before comparing quality.
Q2 and Q8 inference remain pending.
[Artifact, settings and native tokenizer result](../reports/2026-12-16-lfm25-qad-q2-tokenizer-and-fit.md)

**11 December · the next exact transfer is live.** Recovered the inactive Devstral file's allocated bytes after full identity and restore checks, without closing desktop apps. Coder 32B is downloading from the pinned revision. Its full checksum and first response remain pending. The compact 2.5/2.0 GiB fallback uses unchanged tasks and waits behind the first native attempts. [Transfer snapshot](../reports/2026-12-11-coder32-transfer-live-and-qwen4-compact-deferral.json) · [Compact M37 and K2 profiles](../reports/2026-12-11-compact-m37-and-k2-capacity-retry-preflight.json)

**11 December · next new checkpoint.** Qwen2.5-Coder-32B IQ2 is prepared for separate 2K literal and 4K native linked-file and coding trials. The approved path is conditional on fresh disk, RAM and idle checks. Its result and the measured roster count remain pending. [Coder 32B report](model-research/2026-12-11/qwen25-coder-32b-iq2.md)

**11 December.** The response catalog verifies **53 qualifying checkpoints** from the 58-model campaign, with all expanded checklists still open. K2 IQ2_XXS produced five of six exact short answers with a clean CPU run. The December article review also added a source-reviewed Nemotron Lightning 30B candidate. Its first result remains pending. [Current model ranking](tasks/2026-12-05-qwen4-35b-plan/2026-12-11-article-decisions-and-handoff.md#current-leaders-by-task) · [K2 result](../reports/2026-12-11-k2-iq2-matched-sampling-closed.json) · [Lightning 30B plan](model-research/2026-12-11/nemotron-lightning-30b.md)

**10 December.** **39 of 57** source-pinned checkpoints have returned a qualifying response. DeepSeek-R1-Distill-Qwen-14B returned its first visible greeting on Windows CPU. LFM3-1.7B has a verified local Q4 file and awaits its first native trial. [DeepSeek greeting](../reports/2026-12-10-deepseek-14b-ws8p5-visible-greeting.json) · [LFM3](model-research/2026-12-09/lfm3-17b.md) · [Roster](../catalog/candidate-roster-50.json)

**9 December.** **38 of 57** source-pinned checkpoints have returned a qualifying response. LFM3-1.7B and Nemotron 3.5 Bolt E4B have individual plans and verified publisher artifact pins. Their native and editor trials are pending. [LFM3-1.7B](model-research/2026-12-09/lfm3-17b.md) · [Bolt E4B](model-research/2026-12-09/nemotron-bolt-e4b.md) · [Roster](../catalog/candidate-roster-50.json)

**7 December Qwen2.5-Coder-14B.** Official Q4_K_M returns exact English and Hindi literals on Windows CPU. Coverage reaches **38 of 55 observed identities**, with 17 unobserved and zero expanded checklists complete. The 4K file-tool schema renders, and `high` and `xhigh` leave the prompt unchanged. Frozen coding is in progress. [14B model record](tasks/2026-12-07-qwen25-coder14/qwen25-coder-14b-q4.md) · [Identity catalog](../catalog/model-identities.json)

**7 December Gemma 3 12B.** At the 8.5 GiB residency ceiling the verified QAT-derived Q4_0 returned `READY` in **3.516 s** and the exact Hindi path in **8.985 s** on CPU. The frozen Python passes **4/34**, and normal Continue verifies four attachments before the partial response reaches the run deadline. Both text and projector remain installed. Coverage is **37 of 55 observed identities**, with 18 unobserved and zero expanded checklists complete. [Gemma 12B model record](tasks/2026-12-07-gemma3-12b/gemma3-12b-qat.md)

**7 December NVIDIA Dory 4B.** The official Q5_K_M on Windows CPU returns exact `READY` in **25.407 s** at one loop and 2K. The Hindi request reaches its output cap before visible text. Native f16 cache allocation is **207 MiB**. Coverage advances to **36 of 55 observed identities**, 19 unobserved and zero complete expanded checklists. [Dory report](tasks/2026-12-07-dory-4b/dory-4b-q5.md) · [Identity catalog](../catalog/model-identities.json)

**7 December Olmo 3 7B Think.** The pinned IQ4_XS reached about 4 tok/s at the 5.5 GiB ceiling. The alternate template delivered `READY` in 8.063 s and missed the exact Hindi path. The extended TTL/LRU response passed **0/34** isolated checks. The six-file final claims a read while all tool return counts are zero. The inactive model file was retired after review. [Olmo report](tasks/2026-12-07-olmo3-7b/olmo3-7b-think.md)

**7 December Param-1 Instruct.** Q4 and Q6 copied the exact Hindi filename and both missed `READY`. Q4 passed 4/34 cache-code checks and only read the first of six files, with the same malformed final at 2K and 4K. Q6 coding timed out under two sampler settings. Coverage is **34 of 55 observed identities**, 21 unobserved and zero complete expanded checklists. [Param-1 result](tasks/2026-12-07-param1-instruct/param1-q4.md) · [Identity catalog](../catalog/model-identities.json)

**7 December Sarvam-1.** The compact base model delivered all twelve short continuations and then completed the 7,642-token cache tests. It answered the capital of Karnataka correctly in Hindi and English and failed both exact Unicode-path controls. [Sarvam-1 report](tasks/2026-12-07-sarvam1/sarvam1-iq4xs.md)

**Bonsai 2.5 coding and placement.** The first isolated TTL/LRU implementation passed **34/34** after its separate source-only formatting failure. Forty GPU layers reduced the measured default-xhigh greeting from 30.000 to 18.312 s with the same prompt and token counts. The f16 4K replay passed. The 40-layer q8_0 arm was refused at admission. The 30-layer CPU q8_0 arm reached two replies before the system restarted on its edit turn. [Code and placement evidence](tasks/2026-12-05-qwen4-35b-plan/bonsai-2.5.md) · [Hardware stop](../reports/2026-12-07-bonsai-ptq1-gpu30-cpuq8-whea124-stop.json)

**7 December Bonsai 2.5 linked files.** The agentic checkpoint opened all six sources and scored **8/9 typed facts and 7/8 grounded citations**. A copied Unicode path caused both misses. [Bonsai 2.5 results](tasks/2026-12-05-qwen4-35b-plan/bonsai-2.5.md)

**7 December canonical coverage.** The index has **110 groups, 1,170 configurations and 1,022 sealed attempts**. Thirteen added rows record the Param-1 Q4 and Q6 direct cases, output and timeout dispositions, and actual normal Continue requests. All 1,009 earlier attempts retain their seals. [Canonical ledger](../catalog/experiment-ledger.json) · [Current tables](experiment-matrix.md)

**Qwen4 configuration coverage.** The [model report](tasks/2026-12-05-qwen4-35b-plan/qwen4-35b-q4.md) contains measured 0/4/8 GPU-expert placement, an exact linked-file pass with the 512-token reasoning ceiling, a four-case 1K replay and two coding output allowances. Twenty-eight verified rows, including sixteen paired f16/q8_0 context cases and the scored linked-file run, were rendered in an append-only preview of 1,037 rows and 889 attempt seals. The standalone table now includes all 39 prepared cases. The new embedded-test expectation column records the scheduling finding. Earlier examples await independent review. [Working-set evidence](../reports/2026-12-06-qwen4-35b-q4-experts4-context1k-cpuf16-ws55.json) Canonical adoption is pending. The official count of expanded-complete identities is still zero. [Qwen4 configuration table](../reports/2026-12-06-qwen4-35b-coverage/README.md)

**6 December roster update.** The [candidate roster](../catalog/candidate-roster-50.json) now has **54 planned targets**, including Qwen4-35B-A3B and Bonsai 2.5. There are **31 response-observed identities**, 23 unobserved targets and zero complete checklists. Bonsai 2.5 has a separate experiment entry. Review its training lineage before assigning it a new observed identity.

**5 December planning additions.** [Qwen4-35B-A3B Q4 versus Flash-Next](tasks/2026-12-05-qwen4-35b-plan/plan.md) is the next new candidate. [PrismML Bonsai 2.5 27B](tasks/2026-12-05-qwen4-35b-plan/bonsai-2.5.md) is the compact agent challenger. Qwen4 has [two measured native replies](tasks/2026-12-05-qwen4-35b-plan/qwen4-35b-q4.md). Bonsai has a staged runtime, while its weight acquisition and inference remain pending.

**Latest5December:** [M50 Gemma3-4B QAT](tasks/2026-12-05-gemma3-4b/2026-12-05-gemma3-4b-qat-v0.13.12.md)
now has a [sealed own CPU4K response](../reports/2026-12-05-gemma3-4b-qat-cpu4k-hi-and-context.json): hi4.125s,
1030input70.672s; strict JSON fence failure versus separate7facts/6maps
inner diagnostic. Positive CPU9module proof; no real-file/code/editor credit. Qwen3-8B's
[28-report disposition](../reports/2026-12-05-qwen3-8b-final-disposition.json)
and [exact Q4/Q6 retirement](../reports/2026-12-05-qwen3-8b-retirement.json)
are complete for its finite round; expanded gaps remain. The canonical matrix
now has105groups/1009configurations/861seals/154metrics/228columns, preserving
old rows and adding four unsent fitter plans without seals or scores. Coverage
is30observed/52targets/22unobserved/0expanded-complete.

**5December08:18UTC latest M32 cutoff:** [CPUq8/29K](../reports/2026-12-05-qwen3-8b-q4-ws4p5-cpukv-context29k-replay.json)
and [GPUq4/29K](../reports/2026-12-05-qwen3-8b-q4-ws4p5-gpuq4kv-context29k-replay.json)
are both stopped/sealed, with strict7facts/6maps, middle update and omission
passing. GPUq4 cold/repeat/edit46.406/3.343/28.797s versus CPUq8
469.890/56.469/334.218s. Own caches1296MiB CUDAq4 versus2448MiB CPUq8;
both precision and location change. Fixed cache capacity differs from logical
token growth and physical pages. ON actual-file/JS/SQL reports and original
36K startup/32K fitter failures are also sealed. Finish one combined ledger
append, nine-area final disposition and exact Q4/Q6 retirement; nextM50
Gemma3-4B QATQ4_0 with matched PTQ/Q6 controls. No model promotion or new identity.
Older dated paragraphs below preserve their original cutoff.

**5December07:17UTC continuation:** [Q6 nativeON](../reports/2026-12-05-qwen3-8b-q6-gpu28-native-on-ttl.json)
passes unchanged TTL34/34 in782.953s; fenced source fails its format instruction.
Q4ON achieves34/34 in66.796s; different placements/settings prevent a causal
precision ranking. [Matched GPU4K](../reports/2026-12-05-qwen3-8b-q4-ws4p5-gpukv-context4k-replay.json),
[GPU8K](../reports/2026-12-05-qwen3-8b-q4-ws4p5-gpukv-context8k-replay.json) and
[RAM4K](../reports/2026-12-05-qwen3-8b-q4-ws4p5-cpukv-context4k-replay.json)
all pass strict7/7facts6/6maps across cold/repeat/middle-edit plus omissionUNKNOWN.
RAM4K is slower22.765/9.938s cold/repeat versus GPU6.063/1.860s; native918MiB
capacity and physical growth remain distinct. Later ON actual-file/JS/SQL
results await sealed export; new36Kcapacity/actual32K RAMKV trial is running.
That cutoff preceded the actual baseline-ledger adoption: current counts are
105groups/942configurations/798seals. Newer controls await one combined append;
29observed/52targets/0expanded-complete remains unchanged.

**5December06:09UTC continuation:** [Q6GPU28/OFF TTL](../reports/2026-12-05-qwen3-8b-q6-gpu28-hi-and-ttl.json)
passes4/34checks in36.687s; hi1.563s, actual GPU/CPU weight4563.05/1845.58MiB
and split q8KV229.5/76.5MiB. [Actual4K replay](../reports/2026-12-05-qwen3-8b-q4-gpu-context4k-replay.json)
passes7/7facts6/6maps across cold/repeat/middle edit plus omissionUNKNOWN.
[Normal Continue D](../reports/2026-12-05-qwen3-8b-q4-normal-editor-d-code-and-freshness.json)
preserves actual input indentation loss, manual verbatim save and correct
supplied probe/history recovery. Its1/6code diagnostic has no clean-source
model ranking. Read the single model report for remaining ON/cache/tool
conditions and capacity refusals; no promotion or new trained identity.

**5December04:06UTC M32 update:** [GPU supplied1K replay](../reports/2026-12-05-qwen3-8b-q4-gpu-context1k-replay.json)
has three strict7/7facts6/6maps passes, correct middle refresh and omissionUNKNOWN;
cached tokens3/1021/14/0 prove process-local reuse, not long retention/physical
growth. [Eight Indic answers](../reports/2026-12-05-qwen3-8b-q4-gpu-indic8.json)
give3/6strict deterministic contracts,5/8literal JSON. Fenced code's separately
decoded9/9isolated vectors and6/6Codex translation criteria are diagnostics;
human/all-eight quality stays null. The original editor read loop remains
unresolved, Q6 coding/file quality pending, expanded coverage incomplete.
Canonical863configs/728seals and29observed/52targets/0complete remain unchanged.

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


**5 December Phi disposition:** [the single model record](tasks/2026-12-04-phi4-mini/2026-12-04-phi4-mini-q6-v0.13.11.md)
now reviews all9areas; expanded completion remains0 and Phi is not promoted.
[Matched print TTL](../reports/2026-12-05-phi4-mini-instruct-matched-print-ttl-diagnostics.json)
is Q4/Q6/Q8=33/4/8of34, separate from unchanged frozen Q4/Q6 load screens0/1
and Q8frozen8/34. [Q4 selected code](../reports/2026-12-05-phi4-mini-instruct-q4-selected-coding.json)
is JS7/8,SQL0/20,TS9/26(strict compile pass);
[Q8](../reports/2026-12-05-phi4-mini-instruct-q8-selected-coding.json)
is1/8,0/20,20/26(strict compile fail); all whole tasks fail.
[Q4 GPU merge](../reports/2026-12-05-phi4-mini-instruct-gpu-cpu-js-merge.json)
actually runs in2.187s/168.724native tok/s but still fails one of8checks.
[Normal editor](../reports/2026-12-05-phi4-mini-instruct-normal-editor-and-freshness.json)
delivers READY, then invents file access; unchanged pasted E code raises NameError
before six groups. F correctly recalls updated and earlier supplied facts after
client history resend/server restart, not persistent KV or file-tool use.
Full12precision, successful12K+, physical KV growth and a complete live coding
workflow remain gaps. Broader Cartesian arms are explicitly deferred by these
failed prerequisites. [Q6/Q8 were exact-file retired](../reports/2026-12-05-phi4-mini-q6-q8-storage-retirement.json)
after report review, releasing7,240,233,920logical bytes; keep Q4 inactive.
Next [M32 official Qwen3-8B Q4](tasks/2026-12-05-qwen3-8b/2026-12-05-qwen3-8b-q4-v0.13.9.md), not Qwen3.8: its5,027,783,488-byte download
and full SHA verification are complete; own native fit/quality remain unproved.
The separate36-observation ingestion is now adopted:863configurations/728sealed
attempts. Earlier static16K/prefill/KV replay reports still await their own finite
append; no missing measurements are inferred from documentation updates.

**Earlier5December checkpoint (superseded above):** canonical coverage is104groups/827configs/
692sealed attempts after the reviewed23-row tuning/Indic append. Trained
identities stay28/52,24unobserved,0expanded-complete. New standalone
[Q4/Q8 context](../reports/2026-12-05-phi4-mini-instruct-q4-q8-cpu4k-context-replay.json)
and [Q4 CUDA short](../reports/2026-12-05-phi4-mini-instruct-q4-cuda33-cpuq8-hi.json)
records are sealed; their additional matrix ingestion remains pending. Quant
artifacts/configurations never count as another trained model. Dhir5Q4 alone is
exact-file retired after its nine-area dispositions and verified dry/apply;
its incomplete Q8/CUDA/editor/full-suite work remains reproducible, not complete.
PhiQ4/Q6/Q8 remain installed for ongoing precision, placement and real editor
checks, then the pinned M32Qwen3-8B candidate follows without an approval pause.

**4December20:27UTC:** [Phi's partial static16K report](../reports/2026-12-04-phi4-mini-instruct-q6-static16k-partial-long-input.json)
now records3delivered inputs1012/4085/8182tokens, strict-format failures and
separate inner fact/citation diagnostics. Later12Kdeadline leaves3follow-ups
unrun. WholeWS4.085GiB/private1.181GiB and1088MiB cache allocation do not prove
physical KV growth. Matched saved-input prefill controls are collecting before
Q4/Q8, selected placement and actual software-rendered normal editor checks.
No model rotation/completion is claimed; counts remain28observed/52targets,
24unobserved/0expanded-complete and804configs/669sealed attempts.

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
brings coverage to **27 response-observed /52 targets /25 unobserved /0 expanded
complete**. Its own bounded CPU protocol completes hi in 0.797s and one inline
context case in 22.187s. Facts are 7/7, exact citations 4/6 and schema fails.
Native embedded history drops prior structured tool calls. The separate
[baseline-actions report](../reports/2026-12-04-lfm25-12b-q6-hard1g-baseline-actions.json)
now records zero file reads/false read claim, TTL4/34 and JS merge0/8, both whole
tasks failing unchanged isolated checks. Publisher-template history now works,
but the unchanged file question still makes zero reads; its
[two-arm report](../reports/2026-12-04-lfm25-12b-q6-publisher-template-file.json)
retains the original harness failure.
The [remaining ten coding questions](../reports/2026-12-04-lfm25-12b-q6-remaining-ten-coding.json)
are graded whole-task failures; together with the separate TTL/merge diagnostics
they cover twelve questions without a matched full12 score. The
[replay](../reports/2026-12-04-lfm25-12b-q6-context1k-replay.json) retains7/7facts,
4/6citations and correct middle-edit/UNKNOWN, but all four native cache counts
are0 despite requestedTTTF. [Hindi](../reports/2026-12-04-lfm25-12b-q6-indic-six.json)
strict contracts pass0/6; five format failures retain ungraded/null semantics.
The [normal VS Code attempt](../reports/2026-12-04-lfm25-12b-q6-normal-frontend-failure.json)
fails backend qualification before a model prompt; later reads/edit/freshness
remain untried, quality null. The dedicated editor closes normally.
Reports are sealed for these tested arms; the expanded checklist stays incomplete.
Phi4-mini Q6 is the next coding hypothesis; acquisition has started, with no
native response or quality result.

**Earlier4December protocol checkpoint:**26distinct response-observed models /52source-pinned
targets /26unobserved /0expanded-complete. [Granite H-Tiny Q4](tasks/2026-12-04-granite/2026-12-04-granite-h-tiny-v0.13.10.md)
completes its bounded CPU protocol and supplied1K diagnostic: hi1.453s,
1K36.375s,7facts/4literalcitations. No file/code/editor qualification or
promotion. Original0.6B CPU16K now completes four1Kcontrols with actual prefix
reuse, but fenced JSON/citation defects persist. Its separately stopped coding
screen now fails: TTL0/1definition/load check, full34not reached; JS0/8behavior
checks, all call-stack overflow. Both original sources are graded unchanged in
isolation; no pair/full12score. All older dated notes retain their original scope.

The [canonical matrix](experiment-matrix.md) is103groups/752configurations/
617sealed attempts after the CPU16K coding pair, LFM protocol, actions/frontend,
48-row M46 follow-up and two-row normal-frontend appends.
Every earlier row/seal/header and80legacy references is
preserved; configuration rows do not add trained identities. M27's
[exact Q8 retirement](../reports/2026-12-04-qwen35-0p8b-artifact-retirement.json)
follows its finite report/checklist disposition; unrun coverage remains explicit.
The [next small-family plan](model-research/2026-12-04/lfm25-12b-plan.md) retains
the publisher's warning against using LFM2.5-1.2B for programming. Its downloaded
Q6 acquisition alone was not inference evidence; its later stopped protocol is
reported above. [Phi4-mini](model-research/2026-12-04/phi4-mini-instruct-plan.md)
is the next independent coding hypothesis, not a locally measured improvement.

Earlier4December07:04UTC checkpoint: response-observed count was25 after the extra original
[Qwen3-0.6B CPU-only2K control](tasks/2026-12-03-qwen3-dense/qwen3-06b-q8.md).
Two greetings complete in0.594/0.438s with three actual owned CPU-only module
proofs and normal stop; privatepeak0.225887GiB/WS0.778091GiB. This is not a
coding recommendation. All51original targets remain,27still unobserved and
0expanded-complete. Current ledger101groups/671configs/536seals adds22M27CPU
observations while preserving every prior649row/514seal; extra0.6B ledger
append remains pending. Dated earlier counts below retain their original scope.

Storage rotation: [M28Q6/Q8 exact retirement](../reports/2026-12-04-qwen35-2b-artifact-retirement.json)
removes only the two tested weight files after finite rejection/report review,
3,586,974,208bytes. Source/evidence/settings remain; untried coverage is not
completed and earlier ledger installed-state snapshots retain their dates.

Latest candidate [Qwen3.5-0.8B Q8](tasks/2026-12-04-qwen35-0p8b/2026-12-04-qwen35-0p8b-v0.13.9.md)
is response-observed identity24 via its separate CPU0/16K/OFF qualifier:
hi0.719s,7/7supplied facts/2of6literalpaths,correct edit/UNKNOWN/cache0.
Actual-file probe makes0reads/false6-file claim. Full12 has8graded whole
failures,3length/null and1sandboxheap/null; all four stopped/refusal exports
are sealed in its report,no total. Result-ledger append remains pending.
Original GPU preflight and later editor commit refusals remain distinct.

The [conditional next-three plan](../research/reviews/2026-12-04-next-candidates.md)
then tests Granite H-Tiny, Phi-4-mini and Gemma3-4B for architecture/training
diversity, with independent headers/budgets/live-file/editor proof. Availability
and cache forecasts are not a quality ranking or additional tested identities.

Earlier4December ledger snapshot: [101groups/649configurations/514sealed attempts](experiment-matrix.md),
24 response-observed trained identities and0complete expanded checklists.
The M28OFF append preserves every prior506row/373seal and80references;
separate ON/CP2/Q8 append now adds46 rows/seals while preserving that whole
602-row/467-seal baseline. M27's initial refusal is now one appended row/seal,
with all648previous rows/513seals and100candidate objects preserved.
Earlier dated counts below are retained historical snapshots.

M27 now also has an independent CPU0/CPUq8KV16K/OFF profile: RAM6/commit4.75/
WS2.5/freeGPU2048, with old stop floors and unchanged GPU25 profile. Fresh
artifact/runtime/source/event admission and normally stopped greeting/1K collection
succeeded. The [own CPU report](../reports/2026-12-04-qwen35-0p8b-q8-cpu0-context1k.json)
is sealed; normal editor refuses availablecommit before frontend launch. Granite H-Tiny Q4 is
downloaded/full-hash verified only; its own666-tensor header is under review.

4December finite M28 follow-up: [Q8 hi/1K/file](../reports/2026-12-04-qwen35-2b-q8-hi-context1k-file.json)
is natively observed, not a new trained identity. Actual file reads0/claimed6;
selected isolatedTTL0/34 andmerge3/8, supplied1K/12K facts7/7 but paths0/6.
No precision benefit or promotion. Separate [Q6CP2 12K](../reports/2026-12-04-qwen35-2b-q6-cp2-context12k.json)
really restores12252prefix tokens on identical replay; middle edits reprocess.
NativeON also tested, including8192-output empty final. Vision/editor edits
and broader expanded coverage stay incomplete; no pending arm is counted done.

Previous [Coder7 Q4 record](tasks/2026-12-04-qwen25-coder7/2026-12-04-qwen25-coder7-v0.13.7.md)
establishes identity22. Own16KCPUq8KV476MiB/GPU5: hi2.781s, inline1K facts
correct inside unwanted fences;
[actual-file0reads/fabricatedinventory](../reports/2026-12-04-qwen25-coder7-q4-gpu5-cpukv16k-file.json).
[Full12coding](../reports/2026-12-04-qwen25-coder7-q4-gpu5-cpukv16k-full12.json)
has12/12complete and graded,0/12whole-task passes; bothSQL0/20 andTS0/26 with
successful isolation/compiler preflights. [Indic](../reports/2026-12-04-qwen25-coder7-q4-gpu5-cpukv16k-indic.json)
is0/6strict,JSON1/8; codefix/translation scores remain null. Normal frontend
configuration is verified, but native paired start rejects RAM8.490509<8.5GiB;
the initial FIM-a rejects8.06744<8.5, both before launcher/no prompts
([disposition](../reports/2026-12-04-qwen25-coder7-ui-fim-capacity.json)).
Later4December [FIM-b](../reports/2026-12-04-qwen25-coder7-fim.json) proves native
raw PSM under31source pins:83in/36out,12.516s controller, valid syntax/import,
6/11isolated behavior groups, whole task failed because set membership rejects
required lists/dictionaries. No actual editor completion is demonstrated.
The [later02:51UTC required-tool diagnostic](../reports/2026-12-04-qwen25-coder7-required-tool-capacity.json)
refuses RAM7.938961<8.5 before load,
with routing/quality null. Larger-context/GPU16/Q6 remain unrun; checklist remains
incomplete, no promotion or retirement. Rejections are not quality zeros; the
separate FIM behavior result does not change full12coding0/12 or identity22.
Current98groups/503configs/370seals/51targets/0expanded-complete are separate counters.

**M28sealed API evidence, partial editor result:** the [Qwen3.5-2B Q6 record](tasks/2026-12-04-qwen35-2b/2026-12-04-qwen35-2b-v0.13.8.md)
is response-observed identity23;0expanded checklists complete. Its
[own16K/OFF qualifier](../reports/2026-12-04-qwen35-2b-q6-gpu25-cpukv16k-qualification.json)
returns barehi0.266s stream/1.047s controller; three1Kvariants retain7/7typedfacts
but0/6exact citations each. Changed-middle/UNKNOWN pass; allcache0. Native
CPUKV102MiB/RS19.27MiB are capacities, not physical growth. The
[API file workflow](../reports/2026-12-04-qwen35-2b-q6-file.json)
reads6/6sources in10.953s but returns fences,7/9inner facts and0/8per-field
citations; inventory is honest but unsorted. The separate
[sealed nativeON contrast](../reports/2026-12-04-qwen35-2b-q6-nativeon-hi-file.json)
keeps16K/GPU25/CPUq8KV and verifies its own open-thinking template, with no
trained high/ultra effort. Cold/repeat hi takes4.969/2.281s,109output tokens each
and0cached tokens. Its file workflow takes50.141s across5turns/7reads/6sources,
versus OFF10.953s. It retains7/9inner facts, wrong cache/Hindi (`active`),
list-shaped citations0/8, fences and an honest unsorted inventory. The2048token
cap applies per request/tool turn;600seconds covers the whole file workflow.
No nativeON coding aggregate is sealed in this report. The
[sealed normal GUI](../reports/2026-12-04-qwen35-2b-q6-gpu25-normal-live-ide.json)
returns READY(wire1.5s,not exact UIrender latency), then48toolcalls/41host repeats
deliver only4/6required source bodies and native500/no final. Outgoing user
counts2,1,0,0,0 near the error are observed, cause unknown; no physicalKVforgetting
proof. FreshI03Poutside-workspace permission is not granted/no returned source
(no Reject click); no edit/freshness result. Native stops03:39:46.305454UTC,
frontend03:40:28.256438UTC separately.
[Full12](../reports/2026-12-04-qwen35-2b-q6-full12.json) has12attempted/11complete,
ten numeric task failures/zero whole passes, TTLdisallowed-import screening null
and moneylength null; no full12 total. [Indic evidence](../reports/2026-12-04-qwen35-2b-q6-indic-evidence.json)
and [strict rubric](../reports/2026-12-04-qwen35-2b-q6-indic-strict.json)
record8complete,1/6deterministic contracts and3/8literal JSON objects; code
behavior/human translation remain pending, no all8score. The
[12Kcontrol](../reports/2026-12-04-qwen35-2b-q6-gpu25-cpukv16k-context12.json)
measures12256input: three7/7fact/0of6citation JSONs, correct edit/UNKNOWN,
25.078/23.578/23.063s controller, allcache0. Append-only file turns separately
cache658/927/1301tokens. Q8 and CP2 are now measured in the finite follow-up
above; vision and further placements remain pending. The nativeON API
contrast does not fix or replace the earlier failed normal GUI workflow.
Gates remain RAM7.5/commit6/freeGPU4096; no promotion or retirement.

**Previous editor follow-up:** [Instruct2507 Q6](tasks/2026-12-03-qwen3-dense/qwen3-4b-instruct2507-q6.md)
GPU10/CPU q8KV 16K now reaches actual Continue. Greeting READY 19.657s;
six successful file reads/final 229.628s, nine reviewed facts correct but
inventory ordering fails. The coding plan finishes 202.823s with only two of
seven required tool-read sources; skips the router and contradicts its tests.
Actual saved edit and changed-file recovery are not tried after the failed
prerequisite. Native/editor stop normally, no new monitored event; no promotion
or trained-identity increment. The standalone record reviews all nine checklist
items honestly before transition to coding-trained Qwen2.5-Coder-7B.

**Current21st identity:** [Thinking2507 Q6](tasks/2026-12-04-qwen3-thinking2507/2026-12-04-qwen3-thinking2507-v0.13.6.md)
has a2.375s API greeting, but uncapped2048/8192 selected code has no final;
512block cap delivers TTL4/34 and merge5/8, both failed whole contracts.
Original1Kcontext is output-limited. LaterGPU10/CPUq8KV with publisher sampling
finishes cold1K in288.813s but repeat deadlines601.906s; edit/omission unrun,
normal stop/no new monitored event. Its own UI prerequisite fails; no editor
prompt. ActualCPU KV1224MiB, GPU weights1015.07MiB; physical KV growth unmeasured.
Separate Instruct CPU16K qualifies four1K controls with1224MiB
q8KV, but settled normal editor fails9.25GiB RAM admission at8.857GiB, no prompt.
21published observed/0expanded-complete;51targets,463configs/334seals remain separate.

**Latest20th identity:** [Qwen3-4B-Instruct-2507 Q6](tasks/2026-12-03-qwen3-dense/qwen3-4b-instruct2507-q6.md)
GPU37/q8KV16K completes hi,1K/12K, files, Indic and full12. Inline controls each
7/7facts+6/6citations; actual tool workflow3/6reads,4/9facts,1/8grounded; coding
12complete/0whole passes. Indic3/6strict,codefix5/9. Actual normal editor opens;
paired native admission rejects6.192GiBcommit<7.5 before any prompt, no score.
No promotion/expanded completion. Original1.7B cap512 also now reports
10complete/9numericfailures/3nulloutcomes. Counts20observed/0expanded-complete;
51targets and412configs/290ledgerseals are separate counters.

**Latest original1.7B:** [own Q6 record](tasks/2026-12-03-qwen3-dense/qwen3-17b-q6.md)
records all12complete coding answers/0whole passes,6/6actual instruction sources
but4/9facts/1of8grounded citations, and complete1K/12Kcontext controls. Hindi
8complete/0of6strict; separate unchanged codefix8/9isolated vectors and short
translation meaning6/6AI-reviewed criteria do not repair format failures.
GPU29/f16KV16K/OFF is measured; ON now has12output limits/no final, while normal
VSCode native admission rejects before prompt. Request512cap is next.19identities,
0expanded-complete;51roster candidates. Newer rows are not yet in361/239ledger.

**Latest4B continuation:** full-GPU33/CPU4K Q6 now passes TTL34/34 in14.640s,
but intervals67/105 and merge4/8 fail; pool is output-limited/unscored. A new
full12 now records one pass/nine failures/two output-limit nulls. Normal Continue greeting connectivity is observed;
two source-routing workflows loop and are cancelled without finals. Literal
and forced-tool path controls pass, so the loop's cause remains unisolated.
Editing and changed-file recovery are not tried after that failed prerequisite.
The [model record](tasks/2026-12-03-qwen4/2026-12-03-qwen35-4b-v0.13.2.md)
keeps every configuration separate. Ledger361configs/239seals;18identities,
0expanded-complete. No production replacement is promoted.

**Latest nativeON continuation:** own Qwen3.5-4B Q6 CPU4K/request512 now completes
both selected tasks: TTL13/34 and merge3/8,0/2whole-task passes. Uncapped TTL
returns13/34; its merge has no final at2048output and remainsnull. Both owners
stop normally/no new monitored event. These measured arms supersede the earlier
pre-load rejection without deleting it. [512](../reports/2026-12-03-qwen35-4b-q6-cpu4-thinking-cap512-ttlmerge.json)
and [uncapped](../reports/2026-12-03-qwen35-4b-q6-cpu4-thinking-uncapped-ttlmerge.json)
retain exact controls, cap traces and separate memory windows. All three complete
sources are reviewed then isolated; a fresh short CPU16K qualification precedes
actual IDE tests.18trained identities/0expanded-complete remain unchanged.

**Latest measured continuation:** the[4B Q6 CPU16K context attempt](../reports/2026-12-03-qwen35-4b-q6-cpu16-context.json)
stops normally after nine complete cases, an8K-repeat deadline and six unrun
cases. Seven JSON answers each preserve7/7facts but0/6exact source mappings
(`File: `prefix); both tested edits and UNKNOWN answers pass.8Kcold592.453s
includes526.325s prefill. All cached-token counts are0; physical KV growth is
unmeasured. Separate GPU2/4K greetings complete6.547/5.235s, with581.43MiB CUDA
weights (one block plus output); selected TTL14/34andmerge4/8checks give0/2
whole-task passes after isolated grading. Fuller
GPU placement and real VS Code coding remain pending;18identities/0complete.

**Latest source-qualified candidates, still without inference:**
[Qwen3-0.6B Q8](tasks/2026-12-03-qwen3-dense/qwen3-06b-q8.md),
[Qwen3-1.7B Q6](tasks/2026-12-03-qwen3-dense/qwen3-17b-q6.md) and
[Qwen3-4B-Instruct-2507 Q6](tasks/2026-12-03-qwen3-dense/qwen3-4b-instruct2507-q6.md)
have complete physical-E artifact hashes and independent310/310/398-tensor
contracts. All three fresh admissions reject before load on available Windows
commit2.135/2.403/2.195GiB versus2.875/3.125/3.5required. Their
[sealed disposition](../reports/2026-12-03-qwen3-dense-admissions.json) has null
timings/quality. Downloaded models and source tests do not increase the actual
18-model count; all expanded checklists remain incomplete.

The separate same-source CPU-only subset now passes exact static inventory,
binary hashes and PE closure. Its own2.25GiB admission also rejects before
loading at1.961208GiB availablecommit. See the
[CPU-subset preflight record](../reports/2026-12-03-qwen3-cpu-subset-preflight.json).
This is not a native CPU-only qualification or a measured memory reduction.

The further [private384MiB bounded-control preflight](../reports/2026-12-03-qwen3-hard384-preflight.json)
also rejects before native load:1.736881GiB availablecommit versus1.875required.
The process/job cap is requested policy, not observed enforcement or a memory
peak. No public low-gate profile is created. Current count remains18/complete0.

[Granite4.0-H-Tiny research](model-research/2026-12-03/granite4-h-tiny-plan.md)
adds a conditional hybrid architecture candidate and its model-specific cache,
template, context and tool checks. This is source research, not another tested model.

The new [Qwen3.5-4B Q6 record](tasks/2026-12-03-qwen4/2026-12-03-qwen35-4b-v0.13.2.md)
contains actual CPU4K results: hi3.406/3.438s;6/6file reads but7/9facts,
6/8grounded fact/citation pairs; Indic4/6strict,6/8JSON, codefix7/9isolated.
Timeout precedence, exact Hindi literal and missing/None defaults fail. This is
the18th observed trained checkpoint, not a completed expanded checklist.
Its common screen subsequently grades intervals72/105, TTL5/34 and merge4/8;
all three completed tasks fail. The separate original-order
[full12 attempt](../reports/2026-12-03-qwen35-4b-q6-cpu4-full12.json) attempts all
twelve: ten complete answers fail isolated whole-task checks, CSV/pool reach
2048output and remainnull. Full12 subtotalnull. The new native-thinking control
rejects before load at3.014GiB commit versus3.25required; live editor coverage
remains open, so the artifact is retained. The canonical ledger now includes
common4,9B512/1024/unrestricted, full12, logical-context and admission rows:
329configs/213snapshots/153metrics/227columns. The separately linked reports
retain their distinct completion, grade and memory meanings.

**3 December update:** [expanded campaign](tasks/2026-12-02-expanded-campaign/2026-12-02-expanded-campaign-v0.13.0.md)
adds evolving metric/configuration coverage, Indic/device candidates and article
verification. Flint's saved native72K answers are now graded: TS6/6,SQL6/6,
history8/8,10completed coding passes with11complete of12attempts. Router/CSV
remain incomplete, so there is no full public/coding/composite total. Async pool,
NaN TTL and sparse tags defects are documented in its standalone report.
The owner now permits retiring baseline weights after reports; pending coverage
survives retirement. Older dated paragraphs below remain historical snapshots.

[Qwen3.5-9B Q4](tasks/2026-12-03-qwen9/2026-12-03-qwen35-9b-v0.13.1.md)
has source-reviewed partial coverage. The original GPU2/4K profile answers
greetings in3.953/4.250s, reads6/6actual sources and returns9/9typed facts with
7/8grounded citations in346.110s. Its Indic screen is4/6frozen strict contracts
(one punctuation ambiguity),7/8JSON,9/9isolated codefix and6/6AI translation
criteria. The newly admitted [common-four coding run](../reports/2026-12-03-qwen35-9b-q4-common-coding.json)
completes3/4answers: TTL34/34pass, merge4/8fail, intervals output-limited and
frozen pool unscored. A [separate pool diagnostic](../reports/2026-12-03-qwen35-9b-q4-pool-post-review.json)
finds sync-worker TypeError and unresolved async result; it leaves the frozen
null intact. No subset/full12/composite total exists.

The separately reviewed [CPU0/16K nonthinking TTL/merge continuation](../reports/2026-12-03-qwen35-9b-q4-cpu16-off-ttlmerge.json)
completes both answers: TTL4/34 fails in652.406s, merge4/8 fails in152.515s;
the valid selected-two subtotal is0/2, with full12/weighted scores still null.
Keep the originalGPU2/4K TTL34/34 pass separately; the later TTL source differs.
Context, placement and desktop/cache histories differ, so this is not a causal
placement comparison. The separately stopped native-on pair below yields no
final implementation and therefore no native-on behavior score.

GPU2/16K N01 is capacity-rejected at4.391GiB available commit against its
unchanged5.5GiB gate. A distinct [CPU0/16K first1K control](../reports/2026-12-03-qwen35-9b-q4-context16k-cpu0.json)
completes cold/repeat/middle-edit/omission: source cases each7/7typed facts,
6/6source mappings and strict JSON, with correct edit and honest UNKNOWN.
Actual inputs are1029tokens/57on omission, not16K retention. CPU KV reserves
512MiB plus50.25MiB recurrent state; occupied growth is unmeasured. Repeated
rewound requests report0cached tokens, unlike append-only file turns. Q5
inference, broader/native-on completed coding, more GPU residency and larger actual inputs remain pending. The actual Continue2.0.0 GUI delivers
READY onCPU0/16K:1088input/2output,62.437s whole request,61.640s first
content-bearing chunk. Two earlier keepalives are not text. This is a partial
greeting-only result. File/edit/freshness checks are not tried because tool
settings are ambiguous; isolated CDP GUI routing and verified tool policy
precede those checks. No model promotion follows.
The [sanitized actual GUI report](../reports/2026-12-03-qwen35-9b-q4-live-ide-smoke.json)
keeps load/native-hi qualification and automatic-title generation separate.

Native thinking now has two separately stopped greeting diagnostics. The
[256-cap cold run](../reports/2026-12-03-qwen35-9b-q4-thinking-hi256.json)
spends107.156s and256output tokens without final text, then fails closed before
a repeat. At a [separate1024cap](../reports/2026-12-03-qwen35-9b-q4-thinking-hi1024.json),
cold/repeat deliver final text in149.937/172.906s, first final text at146.750/
169.391s,369output tokens each and0cached tokens. The actual native template
boolean is true; no trained high/ultra effort level is established. In147samples
the1024arm peaks at1.361866GiB private commit and5.5GiB working set; minimum
available RAM4.821117GiB, commit3.371449GiB and whole-device freeVRAM4732MiB.
CPU attention512MiB and recurrent50.25MiB are separate capacities; occupied
physical growth remains null.

The [subsequent native-on TTL/merge pair](../reports/2026-12-03-qwen35-9b-q4-cpu16-on-ttlmerge.json)
exhausts2048output tokens on each request: TTL931.859s and merge867.312s,
both finish=length with reasoning but empty final text. Delivery is0/2 and
behavior grading coverage0/2; all behavior/subset/full12/weighted scores remain
null. The no-source metadata-only receipt executes no generated code. These
are output-limit outcomes, not two observed behavioral failures. Coding
payloads/budgets match OFF, but the greeting cap and desktop/cache history
differ; no general mode-only latency or intelligence conclusion follows.
454samples peak at1.368828GiB private commit and5.500004GiB working set;
minimum RAM5.034500GiB/commit3.382656GiB/freeVRAM4648MiB. The owned run stops
normally with no new monitored hardware event; this is not stability proof.
Q5 has a fully verified physical-E copy, with no native Q5 result yet.
The campaign now has18distinct inference-observed trained identities and
0completed expanded model checklists; these are partial experiment records.
The published ledger now contains96candidate groups,329configurations,
213sealed snapshots,153metrics and32dimensions across227table columns, including
the later full12/logical/unrestricted records and admission-only groups.
All194previous seals,309prior configuration/cell records,93candidate headers,
80historical reference rows and the frozen CSV survive this latest increment.
Rejected preflights and read-only observations are not additional model runs.
The earlier176-seal/290-configuration checkpoint remains historical; its parts
and pages are retained. These coverage counts do not imply complete model tests.

Publisher enumeration on2December at18:20UTC found **Flint1.1**, released that day with
new tool/instruction post-training. Its [separate release record](model-research/2026-12-02/flint-release-refresh.md)
pins publisher and GGUF artifacts; no new weights have been downloaded or scored.
Q4_K_M (23.388GB) is the next long-context Flint candidate, subject to runtime and
current memory admission. Q3XL is a distinct smaller control. The requested
"Flint Max" name remains unverified and is not silently replaced by1.1.

Dhir2B now has a [matched Q4/Q8 CPU4K report](tasks/2026-12-02-dhir/2026-12-02-dhir-v0.13.0.md)
and separate immutable [Q4](../reports/2026-12-02-dhir-q4-indic.json) /
[Q8](../reports/2026-12-02-dhir-q8-indic.json) measurements:

| Quant, native nonthinking / CPU f16 KV | Delivered | Strict contracts | Isolated code | Bare greeting | Decision |
|---|---:|---:|---:|---:|---|
| Q4_K_M |8/8 |2/6 |5/9 vectors |0.703s | Fast short replies; incorrect exact paths and default handling |
| Q8_0 |8/8 |3/6 |5/9 vectors |1.219s | Fixes numeric zero and a health path, but regresses other defaults and JSON compliance |

Both translations meet6/6 Codex-reviewed meaning criteria; native-human review
is pending, and Q8's translation fails JSON-only format. These are separate
measures, not an all-eight accuracy score. Higher precision is not uniformly
better. The separate [Q4 actual-file probe](../reports/2026-12-02-dhir-q4-file-probe.json)
completes178.344s with23successful reads but only5/6required files and3/9semantic
facts; JSON and precedence fail. The [Q8 file probe](../reports/2026-12-02-dhir-q8-file-probe.json)
returns all6files across25reads, but exhausts4Kcontext at4007input+89output;
its incomplete answer is unscored. Q4's separate16K/q8 context ladder measures
952MiB CPU KV and1K/4K/8K input reuse, with citation/format failures and a12Kcold
timeout. The matched common coding screen completes all four tasks for each
quant but neither passes any whole task. These are separate diagnostic cohorts;
Q4 GPU4K qualification now completes with29/29layers: greetings0.109/0.078s,
eight Indic answers with2/6strict contracts, and four common coding answers
with0/4whole-task passes. The separate Q8 GPU greeting run is resource-stopped
below1GiB available commit, so it is unqualified despite fast completed replies.
See the [greeting comparison](../reports/2026-12-03-dhir-cpu-gpu-greetings.json)
and [GPU coding evidence](../reports/2026-12-03-dhir-q4-gpu-common-coding.json).
Native16K GPU controls have revised capacity estimates but remain unrun;
neither quant is promoted. [Dhir5B MoE Q4](tasks/2026-12-03-dhir5/2026-12-03-dhir5-v0.13.0.md)
now has reviewed CPU4K results:2/6 strict Indic contracts, a separate8/9
isolated code fix and4/6 Codex translation criteria. Its actual-file probe
reads only1/6 sources and returns1/9 facts with0/8 positive grounded citations.
Explicit inline sources fare better: the1K-input cold/repeat/edit controls each
pass7/7 facts and6/6 source mappings, with correct edit and honest UNKNOWN on
omission. This is not file-tool credit. Common coding has three
graded failures and one screened/unscored task; a separate unchanged-source
compile-only check finds a non-async `await` SyntaxError. That does not fill
the missing behavior grade. No four-task score or promotion; Q8 weights/GPU
remain pending. A separate matched4K greeting control removes the
1771.88MiB CPU_REPACK buffer; sampled private peak2.134â†’0.399GiB and resident
peak4.753â†’2.086GiB accompany unchanged eight-token replies. This does not prove
coding parity or a general speedup. The separate
[16K/f16 no-repack ladder](../reports/2026-12-03-dhir5-q4-context16k-f16-no-repack.json)
now completes all12 variants at1056/4089/8199input tokens: nine JSON answers
each7/7facts and6/6mappings, three correct edits and threeUNKNOWN omissions.
Allocated KV stays1120MiB; sampled private peak1.231GiB and resident3.627GiB
are distinct counters. At8K, cold/repeat wall181.281/42.391s with0/8198cached
tokens. The matched [q8 KV trial](../reports/2026-12-03-dhir5-q4-context16k-q8-no-repack.json)
uses the same Q4 weights and reduces logged allocation to595MiB. Its eight
completed1K/4K variants retain the same facts/citations/edit/omission contracts,
but4K cold takes189.922s versus76.781s with f16. The8K cold request reaches its
600s deadline; it and three later unrun variants remain unscored. Sampled
private/resident peaks0.719/3.088GiB are distinct from occupied KV bytes. For
this measured CPU pair, f16 completes more useful context work when its memory
budget is available; this is not a general quantization-speed conclusion.
The [Q4 detailed assessment](model-research/2026-12-02/dhir-measured.md)
is preserved. The [configuration matrix](experiment-matrix.md)
and [release review](../research/releases/2026-12-02-candidate-verification.md)
cover new requests including non-downloadable or unsupported variants.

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

10November daytime continuation: Gemma12 native-off public workflows finish
**47/60**, with independent Python passes, TypeScript validation/SQL migration
failures, and missed changed-file reads despite an input below10Ktokens.
[Standalone analysis](tasks/2026-11-10-gemma12/2026-11-10-gemma12-v0.12.0.md)
and [measurement](../reports/2026-11-10-gemma12-public-off.json). The matched
native-on router exhausts16K output after45.4minutes without a final answer;
TS/SQL completes5/12 and history5/8; both modes miss the changed-file refresh.
The4096token reasoning-budget comparison finishes49/60 in2472.140s, including
a delivered39/40router, but the same SQL/freshness defects. New72K CPU-KV
native-off public/private/coding collection is now complete; see the result above.
Other agents own GPU diagnosis; the prior
incident remains evidence, and no replacement has been promoted.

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

Updated 10 November 2026. This table is a navigation and decision summary, not
a universal ranking. Exact pins are in [the catalog](../catalog/models.json),
commands in [profiles](../profiles), and every historical combination has a row
in [the configuration inventory](tasks/2026-11-03-master-summary/2026-11-03-all-models-and-combinations-v1.0.md).
The newer [merged review](tasks/2026-11-09-merged-research/2026-11-09-merged-models-articles-and-experiments-v0.11.0.md)
supersedes stale installation/queue status, without overwriting old measurements.

Private means the 36-point instruction/file audit. Public means the 60-point
workflow suite only where explicitly shown. No candidate has a complete,
compatible three-suite result in the frozen1200 cohort. Gemma12's72K/off
profile now has all three components in the separate extended cohort, as
reported above. Separate profiles' best scores must not be combined.

9Nov latest: Flint Q3XL72K/cache256/resident1/cap1024 completes the private
audit in10,380.106s with25/36 (18/3/4). All15sources delivered; null handling,
mutable aliasing and rule/citation errors remain. It does not replace Qwen.
The [new receipt](../reports/2026-11-09-flint-q3xl-private72k.json) is extended,
not part of the1200second ranking. Fifteen performance-only controls now
complete safely; combined u128/cache1536/resident3 improves short prefill.
A native72K audit completes31/36 (19/6/6) on that tuned profile in6,386.703s;
all six isolated merge groups pass. Several controls differ, so this is not
a reasoning-only ablation. [Native receipt](../reports/2026-11-09-flint-native-private72k.json).
The separate full-SWA2K control improves middle-edit cache reuse but
changes outputs; it has not been enabled for the72K quality audit.

| Model / individual record | Quants and principal configurations actually tried | Strengths / measured results | Weaknesses / current take |
|---|---|---|---|
| [Qwen3-Next 80B Instruct](tasks/2026-11-09-qwen3-next80-instruct/2026-11-09-qwen3-next80-instruct-v0.11.0.md) | IQ3_M, llama.cpp, 28 then 10 GPU layers, 32K f16 KV | Original reply/tool smoke; some synthetic checks passed | Shared-GPU spill at 28 layers; hardware interruptions and interval/CSV defects. Retired; old scale |
| [Qwen3.6 35B-A3B](tasks/2026-10-24-qwen-coverage/2026-10-24-qwen36-v0.9.0.md) | Q4/Q5/Q6 XL/plain Q6/IQ3_S/IQ4_XS; mapped64 GPU q8 reference, separate production128K CPU q8; several CPU-expert/cache/cap variants | Reference Q4 private31/36, public52/60. Still the retained reference on instruction evidence | Exact reference coding missing. Different native Q4: 9 task passes, 2 failures, 1 output limit; JS edge defects. No higher-quant improvement established |
| [Qwen3-Coder 30B-A3B](tasks/2026-11-09-qwen3-coder30/2026-11-09-qwen3-coder30-v0.11.0.md) | UD-Q4_K_XL, b11562, public32K/CPU39/q8; private64K; non-thinking | Public workflows complete | Merge/history/SQL failures, private deadline. MoE, not dense; retired |
| [Qwen3-Coder-Next 80B](tasks/2026-11-09-qwen3-coder-next80/2026-11-09-qwen3-coder-next80-v0.11.0.md) | Q4_K_M, stock mmap failure then b11562 prefetch-opt-out64K | Python6/6; separate recovered history pass | Private tool limit, 15 failed reads, TS/SQL errors. Tested and retired, not skipped |
| [Qwen3.8 dense27B](tasks/2026-10-26-qwen38-dense/2026-10-26-qwen38-dense-v0.10.0.md) | Historical Q6 and Q8 partial offload; TQ3_4S via separate fork, draft controls | Legacy short boundary fix 16/16 and source question 5/5 at all three Q6 efforts; Q8 also passes. Six TQ probes measured 1.49â€“2.09 tok/s | Long coding incomplete/restart; short checks are a different scale. Q4/IQ4 unrun; proposed Q6 is the same historically tested artifact with new placement still pending. Higher effort did not improve already-perfect short scores |
| [Qwen3.8 Flash-Next](tasks/2026-10-26-flash-next/2026-10-26-flash-next-v0.10.0.md) | GSQ-RCO IQ3_XXS / Strata0.1.45, no-draft/MTP,32K and128K/int8 host KV; new Q2 on0.1.50/512cache/static32K with isolated frontend ACL fix | New Q2 greetings31.813/9.437s; RSS4GiB, dedicatedGPU5.243GiB. Earlier128K/32K-resident allocated1.55GiB hostKV; separate replays recovered6facts | Historical coding deadlines/empty history final remain. New Q2 has no quality score;64K native growth ended in0x116 during33K prefill; no score or shrink result. Lower precision and changed engine are distinct variables |
| [GLM-4.7-Flash](tasks/2026-11-09-glm47-flash/2026-11-09-glm47-flash-v0.11.0.md) | Q4 XL/Q5/Q6 XL; q8 versus f16 MLA KV; native/capped reasoning; 32K public/64K private | Q4/f16 private27/36 in942s, all15sources read | Higher quant not consistently better. Unread citations, TS and SQL data-loss defects; retired |
| [Gemma4 dense12B](tasks/2026-11-10-gemma12/2026-11-10-gemma12-v0.12.0.md) | Official QAT Q4_0,b12069;32K off/on/budget4096 controls plus complete72K CPU-KV/off/topK20 profile |32K public47/60off versus49/60capped.72K completes public42/60,private13/36,coding5/12;47.39%descriptive extended composite. Hi1.547â€“2.235s;CPU KV824.5MiB | No promotion. Private no file tools/false read claims; nested merge,SQL,TypeScript,async failures. CSV frozen pass plus3new edge failures. Native-on32K router output-limited45.4min. Q6/dynamic-QAT pinned,unrun |
| [Gemma4 26B-A4B](tasks/2026-10-24-gemma26-coverage/2026-10-24-gemma26-v0.9.0.md) | QAT Q4_0; CPU28/26, resident4/6/8, GPUq8; separate128K history | Later public57/60; private23/36 on different sampler. Extended resident6 coding10/12, all12complete | Instruction ownership/citations weaker than reference; CSV/TS/TTL/worker defects.128K commit stop. Retired; scores not one composite |
| [Gemma4 dense31B](tasks/2026-11-09-gemma4-31b/2026-11-09-gemma4-31b-v0.11.0.md) | QAT Q4_0, mapped64K CPUq8, FFN/layer/GPU-KV placement controls | Private26/36; correct frozen Python behavior; history completion on smaller input | Private7234s; TS and SQL errors; some GPU placements stopped. Longer wait did not establish superiority; retired |
| [Kimi-Linear48B](tasks/2026-11-09-kimi-linear-48b/2026-11-09-kimi-linear-48b-v0.11.0.md) | Q4_K_M, b11562/CPU23/32K f16; q8 combinations unsupported; private64K rejected | Real public inference; one seed Python6/6 | Malformed tool/history/SQL problems; private memory gate. Do not describe the whole model as never run; retired |
| [Recursive Flint](tasks/2026-10-23-flint/2026-10-23-recursive-flint-v0.8.0.md) | IQ3_XXS/Q4_K_XL/Q3_K_XL; b11838, CPU/GPU KV, expert cache and resident caps;32/40/72K | IQ3 private29, router39; eleven completed coding passes. Tuned nativeQ3XL private31/36; TS6/6,SQL6/6,history8/8 and ten passing completed coding implementations after2Dec review | Native router/CSV incomplete, async-pool bug and separate TTL/sparse-array defects. Higher-quants had output/deadline/resource limits; no complete native composite. Exact Q3XL retired2Dec, pending higher-precision tests retain pins |
| [Dhir2B](model-research/2026-12-02/dhir-measured.md) | OfficialQ4/Q8,publisher4e70a3aa CPU runtime,4Kf16KV,nothink,T0/seed73; separate Indic,file-tool and common coding diagnostics; Q4 CPU16K/q8 context ladder | Indic strict contracts2/6 Q4 versus3/6 Q8;code5/9 each;translation6/6 AI-only each. Actual tools deliver5/6 versus6/6 required sources. Q4 context measures448MiB KV at4K/f16 and952MiB at16K/q8; cold/repeat/edit/omission variants complete through8K input | Both quants complete four common coding tasks but pass0/4whole tasks. Q4 file facts3/9 manually,mappings0/8,invalid JSON; Q8 file final context-limited/unscored. Context citation/format defects persist;12Kcold times out. No general precision win or verified high/xhigh;16K ceiling. Matched16K precision/GPU and no-repack controls pending; not promoted |
| [LFM2.5 24B-A2B](tasks/2026-10-20-lfm25/2026-10-20-lfm25-24b-a2b-qad-q4-v0.10.0.md) | QAD Q4_0, b11669/CPU28/64Kq8, b512/u128; sampler differs by suite | Public48/60; six completed coding passes | Private reasoning loop and incomplete code cases; retired. QAD did not guarantee instruction reliability |
| [Bonsai2 dense27B](tasks/2026-10-20-bonsai2/2026-10-20-ternary-bonsai2-27b-pq2-ptq1-v0.10.0.md) | PQ2_0 partialGPU and PTQ1_0 fullGPU, Prism runtime | Very small ternary weights permit capacity exploration | PQ2 about2.3tok/s; PTQ1 router deadline despite fullGPU. No quality score; retired |
| [Groot19B-A3B](tasks/2026-11-03-groot/2026-11-03-groot-19b-a3b-apps-open-v1.0.md) | Q4_K_M, CPU36/64Kq8; uncapped then cache512/resident3.31/b128/u32 | Plain smoke4.813s; reduced total weights make it worth qualifying | Both router attempts RAM-stopped; no model-quality result. Exact file retired10Nov after verification; reduced-residency4GiB profile prepared but unrun; no assumption that every apps-open state fails |
| [K2 Horizon MoVA36B-A4B](tasks/2026-10-24-k2-mova/2026-10-24-k2-mova-v0.9.0.md) | Q4_K_M downloaded; CPU FFN and value-expert overrides prepared, not run | Potential sparse-attention candidate; identity pinned | Never loaded. Parked on C: by prior work; needs restored E: storage/full hash and admission. Not Moonshot Kimi K2 |
| [Nemotron 3.5 Bolt 74B-A9B](model-research/2026-12-11/nemotron-bolt-74b.md) | Verified official 22.02 GB text GGUF. CPU-only, 2.5 GiB process ceiling, one slot, f16 KV. Tested 2K literals, 4K SQL and supplied rules, and 8K live tool reads. [Initial rotation and older 64K plan](tasks/2026-11-09-nemotron35-bolt/2026-11-09-nemotron35-bolt-v0.11.0.md) | Exact English and Hindi literals. SQL thinking-off 0/20. All three effort settings recovered the retry count and missed the exact full rule. | Thinking on and efficient SQL timed out. Six-file final, Python/TypeScript, vision, editor and higher-residency tests remain open. |

## Prepared or research-only candidates

| Candidate | Status / exact distinction | Why not counted as tested |
|---|---|---|
| [Qwen3.5-9B Q5](tasks/2026-12-03-qwen9/2026-12-03-qwen35-9b-v0.13.1.md) | Physical-E Q5 copy fully verified3December. Q4 has separate partial inference results above; old64K/partial-FFN proposals remain historical | Native Q5 admission/inference not run; no precision comparison or extra trained-model identity. Source/artifact verification is not a quality test |
| [Dory1.0-4B Q5](tasks/2026-11-09-dory4b/2026-11-09-dory4b-v0.11.0.md) | C:-staged; looped architecture and boolean/efficient controls documented | Local full hash and compatible publisher runtime still required; ordinary b12069 support not established |
| Qwen3.5-0.8B Q8 draft | Installed811.84MB artifact; draft profiles proposed | No current full target/draft comparison or quality gain claim |
| Flint distilled NVFP4 | Pinned22.86GB artifact | Not downloaded; differs from generic Q4 and needs separate hardware/runtime validation |
| Flint official trained INT4 / Q4_1 | Publisher25.99GB export pinned10Nov | Not downloaded; distinct trained codes, FP16 scales/offsets and floating F32 tensors. Publisher's Metal recipe is not a tested3080 configuration |
| Ornith / Logics-SWE / ToolSpace | Claude's [3 Nov research leads](tasks/2026-11-03-deep-research/2026-11-03-deep-research-v1.0.md) | No local trials; vendor/community claims are not our results |
| Token-level fusion | Same-tokenizer, bounded-memory design proposal | No implementation or benchmark; cannot inherit members' scores |
| Earlier OpenRouter nine-model plan | Nine hosted identifiers, 144 planned evaluations | Historical HTTP403 IP-allowlist rejection; zero completed evaluations and zero recorded experiment spend. Owner set it aside; no new key use or cloud spending in this review |
| Large GLM/DeepSeek/Kimi/Llama alternatives | Historical scan and size/support exclusions in the master inventory | Not tested; model families are not permanently rejected by a dated capacity check |

## Thinking controls actually supported

A reasoning-token ceiling limits generation; it is not a trained effort level.
Template keywords, runtime controls and demonstrated answer quality are separate.

| Family / artifact | Native or inspected control | What was measured / limitation |
|---|---|---|
| Qwen3.6 / Groot | Boolean thinking and preserved thinking history; no native xhigh | Qwen settings were tested; Groot never finished its scored workflow |
| Dense Qwen3.8 / Flash-Next | low, medium, xhigh in the reviewed templates | Dense short effort probes exist; full coding comparison incomplete. Flash frontend `high` may alias xhigh; do not invent a distinct level |
| Bonsai2 PQ2 / PTQ1 | low, medium, xhigh, default xhigh; **high rejected** | Both archived server templates rechecked9Nov; SHA c3cf9e34â€¦ . Previous catalog medium/high/xhigh wording corrected. Only xhigh was run |
| Flint | Native reasoning plus engine token ceiling; no validated low/high scale | Router caps1024/8192 produced38/40 and37/40 in separate extended runs. Q3XL private cap1024 gives25/36 in2h53m; tuned native gives31/36 in1h46m with several controls changed. The cap can rearm per reasoning block, not a whole-workflow ceiling |
| LFM2.5 | Native thinking without an effort scale | Private reasoning loop reached deadline despite strong public components |
| Original Next80 Instruct / Coder30 / Coder-Next80 | Non-thinking checkpoints | An ultra/xhigh UI label cannot add a native reasoning mode |
| Qwen3.5-9B | Actual native template boolean true/false; no established high/ultra scale | Q4 native-on256cap produces no final text; separate1024cap cold/repeat final greetings take149.937/172.906s. Subsequent2048cap TTL/merge both exhaust output with no final source; behavior remainsnull. Caps/modes do not establish a quality gain |
| Dory4B | Prepared boolean/template controls, efficient prompt mode and loop count | No inference yet. Loops change runtime computation; they are not just a larger token budget. Exact marker/runtime checks precede claims |

The private benchmark intentionally serves frozen13October source snapshots,
not today's live instruction repository. That preserves a fair comparison.
Passing it would not certify every newer rule or real editor file delivery;
a separately versioned live-project follow-up is needed before promotion.

## Engine findings are separate from model quality

Strata's same-Qwen 32K comparison was faster but introduced a SQL failure.
The newer expert pack and NVML budget change still need a guarded model trial.
azllm's all-GPU headline was not reproduced by its separately tested CPU/GPU
route. New b12069 stock/default/opt-in tiny-model CPU/GPU controls pass all six
cases; this does not promote it over production b11562 or prove a speed gain.

The retained production setting is Qwen Q4,128K CPUq8 KV,1800-second idle sleep.
At 9 Nov recovery it is **off**: its18GiB RAM admission exceeds available RAM.
An endpoint configuration is not a running model. No fresh editor test is
claimed, and the owner's instruction against editor typing remains in force.

## Preserved 17 October shortlist

The original measured rows and artifact links are retained below as a dated
record. Installation and production statements there are historical; use the
9 November index above for current state.

<details>
<summary>Expand the earlier shortlist and measurements</summary>

# Model shortlist and exact artifacts

The [complete inventory](tasks/2026-10-17-complete-model-inventory/2026-10-17-all-models-gemini-and-availability-v0.4.1.md)
now covers14 attempted artifacts, all untested proposals/reasons, pros/cons and
the Gemini recommendation versus measured evidence. This table lists the11
portable campaign artifacts; the three historical entries below are separate.

Checked 17 October 2026. Sizes are GiB of **weights**, not total memory.
Download keys resolve to full pinned revisions and SHA256 in
[catalog/models.json](../catalog/models.json). The [live campaign report](../reports/2026-10-15-campaign.md)
separates completed measurements, downloads and conditional exclusions.

| Order / role | Download key | Weight GiB | Status and rationale |
|---|---|---:|---|
| Measured reference | `qwen36-q4` | 20.614 | Best completed local workflow reference; instruction/citation and aliasing errors remain |
| Smaller candidate | `gemma4-26b-qat` | 13.448 | Python and 52K-input history pass; unrestricted SQL 6/6 and TS 5/6; capped and native private audits both 19/36 |
| Distinct reasoning family | `glm47-udq4` | 16.317 | Capped private audit 21/36; f16 native Python 6/6 but history count fails; native f16 private 27/36 |
| Matched precision comparison | `glm47-q5` | 19.939 | Bounded Python 5/6, 0/6, 0/6; native 6/6, 6/6, 0/6; private retry 21/36; exact weight retired with reports retained |
| Dense extended trial | `gemma4-31b-qat` | 16.439 | Native public Python6/6, TS5/6, SQLite FK failure; private26/36 in2h00m34s; correct private merge but weaker instruction coverage; not promoted |
| Non-thinking coding control | `qwencoder30-udq4` | 16.452 | Python 2/6, 3/6, 1/6; private deadline, unscored; exact weight retired with reports retained |
| Conditional precision | `qwen36-q5` | 24.639 | Matched public Python repeats 6/6; native private 28/36, including only 2/6 code groups and accurate 14-source inventory; no repeatable precision advantage established |
| Matched precision trial | `qwen36-q6` | 29.657 | Reviewed Python6/6 three times; TS5/6, SQL FK failure; private28/36 in35m including mutable alias bug. Both history lengths pass, larger case54m57s with49s cached follow-up. Matched Q4 scores31/36 in11m40s and large history12m04s; retain Q4. |
| Conditional precision | `glm47-udq6` | 24.378 | Public capped Python 5/6, 0/6, 6/6; native 5/6; history count fails; native private 24/36 |
| Linear-attention alternative | `kimi-linear-q4` | 27.997 | Matching f16 public core4/6, malformed call/no code,6/6; TS4/6, SQL syntax failure;64K private gate rejected; exact weight retired with reports |
| Larger coding model | `qwencoder-next-q4` | 45.196 | Verified and loaded using an isolated prefetch opt-out: Python 6/6, TS 4/6, SQL foreign-key failure; recovered history passes all six facts; actual-instruction audit hits16-turn limit without a final answer in67m55s |

Model and artifact sources:

- [Qwen3.6 official model](https://huggingface.co/Qwen/Qwen3.6-35B-A3B),
  [pinned Q4 files](https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF/tree/a483e9e6cbd595906af30beda3187c2663a1118c).
- [Gemma 4 official model](https://huggingface.co/google/gemma-4-26B-A4B-it),
  [pinned Google QAT files](https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf/tree/d1c082be9cf3c8a514acf63b8761f4b41935842e).
- [GLM-4.7-Flash official model](https://huggingface.co/zai-org/GLM-4.7-Flash),
  [pinned quantized files](https://huggingface.co/unsloth/GLM-4.7-Flash-GGUF/tree/0d32489ecb9db6d2a4fc93bd27ef01519f95474d).
- [Qwen3-Coder 30B official model](https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct),
  [pinned coding-control files](https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF/tree/b17cb02dd882d5b6ab62fc777ad2995f19668350).
- [Kimi Linear official model](https://huggingface.co/moonshotai/Kimi-Linear-48B-A3B-Instruct),
  [pinned Q4 files](https://huggingface.co/bartowski/moonshotai_Kimi-Linear-48B-A3B-Instruct-GGUF/tree/228dbe476e5a02091624a19068f4c962caa8a1c5).
- [Pinned Windows llama.cpp build](https://github.com/ggml-org/llama.cpp/releases/tag/b11562).

The Google Gemma revision above is the revision reported working after the
publisher's July malformed-GGUF fix. That improves provenance; it does not
replace a local tokenizer/load/tool test. A
[ggml-org QAT alternative](https://huggingface.co/ggml-org/gemma-4-26B-A4B-it-GGUF)
is a fallback to pin and verify if needed, not an automatic silent substitution.

Qwen3-Coder-30B-A3B is **MoE and non-thinking**, not dense. It is a useful possible
code-edit baseline, but has no native thinking mode to set to ultra/high.
Gemma 4 31B QAT has now completed longer native-thinking tests: public Python6/6,
TS5/6, SQLite foreign-key failure and private26/36 in2h00m34s. Its private merge
helper passes6/6, but instruction coverage and read accounting remain weaker
than the working Qwen reference. Dense placement diagnostics remain separate
from that quality assessment. Qwen Q5
can isolate weight precision more cleanly than changing families, but adds
roughly 4 GiB to the current Q4 artifact.

Kimi-Linear's previous 64K private load was rejected by its resident-memory gate.
Coder-Next 80B now runs with file-backed paging, but input processing is slow
and one history attempt hit the physical-memory stop before a revised profile
completed it. Its stock Windows mmap load also failed before inference; the
successful runs use an explicitly identified modified runtime, not the stock
binary. See the [expanded evidence](tasks/2026-10-16-memory-and-candidate-expansion/2026-10-16-memory-context-and-expanded-model-tests-v0.4.0.md).
Mainline large Kimi, GLM, DeepSeek and
Llama releases must be evaluated by **total stored parameters/artifact size**;
a low active-parameter count does not make all weights fit. See the retained
research for wider candidates, but independently verify each exact artifact.

Do not compare vendor benchmark percentages as a local leaderboard: scaffolds,
precision, contexts and budgets differ. This table tracks **test roles and
progress**. For this owner's instruction priority, QwenQ4's34-expert profile is
the provisional working choice:31/36 private, successful52K history, but code
defects remain. The faster2GiB-cache version scores27/36 private and fails
held-out strict TypeScript. Gemma26QAT is retained as a lower-memory fallback.
GLMQ4/Q6 and QwenQ5 weights were retired after complete reviews, full SHA
verification and evidence preservation. The selected Qwen profile completed six
actual Copilot/Continue probes on 15 October; both editors missed Python-specific
instruction routing, and Copilot cited an unread report. No expanded candidate
has passed new editor validation or been promoted. None is certified for
unattended coding. See the campaign's selection rationale.


17October retention: Coder-Next80B, dense Gemma31 and QwenQ6 exact weights were retired after completed reviews and fresh full SHA verification. QwenQ4/Gemma26 remain. [Retirement receipt](../reports/2026-10-17-retirement.json).

Historical artifacts absent from the portable download catalog:

| Model | Evidence | Status |
|---|---|---|
| Qwen3-Next80B Instruct IQ3_M,34.128GiB | Eight post-reset answers: intervals94/105, TTL/LRU34/34, DAG64/64;18 completed outputs parsed across two batches. No completed file audit; effort fields did not activate reasoning. | Retired12October; distinct from Coder-Next80B. |
| Dense Qwen3.8-27B UD-Q6_K,20.474GiB | Short boundary/source checks passed; large audit cancelled after228.86min, unscored. | Retired; no practical long-file result. |
| Dense Qwen3.8-27B Q8_0,27.052GiB | Corrected short checks passed; long runs interrupted by reboot or lowVRAM. | Retired15October; no established Q8 advantage. |

See the [recovered numeric digest](../reports/2026-10-17-historical-inventory.json).
Do not merge their old fixture scores into the current36-point audit.
Current production configuration2.1 uses the37-CPU-expert mapped64K Q4 profile;
the old34-expert/non-mapped choice above is historical. New API verification is
recorded in the [availability receipt](../reports/2026-10-17-availability.json);
new editor UI validation remains separate.

</details>


### Historical 9 November pre-serving checkpoint (superseded above)

9November recovery checkpoint: all fifteen Flint performance controls now finish normally.
The resident3/6/3GiB comparison gives cold wall123.016/117.203/113.735s,
cached-repeat5.297/3.500/5.391s and changed-input90.719/84.312/83.907s.
Extra residency helps cached repeat, but cold/changed improvement is smaller
than baseline drift; retain3GiB for matched quality follow-ups. No quality
score follows from these short32-token controls. Native private31/36 remains.
Flash Q2's11artifacts pass fresh full hashes. Direct guarded native loading
reaches READY32768 and exits normally on stdin EOF in9.390s; no questions.
Two serving attempts stop fail-closed before requests with WinError5 at
OpenProcess in the working-set guard. All descendants are cleaned up, no
new hardware event. A source lead is frontend adopt_user_defaults using file
access bits in the process token default ACL; harmless reproduction pending.
Guard now preserves traceback/error.json without changing floors or cleanup.
52offline tests and6harmless lifecycle checks pass. Four Flash growth inputs
8178/17356/33788/8178tokens match the real pinned frontend encoder offline;
no growth inference. Production remains off; no model retired or promotion.
