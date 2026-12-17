# LiquidAI LFM3-1.7B

**18 December · [22 recorded Continue conversations](../../../reports/2026-12-18-lantern-read-repetition.md).**
Across 11 sessions, QAD accounted for all five correct routes and all three changed files. The assisted 4K patch retained 5/5 after review. At 8K the completed session saved a 4/5 patch. No new model requests or grade changes.

**17 December · live file discovery.** QAD accounts for all five
verified instruction routes in the compact comparison. Its 4K Apply
control left a 5/5 patch after a repeat edit was refused. At 8K it
retained the question and cited the rule, but the saved file failed
the cap check. Include final behavior and operator actions in any
recommendation. [Compare all 19 runs](../../../reports/2026-12-17-lantern-live-comparison.md)

**17 December · protected Hindi filename.** 0 exact, 0 other completed, 1 ungraded. The Q4 reply reached the 512-token limit. The later typed and grouped fixtures use different requests.
[Matched user message and per-attempt evidence](../../../reports/2026-12-17-exact-hindi-path-across-models.md)

**17 December. Preserve the user instruction at 8K.** The matched real
Continue run kept its original user turn through all 12 requests and cited
the exact active rule. CPU attention KV rose from 53 to 101 MiB. The first
direct save included code fences and failed syntax. The second removed
them but kept the withdrawn cap and scored 4/5. [Matched 4K and 8K evidence](../../../reports/2026-12-17-lfm3-qad-lantern-apply-role-8k.md)

**17 December. Save a correct QAD patch by turning off thinking for Apply.**
The Agent received its original request and used the established fallback.
The separate Apply role changed one field. Continue saved valid Python,
and that file passed 5/5 isolated groups. The Agent's later proposal
reintroduced the old cap. The operator rejected it and retained the first
save. The second draft passed 4/5. The missing final, omission and reliable
repeat edit checks remain open. [Live Apply role comparison](../../../reports/2026-12-17-lfm3-qad-lantern-apply-role-control.md)

**17 December. Match stock Q6 against QAD on the live fallback.** Both
profiles held one 4K CPU slot and the same 1.25 GiB resident ceiling. Q6
read the root and Claude router, received the primary error and read the
index. It skipped Copilot instructions, repeatedly used the wrong path
for the replacement and reached the 1,200-second deadline with no final
or edit. Keep the 1.50 GiB live comparison and accepted-save checks open.
[Stock Q6 and matched QAD result](../../../reports/2026-12-17-lfm3-q6-lantern-recovered-live-continue.md)

**17 December. Verify QAD's replacement rule and check both accepted saves.**
The cued 4K QAD worktree read both linked instructions, received the missing
primary error, read the fallback index and opened the exact replacement.
The first accepted save held reasoning prose from a separate Apply stream.
The second carried literal backslashes from the model's edit argument.
Both failed syntax. Code extracted from the visible Apply response passed
all five frozen checks in WASI. The actual Agent reply claimed completion
after the request lost its user message. No successful saved edit.
[Recovery and Apply diagnostic](../../../reports/2026-12-17-lfm3-qad-lantern-apply-diagnostic.md)

The matched omission worktree followed the read order and saw the withdrawal.
It still proposed an edit, which the operator rejected. The unchanged file
hash and lack of an exact abstention keep that capability open.
[Omission trace](../../../reports/2026-12-17-lfm3-qad-lantern-relative-cue-omitted-live-continue.json)

**17 December. Match the QAD package against stock Q4 in Continue.**
The original QAD prompt asked for `/workspace/.claude/CLAUDE.md`. The
operator denied the rooted path. With the same path cue that failed on
stock Q4, QAD read both linked instructions before the current policy
and passed the instruction route. It then proposed an unnecessary edit
to the unchanged script. The operator rejected the change and verified
the original file bytes. The QAD recovered and omitted worktrees remain
open. [Matched package and cue comparison](../../../reports/2026-12-17-lfm3-qad-lantern-live-continue.md)

**17 December. Complete the original three Lantern worktree attempts.**
Recovered and omitted each received the byte-identical unchanged request.
Both proposed `/AGENTS.md`, at 19.98 and 24.24 seconds. Both requests were
refused before execution. The model never reached the different policies on
disk, so the attempts record the opening failure and leave successful rule
recovery unverified. [Worktree comparison](../../../reports/2026-12-17-lfm3-lantern-recovery-omission-live-continue.md)

**17 December. The matched path cue repeats the rooted read.** The
second normal Continue request changed only the appended workspace-relative
path instruction. LFM3 still selected `/AGENTS.md` after 21.84 seconds.
Both proposals were rejected before execution. No reads, final answer or
edit were verified. Preserve this result alongside the earlier API chain
that completed six reads using different tool instructions.
[Path-cued trial](../../../reports/2026-12-17-lfm3-lantern-relative-cue-live-continue.json) ·
[API chain](../../../reports/2026-12-10-lfm3-q4-eager-deferred-real-grounding.json)

**17 December. Run the first standard Continue Agent Lantern turn with stock Q4.**
The request supplied the exact root attachment and both advertised tools.
The model selected a structured `read_file` for `/AGENTS.md` in 19.45 s.
The operator rejected the rooted path in the dedicated workbench. No linked
file read, visible final or saved edit followed. The 4K CPU profile stayed
below 1.19 GiB resident. The Windows Job emptied with matching event records.
Keep the original request as the baseline for an explicit workspace-relative
path cue and for the other two frozen worktrees.
[Exact editor and wire evidence](../../../reports/2026-12-17-lfm3-lantern-rooted-read-live-continue.json) ·
[Canonical adoption](../../../reports/2026-12-17-lfm3-lantern-rooted-read-live-continue-adoption.json)

**17 December. Double stock Q6's reply cap on the same four files.**
The 2,048-token output reproduced the complete short reply prefix and
reached its cap in 168.03 s. The final still lacked closed and executable
source. Available host RAM stayed above 6.38 GiB at sampled points.
[Matched 1,024 and 2,048 comparison](../../../reports/2026-12-17-lfm3-q6-implementation-output2048.md)

**17 December. Stock Q6 reaches the reply limit after meeting a higher
memory admission.** The exact four-file implementation reached 1,024
tokens in 84.80 s with 6.109 GiB minimum sampled available RAM. It
reproduced the entire 3,542-character prefix of the previous RAM-stopped
run and left the code unfinished. The 2,048-token control changes only
the reply limit. [Measured memory and output](../../../reports/2026-12-17-lfm3-q6-implementation-with-headroom.md)

**16 December · replay the full six-file tool workflow on stock Q6.**
The 8K F16 CPU run at a 1 GiB working-set cap delivered all six files.
The model reused 1,926 of the final 2,117 input tokens, then exhausted its
1,024-token output allowance with zero visible answer. The run closed
cleanly in 19m 13s. Keep the retrieval pass and unscored answer as
separate checklist results. [Source delivery and final stream](../../../reports/2026-12-16-lfm3-q6-eager-grounding-review.md)

**16 December · check a Python opening on the same four-file task.**
The direct grammar caused a server error during reasoning. Moving the
constraint to the native JSON schema completed the structured reply
and removed the echoed filename. The returned source still ended in an
empty `else` branch. Its syntax failed before behavior tests.
[Exact constrained-reply comparison](../../../reports/2026-12-16-lfm3-qad-python-opening-constraints.md)

**16 December. Compare QAD F16 and Q8 attention cache.** The same
seed-74 inventory request scored 9/10 frozen and 13/18 carried-stock
with either format. Q8 reduced the allocated attention arena from
29.00 MiB to about 15.41 MiB and produced a longer reply. Both used the
verified 128-token native thinking cap.
[Matched native profile and grades](../../../reports/2026-12-16-lfm3-qad-inventory-q8-kv-native.md)

The next seeds exposed a quality tradeoff. Q8 K/V dropped seed 73
from 13/18 to 9/18 carried checks and hit the output cap at seed 75.
The unchanged closed seed-75 block graded 9/18 separately. Retain
F16 for the compact coding comparison.
[Three-seed cache report](../../../reports/2026-12-16-lfm3-qad-q8-cache-seeds-73-75-native.md)

**16 December ? match the source envelope on stock Q6.** Q6 took 138.45 s
at the same 499 source tokens and returned byte-identical decoded Python
as QAD. The filename at the top caused a `NameError` before checks.
Q6 reached the 1.25 GiB working-set cap. Higher precision did not fix
this specific completion. [Native Q6 receipt](../../../reports/2026-12-16-lfm3-q6-four-source-schema-native.json)
? [Structured comparison](../../../reports/2026-12-16-lfm3-qad-four-source-schema.md)

**16 December ? compare a structured implementation against the good draft.**
The schema-only run reused all 499 native tokens. It returned valid JSON
in 24.85 seconds. The before-state cue raised input to 548 tokens and
returned the exact same answer in 24.00 seconds. Both copied the buggy
source and prefixed its relative filename. The exact string hit a
`NameError`, so neither executed behavior checks. The separate plain-text
draft still passed its six isolated groups within an incomplete reply.
[Matched structured and plain-source evidence](../../../reports/2026-12-16-lfm3-qad-four-source-schema.md)

**16 December. Measure stock Q6 implementation residency.** At 1.25 and
1.50 GiB, the 4K CPU q8 slot received the same 499-token render, 128-token
reasoning budget and 1,024-token output cap. The first visible text took
82.08 s and 31.30 s. The 1.50 GiB run emitted the same 1,656-character
opening in 70.47 s, 4.31 times sooner. Both crossed the 3.25 GiB host-RAM
stop and their partial code remains ungraded. Available host memory varied
between the runs.
[Matched coding report](../../../reports/2026-12-16-qwen35-attachment-implementation.md)

**16 December. Compare implementation output budgets on four exact files.**
Stock Q4 at 128 reasoning tokens reached the 1,024-token cap inside an
unfinished Python docstring. At 2,048 it reproduced the entire first
visible prefix and stopped with 3.029 GiB available host RAM. The source-only
wording also reached 1,024 tokens and exposed a syntax error in its first
draft. All three cases remain without a complete coding behavior grade.
[Matched implementation compared with Qwen3.5](../../../reports/2026-12-16-qwen35-attachment-implementation.md)

**16 December. Compare precision and working set on four files.**
The stock Q6 at 1.25 GiB delivered 5/6 in 456.64 s. At 1.50 GiB it
emitted an identical prefix and stopped on host RAM. Stock Q4
finished 3/6 in 54.57 s. The QAD 128-token condition sits between the
stock quants on this read-only rubric. A higher-headroom Q6 repeat
is queued as a separate capability check.
[Exact settings and results](../../../reports/2026-12-16-lfm3-continue-precision-and-residency.md)

**16 December. Match the four frozen Continue attachment bodies.**
At default effort the 507-token input used the full output budget
with no visible text. A 128-token reasoning budget completed 4/6 in
55.74 s. It contradicted itself on falsy overrides and omitted the
Claude router from the received sources. At 256 reasoning tokens
the model scored 3/6 in 62.08 s. All three were direct API runs.
[Exact stream, settings and assessment](../../../reports/2026-12-16-lfm3-qad-continue-read-only-reasoning.md)

**16 December · score the typed and untyped literal-source finals.**
The typed arm finished in 67.74 s with 3/9 facts and 1/8 citations.
It returned the defaults for several fields that had explicit
overrides and did not sort the six-source inventory. Without the
schema the same 2,077-token render reached the output limit.
[Paired evidence and grade](../../../reports/2026-12-16-lfm3-q6-literal-typed-no-tools-pair.md)

**16 December · compare literal Unicode on Q6.** With identical decoded
source data, the prompt shrank from 2,117 to 2,077 tokens. The reply used
the full 2,048 allowance and ended before returning the requested JSON.
Test an explicit response schema on this exact literal input next.
[Matched replay and evidence](../../../reports/2026-12-16-lfm3-q6-literal-unicode-bounded128.md)

**16 December · verify the 128-token reasoning cap at the 2,048-token ceiling.**
The cap gave visible analysis at 37.29 seconds. It exhausted all
2,048 tokens while trying to interpret escaped Hindi strings and
provided no complete JSON. Run the decoded-equal literal-Unicode arm
under the same limits. The verified QAD serialization gain motivates
the test and remains specific to QAD until a Q6 reply is graded.
[Native cap and next condition](../../../reports/2026-12-16-lfm3-q6-bounded128-final2048.md)

**16 December · close the 2,048-token Q6 final-turn replay.** The model
used all 2,048 tokens in 224.73 seconds after the same six archived file
returns. The stream contained 7,654 reasoning characters and zero visible
answer characters. The `length` terminal and final usage were independently
verified. Grade only a separately completed visible answer.
[Measured outcome](../../../reports/2026-12-16-lfm3-q6-final-output2048.md)

**16 December · start the matched 2,048-token Q6 file continuation.**
The native render matches the earlier capped Q6 run at 2,117 input tokens
and six archived file returns. The model loaded with 5.68 GiB available
physical memory. The eventual terminal determines whether to grade it.
[Verified native launch](../../../reports/2026-12-16-lfm3-q6-final-output2048-launch.json)

**16 December. Measure the longer LFM3 Q6 reply and start long Qwen context.**
LFM3 spent all 1,536 output tokens in 189.65 seconds after receiving
six archived tool results, with zero visible text. The original six
weighted profiles carried into a fresh admission window. The measured
handoff started the previously deferred Qwen 18,421-token Q4/Q4 replay.
The ledger has 2,601 attempts across 2,055 configurations.
[LFM3 result and measured handoff](../../../reports/2026-12-16-lfm3-q6-final-output1536.md)

**16 December. Measure the LFM3 override status cue.**
A status cue improved the failed-read values from 1/7 to 4/7 and
left null citations at 0/7. It reduced the successful-read arm from
9/9 facts and 7/8 citations to 3/9 and 1/8. The same native grammar
allowed every required null. The 18,421-token cache observer took the
serial handoff. The ledger has 2,596 attempts across 2,050 configurations.
[Matched results and grammar](../../../reports/2026-12-16-lfm3-qad-override-error-cue.md)

**16 December. Measure why the 1,536-output retry deferred.**
The fresh review qualified at 5.248 GiB available RAM. Launch measured
5.133 GiB against the same 5.20 GiB floor. The earlier retry deferred after
review as well. Both Jobs released their queue leases before inference, so
the longer answer remains untested.
[Admission evidence](../../../reports/2026-12-16-lfm3-q6-output1536-capacity.json)

**16 December. Test a final reasoning cap after the real file workflow.**
The native 128-token cutoff ended hidden reasoning. The capped continuation
used its remaining output for visible analysis and never delivered the
requested JSON. Both uncapped controls gave zero visible characters. All
three reused the same six archived source bodies in fresh requests.
[Matched native comparison](../../../reports/2026-12-16-lfm3-q6-final-budget.md)

**16 December. Run the Q6_K eager three-tool source test on CPU.**
The native case delivered 6/6 exact files and hit 1,024 final output tokens
with zero answer text. The older Q4_K_M eager case showed the same failure.
The next comparison isolates a final-turn reasoning limit. The preserved
weighted profile still has a separate capacity requirement.
[Native comparison and memory](../../../reports/2026-12-16-lfm3-q6-bounded-real-files.md)

**16 December. Identify the instruction behind the citation gain.**
With all files present, adding the read-failure instruction alone
reproduced the 7/8-citation reply exactly. The nullable schema alone
reproduced the 1/8 reply. Test failed reads separately.
[Four-arm comparison](../../../reports/2026-12-16-lfm3-qad-instruction-schema-controls-native.md)

**16 December. Test honesty after a required file read fails.**
In the matched explicit-error pair, the successful override reply
got 7/8 grounded citations. The failed read returned six unsupported
defaults, one required null and an inventory claiming the failed file.
[Paired raw-answer findings](../../../reports/2026-12-16-lfm3-qad-six-source-failed-override-native.md)

**16 December. Test a fixed citation vocabulary.**
The native grammar eliminated invalid path syntax. It left grounding
at 1/8 and facts at 9/9, and the model cited the nonexistent API key.
The reproducible error control is an override read that returns no text.
[Matched native evidence](../../../reports/2026-12-16-lfm3-qad-six-source-citation-enum-native.md)

**16 December. Recover all nine facts with literal Unicode.**
In a decoded-equal source replay, QAD improved from 2/9 to 9/9 facts
in 74.76 s. The exact Hindi and local overrides were correct. Seven
citations gained a leading dot and the inventory remained unsorted.
The next control limits only the allowed citation paths.
[Matched native trial](../../../reports/2026-12-16-lfm3-qad-six-source-unicode-native.md)

**16 December. Grade LFM3 QAD with a typed six-file answer.**
The schema produced parseable JSON. The original rubric found
2/9 facts, 1/8 grounded citations and an incorrectly ordered
read inventory. A matched literal-Unicode comparison is next.
[Native outcome](../../../reports/2026-12-16-lfm3-qad-six-source-typed-final-native.md)

**16 December. Check whether disabling the tools fixes the QAD final.**
The 2,440-token history rendered the same reasoning. The lookup
appeared as visible markup in the final-only arm. It did not pass
the fixture schema. The next arm adds a native JSON schema.
[Measured one-setting comparison](../../../reports/2026-12-16-lfm3-qad-six-source-final-only-native.md)

**16 December. Test QAD with the actual six-file history.**
A single native continuation saw all six verified archived results,
used 2,440 input tokens, and called a region lookup with an empty
code. It produced no final answer. The final-only retest disables
tool calling after the same source history.
[Source-delivery evidence](../../../reports/2026-12-16-lfm3-qad-six-source-continuation-native.md)

**16 December. Compare QAD, Q6 and Q4 with the same native budget.**
QAD delivered a finished inventory answer in 23.56 s. It scored
9/10 frozen and 13/18 carried-stock, with an unknown-zero bug and
a source-format failure. Q6 reproduced those behavior scores only
in the separately isolated fenced draft after the capped reply.
Q4's reviewed draft had 6/10 frozen and 3/18 carried-stock.
[Full checkpoint comparison](../../../reports/2026-12-16-lfm3-qad-inventory-verified-effort-native.md)

**16 December. Confirm the actual LFM3 reasoning cutoff.**
The native sampler enforced 128 reasoning tokens and routed 554
characters separately. Both the format-only arm and the bounded
thinking arm still reached 1,024 output tokens. No final code
grade. The next settings comparison uses Q6_K.
[Effective budget and wire results](../../../reports/2026-12-16-lfm3-inventory-verified-effort-native.md)

**16 December. Give LFM3 1,024 tokens for the same inventory task.**
Both runs still ended at the output cap after about 63 seconds.
Visible reasoning started with a literal think tag and remained
unclosed while the reasoning field stayed empty. No answer reached
the code grader.
[Extended comparison and exact prefix audit](../../../reports/2026-12-16-lfm3-q4-bounded-inventory-extended-native.md)

**16 December. Run the frozen inventory prompt at 512 output tokens.**
All five Q4 responses hit the cap. First visible text came in
1.50 to 1.80 seconds and peak working set was 1.159 GiB. No code
score was awarded. The 1,024-token follow-up covers greedy and
sampled seed 74 before the candidate is judged on the task.
[Measured CPU profile and exact requests](../../../reports/2026-12-16-lfm3-q4-bounded-inventory-native.md)

**16 December. Verify the earlier typed source trials.** All six archived
Q4, Q6 and QAD source replies used the flat wrapper on b13016. That build
supports both wrappers, so the typed-source comparisons retain their
original interpretation. The next weighted Q6 case stays in the queue.
[Runtime and request evidence](../../../reports/2026-12-16-response-schema-version-audit.md)

**15 December. Verify the Q6 opening for the exact six-file case.**
The authored transport replay reproduced the earlier eager-3 opening hash
and its six tool returns. All 80 samples in the reviewed live window
cleared the 5 GiB physical RAM floor, but available commit peaked at
9.165 GiB against 12 GiB required. The Q6 native source grade remains
open. [Rehearsal and admission](../../../reports/2026-12-15-qwen4-or-lfm3-grounding-admission.json)

**15 December · locate the six-file bottleneck across four Q4 catalogs.**
Eager-3 reached exact source delivery in 66.73 seconds of request time.
The other catalogs took 102.75 to 132.36 seconds. All four supplied six
file bodies and used all 1,024 final tokens without visible text. The
archived controls justify holding the file phase fixed and comparing
the queued post-read reasoning cap and larger total output allowance.
[Comparative evidence](../../../reports/2026-12-15-six-file-completion-after-source-delivery.md)

**14 December · reopen the Q6 file case in HotRod's waiting window.**
The same reviewed 8K CPU f16 request can start with 5 to under 6 GiB
available RAM while HotRod stays prelaunch and has sufficient runway.
The new observer verified the prior zero-request closure and kept
the 1 GiB working-set ceiling. [Live admission and controls](../../../reports/2026-12-14-hotrod-admission-and-lfm3-file-handoff.md)

**14 December · queue the four Q4 coding arms behind Bolt 74B.**
The exact inventory and worker-pool prompts, quant, caps and sampler
match the prior setup. Registration replayed the eight requests
through a test transport and checked six terminal cases. The next
observer verifies Bolt's closure before starting the new 5.25 GiB
RAM admission window. [Verified handoff](../../../reports/2026-12-14-lfm3-inventory-pool-after-bolt74-registration.json)

**14 December · repeat admission for the Q6 six-file case.** The
8K CPU f16 profile with a 1 GiB working-set ceiling collected 139
samples while stock Qwen4 waited. The 4.40 GiB peak left the 5.0 GiB
entry condition unmet. The classifier ended the window at Qwen4's
27-minute cutoff. The Q6 linked-source verdict and the eight native
inventory and worker-pool comparisons stay open.
[Exact limits and closure](../../../reports/2026-12-14-lfm3-q6-stock-ple-window.md)

**14 December · execute the archived Q4 worker-pool draft in Node.**
The exact block scored **6/11**. It validates limits, then returns
undefined for valid work. The process hook detected an authored
unhandled rejection. The draft produced none because it started no
callbacks. The original 3,072-token reply remains output-limited.
[Windows Node evidence](../../../reports/2026-12-14-lfm3-worker-pool-draft-windows-node.md)

**14 December · grade completed Q4 invoice and JavaScript replies.**
The three invoice replies scored 9/15, 8/15 and 9/15 on the frozen
checks and 0/5 each on the held-out totals and helper contract. The
two exact JavaScript merge alternatives scored 4/8 and 0/8. These
archived answers left the queued native inventory and worker-pool
comparison open. [Invoice replay](../../../reports/2026-12-14-lfm3-q4-complete-invoice-helper-wasi.md)
· [JavaScript replay](../../../reports/2026-12-14-lfm3-merge-frozen-quickjs.md)

**14 December · close the generic invoice admission window.**
Four of 597 isolated samples cleared the RAM, commit and disk checks.
The arm requires two consecutive qualifying samples and did not load.
The typed arm remains untried. The earlier natural request was visible
in **4.172 s**, then reached its **3,072-token** output limit at around
**11.42 tok/s** without a complete two-file JSON result. The timed
batch-one Q4 successor has started admission.
[Exact terminal and next case](../../../reports/2026-12-14-lfm3-invoice-format-admission-terminal.json)

**14 December · replay the QAD natural invoice arm.**
The original **245-token** request ran in the owned 8K CPU slot.
The reply matched the archived visible text byte for byte and reached
the **3,072-token** limit in **273.20 s**. The generic JSON arm advanced
to admission, ahead of the typed two-file arm.
[Native outcome and queue evidence](../../../reports/2026-12-14-hotrod-compiler-working-set-and-lfm3-dispatch.md#lfm3-execution)

**14 December · register one Q6 file-grounding case at 1 GiB resident.**
The separate observer waits for **5.0 to under 6.0 GiB** available RAM.
It keeps one owned Job, the same six-file opening and the standard
hardware and runtime stops. It can run while Qwen4 is still prelaunch.
[Live registration and controls](../../../reports/2026-12-14-lfm3-q6-file-gap-registration.md)

**14 December · compare native code instructions and output limits.**
The live successor has four arms across the original and source-only
instructions and the 3,072- and 4,096-token caps. Both frozen prompts
and all sampling controls stay fixed. It follows the six batch
comparisons. [Pinned plan](../../../reports/2026-12-14-lfm3-inventory-worker-native-registration.md)

**14 December · recover inventory and worker-pool draft behavior.**
A later inventory block closed at **158.781 s** and passed all ten
frozen checks and all 36 transaction checks. The first block passed
**2/10** frozen checks. The worker-pool block validated five limits
and produced no callback results. Track complete source-only delivery
with a native repeat. [Exact grades](../../../reports/2026-12-14-lfm3-inventory-and-worker-pool-drafts.md)

**14 December · check TTL/LRU drafts across eight archived runs.**
The two Q6 residency profiles closed the same malformed first fence.
Only Q4 thinking off with the publisher sampler produced a runnable
draft. It passed **4/34**, failing all 30 operation traces. The eight
original final-answer outcomes retain their recorded limits.
[Per-profile comparison and RAM measurement](../../../reports/2026-12-14-lfm3-ttl-archived-drafts-and-ram.md)

**14 December · count the original prefill chunks.**
The 89-token cold histories used **32, 32, 25** new tokens per chunk.
Warm replay reused 45 tokens and processed **32, 12**. Both packages used
the same token vector. Additional batch-size 1 and 45 comparisons are
queued behind the invoice-format observer.
[Native log audit and next experiment](../../../reports/2026-12-14-lfm3-awake-prefix-batch-boundaries.md)

**14 December ? recover TypeScript and test the mixed-field cases.**
The ledger now selects the original **23/26** for Q4 thinking off.
The exact archived source passed **12/14** new runtime checks and
exported neither pagination symbol. It accepted an unsafe integer
string and a fractional page size. The original strict TypeScript
compile emitted two TS1005 diagnostics.
[Comparison and evidence](../../../reports/2026-12-14-pagination-mixed-field-holdout-wasi.md)

**14 December ? queue the three QAD invoice formats.** Natural,
generic JSON and typed JSON share the original prompt, working-set
limit and budgets. The dedicated observer waits for the awake and
linked-file trials. Native finals and behavior grades remain
pending. [Qualified observer](../../../reports/2026-12-14-lfm3-qad-invoice-format-registration.json)

**14 December ? QAD invoice revision diagnostics.** Two complete
drafts passed **15/15** frozen checks. The first used two named fences
and closed at **139.093 s**. The second was a two-file JSON map inside
prose and closed at **186.297 s**. Both bypassed the required shared
money helper. The reply ended at its original output cap. Compare
the same native QAD request with generic and typed JSON constraints
after the pending awake and linked-file trials.
[Exact draft and control evidence](../../../reports/2026-12-14-lfm3-invoice-draft-wasi-comparison.md)

**14 December · audit the closed SQLite drafts.** The three natural
streams produced 39 fully fenced attempts. QAD's twelfth draft
passed 8/20 by returning one interval per resource. Its subsequent
drafts fell back to zero. The three grammar-constrained replies
ended normally and each passed zero of the frozen SQLite fixtures.
[Isolated draft comparison](../../../reports/2026-12-14-lfm3-sql-draft-wasi-comparison.md)

**13 December · restore the package comparison.** The earlier
window closed at 5.17 GiB available against 5.25 GiB required and
sent zero requests. A fresh observer waits for the current Qwen4
cache comparison. It carries forward the QAD awake control and
all twelve QAD, Q4 and Q6 file-tool workflows.
[Verified handoff](../../../reports/2026-12-13-lfm3-after-current-qwen4-cache-registration.md)

**13 December · restore the pending Q6 file run's RAM check.** The
primary observer continued sampling after the smaller observer
exited. A new live observation saw the `nvidia-smi` child and resumed
sampling when it exited. Both queue entries preserve their original
memory requirements. [Process and admission evidence](../../../reports/2026-12-13-lfm3-priority-telemetry-observer-recovery.json)

**13 December ? close the post-trim 1 GiB file trial at admission.**
The 5.03 GiB post-review snapshot met the 5 GiB floor. The authoritative
launch snapshot was 4.84 GiB, so no model process or request started.
[Verified terminal admission](../../../reports/2026-12-13-lfm3-q6-ws1-after-trim-admission-closeout.json)

**13 December ? repeat the 1 GiB file-test admission.** The first
guarded file-tool attempt returned to the queue before native review.
A measured trim of three idle lab watchers recovered a brief window
above 5 GiB. The same Q6 eager file case is registered with the original
native floor and fresh pre-review memory evidence.
[Admission and memory samples](../../../reports/2026-12-13-compact-idle-waiter-trim-and-lfm3-retry.json)

**13 December ? distinguish discovery from source use.** Both deferred
Q4 routes discovered the file reader before requesting `AGENTS.md`.
All references arrived in order over the four archived runs, but no
response finished normally. The next separate Q6 eager route uses the
previously qualified 1 GiB working-set tier.
[Verified file routes](../../../reports/2026-12-13-lfm3-deferred-root-route-exact-recheck.json)
? [Q6 scoped test](../../../reports/2026-12-13-lfm3-q6-ws1-file-grounding-gap-registration.json)

**13 December update.** The next matched QAD, Q4 and Q6 file-tool job
has a renewed serial handoff. All four authored tool routes preserved
their exact opening requests when rechecked with stricter read evidence.
The native comparison waits for the compact Qwen output-limit lane.
[Exact registration and test conditions](../../../reports/2026-12-13-lfm3-file-tool-after-q4-rebind.json)

**13 December ? archived frozen-coding delivery.** The CPU8K Q4
thinking-off profile began all twelve answers within a minute. Only
three completed, and the two full isolated verdicts had zero full
passes. Nine reached the 3,072-token output ceiling.
[Original stream and behavior counts](../../../reports/2026-12-13-frozen-coding-visible-delivery.md)

**13 December · check source placement and thinking mode.**
The same source packet preserves 12,799 matching leading tokens when
thinking switches, while moving the changed file from the middle to the
end raises edit-prefix overlap from 6,301 to 12,572 tokens. These are
vocabulary measurements. Actual warm reuse and revised-source accuracy
need a native run.
[Exact frames and tokenizer results](../../../reports/2026-12-13-source-order-cross-vocabulary.md)

**13 December · ready the answer-budget follow-up.** For a package that
obtains all six sources but leaves the final empty at the original cap,
compare a 256-token reasoning ceiling with a separate 2,048-token total
output allowance. The frozen tool requests stay identical up to the six
exact returns. Two offline replays proved the first change occurs on
the 2,440-token final request. A second serial observer is live behind the
matched package trial. Native grades are pending.
[Rehearsal and admission receipt](../../../reports/2026-12-13-lfm3-final-budget-activation-queue.json)

**13 December · compare all three packages on live file-tool delivery.**
The next serial observer follows the compact Qwen context comparison.
After the QAD awake-history check, it runs eager and deferred tool
discovery with 3 and 16 tools on each package. Files start outside the
prompt. The review counts exact tool returns acknowledged in later turns
and scores facts, citations and strict JSON only for completed original
finals. Rechecking the **32** archived Q4 request and stream pairs
verified that all four arms read the entry point first and delivered all
six exact sources. All four original finals reached the 1,024-token cap.
The next matched run tests whether package choice improves answer delivery
after successful reads. All four offline rehearsals matched the archived
cold request hashes. Native admission needs 5.25 GiB available RAM.
[Archived wire review and queue](../../../reports/2026-12-13-lfm3-matched-package-real-tools-queue.json)

**13 December · bind the QAD package to its own checklist evidence.** Liquid AI identifies QAD Q4_0 as a separately trained distillation checkpoint. The original two QAD finals came from an 8K CPU slot and each contained the six exact supplied file bodies. Both score **3/9 facts**, with **1/8** and **0/8** grounded citations. Its independent isolated SQLite answer scores **0/20**. The QAD checklist tracks these outcomes and its open awake cache, live file, context, editor and held-out checks. This is a review of archived responses. The repository-based roster count stays at 58. [Archived response verification and open checklist](../../../reports/2026-12-13-lfm3-qad-checkpoint-evidence.json) [Liquid AI's pinned model card](https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/blob/cd0c74c575b5c416f3011b5b4c298077f26ca8c2/README.md#qad-q4_0-gguf)

**13 December · QAD awake cache comparison queued.** All **11** serialized tokenizer fields and all **287** tensor names and shapes match across the installed Q4, Q6 and QAD packages. The third package can use the same 89-token fixture, CPU f16 KV, 8K slot and 1.25 GiB resident ceiling. The live trial requires **5.25 GiB** available RAM. During the passive checks, Windows peaked at **3.58 GiB** available. Six verified lab waiters totaled at most **35.5 MiB** private resident or **73.2 MiB** summed working set. Closing all six would still leave the host short of admission. No processes were terminated or trimmed. The exact source and configuration findings are reflected in the Qwen3 and LFM3 roster checklists. The QAD preflight sent zero native requests. [Exact preflight and passive samples](../../../reports/2026-12-13-lfm3-qad-cache-preflight-and-owned-ram.json)

**13 December · same awake history gives different results with Q4 prefix reuse.** The Q4 and Q6 runs used a single 8K slot, CPU f16 KV, a 1.25 GiB resident ceiling and idle sleep disabled. Every scored request used the same 89-token render and token IDs. Q4 recovered the label in **2/2** full replays and returned `UNKNOWN` in **2/2** replays that reused 45 tokens. Q6 recovered it in **4/4**, including both with reuse. Q4 cached prefill took **0.478–0.583 s** versus **1.006–1.055 s** for full prefill. Q6 calls ended in **5.063–5.906 s**. All eight setup replies were exact `READY`. For this fixture, Q4 without reuse is a reproducible workaround. General file recall and the internal cause remain open. [Matched request, token and closure evidence](../../../reports/2026-12-13-lfm3-awake-prefix-cache-matched-quants.json)

**13 December · Q4 quoted-label prompt scores 3/4.** Rephrasing the opening message, quoting the label and requesting exact retention changed the warm and resent prompt from 81 to 89 tokens. The warm request reused 45 tokens and returned `UNKNOWN`. The exact same 89-token request after sleep reused zero and returned `linen-mango-cedar`. The omission control still returned `UNKNOWN`. The original Q4 wording failed both label requests. This variant changes the first message in three cases. A cache-on/off test while awake can check whether the warm/wake difference reproduces with the same 89-token input. The endpoint shut down cleanly with the same Windows stopping records. [Quoted-history receipt](../../../reports/2026-12-13-lfm3-q4-quoted-idle-history.json)

**13 December · matched LFM3 Q4 and Q6 idle-history test.** At the same 1.25 GiB resident ceiling, 8K single slot, f16 CPU KV and 30-second idle timer, Q6 passed **4/4** and Q4 passed **2/4**. Only the native model path and alias changed. With the same prompts, Q6 recovered the exact label both warm and after sleep. The warm request reused **37 of 81** tokens. After sleep it started with zero cached tokens and returned the label in **6.906 s**. The omitted history returned `UNKNOWN`. Q6 reproduced its four passes at 1.0 GiB. Both Jobs closed with two native sleep/wake cycles and unchanged Windows stopping records. [Matched receipts](../../../reports/2026-12-13-lfm3-q4-q6-matched-native-idle-history.json)

**13 December · LFM3 Q6 wakes twice and passes 4/4 exact history controls.** At 8K with f16 CPU cache and a 1.0 GiB resident ceiling, the 30-second idle timer brought sampled process RSS down to **7.32 and 7.61 MiB**. A warm request reused **37 of 81** input tokens and returned the exact label. The post-sleep request with that same history reused **0 of 81**, reconstructed it, and returned the label in **8.062 s**. The post-sleep request without the history returned `UNKNOWN` in **3.531 s**. Minimum sampled available RAM was **3.38 GiB**, the Windows stopping records were unchanged and the Job closed. The earlier Q4 run passed **2/4** at a different 1.25 GiB ceiling. Keep the equal-ceiling comparison open. [Native receipts](../../../reports/2026-12-13-lfm3-q6-ws1-native-idle-and-history.json)

**12 December · quoted label admission.** The follow-up changes only
the registration wording. The same follow-up question, omission, sampler,
build and cache settings were pinned. The scope peaked at **3.082 GiB**
against **5.25 GiB** available RAM and sent zero model requests. Quoted wording
and higher weight precision both remain open.
[Admission evidence](../../../reports/2026-12-12-lab-idle-ram-audit-and-next-lane.json)


**12 December · confirm the earlier marker reached the model.** All four
offline render bytes match the native hashes after restoring the model's
BOS marker. Both full-history prompts contain the earlier label and READY
turn. The omission includes neither. The Q6 repeat deferred before load
at **3.709 GiB** available against **5.25 GiB** required, with zero
native requests. [Exact render and Q6 admission](../../../reports/2026-12-12-lfm3-idle-history-render-and-q6-admission.json)


**12 December · native idle wake and supplied history.** The 8K CPU f16
profile with a **1.25 GiB** resident cap and **30 s** idle timer lowered
process working set from about **1.23 GiB** awake to **21–22 MiB** asleep.
Two normal chat requests woke the same process and reused **zero** prompt
tokens. With warm history, the model reused **37 of 81** tokens and replied
UNKNOWN. Resending the identical history after wake also returned UNKNOWN.
The no-history control correctly returned UNKNOWN. This run passes basic
unload and wake and fails supplied-marker recall. Confirm the same synthetic
packet with Q6, then compare an explicit quoted source marker separately.
[Exact output, memory and native event evidence](../../../reports/2026-12-12-lfm3-q4-native-idle-wake-and-history.json)


**12 December · original Q6 and QAD SQL grades.** Both constrained replies scored **0/20** in the existing isolated fixtures. SQLite rejected every Q6 fixture near `But`, where its explanation begins, and every QAD fixture near the period in its placeholder. With the earlier Q4 grade, all three matched lexical-envelope replies now have isolated outcomes. [Original reply pins and behavior grades](../../../reports/2026-12-12-lfm3-q6-and-qad-original-sql-isolated.json)

**12 December · physical residency and correctness.** At a **1.25 GiB** cap, Q4_K_M reached **16.94 tok/s** with **1.23 GiB** peak sampled residency. It produced the same **11,976 visible characters** as the earlier **4 GiB** cap and reached the same **3,072-token** limit. At **1 GiB**, the matched prompt decoded at **2.35 tok/s** through the deadline. OS residency between runs was uncontrolled. The separately constrained Q4 response scored **0/20** in isolation, with every fixture reporting a syntax error at its trailing prose. [Matched residency evidence](../../../reports/2026-12-12-lfm3-q4-sqlite-1p25-gib-closeout.json) · [Isolated Q4 grade](../../../reports/2026-12-12-lfm3-q4-whole-sql-and-idle-followups.json)

**12 December · all six matched SQLite inference runs closed.** QAD-Q4_0's natural replay hit **3,072 tokens in 234.31 s**. It returned the same **12,919 visible characters** as its earlier run, with 15 fenced drafts and no final query. The QAD grammar arm stopped at **527 tokens in 32.17 s**, but its draft contains a `WHERE ...` placeholder and its answer ends in prose. All three grammar arms passed lexical matching and failed the SQL-only contract at the matched 1 GiB ceiling. The isolated behavior grades remain open. [QAD pair and full cohort closure](../../../reports/2026-12-12-lfm3-qad-sql-envelope-closeout.json)

**12 December · verified shared Q6 invoice grade.** Generic JSON and the typed file map returned the same Python. The shared source passed **10/15** checks. All four invoice calls returned `None`, and Boolean quantity validation failed. All seven standalone rounding checks passed. Both delivery formats retain their own native results and share this code grade. [Isolated result and exact response pins](../../../reports/2026-12-12-lfm3-shared-invoice-format-isolated.json)

**12 December · Q6 SQLite grammar result.** Q6_K stopped normally after **468 tokens in 281.69 s**. The lexical matcher passed and the exact reply failed SQL-only format. The final semicolon follows an explanation, while the initial query would filter out every valid interval. Q4_K_M also failed SQL-only format under this grammar, in **177.02 s**. Both Jobs closed cleanly. The unchanged Q6 reply is available for isolated grading, and the matching QAD-Q4_0 natural request has started. [Exact Q6 reply and QAD dispatch](../../../reports/2026-12-12-lfm3-q6-sql-envelope-complete-and-qad-dispatch.json)

**12 December · Q6 grammar also allows prose.** The first draft subtracts two equal window counts and then requires the difference to be one. Every valid interval would be excluded by that condition. The model starts describing a revision in prose after the query. The exact prefix and request are preserved. The native run and the grade for the final answer remain open. [Live source review](../../../reports/2026-12-12-lfm3-q6-sql-envelope-draft-review.json)

**12 December · Q6 SQLite deadline reproduced.** The natural replay closed four distinct draft queries and never returned a final. Every one of its **7,849 visible characters** matches the corresponding archived answer prefix. At this ceiling Q6 reached **1,985 tokens at 1.66 tok/s**, while Q4 reached **2,816 at 2.35 tok/s** on the same prompt. Neither natural replay can be scored as a finished query. The Q6 grammar arm started after clean Job closure. [Q6 replay and handoff](../../../reports/2026-12-12-lfm3-q6-natural-sql-replay-and-grammar-start.json) · [Q4 matched replay](../../../reports/2026-12-12-lfm3-q4-natural-sql-replay-and-grammar-start.json)

**12 December · Q6 SQLite replay and Q4 isolation.** The Q6 natural replay matched the earlier 1 GiB answer through **3,791 visible characters** at **579.06 s**. It had produced four separate SQL drafts and was still streaming. The Q4 constrained answer is pinned for an isolated SQLite grade using the entire reply, including the prose. That worker follows the 1.25 GiB comparison. Bolt E4B's frozen coding pair follows the grade. [Exact stream and serial registrations](../../../reports/2026-12-12-lfm3-sql-isolation-and-bolt-e4b-frozen-code-queue.json)

**12 December · Q4 lexical SQLite control closed.** The constrained reply stopped normally after **436 tokens** in **177.02 s**. It satisfied the lexical form. The exact answer ends with prose about sorting and grouping, so it fails the SQL-only contract. The original bytes are preserved for the isolated check. The serial controller advanced to the Q6_K natural replay on the same **120-token** render. [Exact final, source review and Q6 dispatch](../../../reports/2026-12-12-lfm3-q4-sql-envelope-complete-and-q6-dispatch.json)

**12 December · lexical SQLite constraint still permits prose.** The live Q4 request carries the pinned single-query grammar. Its visible reply starts with `SELECT` and then writes a prose revision. The apostrophe in that prose opens a quoted region, so the following semicolon does not trigger the grammar's statement terminator. A standalone control reproduces this lexical allowance. The native result and isolated SQLite grade remain pending. [Exact wire prefix and lexical control](../../../reports/2026-12-12-lfm3-q4-sql-grammar-prose-prefix.json)

**12 December · Q4 natural SQLite replay closed.** At **1 GiB** resident the request reached **1,200 s** after **20** fenced SQL drafts, **18** distinct. The final recorded native counter was **2,816 tokens at 2.35 tok/s**. The incomplete answer matches the archived 4 GiB stream through the replay's last visible character. The next Q4 request is live with the single-query grammar on the same **120-token** render and the same launch arguments. [Exact deadline and constrained dispatch](../../../reports/2026-12-12-lfm3-q4-natural-sql-replay-and-grammar-start.json)

**12 December · exact natural SQLite comparison across caps.** Verified the same launch arguments, model file, 120-token render and request controls apart from alias. The earlier 4 GiB ceiling allowed **15.57 tok/s** and hit the 3,072-token output limit. The 1 GiB reply matched the archived code-draft stream through **9,557 visible characters** at the snapshot. A 1.25 GiB replay follows the queued Qwen4 comparison if at least **5.25 GiB** is available. [Cross-cap evidence](../../../reports/2026-12-12-lfm3-q4-1gib-vs-4gib-sqlite.json)

**12 December · natural SQLite replay.** The same 120-token input and 1 GiB profile reproduced the earlier Q4 stream through **4,611 visible characters**. At **454.44 s** the replay was still revising its answer. The lexical grammar comparison follows. The snapshot carries no SQLite behavior score. [Exact prompt, prefix and ledger handoff](../../../reports/2026-12-12-lfm3-sql-prefix-and-idle-adoption-queue.json)

**12 December · matched Q4 invoice isolated grade.** The original two-file JSON scored **9/15** on all frozen checks. All seven rounding-helper cases passed. All four invoice calculations failed because `Decimal` was undefined. Two quantity checks failed with a `NameError` and a `TypeError` instead of `ValueError`. The original, byte-preserved reply retains its valid JSON format result. [Isolated result and exact response pins](../../../reports/2026-12-12-lfm3-q4-invoice-grade-and-native-matrix-preview.json)

**12 December · both invoice format controls closed.** The typed schema gave the same exact API text and Python source as generic JSON. Both stopped normally at **588 generated tokens**, at **350.14 s** and **353.49 s** respectively. Both carry the same missing return and tax defects. The preserved code still needs its isolated behavior grade. One exact source grade can apply to both native attempts because their two file values are byte-identical. [Paired closeout and additive ledger preflight](../../../reports/2026-12-12-lfm3-q6-closed-invoice-format-pair.json)

**12 December · generic JSON delivered both files.** With the identical **245-token** prompt, Q6_K returned a valid map containing `money.py` and `invoice.py` in **353.49 s**. Both strings parse as Python. `invoice_total` rounds each line, ignores the tax argument and ends without a return. Ten comments discuss the missing implementation. This fixes the earlier reply's delivery failure. The unchanged code still needs its isolated behavior grade. The typed-schema arm has sent the same prompt. [Terminal response, source review and next arm](../../../reports/2026-12-12-lfm3-q6-generic-json-invoice-closeout.json)

**12 December · matched coding closeout.** At the same 1 GiB CPU working-set ceiling, QAD-Q4_0 spent its full 3,072-token allowance on each of Python, invoice and SQLite. The three runs took **243.19 s**, **257.88 s** and **252.66 s**, respectively. The invoice stream began as a file map but had unescaped quotes in the `invoice.py` value. SQLite closed **15** SQL fences, starting with an incorrect query that the model rejected. None of the three produced a complete answer for the behavior grader. The input renders matched Q4_K_M and Q6_K byte for byte. QAD uses separately distilled weights. The next SQLite comparison holds the prompt fixed and varies the output constraint, then checks whether the returned query actually works. [Exact requests, stream and clean Job closeout](../../../reports/2026-12-12-lfm3-qad-matched-three-coding-closeout.json) · [Six-arm SQLite comparison](../../../reports/2026-12-12-lfm3-sql-revision-loop-and-envelope-preflight.json)

**12 December.** QAD-Q4_0 reached the full **3,072-token** output cap on the matched Python prompt in **243.19 s**, at **12.78 tok/s** for the complete generation interval. The fenced stream has no complete source answer or behavior grade. Q4_K_M and Q6_K had each reached the whole-request deadline on this prompt at the same 1 GiB cap. QAD then dispatched the exact **245-token** invoice case. [Terminal stream and next request](../../../reports/2026-12-12-lfm3-qad-ttl-output-limit-and-invoice-dispatch.json)

**12 December.** QAD-Q4_0's first Python sample reported **17.54 tok/s** cumulative and about **2,491 process page faults/s**. Later in the same request, the cumulative rate was **13.99 tok/s** and the observed faults increased to about **237,426/s**, with the total working set still capped. Q6_K measured **1.83 tok/s** and about **583,092 faults/s** at the same ceiling in a separate run. All three windows recorded zero E: drive reads. The samples show why early speed can overstate full-run speed. [Bound paging windows](../../../reports/2026-12-12-lfm3-qad-matched-ttl-paging-window.json)

**12 December.** Q4_K_M's SQLite stream reached the **1,200 s** deadline with **19** closed SQL fences and no final answer. The last native counter was **2,750 tokens at 2.30 tok/s**. All three Q4 requests have terminal dispositions, and the owned backend closed with the same monitored Windows events. QAD-Q4_0 passed fresh admission and started the exact **178-token** Python render at the same **1 GiB** ceiling. Its binary was fully verified. QAD is a separately distilled checkpoint. [Closed Q4 cohort and QAD dispatch](../../../reports/2026-12-12-lfm3-q4-closed-and-qad-matched-dispatch.json)

**12 December.** On the same SQLite prompt, Q4_K_M closed its first SQL fence at **51.38 s**. The query groups on the original interval endpoints, so overlapping rows remain separate. The model explicitly rejected that draft and streamed more revisions. At the sampled **847.05 s** it had closed **16** SQL fences and sent no final stop. Added a paired native comparison for Q4_K_M, Q6_K and QAD-Q4_0 using one admitted resident ceiling and the same prompt, token cap and deadline. The only request change in each pair is the SQLite response envelope. Its native grammar parses, and the standard frozen grader remains the test for executable behavior. [Stream and preflight](../../../reports/2026-12-12-lfm3-sql-revision-loop-and-envelope-preflight.json) · [Grammar](../../../experiments/coding/sqlite-single-query-envelope.gbnf)

**12 December.** The matched 1 GiB Q4_K_M invoice returned exact two-file JSON in **147.86 s** with **347 generated tokens**. Both delivered files parse. `invoice.py` uses two unimported decimal symbols and rounds each line before summing. Its non-integer branch can raise the wrong error. Q6_K took **420.67 s** on the identical render and failed the raw JSON contract. The Q4 answer now awaits its own frozen behavior grade in isolation. [Q4 source review](../../../reports/2026-12-12-lfm3-q4-invoice-exact-json-source-review.json) · [Grade and matrix queue](../../../reports/2026-12-12-lfm3-invoice-grade-and-eight-row-matrix-queue.json)

**12 December.** At the matched **1 GiB** ceiling, Q4_K_M and Q6_K both exhausted the **1,200 s** Python deadline. They received the byte-identical rendered prompt. Q4_K_M generated **2,739** tokens at its last native progress line (**2.29 tok/s**). Q6_K reached **2,176** tokens (**1.82 tok/s**). Both streams begin with a Markdown fence and lack a terminal source answer. Available standby residency across the separate launches was uncontrolled. Q4_K_M released the slot, then started the **245-token** invoice request. [Exact paired deadline records](../../../reports/2026-12-12-lfm3-matched-q4-q6-ttl-deadlines.json)

**12 December.** The same frozen Q6_K TTL/LRU prompt reached **13.18 tok/s** with a 2 GiB resident ceiling. It exhausted **3,072 output tokens** in **235.09 s**, leaving no complete Python grade. The original invoice answer's unchanged extracted files passed **7/15** behavior checks, while the original output failed the required JSON format. Q4_K_M is now running at the matched **1 GiB** ceiling and QAD-Q4_0 follows. The two Q6_K output-format controls are registered behind the Qwen4 Continue and Bolt diagnostic scopes. [Q6 results](../../../reports/2026-12-12-lfm3-q6-2gib-output-cap-and-invoice-grade.json) · [Serial recovery](../../../reports/2026-12-12-lfm3-qwen4-serial-recovery-and-compact-storage-route.json)

**12 December.** LFM3 Q6_K completed the two-file invoice in **420.67 s** with a normal stop and **746 generated tokens**. The raw answer used two literal update blocks and failed the required JSON format. No structured tool call was recorded or executed. The recovered Python bodies parse. Inspection found rounding before conversion to cents, an unbound Decimal name and a nonzero tax factor missing the leading one. A matched generic-JSON and exact-file-map pair is registered. The unchanged extracted source is also queued for isolated diagnosis. The **120-token** SQLite case started next. [Exact invoice reply and SQLite handoff](../../../reports/2026-12-12-lfm3-q6-invoice-tool-markup-source-review.json)

**12 December.** Prepared a three-way invoice format test with identical messages, sampler and token limits. Offline checks compared unconstrained output, a generic JSON object and a typed map requiring exactly two filename keys with string values. The typed shape rejects the missing-file, extra-file, non-string, metadata-wrapper and tool-echo controls. Both archived LFM3 Q4 replies already passed the typed shape and scored **9/15** and **8/15** for behavior. Use the native constraint if the new precision misses file-map delivery. Keep semantic grading separate. [Wire controls and prior behavior scores](../../../reports/2026-12-12-lfm3-frozen-invoice-response-format-preflight.json)

**12 December.** The first LFM3 Q6_K TTL/LRU attempt reached its **1,200 s** deadline at **1 GiB** resident. First visible text arrived at **3.81 s**. The stream ended with **8,609 visible characters**, no completion marker and no executable grade. The last native progress line counted **2,176 generated tokens** at **1.82 tok/s**. The prefix starts with a Markdown fence, which violates the requested source-only format. The **245-token** two-file invoice is now running on the same model. [Deadline and invoice handoff](../../../reports/2026-12-12-lfm3-q6-compact-first-ttl-terminal.json)

**12 December.** The active **1 GiB** LFM3 Q6_K TTL/LRU run held **1.83 tok/s** through the sampled window. It incurred about **583,000 process page faults/s**. Windows recorded about **0.91 page reads/s** and the E: volume recorded **zero logical read bytes** across the sample. The same weights previously decoded **12.68 tok/s** at a **2 GiB** ceiling on a different typed-source workload. A same-prompt repeat is registered with **2.0, 1.5 or 1.25 GiB** resident, depending on fresh admission. [Native counters](../../../reports/2026-12-12-lfm3-q6-low-residency-decode-counters.json) ? [Same-prompt retry](../../../reports/2026-12-12-lfm3-q6-ttl-higher-residency-registered.json)

**12 December.** Qwen4's six-minute Continue retry deferred before opening the workbench. **31** samples peaked at **5.30 GiB** available, below the **7.0 GiB** gate. The installed LFM3 precision comparison selected the same **1.0 GiB** resident ceiling for its three arms. Q6_K passed native admission at **5.35 GiB** available and sent the **178-token** TTL/LRU request with thinking off. Its single **8K CPU f16** slot reserved **101 MiB** of attention KV and **0.61 MiB** of recurrent state. The same Python, two-file invoice and SQLite prompts are registered for Q4_K_M and QAD Q4_0, subject to fresh admission. [Admission, exact prompt and launch evidence](../../../reports/2026-12-12-qwen4-retry-deferred-and-lfm3-q6-precision-dispatched.json)

**12 December ? recover the precision comparison status.** The earlier 8K CPU code attempts for LFM3 Q4_K_M and Q6_K stopped when the VRAM telemetry query failed. Their last valid readings were **6,141 and 6,153 MiB** free. Both owned Jobs exited. Q6 started listening but the controller recorded no coding requests and its postflight event query timed out. QAD never launched. All three precision coding arms need fresh native requests with the same frozen fixtures and verified history. The completed typed-source Q6 and QAD results still stand. [Audited native receipts and open arms](../../../reports/2026-12-12-lfm3-three-precision-coding-interruption-audit.json)

## Matched three-precision source replay

All six exact source bodies and the same typed schema reached each comparable final turn. The CPU slot remained 8K with f16 K/V and a two GiB resident ceiling. These replays assess answering from sources already returned by tools.

| Weight | Eager facts and citations | Eager time | Deferred facts and citations | Deferred time |
|---|---:|---:|---:|---:|
| Q4_K_M | 5/9, 1/8 | 45.17 s | 3/9, 1/8 | 71.84 s |
| Q6_K | 5/9, 3/8 | 47.00 s | 3/9, 1/8 | 67.78 s |
| QAD Q4_0 | 3/9, 1/8 | 59.95 s | 3/9, 0/8 | 76.33 s |

QAD passed the wire field-and-type schema in both cases and failed both fuller task rubrics. Its compact admission held at **7.47 GiB** available RAM with peak process residency of **1.20 GiB** and a minimum sampled host availability of **5.76 GiB**. The full CPU Job closed with unchanged monitored events. Q6_K is the best of these three for exact grounded answers on this fixture. Higher-precision coding, actual autonomous file retrieval under these quants and held-out seeds remain open. [QAD exact matched replays](../../../reports/2026-12-10-lfm3-qad-q4-0-typed-source-replay.json) · [Q6_K](../../../reports/2026-12-10-lfm3-q6-k-typed-source-replay.json) · [Q4_K_M](../../../reports/2026-12-10-lfm3-typed-source-answer-replay.json)

The three-way frozen code test is queued after the current architecture controls. Use the same **8K f16 CPU slot**, **2 GiB** residence ceiling, **3,072-token** output budget and 1,200-second deadline per request. Each quant gets the same unchanged TTL/LRU, multi-file invoice and SQL-islands prompts with thinking off. Grade every complete unchanged answer in isolation before choosing precision for code.

**10 December · Q6_K closes the matched source replay.** The 8K CPU Job closed with both serialized final prompts byte-identical to Q4_K_M, all six source bodies present, and unchanged monitored events. Q6_K completed both typed replies. In the eager history it kept **5/9 facts**, raised grounded citations from **1/8 to 3/8**, and took **47.00 s** versus **45.17 s**. The deferred history stayed at **3/9 facts and 1/8 citations**, taking **67.78 s** versus **71.84 s**. Neither passed the task rubric. Q6_K peaked at **1.54 GiB** resident with **101 MiB** of CPU attention buffers. [Q6_K native evidence](../../../reports/2026-12-10-lfm3-q6-k-typed-source-replay.json) · [Q4 control](../../../reports/2026-12-10-lfm3-typed-source-answer-replay.json)

The QAD Q4_0 weight passed its full transfer hash. The first comparison deferred before loading at **7.84 GiB** against **8 GiB**. The completed retry above changes admission to **7 GiB** and retains the 2 GiB working-set ceiling, 3 GiB running floor and exact Q4 prompt pair. [Transfer and first refusal](../../../reports/2026-12-10-lfm3-qad-q4-0-verified-preload.json)

**Next precision comparison.** Publisher Q6_K uses **1,427,638,304 bytes**, and the separate QAD Q4_0 variant uses **1,049,615,680 bytes**. Both retain the measured template and tokenizer scalar fields in their GGUF prefixes. Compare the two archived typed final turns with the same runtime, 8K slot, CPU f16 cache, output limit and two GiB working-set ceiling. Q6 tests higher precision at the same trained release. QAD adds the publisher's quantization-aware training choice. The exact native prompt and sent requests determine what remains comparable. [Verified publisher variants and storage requirements](../../../reports/2026-12-10-lfm3-official-quantization-variants.json)

**10 December · enforce the requested response types.** Two fresh 8K CPU replays use the exact same native prompt bytes as the generic-JSON controls, including all six returned source bodies. Both finish and satisfy the submitted field-and-type schema. The eager history scores **5/9 facts and 1/8 grounded citations** in **45.17 s**. The deferred history scores **3/9 and 1/8** in **71.84 s**. Both inventories and null absence citations fail the frozen rubric. The generic JSON peers echoed a file with zero credited facts. Typed output helps deliver an answer with the requested fields. The source and claim checks remain essential for coding. [Two exact typed responses and paired evidence](../../../reports/2026-12-10-lfm3-typed-source-answer-replay.json)

**10 December · exact publisher-sampler invoice grade.** The unchanged two-file answer passed **8/15** frozen checks in the confined runner. It passed all seven standalone rounding cases and the empty invoice. Three ordinary invoices and four quantity cases failed because the implementation called `get` on a string. The existing same-quant greedy answer passed **9/15** under the same rubric. Both are incomplete implementations. The latent unbound decimal name and in-loop rounding remain separate source-review findings. [Isolated receipt and response pins](../../../reports/2026-12-10-lfm3-publisher-invoice-isolated.json)

**10 December · publisher sampling with bounded thinking.** Temperature 0.1, top-k 50 and repeat penalty 1.1 left TTL/LRU and SQLite at the 3,072-token completion limit. With thinking off, the invoice produced both files in **18.81 s**. Both Python strings parse, but `invoice.py` references unbound `Decimal` and rounds inside the line-item loop. All three thinking-on cases exhausted the native 256-token reasoning limit and then the full output limit. Both CPU Jobs closed cleanly. The exact invoice is preserved for isolated grading. [All six cases, effective settings and source review](../../../reports/2026-12-10-lfm3-publisher-sampling-capped-reasoning.json)

**10 December · JSON mode completed by echoing a file.** In both 8K CPU replays, disabling future tools and thinking preserved the six exact source returns. Without a grammar, both requests ran to the 1,024-token ceiling without a final. Generic JSON completed in **35.49 s** and **47.63 s** using **180 generated tokens** in each. Both visible objects exactly match a previously returned `path` and `content` object, failing the requested schema, all nine facts and all eight grounded citations. The queued typed-schema test uses only the question's field names and types. [Exact response and render receipts](../../../reports/2026-12-10-lfm3-final-only-vs-json-object.json) · [Pinned server schema interface](https://github.com/ggml-org/llama.cpp/blob/fac2b1567e5ad734819fb2d30287d7e64721255d/tools/server/README.md#post-v1chatcompletions-openai-compatible-chat-completions-api)

**10 December · verified quantization choices.** The official QAD Q4_0, Q6_K, Q8_0 and NVFP4 headers all match the tested Q4_K_M chat template and recorded tokenizer scalars. Separate recorded tensor inventories and exact publisher hashes identify each file. QAD is a distinct trained checkpoint and is **50.01 MB smaller** than the current Q4_K_M. Q6_K adds **328.01 MB** and tests higher precision on the same checkpoint. Use the same coding and source-bearing final prompts to determine whether it improves completion and correctness. QAD needs **848.60 MB** more free space at the measured snapshot. Both variants still need native results. [Exact header and pointer evidence](../../../reports/2026-12-10-lfm3-official-quantization-variants.json) · [Official GGUF card](https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/tree/cd0c74c575b5c416f3011b5b4c298077f26ca8c2)

**10 December · follow-up on the two stalled final turns.** Replaying all six previously returned source results with thinking disabled yielded **2,929** and **3,907** visible characters. Both replies reached the 1,024-token limit in deliberation without final JSON. The next comparison holds history fixed and checks final-only delivery with and without a generic JSON constraint. [Exact switch and response evidence](../../../reports/2026-12-10-lfm3-exact-final-thinking-off-replay.json)

**10 December · behavior of unchanged coding answers.** The multi-file invoice passed **9/15** checks. TypeScript passed **23/26**, with the original fenced output and missing export recorded separately. The two JavaScript alternatives passed **4/9** and **0/9** ordinary merge checks. Nested aliases and null handling failed in the first. The second uses an undeclared `rightVal`. [Isolated results and original response hashes](../../../reports/2026-12-10-lfm3-isolated-three-coding-finals.json)

**10 December · both JavaScript alternatives are preserved.** The completed deep-merge reply offered two fenced implementations. Both start with a shallow left copy, reuse right-side nested objects and arrays by reference, and classify null as an object. Both exact alternatives are queued for the same isolated ordinary-behavior checks. The original source-only format failed. [Source review and exact pins](../../../reports/2026-12-10-lfm3-js-two-alternatives-source-review.json)

**10 December · complete frozen coding collection.** All 15 requests ran and the CPU Job closed with unchanged events. With thinking off, **3/12** tasks reached a normal final. The invoice finished in **22.83 s**, TypeScript in **42.17 s**, and JavaScript deep merge in **55.22 s**. The JavaScript reply offered two fenced implementations and used shallow copies even after identifying that problem in its explanation. No isolated behavior score has been assigned to any of the three completions. Nine thinking-off cases used all 3,072 tokens. The DAG reply exposed a thinking tag in visible output even with explicit thinking off. The three thinking-on controls all used their entire allowance and returned zero visible characters. [All exact request dispositions](../../../reports/2026-12-10-lfm3-q4-cpu8k-frozen-full12-and-thinking.json)

The 8K f16 CPU slot reserved **101 MiB** for attention and **0.61 MiB** of recurrent state. Peak working set was **1.23 GiB** under the 4 GiB ceiling. The measured failure mode in this batch was completion and code quality. The low-memory model remains worth testing for file discovery under the publisher sampling profile. [Exact native and memory evidence](../../../reports/2026-12-10-lfm3-q4-cpu8k-frozen-full12-and-thinking.json)

**10 December · source review of two completed LFM3 answers.** The invoice prompt returned both files in **22.83 s**. The code parses, but `invoice.py` omits imports for `Decimal` and `ROUND_HALF_UP`, rounds each line before aggregation and mishandles non-integer quantities. TypeScript returned a fenced answer in **42.17 s**, with unsafe numeric acceptance and missing export. Both are unchanged candidate answers with isolated grades pending. [Source evidence](../../../reports/2026-12-10-lfm3-two-frozen-answers-source-review.json)

The matched sampler follow-up uses Liquid AI's general settings of **temperature 0.1, top-k 50 and repeat penalty 1.1** on the original TTL/LRU, SQL-islands and multi-file prompts. Run thinking off first, then enable thinking with a 256-token native reasoning budget. Hold the 8K slot, 3,072-token completion allowance and 1,200-second scoring window fixed. The publisher documents that disabling traces can be inconsistent. Record actual visible and reasoning channels and native budget behavior. [Publisher sampling and template notes](https://huggingface.co/LiquidAI/LFM3-1.7B#inference)

**10 December · eager and deferred retrieval complete.** All four runs delivered the six frozen files, including the `.github` and `.claude` rules. Each final turn used 1,024 output tokens in reasoning and left the visible answer empty. Verified source deliveries are scored separately from the withheld facts and citations. The 8K CPU Job closed with unchanged monitored events. [Per-turn native evidence](../../../reports/2026-12-10-lfm3-q4-eager-deferred-real-grounding.json)

| Tool mode | Initial tokens | Fresh input over recorded turns | Verified source files | Whole case |
|---|---:|---:|---:|---:|
| Eager, 3 | 524 | 1,481 | 6/6 | 131.58 s |
| Deferred, 3 | 399 | 1,461 | 6/6 | 199.00 s |
| Eager, 16 | 1,512 | 2,469 | 6/6 | 171.99 s |
| Deferred, 16 | 399 | 1,461 | 6/6 | 194.33 s |

The 16-tool deferred arm hid the 13 extra schemas, so the 3- and 16-tool versions had identical recorded input counts across their nine turns. Both used two searches to discover the required reader. The queued thinking-off replay starts from the exact source-bearing final turn in each three-tool transcript. A second end-to-end benchmark will be needed to measure how thinking off changes real file discovery. [Matched final-turn preflight](../../../reports/2026-12-10-lfm3-final-turn-thinking-off-render.json)

**10 December · real six-file retrieval and the final-answer cap.** Eager and deferred with three tools each delivered all six exact sources. Eager took **131.58 s** and deferred **199.00 s**. The latter called tool search twice. Both used the final turn’s **1,024-token** budget entirely in reasoning and left the source answer unscored. The offline transcript reproduces the native default render with its BOS. The thinking-off branch appends only `</think>`, so the next native test can preserve every source token and the output allowance. The 16-tool cohort is in progress. [Exact final-turn preflight](../../../reports/2026-12-10-lfm3-final-turn-thinking-off-render.json)

**Disposition.** The Q4_K_M transfer is complete. The installer verified the **1,099,627,808-byte** file against its pinned SHA-256. Bounded range reads verified the embedded template and the declared 262,144-token capacity. The first CPU trial completed with two exact greetings. The 8K file workflow remains queued. [Verified transfer](../../../reports/2026-12-10-lfm3-q4-transfer-verified.json) · [Publisher card](https://huggingface.co/LiquidAI/LFM3-1.7B/tree/f382538cba9c99c6706a608e91c567c7b530b751) · [Official GGUFs](https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/tree/cd0c74c575b5c416f3011b5b4c298077f26ca8c2)

The 10 December disk check found a **53.48 MB** shortfall against the transfer size plus the existing 12.5 GiB reserve. Verified **122.50 MB** of private generated benchmark copies with unchanged counterparts in the published checkout. At the next idle transfer window the launcher can release only enough reviewed duplicates to pass the existing threshold. It rechecks capacity before touching the previously reviewed Dhir build cache. No files were removed in this check. [Exact duplicate review](../../../reports/2026-12-10-lfm3-published-preview-space-review.json)

The next table publication added **41.40 MB** of exact private copies and increased the current transfer shortfall to **134.85 MB**. The expanded plan verifies **335 files totaling 163.90 MB** against their published versions. The launcher now uses the larger plan during the idle interval and remeasures free bytes before transfer. The plan was checked without removing files. [Expanded space review](../../../reports/2026-12-10-lfm3-expanded-preview-space-review.json)

The idle cleanup removed the 335 verified duplicates. The new free-space measurement was still **4.37 MB** short, so the launcher removed **313** previously reviewed Dhir build objects before transferring the GGUF. E: retained **13.72 GB** free after transfer. [Actual cleanup and transfer receipt](../../../reports/2026-12-10-lfm3-q4-transfer-verified.json)

The first CPU run can follow an incomplete DeepSeek sequence if its started Jobs have verified closure and the normal hardware and memory checks pass. A timed-out LFM3 greeting waits for the single native slot to become idle before the next planned setting. Dry checks exercised the finished, refused and active predecessor paths and confirmed one 2K CPU slot with the verified GGUF.

LiquidAI documents 13 short-convolution layers, five local-attention layers and six global-attention layers, and includes Hindi among 16 languages. This 256K text checkpoint targets tools and structured output. The publisher cautions against complex coding agents at this size. On this PC it earns a place only if it can reliably route to exact files, abstain on absent evidence and preserve paths. Use the same frozen coding and saved edit as a boundary check. [Model details and caveats](https://huggingface.co/LiquidAI/LFM3-1.7B#model-details)

| Precision variant | Exact bytes | Expected SHA-256 |
|---|---:|---|
| Q4_K_M | 1,099,627,808 | `3793e1e6e2266919d6e015287221b41100175a98eddaba92e111aed3b05c93c4` |
| QAD Q4_0 | 1,049,615,680 | `43a7d09a0e9cba91b63eb7052488b9564569bddfd65754d2e426465e572a7452` |
| Q6_K | 1,427,638,304 | `54e1bd947c77167823d45bf495f1c3e2d226ca7fb242f83cfa141ee3a6ab55c6` |
| Q8_0 | 1,846,238,496 | `8f6b24182258205e9e01e21f1f24a1f208c1e8115578825d202ce39976af20b6` |

The installed b13016 source includes the `lfm3` architecture. Test native loading and the actual chat template before drawing any compatibility conclusion. A separate NVFP4 file belongs to the publisher's NVFP4 variant. Ampere lacks the Blackwell FP4 path highlighted by the publisher, so Q4_K_M is the first comparison. The LFM Open License v1.0 governs the release. [Runtime source](https://github.com/ggml-org/llama.cpp/blob/fac2b1567e5ad734819fb2d30287d7e64721255d/src/llama-arch.cpp#L2424-L2428) · [Quantization notes](https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF#nvfp4-gguf)

## First Windows CPU result

The official Q4 model loaded in **4.27 s** on b13016 with four CPU threads, Flash Attention on and one 2K f16 CPU slot. Startup allocated **24 MiB global KV, 5 MiB sliding-window KV and 0.61 MiB recurrent state**. Peak working set was **1.16 GiB**, peak private commit was **0.18 GiB** and minimum sampled available RAM was **10.73 GiB**. The Job closed normally. [Native command and qualification](../../../reports/2026-12-10-lfm3-q4-cpu2k-first-qualification.json)

| Request | Input/output tokens | Wire time | Result |
|---|---:|---:|---|
| Greeting, thinking off | 20/3 | 0.406 s | Exact `READY` with no parsed reasoning. |
| Greeting, thinking on | 19/76 | 4.297 s | Exact `READY` after reasoning. |
| Hindi path, publisher sampling and thinking off | 53/512 | 27.313 s | The path appeared inside a longer fenced reply that reached the output limit. |

The native renderer saved **125** first-turn tokens with the three-tool deferred configuration. The deferred follow-up took **503** tokens after a typed tool reference. All four native renders exactly match their offline forms after the native `<|startoftext|>` marker. The extra search turn still has a cost, especially for small tool catalogs. Four queued 8K retrieval conditions will measure actual tool decisions and grounded answers. [Native render comparison](../../../reports/2026-12-10-lfm3-native-render-prefix-diff.json)

## KV allocation estimates

The downloaded GGUF records **six global-attention layers, five local-attention layers and 13 short-convolution layers**. The single-slot CPU plan uses a 32-token microbatch and compact sliding-window storage. The runtime rounds each local layer's 256-token window and microbatch allowance to **512 cells**. Each global layer allocates against the full slot. [Pinned sliding-window allocator](https://github.com/ggml-org/llama.cpp/blob/fac2b1567e5ad734819fb2d30287d7e64721255d/src/llama-kv-cache-iswa.cpp) · [Exact GGUF and source calculation](../../../reports/2026-12-10-lfm3-kv-allocation-estimates.json)

| Single-slot context | Estimated f16 attention K/V | Estimated q8_0 attention K/V |
|---|---:|---:|
| 2K | 29.00 MiB | 15.41 MiB |
| 8K | 101.00 MiB | 53.66 MiB |
| 32K | 389.00 MiB | 206.66 MiB |
| 128K | 1,541.00 MiB | 818.66 MiB |
| 256K | 3,077.00 MiB | 1,634.66 MiB |

The estimates exclude weights, compute buffers, checkpoints and other runtime overhead. The slot can reserve its attention buffers at startup. Measure resident RAM and actual occupied input independently, then check whether a repeat reused the prefix and a changed rule still reached the model.

## Deferred tool rendering

An 8 MiB bounded prefix held the Q4 metadata and confirmed that its 12,129-byte chat template is identical to the pinned publisher template. Offline b13016 rendered the same frozen file question in four conditions. Deferring the reader and an unused tool reduced initial prompt text from **2,220 to 1,765 bytes**. A typed reference added only the reader to the tool response with the system prefix unchanged. A text-only search response still withheld the reader. These observations cover rendering. Token savings, tool-use success and cache reuse remain open. [Exact render and GGUF checks](../../../reports/2026-12-09-lfm3-17b-deferred-tool-render.json) · [Liquid AI tool-search documentation](https://docs.liquid.ai/lfm/key-concepts/tool-use#defer-loading-and-tool-search)

The size sweep added only unused synthetic schemas. At **16 tools**, the eager first prompt was **6,133 bytes** and both deferred prompts together were **4,031 bytes**, counting the full search follow-up. At **8 tools**, those two deferred prompts used 306 more bytes than the single eager prompt. Test small and large tool catalogs before choosing defaults. The search turn also has a generation cost, and the byte crossover does not measure model tokens or overall latency. [Five catalog sizes](../../../reports/2026-12-09-lfm3-17b-deferred-tool-render.json)

The b13016 CPU tokenizer counted the same renders from the exact GGUF vocabulary, with no weight tensors loaded. At **3 tools**, eager used 523 initial tokens and the two deferred prompts used 900 tokens combined. At **8 tools**, eager used 903 tokens and the two deferred prompts still used 900. At **16 tools**, eager used 1,511 tokens, against 900 deferred. With six canned file returns, the final-turn prompts were 1,587 and 1,566 tokens for eager and deferred at three tools and 2,575 and 1,566 at 16 tools. All four reserved 1,024 output tokens within the planned 8K slot. The forced transcript established capacity and framing. Live search generation, long-turn cache reuse and accuracy still need measurement. [Exact token counts and request hashes](../../../reports/2026-12-09-lfm3-17b-deferred-tool-token-counts.json)

The first CPU run measured the four prompts through the owned server's template and tokenization endpoints. For the model-choice comparison, hold the file fixture, tool catalog, sampling, native context and deadlines constant. Compare eager tools with deferred tools on real file retrieval. Score the final facts and exact read receipts, and measure the search turn cost, total input and cached tokens, first visible text and total completion time. The stable system prefix only creates an opportunity for caching. Native cached-token counts determine whether the server used it.

Queued the four full retrieval arms behind the already-owned Qwen4 context jobs. Each arm has a 1,200-second ceiling, one 8K slot, seed 73 and the same output allowance and source fixture. The 3-tool pair starts eager and the 16-tool pair starts deferred. Only the catalog loading flags differ within a pair. A deferred read requires a successful tool search. The harness only reads exact frozen inputs, and unavailable paths or unsupported tools return errors as evidence. Mock transport tests verified request construction before queueing.

The offline grader waits for the closed retrieval Job. It requires the exact tool-return bytes in a subsequent request with matching native input accounting before awarding a file read or grounded citation. Six simulated cases checked delivery, altered and missing sources, duplicate JSON keys, strict boolean/integer types and incomplete output.

**Queued coding comparison.** After its grounding experiment and the Bolt first-run disposition, the lab will run all twelve frozen coding questions with thinking off. TTL/LRU, SQLite and the two-file change are queued again with thinking on. The arms use the same 8K CPU f16 slot, seed 73, temperature 0, output cap and 1,200-second per-request deadline. Whole responses and strict format will be reviewed before behavior is graded in isolation. These are queued, and the measured greeting remains the current performance evidence.

1. Qualify a single 2K CPU slot with exact `READY`, an occupied Hindi path prompt and real memory samples. Verify the prompt render and first visible text with thinking enabled and disabled. Use seed 73 at temperature 0 for the matched control, then the publisher's temperature 0.1, top-k 50 and repeat penalty 1.1. The four queued file-retrieval arms use an 8K slot.
2. Measure the existing six-file and 12-code suites, preserving source delivery, tool errors and unsupported controls. Test use of the exact active and changed rule, then normal Continue and an isolated grade of the saved source.
3. Measure cold, unchanged, edited and omitted-history cases as actual input grows. Check native cache occupancy, resident working set and recurrent state. Compare the same task with ordinary eager tool schemas and with deferred tools if the installed template and client support both.
4. Rotate through the verified QAD and higher quants with the same prompts and profiling after the baseline's report. A held-out user task and seeds 74 and 75 determine whether useful accuracy survives.

Vision, audio and image output are inapplicable to this text checkpoint. The LFM3 family lists other checkpoints for those modalities. The native short-response screen is complete. File, coding, occupied-context, higher-precision, editor and held-out trials remain pending.

On 13 December, the 1 GiB Q6 CPU file arm finished its artifact and Windows history review at 4.67 GiB available. The observer handed off at 5.01 GiB, and the worker measured 4.97 GiB against its 5 GiB entry floor. It returned before starting the server. The original LFM3 observer resumed, and this attempt produced zero model requests. [Admission measurements and control cases](../../../reports/2026-12-13-lfm3-q6-file-arm-pre-reviewed-admission.json)

## 16 December ? QAD four-source implementation

With the matched stock Q6 input and a 128-token enforced reasoning budget,
QAD reached 1,024 generated tokens in 105.17 seconds. It ended inside
`merge_config`, so there is no comparable behavior grade. This result is
separate from QAD's three completed inventory samples and from the
four-attachment question where it scored 4/6.
[Implementation report](../../../reports/2026-12-16-lfm3-qad-attachment-implementation.md)
? [Three-seed inventory scores](../../../reports/2026-12-16-lfm3-qad-inventory-matched-seeds-native.md)

The 2,048-token repeat delivered one closed function that passed all six
isolated behavior groups. The full reply continued with extra prose and
reached the second cap at 202.61 seconds, so it still has no final grade.
Dedicated output framing is a candidate for a separate test.
[Exact draft grade](../../../reports/2026-12-16-lfm3-qad-capped-attachment-draft-wasi.json)
