# Qwen4-35B-A3B Q4_K_M on the Windows RTX 3080

**28 December · [Six matched scenarios](../../../reports/2026-12-28-qwen4-paired.md).** The two CPU builds each met three of four changed-rule contracts. Q4 used 20m39s versus 37m54s across the four. The separate six-file high/512 control produced literal tool markup on Q4 and a timeout on the NVIDIA-derived build. Keep Q4 for sourced edits. The latter file was retired with its retrieval record intact.

**23 December · [NVIDIA NVFP4 variant](../../../reports/2026-12-23-qwen4-nvfp4.md).**
Keep the installed 32.90 GB Q4_K_M as the reference. The 44.31 GB
community text conversion preserved the sampled expert and table
values. Its tokenizer matched across 110 request pairs. There is no
new accuracy result. Next test the same 8K input contract and then
the [changed instructions](../../../reports/2026-12-23-linked-revision.md)
in a separately sized slot. The full NVIDIA checkpoint is a distinct
Blackwell configuration. The [plan](../2026-12-11-december-article-review/2026-12-17-recheck-and-execution.md#current-position)
records storage, runtime and hardware requirements.

**18 December · [SQLite comparison](../../../reports/2026-12-18-sqlite-scale.md)**

| Setting | Task | Original rows | Edge rows | Edge names | Scale joint | Scale result | Original seconds |
|---|---|---:|---:|---:|---:|---|---:|
| Qwen4 35B Q4 high | Bookings | 20/20 | 5/5 | 5/5 | 4/4 | Correct | 280.7 |
| Qwen4 35B Q4 high | Customers | 20/20 | 5/5 | 5/5 | 4/4 | Correct | 200.1 |

Both queries passed all 29 cases after extraction. On 32 customers the original used 97,700 SQLite VM steps without secondary indexes. An [independent rewrite](../../../reports/2026-12-18-qwen4-sql-review.md) used 10,200 in the same test. Only the original counts toward the model.

**18 December · [Build order and scheduling](../../../reports/2026-12-18-builds-and-schedules.md).**
The four-expert high answer passed all 384 cases in both processes.
All six historical Flint, Qwen3.6 and Gemma 4 settings also passed.
The Qwen4 reply had an extra Markdown fence. Keep the generated
changed-rule editor save separate from these function-only tests.

**18 December · [CSV record boundaries](../../../reports/2026-12-18-csv-factorial.md).**
High/512 passed 48/120 controlled inputs and 60/150 endings. Changing LF
between rows to CRLF broke 32/32 matched pairs. Hindi, symbols and the
trailing delimiter caused no such flips. Its code merged rows or added a
spurious row. Keep this risk separate from its instruction score.

**18 December · [CSV retention and parsing](../../../reports/2026-12-18-csv-retention.md).**
High/512 reproduced 75/120 original checks and 12/32 additional
partitions. It passed 18/24 new partitions. Blank CRLF records and the
mixed trailing-delimiter case failed in all layouts. Check the
individual features before blaming Unicode handling.

**18 December · [Reasoning threshold, output and history](../../../reports/2026-12-18-strata-answer-room.md).**
Strata's tested defaults picked a 6,144 threshold for an 8,192
output. Request `reasoning_budget_tokens` at the top level to compare
512 with 2,048. High and xhigh matched on thresholds. The history
option did not survive the tested API conversion. No model ran here.

**18 December · [Matched Windows assignment](../../../reports/2026-12-18-matched-editors.md).**
With 8,192 reserved, Continue needed 10,805 including the reply.
Copilot needed 25,524. A visible Copilot response at 16K could omit
the actual question. The [Strata controls](../../../reports/2026-12-18-strata-083-effort.md)
verified off, low, high and xhigh. Medium mapped to high and max to
xhigh. The controlled patch is a client reference only.

**18 December · [Real VS Code tool selection](../../../reports/2026-12-18-copilot-tool-picker.md).**
Read plus edit reduced the two controlled remote greetings by 16,772
and 8,745 tokens. The largest Qwen4 input still reached 53,502.
The same input would need 69,886 with a full answer. Test a small
Continue task first. The controlled file saves give no new Qwen4 grade.

**18 December · [Copilot versus the tested slot](../../../reports/2026-12-18-editor-slot-budget.md).**
The largest completed slot in the frozen ledger was 16,384. The peak
remote request projected to 90,047 with the requested reply. With
only the two used tools and no repeated updates, 51,139 would suffice
arithmetically. The three earlier Continue inputs all fit at 16K.
A real 64K run and a changed-policy save remain open.

**18 December · Remote inputs.** The [first two remote greetings](../../../reports/2026-12-18-copilot-remote-editor.md)
measured 36,846 and 29,002 estimated Qwen4 tokens. One workload grew
to 73,663. The [offline repeat check](../../../reports/2026-12-18-copilot-catalog-cost.md)
retained the first update and measured 50,427 tokens without two
exact repeats. Keep the original available for a matched comparison.
Neither input has a new model grade.

**18 December · [Copilot delivery and cost](../../../reports/2026-12-18-copilot-local-delivery.md).**
The 64K and 128K budget profiles both delivered all three instructions
in every greeting. Qwen4 input estimates were about 32.6K in Copilot
Agent and 28.3K in Local Agent. This cannot fit the prepared 8K
backend. [A scripted saved change](../../../reports/2026-12-18-copilot-project-edit.md)
now provides an editor control. The model's own changed-rule test
remains open. Never overstate the slot in client settings.

**18 December · [Budget for locating a rule](../../../reports/2026-12-18-continue-locate-policy.md).**
Two paired scripted profiles sent identical Qwen4 input vectors in
4,096 and 131,072 slots. Their last requests used 2,191 and 2,263
tokens. For the next real save, verify [the target project](../../../reports/2026-12-18-continue-multi-root.md)
as well as the revised rule. The script controlled the tool calls
here. No fresh answer has been scored.

**18 December · [Refresh after editing](../../../reports/2026-12-18-continue-instruction-refresh.md).**
The two fresh-chat controls without reloading sent old rules, even
with only a single user message. Require an explicit reread on the
next Qwen4 run. No new inference performance is claimed here.

**18 December · [Request sizes in Continue](../../../reports/2026-12-18-continue-linked-rules.md).**
The offline renderer matched three earlier native prompts down to
the token IDs. A new scripted changed-policy request used 2,094 input
tokens at both 4K and 128K. A moved policy used 2,248. The 128K
whole-file reader could still omit the new rule at byte 100,000.
An exact range restored it. A [fresh greeting](../../../reports/2026-12-18-continue-title-and-fresh-read.md)
used 816 input tokens and the default client made one extra title
call. These results measure delivery and estimated input, with no
new Qwen answer or speed measurement.

**18 December · [Cache clock checks](../../../reports/2026-12-18-ttl-translated-clock.md).** The Q4 experts4 high/512 answer passed all six ordinary and fractional traces. It lost a live value on both large-integer prefixes, giving 6/12 overall and 3/5 on the earlier clock checks. It alone rejected both a NaN lifetime and a Boolean capacity. Retest an explicit integer-preserving implementation before using this code. The original 34/34 score stays separate. This was a replay of returned code.

**17 December · Continue read both files but missed the save.**
At a 1.25 GiB working-set ceiling the same first request took 619.20 s,
against 594.00 s at 2 GiB and 362.28 s at 3 GiB. Continue supplied both
exact files. The second turn reused 1,508 of 1,601 tokens. The third
reused 1,649 of 1,746 but remained incomplete at 1,200 and 1,800 s.
All ten files were unchanged. The earlier 3 GiB edit still leads with
6/6 behavior groups. Retry that profile when the open desktop has room
and check for an actual reread after a rule change. Increasing context
alone would not address this particular delay.
[Timings, memory and tool evidence](../../../reports/2026-12-17-qwen4-continue-residency.md)

**17 December · account for Continue before choosing a profile.**
The previous dedicated window consumed 1.27 GiB of available RAM and
1.87 GiB of available commit between the final sample and server
admission. Allow 1.35 and 2 GiB respectively for scheduling. On two
qualifying samples, the smallest profile needs 8.35 GiB RAM and
14 GiB commit before opening. Recheck the original 7 and 12 GiB
minimums once open. All four original bindings passed the registration
checks. The 8K Continue test exercises a changed rule. The separate
two-save implementation still uses 16K.
[Profile thresholds](../../../reports/2026-12-17-qwen4-editor-reserve-and-sarvam-order.json) ·
[Two-save context budget](../../../reports/2026-12-17-qwen4-reread-and-two-save-budget.json)

**17 December · second live capacity check.** The isolated Continue
window selected Qwen4 with one visible composer. Available RAM went
from 7.86 to 6.59 GiB and available commit from 12.39 to 10.52 GiB.
The 1.25 GiB profile required 7.25 and 12 GiB after opening. The
guard stopped before inference. All ten fixture files matched after
the owned window closed. The changed-rule save remains open.
[Measured admission](../../../reports/2026-12-17-qwen4-after-path-routing-workbench-capacity.json) ·
[Updated upstream and Tandem comparison](../../../reports/2026-12-17-upstream-tandem-cache-switches.md)

**17 December · measure the dedicated workbench's memory cost.** The 1 GiB
candidate qualified on two pre-open samples. The Continue composer showed
the correct local model. A fresh backend check found 6.26 GiB RAM and
10.95 GiB commit, below the required 7 and 12 GiB. The window closed with
zero requests and all ten fixture hashes intact. The changed-rule reread
and second save remain pending.
[Measured workbench admission failure](../../../reports/2026-12-17-qwen4-after-sarvam-workbench-capacity.md)

**17 December. Reconcile the 8K editor reread and full 16K workflow.**
The two-save authored xhigh trace requires 11,797 tokens with reply
room. Its 16K native fixture stays queued. The verified 8K Continue
reread is a separate live editor task, with the smallest existing
profile requiring 7 GiB available RAM and 12 GiB available commit.
[Context budget and verified handoff](../../../reports/2026-12-17-qwen4-reread-and-two-save-budget.md)

**16 December.** High/512 was the only one of 15 archived deployments
whose cache rejected both NaN TTL and Boolean capacity. Its exact
fractional expiry passed. Two earlier large-integer expiry cases still
fail because the implementation casts the lifetime to float.
[Cross-model checks](../../../reports/2026-12-16-ttl-constructors-across-archive.md)

**16 December. Verify continuity across the changed-rule chat turn.**
The new grading controls reject a dropped latest read even if a previous
exact return survived. They also reject conflicting contents under the
same read ID across requests. The original 6/6 saved edit stands. The
live updated-rule response and Copilot save remain open.
[Continue capture controls](../../../reports/2026-12-16-qwen4-editor-reread-continuity.md)

**16 December. Freeze the fresh read-only baseline.** Qwen4's earlier 6/6
answer used 630 UTF-8 bytes of prior chat and a 512-token reasoning ceiling.
The new read-only comparison preserves the last user message in a fresh chat.
The original saved edit is separately verified, and the changed-rule save
remains pending. [Wire evidence and replay](../../../reports/2026-12-16-continue-matched-read-only.md)

**16 December.** The three cold six-file requests at temperature
0.2 differ from one another only by seed. The pinned renderer and
literal tokenizer reproduced the original 1,765 IDs. Actual
sampling and changed-source saved edits remain open.
[Exact three-seed preflight](../../../reports/2026-12-16-matched-seed-audit-and-finalist-packets.md)

**16 December. Stress close cache-key rankings.** A scalar comparison
reproduced the six archived native calibration counts. For the new
near-tie data, Q8 keys retained 63/64 F16 winners and Q4 retained 48/64.
The native replay deferred before launch. Use Q8/Q8 for the first
changed-rule comparison and Q8/Q4 as the first lower-memory arm. Measure
literal rule and citation retention before evaluating Q4/Q4.
[Exact key-margin experiment](../../../reports/2026-12-16-qwen4-key-margin-reference.md)

**15 December. Close the first compact weighted admission window.**
Fifteen samples peaked at 6.277 GiB free physical RAM and 9.022 GiB
available commit against the 7 and 12 GiB entry requirements. The
installed, default-patch and enabled-patch arms await weighted replies.
[Exact capacity and fresh plan](../../../reports/2026-12-15-qwen4-compact-weighted-admission-deferral.md)

**15 December. Qualify the compact scheduler in the installed CPU closure.**
The exact candidate supplied all 394 distinct required names and matched
all 699 exported ordinals. The isolated server help test passed.
Proceed with a weighted greeting before drawing any speed, memory or code
comparison.
[Installed launcher qualification](../../../reports/2026-12-15-qwen4-compact-scheduler-installed-abi.md)

**15 December · lead the six JavaScript settings application checks.**
The capped CPU reply's implementation passed 6/6 on repeated overrides,
nested consumers, falsy values, Unicode and deeper settings. Its original
reply failed bare-source delivery. This was the only 6/6 among 37 archived
deployments and used zero new model requests. A separate live Continue
save passed 6/6. Changed-rule reread and Copilot save are still open.
[JavaScript archive comparison](../../../reports/2026-12-15-js-merge-reapplication.md)
· [Measured task leaders](../2026-12-11-december-article-review/2026-12-14-post-article-status.md#measured-leaders)

**14 December · first HotRod load deferred.** Peak available RAM was **4.73
GiB** against **7 GiB** across 596 admission samples. The sealed 2K INT8
request remains open. Bolt vision verified the terminal receipt and took
the next admission window.
[Exact HotRod and Bolt handoff](../../../reports/2026-12-14-hotrod-first-load-deferral-and-bolt-handoff.json)

**14 December · queue the first HotRod native request.** The observer
is live behind the existing stock alias comparison. Its owned
rehearsals verify the same frozen input reaches the stand-in with safe
headroom and that a low-RAM transition after readiness blocks the
request. No new model score was recorded.
[Verified observer and rehearsal](../../../reports/2026-12-14-hotrod-native-literal-registered.md)

**14 December · compare HotRod lookup cache sizes on the six-file prompts.**
The 131,072-row cache submitted zero new reads for either exact repeat
and 40 per middle edit. The 32,768-row control submitted 47 and 187
new reads on the two exact repeats. The larger row cache uses about
9.52 MiB before reader buffers. Keep it for the first native trial.
[Exact six-file lookup comparison](../../../reports/2026-12-14-hotrod-qwen4-ple-io-witness.md#six-file-instruction-prompts)

**14 December · verify Swift Q4 with the installed stock lookup.** The
compiled Windows CPU loader accepted the exact Swift Q4_K_M directory
with the NTFS alias to the existing lookup. It registered **912** tensor
descriptors and produced the same 11-token witness as the stock baseline.
The missing-table control rejected the split. Full-weight compatibility,
reasoning behavior and code quality still require generation.
[Both owned Jobs and fixture cleanup](../../../reports/2026-12-14-swift-qwen4-fixed-table-native-metadata.json)

**14 December · close HotRod's exact artifact checks.** The final shard passed
its complete SHA-256 in **21.781 s**. The current runtime and pack file
identities, two hardlinks and five tokenizer files match the frozen literal
plan. The Swift Q4_K_M publisher trunk also passed a bounded header read and
shares stock Unsloth's IQ4_NL lookup hash. The alias-backed loader route needs
a native reply before the lookup can be reused. HotRod and Swift have no
new inference scores.
[Exact checks](../../../reports/2026-12-14-article-followup-artifact-closure.json)

**14 December · verify another shard and size the cache on this engine.**
The third shard passed its full hash before the guard stopped the larger
read. The source-based INT8 ladder is **20.63 MiB** at 2K and **1,320 MiB**
at 128K for the attention K and V payload. Native Windows streaming
preallocates the full host copy. Actual memory and correctness at
those contexts remain open.
[Exact shard and cache evidence](../../../reports/2026-12-14-hotrod-qwen4-readiness-and-kv-budget.md)

**14 December · verify HotRod's exact launch artifacts.** The linked
Windows binaries, portable CUDA DLLs, six pack files and GGUF shard one
matched SHA-256. The planned file aliases still refer to the installed
shards. Fresh whole-file reads of shards two and three have a separate
read-only observer. The native run remains open.
[Runtime and model bytes](../../../reports/2026-12-14-hotrod-qwen4-runtime-artifact-audit.md)

**14 December · qualify the HotRod reply collector.** The corrected
collector checks the effective serve settings, accepts the cold
prefill frames, keeps EOS in the raw token stream and grades the exact
visible body with the installed tokenizer. Seven Windows pipe controls
passed. GPU inference remains pending.
[Exact launch transport evidence](../../../reports/2026-12-14-hotrod-qwen4-owned-literal-pipeline.md)

**14 December · verify Qwen4's actual HotRod table reads.** The CPU
witness resolved all lookup indices for the frozen prompt using the
model's own constants. Direct with row cache, direct without and
unlocked mapping matched all **57,344** reference values per gather.
Cached direct took **40.680 ms** first and **0.0559 ms** on exact repeat.
The native model has yet to load in this engine.
[Lookup evidence](../../../reports/2026-12-14-hotrod-qwen4-ple-io-witness.md)

The twelve-setting follow-up found identical read counts across three
I/O depths. At 131,072 cache rows an exact repeat issued zero reads
and one changed token required **40** reads. A 512-row cache required
**32** and **64**. All thirty-six gathers match the independent ggml
reference. [Exact sweep](../../../reports/2026-12-14-hotrod-qwen4-ple-io-witness.md#direct-cache-and-queue-depth-sweep)

**14 December · verify HotRod's exact serve flags and production expert layout.**
The first two command revisions remain as parser and source evidence.
The third plan uses a zero-expert-cache serve loop with the same
28 input tokens. The CPU witness checks **120/120** routes across the
actual shards. Native memory, latency and coding quality remain open.
[Exact launch and layout qualification](../../../reports/2026-12-14-hotrod-native-command-qualification.md)

**14 December · compile the final HotRod source with a portable driver.**
Clang emitted the expert source object, and the mixed-compiler ABI
witness passed. The Windows executable linked and the delay-load
version printed `qwen4exp qwen35moe`. The exact 28-token first diagnostic
is frozen. The model comparison remains open.
[Compiler choice and link status](../../../reports/2026-12-14-hotrod-clang-expert-control.md)

**14 December · link the CUDA helper and qualify three more host objects.**
The Windows build reached **five** pending targets after the helper DLL
and three independent C++ files passed. The `expert_source.cpp` compiler
controls hit the commit guard after successful preprocessing. No native
HotRod rate, quality score or memory result is available yet.
[CUDA and host batches](../../../reports/2026-12-14-hotrod-cuda-batch-and-symbol-control.md)

**14 December · verify the linked HotRod kernel library.**
The archive contains the complete replayed Windows object. The commit
guard closed the resumed build with **57** alternate targets pending.
Two smaller Jobs then left **33**. The exact Q4 model run awaits the
complete executable.
[Linked object and resource measurements](../../../reports/2026-12-14-hotrod-windows-kernel-library-and-commit-stop.md)

**14 December · rebuild the HotRod Windows CUDA object.**
Independent verification recovered the exact **9,771,632-byte** device
image from the new COFF object. The alternate Ninja graph consumed that
object and completed fourteen further targets before its first Job
stopped. The resumed Job starts with **85** pending targets. The native
HotRod comparison still needs an executable and a completed request.
[Replay and build receipts](../../../reports/2026-12-14-hotrod-native-mmvq-replay-and-build.md)

**14 December · materialize the HotRod direct GGUF pack.**
Two hardlinks replace **506** contiguous payload copies. The exact
**370.72 MiB** dense file and its two linked shard ranges produced
byte-identical payloads to the original packer. The build and online
comparison remain pending. [Actual pack and full check](../../../reports/2026-12-14-hotrod-qwen4-direct-pack.md)

**14 December · build a HotRod CUDA kernel and verify the installed split.**
The pinned HotRod branch configured for `sm_86` and compiled its
production Gated DeltaNet CUDA object. The native Windows reader and
split witness passed the installed Q4 architecture and all **882** tensor
bounds. Swapped and missing shard controls both rejected. Finish the
engine build and pack, then run the matched file-grounding and edit tests.
[Windows build and split proof](../../../reports/2026-12-14-hotrod-windows-sm86-and-split-reader.md)
The later engine build completed **49** steps before its RAM watchdog
stopped it. The retry retains those steps. The pack dry run measured
**708** aligned dense records.
[Resume and exact pack size](../../../reports/2026-12-14-hotrod-windows-sm86-and-split-reader.md#follow-up-engine-build)

**14 December · compare exact HotRod tokenizer exports.**
The installed and publisher inputs exported four byte-identical tokenizer
files and separate chat templates. All nine token fixtures and six
rendered prompts matched. Four assistant-history controls have distinct
generation spans. [Export, prompt and storage controls](../../../reports/2026-12-14-hotrod-tokenizer-and-linked-capacity.md)

**14 December · check the HotRod branch against the installed Q4.**
The header-only packer accounted for all **882 tensors** and projected
**1.47 GiB** of additional dense data. It flagged **121** Q8_0
projections for BF16 packing. One real conversion changed decoded values.
The row splits agree with the installed graph at **30** layers, and the
disk snapshot left about **1.09 GiB** still needed
before the temporary pack can be made with reserve.
[Windows packer checks](../../../reports/2026-12-14-hotrod-qwen4-windows-packer-preflight.md)

**14 December · Windows worker-pool liveness.**
The capped Q4 CPU worker-pool reply passed **8/10** individual Windows
Node checks. Bounded parallelism and synchronous results stayed pending.
The first-failure check passed without an unhandled rejection. The unmodified full suite exited without a verdict.
[Exact conditions and outcomes](../../../reports/2026-12-14-worker-pool-windows-named-liveness.md)

**14 December · verify potential rotation rollback.**
Pinned restore URLs for Bolt 74B, Sarvam 30B and Sarvam-M each returned a
matching 4 KiB GGUF prefix and the exact catalog LFS digest and length.
The Bolt plus Sarvam-M projection leaves **5.63 GiB** for Q4,
**2.50 GiB** for Q5 or **0.48 GiB** for Q6 above the 12.5 GiB reserve,
using the existing lookup table. The shared-table native result and
donor dependency eligibility still decide rotation.
[Restore checks and fresh projection](../../../reports/2026-12-14-qwen4-rotation-restore-verification.json)

**14 December · confirm the capped Q4 worker-pool behavior with real timers.**
The CPU q8 KV answer passed **1/3**. The error path waits for running
workers, and the success path leaves its settlement promise pending.
The process monitor recorded zero unhandled rejections on this fixture.
[Exact real-time comparison](../../../reports/2026-12-14-worker-pool-settlement-real-node.md)

**14 December · validate the external table route before a model load.**
The compiled loader treated the original marked filename as a regular numbered
split. An explicit NTFS stream for the same file reached the PLE override and
matched the ordinary vocabulary tokens. A separate missing-table file rejected
at the intended check. Ordinary and alias-backed `READY` runs are queued with
the same measured RAM gates behind the active LFM3 chain.
[Exact loader witness and corrected native successor](../../../reports/2026-12-14-qwen4-ple-metadata-route-windows.md)

**14 December ? replay the TTL cache at three capacities.**
The high/512 reply passed all nine larger-cache checks. Its 16 inserts grew
from 704 to 8,384 traced lines between capacity 32 and 512. The
implementation scans entries for expiry on insertion and checks only the
requested key on a hit.
[Per-deployment capacity and behavior results](../../../reports/2026-12-14-ttl-live-capacity-growth-aot.md)

**14 December · record longer CSV weaknesses and the live cache transition.**
The unchanged high/512 CSV reply passed **2/8** longer-input checks. Both
quoted CRLF fixtures collapsed to a single row. The LF fixture produced an extra
row. The four-checkpoint live cache arm deferred at a **4.13 GiB** RAM peak
against **10 GiB** required. Its zero-checkpoint control is sampling before load.
[CSV evidence](../../../reports/2026-12-14-archived-csv-long-streams-wasi.md)
· [Verified live transition](../../../reports/2026-12-14-qwen4-cache-first-arm-deferred-and-control-sampling.json)

**14 December · check larger merges and close the editor admission.**
The original accepted Continue file passed **6/6** and the
earlier isolated proposal passed **6/6**. The original
six-group checks and the unrun live changed-rule read are separate.
[Archived behavior](../../../reports/2026-12-14-archived-large-config-merge.md)
· [Editor closeout](../../../reports/2026-12-14-qwen4-editor-window-closed-cache-advanced.json)

**14 December · add the carried-stock inventory check.**
The original high-effort implementation passed **18/18** stages in each
mode and left stock unchanged for **8/8** rejected calls in each mode.
The 10/10 original grade and the next saved-edit test remain separate.
[Inventories and controls](../../../reports/2026-12-14-inventory-transaction-holdout-wasi.md)

**14 December ? TypeScript pagination holdout.** Q4 high passed
**14/14** mixed-field runtime cases and exposed both requested
exports. It is the only archived deployment to combine those
results with strict compilation. Its original raw reply used
a Markdown fence. [Exact TypeScript evidence](../../../reports/2026-12-14-pagination-mixed-field-holdout-wasi.md)

**14 December ? SQLite schema and data holdout.** The exact archived
Q4 high-effort queries passed 5/5 reporting and 5/5 interval cases
for both rows and requested column names. The original responses
were fenced. [Exact archived comparison](../../../reports/2026-12-14-sqlite-schema-and-data-holdout-wasi.md)

**14 December ? interval holdout.** The exact archived answer passed
all 20 supplemental checks. It handled five interval shapes under
small, large positive, large negative and trillion-unit scaling
conditions and preserved the inputs. The original fenced answer
keeps its own score and format result. Inference with three distinct
seeds remains open. [Model-by-model evidence](../../../reports/2026-12-14-interval-coordinate-scale-wasi.md)

**14 December ? invoice rounding diagnostic.** Q4 experts4 high/512
passed **5/5** exact helper calls and **1/5** totals under the earlier
type-name allowance. The helper truncated fractional cents after
rounding to a hundredth of a cent. The strict evaluator screen and
the earlier scoped 8/15 are preserved.
[Exact invoice receipt](../../../reports/2026-12-14-qwen4-invoice-scoped-helper-wasi.json)

**14 December · start Continue admission after the compact closeout.**
The changed-rule reread and save trial verified the predecessor's
exit and began sampling. Its 1 GiB working-set profile requires
7 GiB available RAM and 12 GiB available commit.
[Active admission evidence](../../../reports/2026-12-14-compact-q4-output-closeout-and-qwen4-editor-admission.json)

**14 December · check exact TTL clock precision.** The four-expert
high/512 implementation passed 3/5 supplemental cases. It cast the
lifetime to float and expired values early in both integer cases.
The original 34/34 behavior grade remains recorded.
[Targeted cases across fifteen deployments](../../../reports/2026-12-14-ttl-clock-boundaries.md)

**14 December · supplemental dependency resolution.** The four-expert
Q4 high answer passed all four cases. It preserved caller data and
handled a 1,250-task chain, duplicate prerequisites, Unicode order and
a disconnected cycle.
[Exact supplemental results](../../../reports/2026-12-14-dependency-scale-archive.md)

**14 December · supplemental weighted scheduling.** The original high-effort scheduler returned every exact profit and preserved all five inputs. It completed the fully overlapping 512-job case in 4,104 observed Python line events.
[Five isolated cases and original verdicts](../../../reports/2026-12-14-archive-schedule-overlap-wasi.md)

**13 December · alternate Q4/Q5/Q6 release.** The pinned AgentionAI
trunks share a chat-template digest and omit the lookup table. With a
qualified IQ4 lookup on disk, their new transfers would need 34.01,
37.94 and 40.66 GiB free including reserve. The publisher's own Q8
lookup is a separate 20.27 GiB artifact. Use the original Unsloth
same-table experiment first, with drafting off. This range check
leaves native loader and coding results open.
[Exact publisher headers](../../../reports/2026-12-13-qwen4-ap-alternate-precision-range-preflight.json)

**13 December · 12K checkpoint comparison restored.** The original
12,267-token comparison now follows the active Continue changed-rule
trial. Use the same CPU 16K q8_0 profile to compare four checkpoints
at 1,024-token minimum spacing with zero checkpoints. The test is
waiting for the verified editor closure and fresh admission.
[Recovered queue and unchanged limits](../../../reports/2026-12-13-qwen4-12267-after-editor-registration.md)

**13 December · supplemental CSV.** The exact high/512 CSV reply scored
**12/32** on the supplemental multi-boundary fixture, passing every
partition of three inputs and none of the other five. Its original
**75/120** score and the uncapped output limit remain recorded.
[The WASI comparison and checks](../../../reports/2026-12-13-csv-v2-wasi-archived-results.md)

**13 December · worker-pool settlement.** The archived CPU q8 KV
answer with a 512-token reasoning cap passed **1/3** virtual-time checks.
It retained the null rejection and failed prompt rejection with a pending
peer and ordered completion after a replacement worker. The separate
frozen-runtime behavior grade remains unchanged. [Exact diagnostic](../../../reports/2026-12-13-quickjs-worker-pool-settlement-diagnostic.md)

**13 December · queue the checked Continue follow-up.** The live
runner now passes the settled changed-rule turn through the latest
rule-return grader. The rehearsal combines the real archived opening
with three authored SSE cases. It accepts the fresh case and rejects
the two cases with stale or conflicting source returns. The real
editor waits behind LFM3 and both compact Qwen jobs for at least
**7 GiB** available RAM. [Live registration and authored receipts](../../../reports/2026-12-13-qwen4-editor-latest-rule-runner-queued.json)

**13 December · grade the newest verified rule read in Continue.**
An authored replay with current bytes followed by a stale result
now fails the changed-rule check. The grader also rejects
contradictory returns under one call ID. A later fresh read can
supersede stale history. These are wire controls for the pending
live reread. [Changed-rule grading](../../grading.md)

**13 December ? archived default-high coding replies.** The four-expert
GPU launch began 9/12 answers and completed 8/12. Seven passed every
fixture check. The observed median first visible answer was 316.48 seconds,
and six prompts completed within ten minutes. Keep this original
3,072-token total cap separate from the later targeted ceiling controls.
[Per-task timings and output limits](../../../reports/2026-12-13-frozen-coding-visible-delivery.md)

**13 December · isolate the effect of moving one changing source.**
The final file position raised the exact edited-input prefix from
6,043 to 12,043 tokens within the same 12,267-token prompt. The
native tokenizer confirmed all three placements and the original
67-token omission case. Add this independent layout comparison after
the current checkpoint queue. Score the changed fact and citations
before selecting any layout for the editor.
[Exact source-position measurements](../../../reports/2026-12-13-qwen4-12267-source-order-prefix.md)

**13 December · verify six deployments on the original Continue analysis.**
All six received exact source files. Qwen4 answered all six review items
and ended normally. The later accepted save still passes its exact
6/6 isolated grade. The same-chat changed-rule request remains open.
[Wire and accepted edit comparison](../../../reports/2026-12-13-continue-four-attachment-wire-comparison.md)

**13 December · register the 12,267-token checkpoint pair.** The observer
is waiting behind the existing serial queue. It will keep the 16,384-token
CPU slot, q8_0 K and V, 4 GiB working-set ceiling and the original four
requests. The four-checkpoint run is followed by a fresh zero-checkpoint
control. The controller verifies the unchanged prefix by native token ID,
then measures reuse, time to visible output, edited-rule accuracy and
the omission check.
[Live registration](../../../reports/2026-12-13-qwen4-12267-checkpoint-live-queue.json)

**14 December · verify the larger occupied packets.** The original
64K and 128K packets rendered to 49,123 and 98,332 tokens with the
native template and zero-tensor tokenizer. Both preserve the exact
67-token omitted-source case. The edited line leaves 24,470 and
49,076 candidate reuse tokens. Full-weight generation and actual
KV residency remain open. [64K and 128K controls](../../../reports/2026-12-14-qwen4-occupied-64k-128k-packet-recheck.md)

**15 December · compare regional source order.** The 49,123 and
98,332-token packets retain the same lengths in all three layouts.
Moving the changed source late leaves 224 tokens after the shared
prefix in each packet. Measure server reuse and grade the updated
source citation before using the new order in the editor.
[Long-context source placement](../../../reports/2026-12-15-qwen4-long-context-source-order.md)

**15 December · compare Qwen4 checkpoint eligibility by batch size.**
The compiled selector accepted the 256/256 near-end checkpoint for the
late edit, with 256 tokens left to process. It rejected both near-end
checkpoints at 32/32 and selected 13 tokens. Use the original 32/32
checkpoint pair and a separate matched 256/256 source-placement run.
[Replay results and admission order](../../../reports/2026-12-15-qwen4-checkpoint-source-placement-replay.md)

**15 December · trace the CPU workspace diagnostic.** The stock Qwen4
16K 32/32 scheduler requested 556.14 MiB in the no-weight context
test. The larger diagnostic Job needs 2.406 GiB available RAM. Continue
with the same probe for the 32/32 and 256/256 workspace comparison.
[The allocation trace and pending comparison](../../../reports/2026-12-15-qwen4-dry-batch-scheduler-allocation.md)

**15 December · qualify the opt-in CPU scheduler through 128K.** Both
batch arms at each of three slots reserved a 1.20 MiB dry scheduler arena.
The 32/32 compute estimate matched the archive at 14.47 MiB. The
256/256 estimate was 82.18 MiB. Compare the matched builds with live
checkpoint restores and the changed-rule grade before switching the editor.
[Source patch and validation](../../../reports/2026-12-15-qwen4-compact-cpu-scheduler-preflight.md)

**13 December · regrade three occupied CPU context rungs.** The 4,066,
6,144 and 12,267-token runs passed all four fixture cases each. The
12,267-token cold turn took 1,160.89 s on the wire and the edit took
1,178.09 s. The repeat reused zero tokens. The next matched attempt
needs the separately verified four-checkpoint spacing profile and a
check of the actual unchanged prompt prefix.
[Cross-profile context table](../../../reports/2026-12-13-archived-context-ladder-cross-profile.md)
· [Pinned 12K checkpoint preflight](../../../reports/2026-12-13-qwen4-12267-checkpoint-spacing-preflight.json)

**13 December · original default-high cohort and JavaScript follow-ups.**
The four-expert Q4 run set reached eight complete answers and
passed its seven full frozen grades. Worker pool and deep merge
hit the output limit. The prepared 512-token retries match the
original input and output budget in both dry runs. The old prefill
stage deferred at 6,381 MiB free against 7,000 MiB required. Keep
the original receipts and qualify GPU admission before a new run.
[Whole original profile and remaining cases](../../../reports/2026-12-13-coherent-frozen-coding-coverage.md)

**13 December · archived SQLite scoring.** Q4 high with four GPU
expert layers passed **20/20** reporting and **20/20** interval
fixtures. Both replies fenced their SQL. GPT-OSS 20B medium ties the
interval result with an unfenced reply. Use the Qwen4 setting as the
two-task behavior control when comparing the next matched effort and
editor runs. [Cross-model comparison](../../../reports/2026-12-13-archived-sqlite-reporting-and-islands.md)

**13 December · original Python answers by failure mode.** The archived
Q4 experts4 inventory request passed all **10/10** checks, tied with
Coder 14B Q4. The capped high/512 invoice reply met the raw JSON
requirement and failed the frozen source screen. The existing scoped
diagnostic passed **8/15** after allowing type-name access. Preserve
the two outcomes and compare changed settings on the same frozen task.
[Cross-model comparison](../../../reports/2026-12-13-archived-python-inventory-and-invoice.md)

**13 December · put the original Python algorithm results in context.**
The high-effort four-expert Q4 profile passed 64/64 dependency checks and
61/61 weighted scheduling checks. It was the only deployment in the
33-reply archive to pass either contract. Both selected pieces of code
came from fenced replies. [Exact comparison](../../../reports/2026-12-13-archived-python-dependency-and-scheduling.md)

**13 December · recover the complete JavaScript merge grade.** The CPU
Q4 run with a requested 512-token reasoning cap passed all eight frozen
checks after fence extraction. Its original response took 437.8 seconds.
It was the only 8/8 in the 37-deployment archive.
[Original request and check outcomes](../../../reports/2026-12-13-archived-javascript-deep-merge.md)

**13 December · compare the uncapped high-effort TypeScript answer.**
The 4K Q4 run passed strict compilation and all 25 runtime checks. It
used a fence despite the source-only instruction. It led the archived
pagination test, which covered 18 deployments with different settings.
[Aligned archive and settings](../../../reports/2026-12-13-archived-typescript-pagination-comparison.md)

**13 December ? register the separate 8K CPU file replay.**
The original 4K CUDA history check rejects the current Windows event
history. The verified CPU-only 8K q8_0 profile retains all 25 reviewed
stopping records. The live observer is queued to run four cold and four
warm file controls after compact recovery, at the existing 7.25 GiB RAM
floor. [Exact CPU configuration and requests](../../../reports/2026-12-13-qwen4-cpu-six-file-replay-registration.md)

**13 December ? identify the capped CSV failures by input.**
The isolated 75/120 result consists of eight fully passing inputs and
four uniformly failing inputs. The failures include blank and trailing
LF, two CRLF records, and a combined quoted CRLF with an escaped quote.
Its complete response compiles after fence extraction. The uncapped
request stopped with zero visible source.
[Matched CSV profiles](../../../reports/2026-12-13-archived-csv-chunk-comparison.md)

**13 December ? pass the offline replay worker controls.**
The bounded replay worker accepts all eight exact requests with the
archived render and tokenizer evidence. It requires zero cached tokens
on a cold arm and observes a separate one-token primer on a warm arm.
The admission-only check stopped before load under the preserved
8 GiB floor. No new model response was collected.
[Worker and capacity report](../../../reports/2026-12-13-qwen4-file-replay-worker-and-compact-closure.md)

**13 December ? measure the final-only replay's native input lengths.**
The identical auto and final-only prompts use **1,765 input tokens**.
The staged warm-up shares **1,151**. Removing the catalog saves **151**
input tokens and changes the shared prefix to **11**. Switching from
high to low, extra high or off leaves **9** shared tokens. Each tested
six-file prompt fits the 4K slot with the fixed 1K reply budget. Actual
cache reuse and answer quality are pending.
[Matched native tokenizer evidence](../../../reports/2026-12-13-qwen4-six-file-native-token-calibration.md)

**13 December ? verify all nine fields in the capped known-path archive.**
The high/512 reply copied the mixed-script cache path and Hindi status
exactly, cited the cache-deletion condition and reported the six verified
files. Use these fields as the exact replay controls. Root-only discovery
and the changed-rule editor turn remain separate.
[Cross-model source and field table](../../../reports/2026-12-13-six-file-archived-fact-and-citation-errors.md)

**13 December ? distinguish a fast visible response from a final.**
In the pinned parser, final-only converted the authored read-call markup
to visible text with zero structured calls. The exact archived valid
answer still passed the original **9/9 facts and 8/8 citations** after
parsing with all four settings. Use the strict grader in the pending
native replay. [Parser and grader evidence](../../../reports/2026-12-13-six-file-final-output-parser-controls.json)

**13 December ? effort changes can invalidate the warm prefix.** On the
same six-file final-only packet, explicit `high` matched the default.
Switching to `low`, `xhigh`, or off left just **46 leading bytes** in
common with the preceding high-effort request, versus **4,672** when high
was retained. All six file results survived. Compare each effort in its own
warmed session before scoring a mid-chat switch.
[Four-effort input comparison](../../../reports/2026-12-13-archived-six-source-tool-choice-render.md)

**13 December ? isolate the six-file final answer.** Changing only
`tool_choice` to `none` preserved the rendered input and all six file
returns. Removing the catalog saved **601 bytes** and reduced the prefix
shared with the preceding request from **4,672 to 51 bytes**. The
original archive reported **1,286 reused tokens**. The matched native
replay keeps the original high/512 profile and 1,024-token output limit.
[Offline controls and follow-up](../../../reports/2026-12-13-archived-six-source-tool-choice-render.md)

**13 December · retain the Windows recurrence comparison files.** The
official two-pass adapter keeps all 26 release weight payloads. Its default
and configuration tensor select two passes. The separate same-coefficient
T2 control reproduces the earlier SHA-256 from the first T3 repeated pass.
The official T3 and released CPU executable remain verified alongside both.
Native startup and quality checks stay open. [Exact ready artifacts](../../../reports/2026-12-13-qwen4-recurrence-three-adapters-staged.json)

**13 December · stage a single official Windows recurrence arm.** The
released CPU executable and a **46,991,552-byte** T3 GGUF subset passed
exact SHA-256 and tensor checks. The subset retains the 26 original
learned tensors and original configuration tensor. The full ZIP and
base Q4 assets remain intact. The binary still needs guarded startup
and real inference admission. [One-arm staging evidence](../../../reports/2026-12-13-qwen4-official-t3-single-arm-staged.json)

**13 December · validate the Windows recurrence artifacts.** The
complete Windows CPU ZIP matched its published SHA-256. The bundled
executable ran its version and help commands. All 52 learned GGUF tensors
matched the pinned T2 and T3 exports. All 81,920 reviewed coefficients
in shared first-pass slices differ, while all 16 equal-shaped tensors
match. A separate 46,663,840-byte T2 diagnostic preserves the first T3
repeated-pass values byte for byte and passed the static format checks.
The installed Q4 shards remain the target for all native comparisons.
[Exact artifact and command verification](../../../reports/2026-12-13-qwen4-windows-loop-release-closure.json)

**13 December · require proof of the new rule in the final Continue request.**
The replay verifier checks the original user message, the current response
window, the backend-issued read, the returned bytes, and the exact visible
answer. It distinguishes a correct answer from an independently verified
reread. The earlier 6/6 saved edit remains graded. Its automatic continuation
was cancelled. The pending same-chat merge follow-up answers a question. The
held-out Canvas test grades a second saved edit under a changed rule.
[Verifier and historical controls](../../../reports/2026-12-13-qwen4-continue-reread-verifier.json)

**13 December · check the installed weights for Strata.** The pinned
intake recognized the model. The stock splitter returned success with
zero tensors because the first shard only holds metadata. A shard-aware
build would preserve the Q4_K expert payloads and may reuse the original
lookup table in place. Its required dense packing changes sampled Q8_0
values. Keep this as a derived-weight trial and preserve the installed
GGUF as the stock/Tandem control. [Exact reuse preflight](../../../reports/2026-12-13-strata-installed-qwen4-gguf-reuse-preflight.json)

**13 December · quantify checkpoint spacing before the next changed-rule
run.** At four configured checkpoints, tightening spacing from 8,192 to
1,024 recovered **3,009** unchanged tokens instead of **13**. It saved
**334.14 s** of prefill and **381.69 s** on the whole edited turn. Both
finals met the same facts and citation rubric. At 1,024 spacing, moving
from two to four checkpoints saved **318.44 s** with byte-identical
answers and **126.188 MiB** more checkpoint payload. Keep the pending
Continue reference on its registered settings. Use the four-checkpoint
profile for a separate editor comparison once the reference save and
reread are verified. [Matched request and log audit](../../../reports/2026-12-13-checkpoint-common-prefix-recovery-review.json)

**13 December · return the same-chat changed-rule edit to the live queue.**
The new observer follows the compact and LFM3 tests and gives the owned
Continue workbench first priority at its existing floors. The four
reviewed CPU working-set ceilings remain **3.0, 2.0, 1.25 and 1.0 GiB**,
requiring **9.0, 8.0, 7.25 and 7.0 GiB** available RAM respectively.
Keep the 8K slot, q8_0 cache, two exposed tools and exact saved-edit
fixture. After the first save, verify the real reread and grade the next
save against the updated rule. The new workbench still awaits admission.
[Current serial queue](../../../reports/2026-12-13-priority-checks-after-lfm3-queue.json)

**13 December · verified archived 512-token reasoning ceiling.** These four
selected paired trials match the initial request once the ceiling is removed,
as well as the native argument hash. The file workflow diverges after the
initial request. Later tool use increased from six verified returns to seven.
The native traces confirm 512 in every capped turn. The eight runs closed
their owned Jobs, and the archive review did not launch a model.

| Task | Default high without explicit ceiling | Default high with 512 | Quality of capped answer |
|---|---|---|---|
| TTL/LRU | Complete, 1,012.422 s | Complete, 355.125 s | Markdown fence. Unchanged inner code passed 34/34 frozen checks. |
| Streaming CSV | Length limit, zero visible code, 767.266 s | Complete, 302.437 s | Markdown fence. Unchanged inner code passed 75/120. |
| Two-file invoice | Length limit, zero visible code, 692.859 s | Complete, 501.125 s | Strict JSON. Frozen grader screened the source. Scoped diagnostic 8/15, with half-cent errors. |
| Linked instructions | Length limit during JSON, 986.640 s | Complete, 832.016 s | Strict JSON, 9/9 facts and 8/8 citations, with correct absence. |

The baseline TTL/LRU also passed 34/34 in the separate diagnostic that allowed
one additional standard-library import. Each arm had its own paging and
startup environment. For the next admitted editor comparison, keep high/512
as the reference. Hold model, verified files and visible output allowance
fixed when comparing the other effort settings. Include CSV and invoice
again after the original changed-rule save, since both exercises finished
under the cap and still had behavior defects. [Archive and grader pins](../../../reports/2026-12-13-qwen4-q4-matched-reasoning-ceiling-review.json)

**12 December · measure the Continue restart admissions.** The portable VS Code 1.149 workbench opened its owned debugger after readings of **4.60** and **4.55 GiB**. It reached the memory guard before capturing the changed-rule request. The scoped window closed and the same native admission watcher resumed. The trial using the installed VS Code 1.150 image never launched. The 34 samples peaked at **4.35 GiB** against the **4.50 GiB** startup floor. No model requests or new quality scores were added. [Exact admissions and cleanup](../../../reports/2026-12-12-qwen4-continue-archive-editor-memory-admissions.json)


**12 December · original live edit timing.** The first tool call spent **281.95 s** reading 1,399 uncached tokens. In the final edit turn, **1,649 of 1,746** prompt tokens were reused. Native timing shows **26.67 s** for the remaining prefill and **686.14 s** generating 914 tokens. Test generation controls on this warm edit and prefill controls on the cold read. [Exact timing, input and RAM window](../../../reports/2026-12-12-qwen4-original-continue-prefill-versus-decode.json)


**12 December · latest saved-edit and reread retry deferred.** After the Bolt batch screen closed, 31 fresh admission samples peaked at **6.758 GiB**, about **248 MiB** below the **7 GiB** minimum. The workbench stayed unopened and the operator sent zero requests. The previous graded edit stands. The actual same-chat changed-rule reread and Copilot stay open. [Exact admission disposition](../../../reports/2026-12-12-qwen4-after-bolt-batch-screen-deferral-verified.json)

**12 December · reserve the next owned idle window for the real Continue retry.** The previous editor trial stopped at admission. The new observer follows Bolt's batch comparisons and preserves the existing model, actual edit and changed-rule steps, two fresh samples, and the **7 GiB** minimum. [Verified serial registration](../../../reports/2026-12-12-qwen4-owned-editor-after-bolt-screen-registration.json)

**12 December · newest Continue entry closed on capacity.** The 7 GiB profile found at most **6.437 GiB** available across **31 samples**. The run deferred before the owned workbench opened. Keep the verified prior save and 6/6 behavior grade. The live same-chat changed-rule response and Copilot remain open. [Exact admission and publication receipts](../../../reports/2026-12-12-qwen4-editor-and-gpt-post-read-admission-closeout.json)

**12 December · table qualification deferred at RAM admission.** After the GPT-OSS read-only trial closed, 21 idle samples peaked at **6.677 GiB** available. The smallest reviewed profile requires **7 GiB**. Zero native table modes ran. The live Continue observer advanced to its own admission window for the saved-edit and changed-rule workflow. [Exact samples and editor handoff](../../../reports/2026-12-12-qwen4-table-deferred-editor-admission-active.json)

**12 December · queue a fresh real Continue save and reread.** After the compiled table qualification closes or defers, the same isolated workbench will try the original edit and same-chat changed-rule exercise. It preserves the actual file returns, the accepted diff and the post-edit rule check as separate evidence. The 8K CPU q8_0 profiles retain the **7.0 GiB** minimum and native readmission after workbench launch. The previous saved edit has a **6/6** isolated grade. The queued workbench and Copilot have no new results. [Verified registration](../../../reports/2026-12-12-gpt-oss-medium-file-closeout-and-qwen4-continue-queue.json)

**12 December · next idle window registered.** The earlier compiled comparison deferred before loading any mode. Its replacement waits for the owned one-tool GPT-OSS trial to close or defer cleanly. The inherited table trial still requires at least **7.0 GiB** available. It compares the ordinary numbered Q4 shards, the same table selected explicitly and the missing-table rejection. A pass would support the storage-saving path. An alternate publisher trunk with the standalone table still needs its own native qualification. [Verified queue and fixed limits](../../../reports/2026-12-12-gpt-oss-low-row-and-qwen4-table-idle-queue.json)

**12 December.** The three-arm lookup-table check is registered after the LFM3 ledger publication. Verified the same compiled loader and exact arguments as the earlier deferred comparison. The entry floor for the lightest profile remains **7.0 GiB**. The matching short replies, expected missing-table rejection and subsequent publisher split-trunk qualification are pending. [Exact retry and admission settings](../../../reports/2026-12-12-qwen4-table-admission-after-merged-ledger.json)

**12 December.** The compiled CPU lookup-table view passed binary-manifest and argument preflight. It waits behind the LFM3 format arms for fresh memory admission. Compare the stock table in the installed Q4 with the same bytes selected from its mixed shard, then verify the intentional missing-tensor rejection. A qualified reuse route would avoid the **10.73 GiB** duplicate table and make the precision rotation feasible with two large donors. The real split-trunk load still has its own check. [Compiled loader and storage routes](../../../reports/2026-12-12-qwen4-compiled-table-view-and-storage-fork.json)

**12 December.** Qwen4's six-minute Continue retry deferred before opening the workbench. **31** samples peaked at **5.30 GiB** available, below the **7.0 GiB** gate. The installed LFM3 precision comparison selected the same **1.0 GiB** resident ceiling for its three arms. Q6_K passed native admission at **5.35 GiB** available and sent the **178-token** TTL/LRU request with thinking off. Its single **8K CPU f16** slot reserved **101 MiB** of attention KV and **0.61 MiB** of recurrent state. The same Python, two-file invoice and SQLite prompts are registered for Q4_K_M and QAD Q4_0, subject to fresh admission. [Admission, exact prompt and launch evidence](../../../reports/2026-12-12-qwen4-retry-deferred-and-lfm3-q6-precision-dispatched.json)

**12 December.** Qwen4's **1.0 GiB** Continue fallback deferred before opening the workbench. Available RAM reached **6.72 GiB** across **16** samples, below the **7.0 GiB** gate. About six seconds after the last sample, the next scope measured **7.15 GiB**. The next Qwen4 attempt extends the sampling window to six minutes and retains both fresh qualifying readings and the independent native check. The idle ledger export precedes that attempt. [Measured admission](../../../reports/2026-12-12-qwen4-smallest-editor-deferred-and-bolt-file-route-admitted.json) [Next exact Continue registration](../../../reports/2026-12-12-qwen4-editor-recheck-and-ledger-export-registered.json)

**12 December.** Verified the full tensor directories for the three pinned Unsloth Qwen4 trunks. Each declares **912** total tensors and holds **911**, so the external IQ4_NL lookup table fills the one missing tensor. Their numbered stock tables are IQ4_NL, Q5_1 and Q8_0 respectively. The installed Q4 tensor reproduces the publisher's standalone **4 KiB** table prefix when it is combined with the exact publisher header. The complete table copy still needs a full SHA-256 match. Keeping one shared table and cycling one trunk at a time, the Q6 arm needs **50.41 GiB** free including reserve. E: had **12.80 GiB** free. A projected route keeps the installed Q4 and GPT-OSS weights and clears the Q6 requirement by **1.22 GiB** after the idle Bolt, Sarvam 30B, Sarvam-M and LFM3 Q6 files are eligible for exact rotation. The two Sarvam weights plus Bolt can fit Q4 and Q5 with the same table. Recheck the gap for Q6 before considering the fourth file. No weights were moved. [Exact header, loader and storage projections](../../../reports/2026-12-12-qwen4-fixed-table-loader-and-storage-path.json)

**12 December.** Added a **1.0 GiB** Qwen4 editor working-set choice with a **7.0 GiB** admission floor. The last failed window had **six adjacent sample pairs** that would have met the new floor. The exact Continue save and changed-rule test, CPU 8K slot, q8_0 cache, six GiB headroom, and stop limits stay fixed. The new test waits behind the active Bolt coding suite. The same three Bolt file variants wait behind Qwen4. [Fallback and current queue](../../../reports/2026-12-12-qwen4-editor-1gib-fallback-and-serial-queue.json)

**12 December.** Dropping three archived Qwen4 reasoning blocks preserved both exact facts and strict JSON in the matched 8K CPU q8_0 replay. Measured input was **2,872 vs 2,260** uncached tokens. Keeping history took **929.19 s** and dropping it took **859.41 s**. Prefill fell by **122.33 s** and total time by **69.78 s**. The owned Job closed with the reviewed event history unchanged. The changed-rule editor check remains open. [Verified paired replies and Windows samples](../../../reports/2026-12-12-qwen4-archive-thinking-retention-pair-closed.json)

**12 December.** **Qwen4 kept the updated rule and earlier chat marker at 1.25 GiB working set.** The 8K CPU q8_0 preserve arm completed strict JSON and both exact facts in **929.19 s**. Native prefill of **2,872 uncached tokens** took **870.03 s**. The paired drop-old arm renders **2,260 tokens** and is running. Its result determines whether to remove old reasoning from this history. This was a supplied-history API replay. The live Continue and Copilot follow-ups remain open. [Exact response proof](../../../reports/2026-12-12-qwen4-archive-preserve-exact-final.json)

**12 December ? current saved-history prefill reaches the resident cap.** In the preserve arm, the working set stayed near **1.25 GiB** as native prefill passed **1,600** and **2,080** tokens. Private commit stayed near **976 MiB**. E: recorded median **474.7 and 471.7 MiB/s** across the host at those positions. Confirm the paired drop-arm samples and exact finals after closure. [Live Windows evidence](../../../reports/2026-12-12-qwen4-archive-preserve-prefill-paging.json)

**12 December ? the 1.25 GiB saved-history profile started.** Admission readings were **7.52 and 7.55 GiB**. The actual native renders measured **2,872 and 2,260** tokens. Removing three historical reasoning blocks saved **612 tokens** while preserving the updated source. The preserve request started first. Reply quality and changed-rule grading remain pending. [Rendered inputs and actual dispatch](../../../reports/2026-12-12-qwen4-saved-history-1p25-first-request-live.json)

**12 December ? 32K replay deferred before startup.** The exact **24,570-token** occupied-source fixture retained its **4 GiB** resident profile. Seven fresh samples reached at most **7.50 GiB** against **10 GiB** required. No inference ran. [RAM disposition](../../../reports/2026-12-12-qwen4-32k-occupied-ram-deferred.json)

**12 December ? add smaller resident caps to the saved-history replay.** The same direct archive test retains the original **8K** context, q8_0 cache, reasoning budget, payloads and **1,200 s** deadline. The **1.25 and 1.0 GiB** fallbacks retain **6 GiB** system headroom and the existing stop rules. The original larger caps remain first in admission order. A fresh RAM check follows Bolt's native scope. These smaller caps may increase weight paging. [Four-profile preflight](../../../reports/2026-12-12-qwen4-saved-history-lower-resident-replay-preflight.json)

**12 December ? the new actual Continue changed-rule retry deferred.** Windows reached at most **7.16 GiB** against the verified **9 GiB** start requirement. The owned synthetic workbench was never created. Its earlier saved edit and isolated score stand. Live changed-rule retention remains open. [Measured workbench gate](../../../reports/2026-12-12-qwen4-continue-after-history-replay-ram-deferred.json)

**12 December ? native saved-history replay deferred.** The two-arm archive test still has no native reply. Available RAM reached **7.14 GiB**, short of the smaller **2 GiB** resident profile's **8 GiB** entry gate. The archived source bytes and marker are unchanged for the next admitted replay. [Measured gate](../../../reports/2026-12-12-qwen4-saved-history-replay-ram-deferred.json)

**12 December ? 32K replay with 24,570 supplied tokens registered.** The full token vectors for cold and repeat match. The middle-edit arm preserves **12,194 prefix** and **12,372 suffix** token IDs and changes four. The 67-token omission control retains the original rubric. Match the 16K CPU q8_0 settings at **4 GiB** resident, with checkpoint snapshots off. The ordinary **1,200 s** comparison cutoff remains. Each occupied request also has a **2,900 s** diagnostic allowance because the 16K cold prefill alone took **1,070.45 s**. The recheck used vocabulary-only execution. Native memory and quality at 32K remain open. [Exact preflight](../../../reports/2026-12-12-qwen4-q4-cpu32k-actual-source-replay-preflight.json)

**12 December · restore the pending live changed-rule check.** The dedicated Continue test is registered after the direct history replay with the existing **3.0 GiB** working-set ceiling and **9.0 GiB** idle requirements. The original acceptance and updated rule test run only in a new owned copy of the synthetic workspace. The preflight matched the earlier renderer tool ID and arguments and rejected a changed ID and cancelled stream. An earlier deferral remains recorded. [Live editor profile and next handoff](../../../reports/2026-12-12-qwen4-live-editor-after-history-replay-preflight.json)

**12 December · queue the native saved-history reasoning control.** The two requests reuse the verified synthetic Continue history, supply the same updated instruction verbatim and disable new tool calls. They differ only in `preserve_thinking`. One CPU 8K q8_0 slot uses the previous editor's exact launch arguments and the same output and reasoning caps. It selects the **2.5 or 2.0 GiB** resident profile only after its corresponding **8.5 or 8.0 GiB** load admission. Verify that the actual rendered delta consists of three old reasoning blocks. Score the exact changed label and the earlier chat marker separately. This is a direct replay, with the live editor changed-rule test still open. [Replay plan, source pins and admission](../../../reports/2026-12-12-qwen4-saved-history-thinking-native-replay-preflight.json)

**11 December · close the matched Qwen4 stock/trace residency sweep.** Both 16K CPU q8_0 Jobs closed with all five request and output pairs identical. The 1K middle edit sampled **15.8 MiB** in the named arenas, the 3,072-token cold request sampled **57.4 MiB**, and omission sampled **17.3 MiB**. Allocation stayed fixed. All five inputs reprocessed in full with checkpoints disabled. Both 8K profiles deferred at the 9 GiB load floor. Flint's resumed queue has the exact closed Qwen4 receipts. [Matched outcomes and complete page evidence](../../../reports/2026-12-11-qwen4-16k-kv-page-sweep-closed.json)

**11 December · measure Qwen4's physical cache residency on Windows.** The verified 16K CPU q8_0 runtime had **70,555 resident pages** across attention, sparse index and recurrent state at readiness. After the exact **1,024-token** cold input, **15,928 pages** remained resident. The three allocated ranges stayed fixed. The stock and traced runtime returned the same one-token output. The exact repeat processed all 1,024 input tokens again and its sample held **61.0 MiB** in the three buffers. [Live page counts and ownership](../../../reports/2026-12-11-qwen4-trace-first-live-cache-pages.json)

**11 December · link the Qwen4 trace and start the 16K stock control.** The traced CPU DLL matched all 270 stock exports, direct imports and the rest of the runtime. Both 8K arms deferred at the 9 GiB RAM admission. The 16K stock control processed all 1,024 tokens on the exact repeat and middle edit with saved checkpoints off. The native log records full reprocessing. Actual traced page data is pending. Flint at 3.5 and 2.5 GiB and the two isolated SQLite grades will run after this Qwen4 queue closes. [Build and live control evidence](../../../reports/2026-12-11-qwen4-trace-dll-linked-and-stock-prefix.json)

**11 December · prepare a separate 8K Copilot profile on VS Code 1.150.0.** The two current loopback entries each advertise 131,072 context tokens. The owned Qwen4 CPU trial uses an 8,192-token slot. Its private profile reserves 6,144 input tokens and 1,024 output tokens, leaving 1,024 for headroom. The offline checks reject a stale alias, the 131K profile against the 8K backend, and input plus output over the slot. The active user profile remains untouched. A live Copilot request, exact file delivery and an actual saved edit still need verification. [Read-only installed-profile and fixture evidence](../../../reports/2026-12-11-copilot-1150-qwen4-owned-budget-preflight.json) · [VS Code Custom Endpoint documentation](https://code.visualstudio.com/docs/agent-customization/model-providers)

**11 December · queue the Qwen4 changed-rule check after Sarvam.** Keep the previously working 3 GiB profile, four exact attachments and two tools. The preflight matched the saved edit's actual automatic call and rejected a changed call ID and the old cancelled answer. The receiver checks the reviewed Windows stopping history in the new scope. After a fresh 9 GiB RAM and 12 GiB commit admission, the live test repeats the scoped save and checks that the same chat receives the updated rule. [Reviewed serial preflight](../../../reports/2026-12-11-qwen4-continue-ws3-changed-rule-serial-preflight.json)

**11 December · 2 GiB completed the reads and ran out of time on the edit.** The third request carried the same content and settings as the 3 GiB save control after linking the two generated tool IDs. The server had generated 578 tokens by cancellation, and the recorder preserved 40 partial tool fragments with no terminal event or visible reply. The 3 GiB control completed 914 tokens in its third request. All fixture hashes matched their starting values in the 2 GiB run. The 20-minute comparison and the 30-minute diagnostic both ended without a save. The clean stop provides a completion-time outcome only. [Closed paired diagnostic](../../../reports/2026-12-11-qwen4-editor-ws2-closed-without-save.json)

**11 December · cache reuse preserved across RAM ceilings.** The second Continue request used 1,601 input tokens, with 1,508 reused and 93 fresh, at both 2 GiB and 3 GiB resident. Both issued the same `read_file docs/host.md` call in 49 output tokens, and both subsequent requests carried the exact contents. At 2 GiB the read took **123.47 s** versus **60.03 s** at 3 GiB. About **54.24 s** of the **63.44 s** difference was decode. The two conditions have one observed turn each. The extended saved-edit and changed-rule trials remain open. [Requests, cache and memory receipts](../../../reports/2026-12-11-qwen4-editor-second-tool-cache-2gib-3gib.json)

**11 December · matched first editor tool call at 2 GiB and 3 GiB.** Both launches received the same 6,069 request bytes, rendered 1,399 input tokens with no cache reuse, and returned the exact `read_file` call for `src/config_loader.py`. The 2 GiB profile took **594.00 s** versus **362.28 s** at 3 GiB. Native prefill took **386.43 s** versus **281.95 s**. Minimum available RAM was **5.87 GiB** at 2 GiB and **5.53 GiB** at 3 GiB, with different desktop conditions across the two runs. The 2 GiB follow-up delivered the exact file body. Saving and applying the changed rule are still live. [Matched first-turn evidence](../../../reports/2026-12-11-qwen4-editor-identical-first-tool-2gib-3gib.json)

**11 December · next-turn context vs prompt-cache reuse.** The native replay matches the three completed editor inputs at **1,399 / 1,601 / 1,746** tokens. Within the same user turn, the carryover switch leaves the render and vector unchanged. For the synthetic next question, it removes only the three old reasoning bodies and takes input from **2,782 to 2,170 tokens**, or **2,876 to 2,264** with the updated rule supplied verbatim. Compared with the recorded automatic post-edit prompt, shared input falls from **2,721 to 1,399**. That prompt has no recorded output, so these are bounds from input IDs without an observed slot hit. Keep default carryover for the primary live follow-up. Then run a matched cold/unchanged-repeat/changed-rule arm with carryover disabled, preserving tools, rule bytes, effort and output reserve. [Native replay](../../../reports/2026-12-11-qwen4-continue-native-reasoning-context-cost.json)

**11 December · the smaller editor scope deferred.** Six pre-workbench observations remained below **8 GiB** available RAM. Neither the owned VS Code instance nor backend launched. The previous saved edit and its exact behavior grade remain valid. The live changed-rule run stays pending, and the serial worker advanced to the next model's transfer. [Capacity and transfer evidence](../../../reports/2026-12-11-coder32-transfer-live-and-qwen4-compact-deferral.json)

**11 December · a smaller editor profile is queued.** The exact 3 GiB profile measured **8.16 GiB** after the owned editor opened and deferred at **9 GiB**. The new 2 GiB resident ceiling requires **8 GiB available** and preserves the same **6 GiB** margin above the cap, both independent stop limits and the same CPU 8K q8_0 profile, editor tools and changed-rule task. Native fit and test outcomes remain pending. [Verified window and condition changes](../../../reports/2026-12-11-qwen4-continue-ws2-queued-preflight.json)

**Suppress old reasoning as a separate context control.** Qwen's template defaults to preserving prior reasoning. We rendered four exact Continue requests through the installed GGUF's template offline. They all belong to the same user turn and produced byte-identical prompts with the setting either way. Appending the prepared changed-rule question as a synthetic next user turn removed exactly three older reasoning blocks, **2,748 UTF-8 bytes**. Assistant text, tool calls, and tool results were byte-identical after removing those three spans. That count measures rendered bytes. It establishes neither native token savings nor a faster request. After the real changed-rule check, test the same frozen two-turn history with the default and then with request-level carryover disabled. Compare fully cold requests separately from unchanged-repeat and middle-edit reuse. Measure native input and reused tokens, the first fresh-rule answer, grounded citations and whether the edited assignment is followed. A shorter history that invalidates a cached prefix can still cost more prefill. [Qwen4 model card](https://huggingface.co/Qwen/Qwen4-35B-A3B#thinking-control) · [Local offline render evidence](../../../reports/2026-12-11-qwen4-continue-prior-reasoning-render.json)

**11 December · the retry at the reviewed threshold deferred again.** The serial Qwen4 changed-rule retry reached **8.90 GiB available RAM** against **9.0 GiB** required, with **29.41 GiB** available commit. Neither the owned workbench nor its backend started. The earlier actual save and **6/6** behavior grade remain valid. The real changed-rule response still needs a fresh admitted editor run. [Second admission receipt](../../../reports/2026-12-11-qwen4-continue-post-edit-new-native-gate-deferral.json)

**11 December · preserve the retry's capacity deferral.** Available Windows RAM recovered to **9.19 GiB** in the last pre-workbench sample. The inherited launcher threshold was **9.25 GiB**, and no editor or backend started. The previously reviewed backend requires **9.0 GiB** available and **12 GiB** available commit. The next serial retry uses those reviewed values for its outer check, then retains fresh native checks after editor startup and the original **3 GiB** running RAM floor. It waits behind Qwen3-32B and K2. [Admission evidence and scope](../../../reports/2026-12-11-qwen4-continue-post-edit-outer-gate-deferral.json)

**11 December · the actual Continue save passes all six isolated test groups.** Graded the exact saved `src/config_loader.py` after its owned backend closed. The network-isolated evaluator reports **6/6 groups and 12/12 points**. It checked deep mutation isolation, dictionary/scalar conflicts, false and empty values, invalid roots, nested defaults and unknown keys, and repeat calls. The grade uses the file written by the normal editor acceptance, with the final newline verified in the save receipt. The real changed-rule response is still on its own follow-up. [Exact saved file grade](../../../reports/2026-12-11-qwen4-continue-exact-saved-merge-behavior.json) · [Save and wire evidence](../../../reports/2026-12-11-qwen4-continue-cpu8k-saved-edit-and-followup-stop.json)

**11 December · Continue saved the generated Python edit in 19m 03s.** The dedicated 8K CPU run returned the exact target and host documents, then completed the scoped edit. The normal Accept control saved only `src/config_loader.py`. VS Code added one final newline to the proposed bytes, and the AST is identical. The original saved file is preserved for isolated behavior grading. Continue automatically started a post-edit tool continuation. The controller stopped on the busy composer before sending the changed-rule question. At backend exit, available Windows RAM rose from **5.66 to 8.77 GiB** across one **1.50 s** interval without an app closure or memory trim. [Save, wire and exit evidence](../../../reports/2026-12-11-qwen4-continue-cpu8k-saved-edit-and-followup-stop.json)

**11 December · measure the live 8K Continue prefill.** The owned CPU-only run maps **30.63 GiB** of weights with a **3 GiB** resident ceiling. The 8K q8_0 context allocates **85.00 MiB** for attention KV, **21.25 MiB** for the sparse index, and **63.09 MiB** for recurrent state. In a 20.91 s sample, the exact first request advanced 128 input tokens while volume-wide E: reads increased by **6.79 GB**. Available system RAM was **5.64–5.77 GiB**. The sample supports testing a larger resident ceiling under fresh admission using the same editor packet. KV precision remains a separate comparison. This capture covers the first input phase only. [Owned CPU prefill and memory counters](../../../reports/2026-12-11-qwen4-continue-cpu8k-first-prefill-window.json)

**11 December · the repaired editor route completed two scoped reads.** Qwen4 first called `read_file` on `src/config_loader.py`, then on the existing `docs/host.md`. Their unmodified contents reached the next two requests. The first tool reply finished in **341.53 s** with **263.00 s** of prefill across **1,399 input tokens**. The second finished in **57.44 s**. The controller required an edit at turn two and cancelled the third request, with the fixture files unchanged. The next workflow allows bounded reads from the frozen fixture before reviewing the actual edit proposal. [Exact closed wire receipts](../../../reports/2026-12-11-qwen4-continue-async-scoped-read-stop.json)

**11 December · asynchronous attachment retry reached the backend.** Continue's four exact file selections completed after the owned composer waited for each insertion. All four source bodies, including the Python file and linked Python rule, matched in the serialized turn sent to the one-slot 8K CPU endpoint. The request carried the measured two-tool schema, 1,024 output tokens and a 512-token reasoning budget. This checkpoint verifies input delivery on the repaired route. The scoped tool return, saved edit, isolated grade and changed-rule reread are still in progress. [Initial wire and source proof](../../../reports/2026-12-11-qwen4-continue-async-attachments-initial-wire.json)

**10 December · four-turn CPU history and changed rules.** A matched set of four one-slot, 8K CPU q8_0 runs held the exact 6,236-token input, weights, four CPU threads and 4 GiB working-set cap fixed. Four checkpoints at 1,024-token spacing retained a state at token 3,009, just before the changed rule at 3,027. The model read the remaining 3,227 tokens and returned the correct new rule. [Completed four-checkpoint run](../../../reports/2026-12-10-qwen4-multiturn-6236-cp4-spacing1024-closed.json)

| Checkpoint count and minimum spacing | Cold | Exact repeat | Middle edit | Source omitted |
|---|---:|---:|---:|---:|
| Two, 8,192 tokens | 852.66 s | 117.94 s, 6,232 reused | 931.14 s, zero reused | 30.38 s, exact `UNKNOWN` |
| Two, 1,024 tokens | 915.53 s | 135.69 s, 6,232 reused | 889.36 s, zero reused | 28.36 s, exact `UNKNOWN` |
| Four, 8,192 tokens | 874.14 s | 120.28 s, 6,232 reused | 952.61 s, 13 reused | 27.47 s, exact `UNKNOWN` |
| Four, 1,024 tokens | 910.80 s | 143.63 s, 6,232 reused | 570.92 s, 3,009 reused | 28.64 s, exact `UNKNOWN` |

All four middle edits used the new rule and passed seven facts and six source mappings. With 1,024-token spacing, two checkpoints evicted the state at 3,009. Four kept it, lowering middle-edit prefill from **769.84 to 449.45 s** with identical visible answers and 229 generated tokens in each arm. The four-checkpoint run retained **252.376 MiB** of snapshots, up from **126.188 MiB** with two. It reached **1.206 GiB** private commit and **4.00 GiB** resident, with **5.08 GiB** minimum available host RAM. A first admission at **9.84 GiB** was refused and kept separately. All four native Jobs closed with unchanged monitored events. Later turns must carry the relevant input for a live client to realize these gains. [Two, 8,192 spacing](../../../reports/2026-12-10-qwen4-multiturn-6236-cp2-spacing8192-closed.json) · [Two, 1,024 spacing](../../../reports/2026-12-10-qwen4-multiturn-6236-cp2-spacing1024-closed.json) · [Four, 8,192 spacing](../../../reports/2026-12-10-qwen4-multiturn-6236-cp4-spacing8192-closed.json) · [Pre-load refusal](../../../reports/2026-12-10-qwen4-context-admission-and-serial-handoff.json)

## 10 December higher-precision experiment design

Qwen4's GGUF precision label can change both the main weights and the n-gram table. Unsloth ships Q4 with IQ4_NL, Q5 with Q5_1 and Q6 with Q8_0. Holding the IQ4_NL table constant reduces the Q6 set from **47.45 GiB** to **37.91 GiB** and isolates the main-weight change for the frozen coding, multi-file and editor comparisons. The current E-drive reserve prevents either Q6 transfer. Compare against an Unsloth Q4 baseline with the same standalone table, then change only the table on the chosen trunk. Five matching table windows establish sampled compatibility with the local ggml-org weights. The installed multi-tensor shard cannot itself serve as the one-tensor extra required by the current loader. [Exact measurements and storage scenarios](../../../reports/2026-12-10-qwen4-constant-engram-precision-preflight.json)

## 10 December JavaScript and editor checks

**10 December · Continue reached the correct model before the backend refused admission.** The Activity Bar and `View: Show Continue` sequence revealed the expected composer with the correct model selected. The CPU backend then saw **8.66 GiB** available RAM against its **10 GiB** load requirement. Available commit was **12.34 GiB**. The owned window closed and no model request or edit was sent. Local repository checks ran around this setup, so the recorded host sample cannot attribute consumption to any one app. [Renderer, native admission and close receipts](../../../reports/2026-12-10-qwen4-continue-composer-ready-and-ple-admission.json)

The unchanged fenced JavaScript merge passed **8/8** frozen checks. The original reply failed the source-only format. The frozen pool grader produced no usable score. A separate test invoked all three callbacks and still observed the returned promise pending at **200 ms**, which confirms the merge and pool results need separate treatment. [Isolated grades](../../../reports/2026-12-10-three-model-isolated-coding-grades.json)

In the isolated VS Code window, `View: Show Continue` surfaced the expected selected model and an empty writable composer. The backend was off throughout this check. A real accepted, saved and graded edit and a subsequent changed-rule read remain open. [Renderer receipt](../../../reports/2026-12-10-continue-owned-renderer-command-proof.json)

**10 December · all four occupied 16K-slot cases closed.** One CPU slot, q8_0 K/V and a 4 GiB working-set ceiling. The two long repeats reprocessed the full input. Cold and unchanged outputs matched byte for byte. The changed rule was applied and omitting its source returned exactly `UNKNOWN`. LFM3's six-file tool comparison followed the clean owned shutdown. [Exact request, memory and event receipts](../../../reports/2026-12-10-qwen4-q4-cpu16k-occupied-closed.json)

| Input case | Actual input | Native prefill | Whole request | Correctness |
|---|---:|---:|---:|---|
| Cold | 12,267 | 1,070.45 s | 1,161.26 s | 7/7 facts and 6/6 source mappings |
| Unchanged | 12,267 | 1,066.05 s | 1,158.64 s | Same exact final |
| Changed rule | 12,267 | 1,088.82 s | 1,178.42 s | New value, 7/7 facts and 6/6 mappings |
| Source omitted | 67 | 12.70 s | 33.09 s | Exact `UNKNOWN` |

**10 December · Q4 trunk, lookup table and draft.** The installed ggml-org Q4 has **882** tensors across two data shards and a metadata-only first shard. Its **11.52 GB** IQ4_NL lookup table shares shard 2 with 117 other tensors. The base has 40 blocks and the co-published MTP head is an external file. The publisher has two **1.087 GB** Q4_0 head revisions with matching GGUF headers and different full hashes. The three target shard hashes match across those revisions. This gives a controlled earlier-versus-current head comparison after admission. [Exact shard and head inventory](../../../reports/2026-12-10-qwen4-installed-q4-shard-and-mtp-layout.json)

**10 December · unchanged 16K-slot replay.** With zero checkpoints the second reply processed the same **12,267** tokens in **1,066.05 s** and returned the byte-identical correct final at **1,158.64 s**. Private commit moved from **1.06927 to 1.06964 GiB**, and the process stayed at its **4 GiB** working-set ceiling. Both the cold and repeat made the 1,200-second comparison window. [Matched result](../../../reports/2026-12-10-qwen4-q4-cpu16k-occupied-repeat.json)

**10 December · first occupied 16K slot.** Qwen4 used all **12,267** cold input tokens with zero reuse. Its strict final contained **7/7 facts and 6/6 source mappings**. Prefill took **1,070.45 s**, first visible text arrived at **1,099.41 s**, and the response finished in **1,161.26 s**. Attention and sparse-index buffers reserved **170.00** and **42.50 MiB** at readiness, twice their 8K sizes. The recurrent buffer remained **63.09 MiB**. Process private commit moved from **1.0634 to 1.0671 GiB** across the request. This is whole-process memory under a **4 GiB** residency ceiling. [Measured cold case](../../../reports/2026-12-10-qwen4-q4-cpu16k-occupied-cold.json)

**10 December · prompt checkpoints at 4K and 6K.** With two checkpoints enabled and prompt RAM cache still disabled, exact repeats reused **4,062/4,066** and **6,140/6,144** tokens. Both token sizes preserved all seven facts and six source mappings. At 6K the unchanged reply finished in **74.47 s**, against **754.80 s** with zero checkpoints. Changing one rule forced full prefill and returned the new value in **660.30 s**. Omission returned exact `UNKNOWN`. The separate 16K-slot control uses zero checkpoints to measure cold and unchanged-prefill cost at a higher actual input. [4K cohort](../../../reports/2026-12-10-qwen4-q4-cpu-checkpoint2-4096-closed.json) · [6K cohort](../../../reports/2026-12-10-qwen4-q4-cpu-checkpoint2-6144-closed.json)

**13 December · archived file-route check.** Both known-path file arms
opened the root, then the two routers, then the policies. The 1,200-second
arm delivered its scored final and carried all six exact returns into
terminal turns. The 450-second arm carried all six into acknowledged
requests and only three into terminal turns before the cutoff. The
root-only arm remains open. [Exact turn order](../../../reports/2026-12-13-file-probe-archived-route-order.json)

**9 December · capped JavaScript group closed.** Both 512-token reasoning-limit requests reached complete finals in the 4K CPU profile. The deep-merge response took **438.09 s**, with first visible code at **230.59 s**. Source review found recursive cloning, right-side replacement and blocked-key filtering in the merge. The worker-pool success path still leaves its promise unsettled. Both responses used Markdown fences under a source-only instruction. Isolated behavior is unscored. The closed Job advanced to Qwen2.5-Coder-14B. [Closed JavaScript pair](../../../reports/2026-12-09-qwen4-q4-cpu-capped-js-closed.json)

The original JavaScript responses, frozen prompts, grader and isolation code have matching review hashes. Queued the unchanged checks for the next idle interval after the current inference chain. A separate liveness diagnostic will check whether successful worker callbacks all run while the returned promise remains pending. This diagnostic has its own result and leaves the frozen 11-check score separate.

**9 December · completed worker-pool delivery, failed source review.** The CPU 4K profile with a 512-token reasoning ceiling returned one JavaScript fence in **400.28 s**, with first visible code at **231.67 s**. Its `mapLimit` creates and awaits an outer promise. It calls the reject function on error and never calls the resolve function after successful work, so a nonempty successful input can remain pending forever. The isolated 11-check grade remains open while the second JavaScript case runs. The prior output-limited run used different CPU/GPU placement and KV precision, so it is a separate configuration. [Worker-pool source review](../../../reports/2026-12-09-qwen4-q4-cpu-capped-js-pool-source-review.json)

**9 December · all four 6K context cases finished.** Without context checkpoints, the 8K CPU slot processed all prompt tokens on every request. The model applied the changed middle rule and returned exactly `UNKNOWN` when its source was omitted. The owned Job exited cleanly and the recorded Windows event inventory matched before and after. [Closed 6K series](../../../reports/2026-12-09-qwen4-q4-cpu8k-occupied-6144-closed.json)

| Case | Actual input tokens | Reused tokens | First visible text | Wall time | Exact result |
|---|---:|---:|---:|---:|---|
| Cold | 6,144 | 0 | 722.14 s | 787.09 s | 7/7 facts and 6/6 source mappings |
| Unchanged repeat | 6,144 | 0 | 685.73 s | 754.80 s | Identical final text |
| Changed middle rule | 6,144 | 0 | 619.91 s | 699.03 s | Changed rule applied, 7/7 facts and 6/6 source mappings |
| Source omitted | 67 | 0 | 29.86 s | 30.81 s | Exact `UNKNOWN` |

**9 December · repeated 6,144 input tokens.** The repeated answer was byte-identical to the cold final and again passed all seven facts and six source mappings. The only request change enabled prompt reuse. The runtime processed all 6,144 tokens again and reported zero reused tokens. The repeat took **754.80 s**, with **653.68 s** of native prefill and first visible text at **685.73 s**. The matched cold run took 787.09 s, with 694.16 s of prefill. Both produced 180 completion tokens. The changed-middle case started in the same slot. [Exact cold and repeat measurements](../../../reports/2026-12-09-qwen4-q4-cpu8k-occupied-6144-repeat.json)

**9 December · first 6,144-token answer.** The cold case reached first visible text at **722.14 s** and finished in **787.09 s**. It kept all seven facts and six source mappings, with the same visible JSON bytes as the 4,066-token cold answer. The 8K CPU profile allocated the same **106.25 MiB** for attention and sparse-index caches and **63.09 MiB** for recurrent state. These are native allocation measurements. Process private commit was 0.954 GiB before the request and 0.957 GiB after. The repeat began with a full prefill. The edited and omitted 6K controls follow. [First 6K request](../../../reports/2026-12-09-qwen4-q4-cpu8k-occupied-6144-cold.json)

**9 December · the full 4,066-token tier passed.** Qwen4 read the changed middle value, preserved the other six facts and six mappings, and returned strict JSON in **584.42 s**. It reprocessed all 4,066 prompt tokens. In the 67-token omission control the model correctly returned exactly `UNKNOWN` in **33.11 s**. The earlier cold and repeat also passed. The owned CPU Job closed with the stopping-event inventory intact. The 6,144-token successor started on the same CPU 8K profile. These supplied-context results establish freshness and abstention for this synthetic packet. The saved Continue edit and live rule reread remain open. [Four completed requests and closed Job receipt](../../../reports/2026-12-09-qwen4-q4-cpu8k-occupied-4096-closed.json)

**9 December · repeated 4,066 input tokens.** The visible JSON matched the cold answer byte-for-byte, retaining 7/7 facts and 6/6 source mappings. The response took **631.66 s**, compared with **715.31 s** cold. The server reused **zero tokens** and spent **526.42 s** in prefill. Most of the wall-time difference was faster decoding of the same 180-token output. The repeated request changed only the prompt reuse flag. Test two context checkpoints on the same launch and require a restored prefix, unchanged cold and repeated answers, and the correct updated fact after the middle edit. [Cold and repeat receipts](../../../reports/2026-12-09-qwen4-q4-cpu8k-occupied-4096-repeat.json)

**9 December · real 4,066-token input in the 8K slot.** CPU q8_0 K/V, four threads and a 4 GiB working-set cap delivered a strict final with **7/7 exact facts and 6/6 source mappings** in **715.31 s**. The cold slot reported zero cached tokens. Native prefill took **540.32 s** at 7.53 tok/s and decode took **174.50 s** at 1.03 tok/s. The preallocated attention and index buffers used 106.25 MiB total. Recurrent state used a separate 63.09 MiB. Process private commit was 0.953 GiB just before the request and 0.957 GiB just after. Resident working set reached the cap after touching more mapped pages. These snapshots include the model and runtime as well as cache. The full warm-repeat, changed-source and omission results remain open at this checkpoint. [Cold case and timings](../../../reports/2026-12-09-qwen4-q4-cpu8k-occupied-4096-cold.json)

**9 December · outcome of the two-tool Agent edit.** The first Agent request used 2,372 input tokens with zero reuse. Reading the prompt took 566.03 s, generation took 71.86 s, and the complete `read_file` call took 638.06 s. Continue returned the exact bytes of `src/config_loader.py` to the model. The shared 30-minute editor session ended 258 s into that next response, before an edit was delivered. All ten fixture files retained their hashes. The next editor trial needs its own edit clock, with Chat setup timed separately. The saved edit and fresh-rule scores remain open. [Agent calls, source verification and stopping evidence](../../../reports/2026-12-09-qwen4-q4-continue-4gib-agent.json)

**9 December evening · live Continue on the 4 GiB CPU profile.** The bare native greeting took 8–20 s. Continue sent 516 tokens for its greeting, generated 143 and displayed `READY` after 193.94 s. On the next turn it received all four attached files byte-for-byte, reused 658 of 1,167 input tokens and returned its answer in 607.04 s. It identified all three bug families and distinguished the active Python rule, the superseded path and two unread documents. Its falsy-value explanation needs one qualification. An empty dictionary merges with an existing dictionary under the contract's two-dictionaries rule. The subsequent Agent request contained exactly `read_file` and `edit_existing_file`. The same two Chat requests took 100.57 s and 291.09 s under the older 6 GiB limit. Both the host load and run date differed. [Live request timings and reviewed answer](../../../reports/2026-12-09-qwen4-q4-continue-4gib-chat.json)

**9 December evening · smaller CPU working set.** With the same native arguments and 2K CPU q8_0 slot as the previous 6 GiB ceiling, a fresh **4 GiB** ceiling produced exact `READY` in **8.000 s off** and **20.031 s high**. Yesterday's 6 GiB run took 3.563 and 9.171 s respectively. The runs took place on different days with different system loads. The new process peaked at 4.000 GiB resident and 0.878 GiB private commit. Host available RAM stayed above 8.269 GiB in the recorded samples. Model readiness took 7.688 s. One earlier trim of 18 idle Edge renderers preserved all processes. Available RAM moved from 10.749 to 11.271 GiB after four seconds, then reached 12.883 GiB at model admission. The observed changes include concurrent Windows activity. [Exact two-effort settings, timings, resources and clean close](../../../reports/2026-12-09-qwen4-q4-cpu-4gib-qualification.json)

**9 December · tool overhead in actual Continue requests.** Qwen4's stock b13016 template and tokenizer reproduced 3,497 tokens before the read and 3,690 after it. With the exact same messages, including the returned file, retaining only `read_file` and `edit_existing_file` yielded 2,372 and 2,565. The 1,125-token saving per turn justifies a live test. The measured first stock prefill took 417.759 s. Elapsed time, a correct save and fresh instructions on the two-tool arm remain unmeasured. [Four render receipts](../../../reports/2026-12-09-qwen4-continue-tool-token-cost.json) · [Next execution](2026-12-09-research-and-resume.md#run-order)

**8 December · normal Continue with the same Q4 on CPU.** The owned 8K q8_0 server was ready in 5.531 s. Continue returned exact `READY` in 100.573 s and accurately diagnosed all three merge bugs after receiving four byte-exact attached files. The Chat answer took 291.088 s. Agent mode sent 3,497 tokens with zero reuse and requested the target read in 450.506 s. The next request contained the exact file returned by that call. The planned switch stopped that request while it was generating. The Job closed with unchanged Windows events and all ten fixture files matched the starting hashes. A completed CPU proposal, saved edit, isolated grade of that saved file, fresh-rule response and Copilot check remain open. [Four wire exchanges](../../../reports/2026-12-08-qwen4-35b-q4-8k-cpu-live-continue.json) · [Resume point](2026-12-08-owner-switch-plan.md#stop-and-start-here)

**6 December 2026.** Qwen4 delivered an exact cold and repeated greeting on this PC. This establishes native inference for the 31st distinct observed checkpoint. The main question is whether it can follow linked repository instructions and deliver correct code within the complete workflow's budget. The first short prompt has no coding or long-context score. [Measurement summary](../../../reports/2026-12-06-qwen4-35b-q4-first-qualification.json)

Qwen4 is the first challenger because its 35B/3B-active hybrid MoE is a smaller test of the publisher's Qwen3.8-Flash-Next parity claim. The model's n-gram table and sparse-index buffers have separate storage and placement costs. Correct citations, the saved code, and fresh instruction values after an edit will decide whether it fits this workflow. [Publisher card](https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920) · [Matched workflow plan](plan.md)

## Exact starting condition

- Verified all three ggml-org Q4_K_M shards, **32,897,838,496 bytes**, at revision `d41263c4956a3c8eaec6b6f3b7139b0f82fb7f2e`. The first shard is only 10.95 MB and the other two are both required. E had 16,205,045,760 bytes free after the transfer. No additional models were removed during acquisition. [Artifact manifest](artifacts.json)
- Windows x64 llama.cpp **b13016** CUDA 12.4, commit `fac2b1567e5ad734819fb2d30287d7e64721255d`, with the separately built opt-in mmap loader DLL. Six tiny server requests matched 16 greedy token IDs and exact text within each three-case CPU and GPU group. The disable marker appeared only when opted in. The first CLI attempt failed on timestamp parsing, the second exited with a partial async log, and the first HTTP control kept the marker hidden at verbosity 3. The accepted control captured the JSON response and used native verbosity 4. [Loader patch](../../../experiments/llama-mmap-prefetch/README.md) · [b13016 log implementation](https://github.com/ggml-org/llama.cpp/blob/fac2b1567e5ad734819fb2d30287d7e64721255d/common/log.cpp#L464-L475)
- One 4,096-token slot, 30 of 41 layers reported offloaded, routed experts on CPU, f16 K/V on CPU, batch and microbatch 32, six inference and six batch threads, mmap, lazy auto, no repack, automatic flash attention, text only and no draft. The actual embedded template rendered default **high**. The stopped greeting used an 8 GiB commit ceiling each for the native process and its Windows Job, plus an approximately 4.5 GiB working-set cap. The launch arguments and per-request settings are in the measurement summary.
- Server ready in **11.016 s** from the launcher's timer, excluding checksum verification. The Job closed cleanly after both replies, and the checked System event inventory was unchanged across the run. This is a bounded trial on the current host state.

| Request | Prompt tokens / reused | First stream event | First visible final | Full reply | Native decode |
|---|---:|---:|---:|---:|---:|
| Initial, cold slot | 29 / 0 | 8.015 s | 17.437 s | 18.000 s | 2.60 tok/s |
| Identical repeat | 29 / 25 | 0.640 s | 8.031 s | 8.406 s | 3.35 tok/s |

Both requests used temperature 0 and a 96-token cap. Each emitted 27 completion tokens including reasoning and stopped with visible `READY`. The repeat reprocessed four prompt tokens. Measured prefill went from 7.962 s cold to 0.588 s on the repeat. The full Windows page cache was uncontrolled, so cold here means a new server slot.

## RAM and VRAM at 4K

Native buffers reported **1,996.77 MiB** of CUDA model weights and **163.09 MiB** of CPU cache and state. CPU allocation comprised 80 MiB attention KV, 20 MiB sparse-index K and 63.09 MiB recurrent state. The 4,096 cells were allocated during context initialization, and the repeat used 25 cached tokens. A larger occupied prefix and a larger configured allocation are different measurements. This short test establishes the 4K starting allocation and small-prefix reuse. Context growth, edited-file replay and physical page residency still need the actual-input ladder. [Tensor worksheet](../../../reports/2026-12-06-qwen4-context-tensor-worksheet.json)

| System measure | Admission | Worst sampled during greeting |
|---|---:|---:|
| Windows physical RAM available | 13.34 GiB | 8.51 GiB |
| Available commit | 13.72 GiB | 9.63 GiB |
| Free whole-device VRAM | 8,323 MiB | 5,914 MiB |
| Owned process working set / private commit | Before launch | 4.50 / 4.03 GiB |

The system reads include the desktop and other applications. The model's mapped size, process private commit and device-wide VRAM change measure different things. Windows includes reclaimable standby pages in available memory. Existing apps stayed open. [Storage and memory baseline](2026-12-06-resume.md)

## Actual files and first workflow limit

The same 4K profile made six successful read calls across three assistant tool turns. It began with AGENTS.md, then read the Copilot and Claude routers, runtime defaults, host settings and local overrides. All six decoded tool replies in the fourth serialized request matched the frozen files, including the original indentation and blank lines. Native prompt occupancy reached **1,782 tokens** without changing the configured 4K capacity.

| Turn | Native prompt | Reused | Prefill | Decode | Result |
|---|---:|---:|---:|---:|---|
| 1 | 532 | 0 | 121.089 s | 15.141 s | AGENTS.md |
| 2 | 772 | 570 | 48.877 s | 43.657 s | Copilot and Claude routers |
| 3 | 1,152 | 872 | 71.557 s | 65.691 s | Runtime, host and local overrides |
| 4 | 1,782 | Unclosed | Unclosed | Unclosed | 450 s workflow deadline before the first event for this request |

There was no final response to grade for facts, citations, format or honest inventory. The three completed turns establish actual source delivery. The Job closed its owned process and the checked System history was unchanged. Minimum Windows available RAM was **6.52 GiB**, minimum available commit **7.68 GiB**, and minimum GPU free memory **5,855 MiB**. The process peaked at 4.50 GiB working set and 4.57 GiB sampled private commit. This is an API fixture. [Closed file-probe results](../../../reports/2026-12-06-qwen4-35b-q4-first-file-probe.json)

## What the evidence supports

This profile answers brief queries and has VRAM headroom for a matched expert-placement trial. Qwen's CPU residency and small batch keep the first load inside the measured footprint. Cold prefill was only 3.64 tok/s in this 29-token request and native decode was 2.60 tok/s. Repository work has more input, turns and output, so its actual wall time is the next decision point. A fast repeat mainly shows reuse of the identical prefix.

The frozen file probe used 241.524 s of native prefill across its three completed turns and 124.489 s of decode. A short paired placement screen kept the GGUF, slot, CPU f16 cache, default high and sampling fixed. The extra weights added **432 MiB per routed layer** as projected. [Placement measurements](../../../reports/2026-12-06-qwen4-35b-q4-expert-placement.json)

| Routed layers on GPU | Native CUDA weight buffer | Minimum free VRAM | Cold first visible | Repeat first visible | Cold / repeat decode |
|---|---:|---:|---:|---:|---:|
| 0 | 1,996.77 MiB | 5,914 MiB | 17.437 s | 8.031 s | 2.60 / 3.35 tok/s |
| 4 | 3,724.77 MiB | 4,188 MiB | 13.984 s | 5.672 s | 3.43 / 4.84 tok/s |
| 8 | 5,452.77 MiB | 2,386 MiB | 16.390 s | 10.359 s | 2.84 / 2.63 tok/s |

Each condition produced both exact replies with the same 29 prompt and 27 completion tokens. Four GPU-routed layers had the quickest short finals in this pass. Eight used more VRAM and decoded more slowly. The matched file run then used four. The initial serialized requests were identical except for alias. Later model-generated tool turns differed, so their timing includes different token sequences. Cache placement and precision each need an independent control. Compare high with xhigh on the same frozen inputs and deadline after the baseline. The advertised 1M capacity, weight-precision alternatives and other runtimes remain separate tests.

## Matched file workflow with four GPU expert layers

Four layers also delivered all **six exact files**. The first three native prefills totalled **211.594 s**, versus **241.524 s** with CPU experts. Their decode took 92.449 s versus 124.489 s as output varied from 292 to 275 tokens. The fourth request reached 1,765 tokens and began reasoning about 392 s into the workflow. Neither configuration delivered a visible final by 450 s. Four made tangible progress on the same input, with no scored gain in correctness yet. At the lowest sample it left 6.57 GiB of system RAM and 3,930 MiB of VRAM free. [Matched file-probe record](../../../reports/2026-12-06-qwen4-35b-q4-experts4-file-probe.json)

## First executable coding question

The frozen TTL/LRU case used the same four-layer condition, default high effort, 174 actual input tokens, a 1,200 s deadline and a 2,048 completion-token cap. The first visible code arrived after **453.219 s**. The stream hit the output cap after **647.969 s** at **3.39 tok/s** native decode. Prefill took **44.679 s**. Its Python fence was unclosed and the last line was a bare `if`. This is an interrupted answer due to its output budget, so there is no syntax or behavior score. The Job closed its process and the checked event inventory was unchanged. It left at least 5.20 GiB system RAM and 3,685 MiB GPU memory free in the capture. [TTL/LRU output limit record](../../../reports/2026-12-06-qwen4-35b-q4-experts4-ttl2048.json)

The **512-token reasoning ceiling** produced a complete TTL/LRU answer in **355.125 s**, with first visible code at **144.640 s**. The previous 3,072-token run took **1,012.422 s**, with first visible code at **546.969 s**. The server applied the cap and the matched request preserved all other input and launch arguments. Total completion tokens fell from 2,252 to 1,505. Decode speed and system cache conditions also varied between runs. The capped response still wrapped the code in Markdown. This implementation imports only `math` and `collections.OrderedDict`, which the frozen grader allows. Its 34 behavior checks are pending. [Matched TTL/LRU result](../../../reports/2026-12-06-qwen4-35b-q4-experts4-ttl_lru3072-reasoning512.json)

The separate 1,200 s file diagnostic used the same 4K settings and byte-identical initial request. It again returned six exact files. The fourth request reused 1,286 of 1,765 input tokens, then spent **107.802 s** on the remaining prefill. Visible JSON began at **938.484 s** across the workflow. The fourth turn hit its **1,024-token output cap** at **986.640 s** and ended inside the enabled-source citation. That is a distinct output-limit failure after the earlier 450 s deadline failures. It has no instruction accuracy, citation or inventory score. The checked host events were unchanged, and available RAM/commit/VRAM fell to 4.72 GiB, 3.67 GiB and 3,885 MiB. [Extended file output limit](../../../reports/2026-12-06-qwen4-35b-q4-experts4-file1200-output-limit.json)

## TTL/LRU output allowance comparison

Raising the cap from 2,048 to **3,072** was the only change in the serialized request. The model again processed **174 prompt tokens**, reproduced all earlier reasoning and all **3,290 bytes** of the clipped code, then closed the Python block. It reached a natural stop at **2,252 completion tokens**. First code appeared at **546.969 s** and the full answer took **1,012.422 s**, with **2.32 tok/s** native decode. Windows kept at least **5.58 GiB RAM**, **4.21 GiB available commit** and **3,886 MiB VRAM** free. The owned Job closed cleanly and checked events were unchanged. The fenced response fails the source-only format. The original source parsed as Python. The unchanged frozen tester screened out its standard-library `numbers` import. A separate isolated diagnostic allowed that import and ran the identical code through all **34/34 behavior checks**. The raw response still failed the source-only contract. [Isolated review](../../../reports/2026-12-06-qwen4-35b-q4-experts4-ttl3072-isolated.json) [Matched 3,072-token result](../../../reports/2026-12-06-qwen4-35b-q4-experts4-ttl3072.json)

## Frozen interval subtraction and dependency ordering

The first case in the eleven-question queue reached a natural stop with **2,295 output tokens** and 106 actual input tokens. Visible Python began at **402.703 s** and the request completed at **649.734 s**, with 3.66 tok/s native decode. It used default high and the same 3,072-token cap as TTL/LRU. The returned function normalizes intervals and scans sorted cuts, and its Markdown fence fails the raw source-only format. The full original candidate was reviewed and its unchanged response was queued for the 105 frozen behavior checks when the single-engine native queue is idle. [Interval evidence](../../../reports/2026-12-06-qwen4-35b-q4-experts4-intervals3072.json)

Dependency ordering reached a natural stop at **216.625 s** with 108 actual input tokens and 717 output tokens. Visible code began at **101.032 s**. The full candidate uses a min-heap with topological sorting and a cycle check. Its Markdown fence makes this the third raw source-only formatting failure. The isolated run retains the original candidate for all 64 behavior checks. [Dependency ordering evidence](../../../reports/2026-12-06-qwen4-35b-q4-experts4-dag3072.json)

## Frozen streaming CSV

At default high, the streaming parser question hit the **3,072-token output limit** after **767.266 s**. The prompt occupied 179 tokens. The collected response contained **zero visible code bytes**, so syntax, formatting and behavior remain unscored. The owned process closed normally and the checked event inventory matched. A separate 512-token reasoning-ceiling retry with the same 4K slot, output allowance and deadline is armed after isolated grading. [CSV output-limit evidence](../../../reports/2026-12-06-qwen4-35b-q4-experts4-csv_stream3072.json)

The matched 512-token ceiling delivered a complete fenced parser at **302.437 s**, with first visible code at **131.234 s**. The saved response contains two specific bugs. Static tracing of `a\r\nb` predicted a single `ab` field because the CRLF branch never ends the record. Tracing `a\n` predicted an extra blank record because `record_open` stays true after the final line break. The 120-fixture isolated grade is queued on the original code. [Capped CSV and bug traces](../../../reports/2026-12-06-qwen4-35b-q4-experts4-csv_stream3072-reasoning512.json)

## Frozen weighted scheduling

The model returned a fenced dynamic-programming solution with 118 actual input tokens and 1,241 output tokens. The first visible source arrived in 161.500 s and the answer finished in **335.610 s**. The raw response failed source-only formatting again. [Scheduling evidence](../../../reports/2026-12-06-qwen4-35b-q4-experts4-schedule3072.json)

One supplied standalone assertion expects a profit of **17** for six jobs, including one duplicate. Exhaustive enumeration found an optimum of **13**, from jobs `(2, 5, 10)` and `(6, 9, 3)`. This is a bug in the generated example's expectation. The frozen evaluator imports the function under a different module name, so it will leave the standalone test block inactive. The 61 imported-function behavior checks are queued separately.

## Frozen inventory reservation

Qwen4 finished the atomic reservation candidate in **580.250 s**, with first visible code at **474.656 s**, 177 actual input tokens and 1,821 output tokens. The original program validates quantities, aggregates duplicate requests and checks stock before applying reservations. It returned a Markdown fence again. Ten behavior checks for validation and atomicity are queued on the unchanged source. The embedded-test metric is inapplicable because the answer contains only the function definition. [Inventory evidence](../../../reports/2026-12-06-qwen4-35b-q4-experts4-inventory_fix3072.json)

## Frozen two-file money and invoice task

The same high-effort 4K profile hit its **3,072-token output limit** after **692.859 s**. It processed 252 actual input tokens and emitted zero visible code bytes. This is the second reasoning-only output limit in the frozen coding queue. The benchmark records no delivered file pair or behavior score. A matched 512-token reasoning-ceiling retry is armed after the guarded vision lane. [Two-file output-limit evidence](../../../reports/2026-12-06-qwen4-35b-q4-experts4-multi_file3072.json)

The matched retry finished in **501.125 s** and returned both expected file names in a strict JSON object. The shared conversion helper has a rounding bug. It multiplies by 100, quantizes to hundredths and casts to an integer. An independent Decimal calculation reproduces **100 and −100** for the half-cent ties where the contract requires **101 and −101**. The validation follows the shown arithmetic without running generated code. The complete two-file response remains available for the frozen isolated grader. [Two-file retry and rounding evidence](../../../reports/2026-12-06-qwen4-35b-q4-experts4-multi_file3072-reasoning512.json)

## Frozen SQL reporting task

Qwen4 returned one complete query in **200.094 s**, with first visible SQL at **124.953 s**. It separately aggregated items and refunds before joining orders, retained customers without paid orders and broke timestamp ties by order ID. The original Markdown fence failed the SQL-only format check. The unchanged query is queued for all 20 read-only SQLite fixtures. [SQL reporting evidence](../../../reports/2026-12-06-qwen4-35b-q4-experts4-sql_report3072.json)

## Frozen SQL interval merging

The second complete query arrived in **280.656 s**, with first visible SQL at **230.906 s**. It compares each interval's start with the largest end among preceding intervals. This is the intended way to preserve nested intervals and merge touching endpoints. The answer used a Markdown fence again. The unchanged query has 20 separate read-only fixtures queued. [SQL interval evidence](../../../reports/2026-12-06-qwen4-35b-q4-experts4-sql_islands3072.json)

## Frozen TypeScript pagination validation

Qwen4 finished the complete TypeScript answer in **458.594 s**, with first visible code at **316.484 s**. The candidate uses a discriminated union, checks ASCII decimal strings and safe positive integers, and defaults only missing values. It used a Markdown fence despite the source-only instruction. The unchanged answer is queued for strict TypeScript 5.9.3 compilation and 25 additional isolated checks. [TypeScript evidence](../../../reports/2026-12-06-qwen4-35b-q4-experts4-ts_validation3072.json)

## Frozen JavaScript worker pool

The high-effort response reached the **3,072-token output limit** in **618.656 s** after processing 144 input tokens. It emitted no visible JavaScript, leaving format and all 11 behavior checks unscored. This joins CSV and the two-file task as a reasoning-only output limit. The next matched condition keeps the original request and adds only a 512-token reasoning ceiling. [Worker-pool evidence](../../../reports/2026-12-06-qwen4-35b-q4-experts4-js_pool3072.json)

## Frozen JavaScript deep merge

Deep merge began emitting code at **566.500 s**, then reached the **3,072-token output limit** at **629.953 s**. The original response started a recursive clone that filters unsafe keys. It stopped just after the first conditional inside the merge function, before the merge body, closing braces or closing fence. The interrupted program is unscored. The overall queue finished with **seven complete answers and four output limits**. Three limited answers emitted no code. The original 2,048- and 3,072-token TTL/LRU trials are a separate pair. [Deep-merge evidence](../../../reports/2026-12-06-qwen4-35b-q4-experts4-js_merge3072.json)

## Same 1K input in an 8K slot

With four GPU expert layers and mixed CPU/CUDA f16, changing the slot from 4,096 to 8,192 tokens doubled the attention KV and sparse-index arenas from **100.00 to 200.00 MiB**. Host arenas grew from 20 to 40 MiB and CUDA arenas from 80 to 160 MiB. The recurrent arena stayed at **63.09 MiB**. The model runtime reserved those buffers at startup. The replay occupied 1,040 input tokens before generation and reused 1,036 on the exact repeat, then 13 after the middle edit. All four final answers matched the 4K control byte for byte. Cold, repeat, edit and omitted-history ran in **184.782 / 41.359 / 169.671 / 13.109 s**. Host file-cache conditions can vary between runs. The model process peaked at 6.55 GiB private commit and a 4.50 GiB working set. The actual 2K input uses the same 8K slot in the next arm. [Measured capacity pair](../../../reports/2026-12-06-qwen4-35b-q4-experts4-8k-slot-1k-input.json)

The first 2K arm loaded the 8K slot and stopped before any model request. Its shared fitter admitted 1K, 4K, 8K and 12K targets and rejected the selected 2,048-token target. The retry permits that one value in the trial process and keeps the original fixture, bounded search, tolerance, runtime arguments and request limit. A source-only test reproduced the refusal and verified the corrected admission. The original attempt contributes startup allocation and no 2K retrieval score. [Archived harness stop](../../../reports/2026-12-06-qwen4-35b-q4-experts4-8k-slot-2k-input-harness-stop.json)

The corrected retry occupied **2,024 tokens** in the same 8K slot, with the three source blocks beginning at offsets 96, 891 and 1,691 tokens within the supplied document. Every full-information reply again passed **7/7 facts and 6/6 source mappings**. The edit returned the new value and omission returned exactly `UNKNOWN`. All four final bodies matched the 1K replay. Cold, repeat, edit and omission took **258.062 / 42.312 / 247.031 / 11.796 s**. Exact repeat reused 2,020 tokens and the middle edit restored 13. The reserved KV/sparse buffers stayed at **200.00 MiB**, the recurrent state at **63.09 MiB** and the working-set ceiling at 4.50 GiB. Peak private commit was about 6.59 GiB. The 2K condition used a longer per-case deadline. Both trials kept the same output allowance. [Actual 2K occupied input](../../../reports/2026-12-06-qwen4-35b-q4-experts4-8k-slot-2k-input.json)

## 1K context replay on CPU f16 cache

All four cases completed in the same 4K slot. The first three delivered strict JSON with **7/7 typed facts and 6/6 exact source mappings** each. The middle edit returned the new value. With prior input omitted, the model returned exactly `UNKNOWN`.

| Case | Actual input | Reused | Native prefill | Complete request |
|---|---:|---:|---:|---:|
| Cold | 1,040 | 0 | 212.816 s | 299.954 s |
| Identical repeat | 1,040 | 1,036 | 1.137 s | 72.172 s |
| Middle edit | 1,040 | 13 | 177.604 s | 239.204 s |
| Omitted history | 67 | 0 | 8.099 s | 16.140 s |

The cold and repeat finals were byte-identical. The edited prompt shared **430 native tokens** with the original, but the server restored the earlier **13-token recurrent checkpoint** and recomputed 1,027 tokens. In the identical repeat it restored the 1,036-token checkpoint. The active allocation was 80 MiB attention KV, 20 MiB sparse-index KV and 63.09 MiB recurrent state on CPU. The restored state records showed 63.094 MiB per checkpoint. Minimum available RAM was **5.42 GiB**, commit **3.87 GiB** and VRAM **3,847 MiB**. The process peaked at **6.45 GiB private commit** with the 4.5 GiB working-set ceiling. These are measured request and process counters. They do not establish physical page residency per buffer or accuracy in a larger window. [Calibrated context result](../../../reports/2026-12-06-qwen4-35b-q4-experts4-context1k-cpuf16.json)

The matched mixed-placement f16 replay has finished. Both q8_0 placement arms have also finished. Compare forced CPU and offload-requested placement with f16 and q8_0. Measure actual placement for attention, sparse-index and recurrent buffers separately, since offloading can leave some layers on CPU. Larger measured input rungs follow. The separate 512-token file workflow finished before the cache matrix. It kept default high, the 1,200 s workflow deadline and the 1,024-token output budget. Low and xhigh effort settings still need matched trials. A whole task remains incomplete until its original answer and isolated behavior checks can be reviewed.

## Reasoning ceiling and the linked instruction files

The matched 512-token reasoning ceiling **completed the entire file task in 832.016 s**. The original final passed strict JSON and schema, **9/9 typed facts**, **8/8 grounded citations**, the null absence citation and the honest read inventory. It began with AGENTS.md and made seven verified successful calls across six unique files. The fourth turn reread the runtime policy. The final request carried **2,444 actual prompt tokens**, with **2,306 reused**, and reached a natural stop after 767 generated tokens. The server logged the 512-token ceiling in all five requests. [Exact file review](../../../reports/2026-12-06-qwen4-35b-q4-experts4-file1200-reasoning512.json)

| High-effort file condition | First visible | Whole workflow | Exact file evidence | Final |
|---|---:|---:|---|---|
| No explicit reasoning ceiling | 938.484 s | 986.640 s | 6 calls, 6 unique | Clipped at the 1,024-token output cap; unscored |
| 512 reasoning tokens per turn | 760.359 s | 832.016 s | 7 calls, 6 unique | Strict JSON; 9/9 facts and 8/8 citations |

Both trials used the same four GPU expert layers, CPU f16 KV, 4K single slot, default high, 1,024 total output tokens per turn and 1,200 s workflow limit. Removing the budget field reproduces the previous initial request bytes exactly. Subsequent turns followed the model's chosen tool path. The capped run left at least **6.46 GiB available RAM**, **6.37 GiB available commit** and **3,845 MiB free VRAM**. The process peaked at **6.40 GiB private commit** under the **4.5 GiB working-set ceiling**. The owned Job closed and the checked System event inventory was unchanged.

For this task, the lower ceiling left enough output for a usable answer and brought visible text forward by **178.125 s**. It is the current Qwen4 setting to use for the next matched file test. The first visible text still took **12 min 40 s** on this instruction-heavy request. Changed-file recovery across tool turns, executable coding comparisons, larger context and editor delivery determine whether the setting is suitable for regular work.

## Matched cache placement at f16

Switching from forced CPU cache to offload-requested f16 preserved **all four exact final answer bodies**. The model again returned 7/7 facts and 6/6 source mappings in each populated request, refreshed the edited value, and returned `UNKNOWN` when history was omitted. Every compared request matched the original payload and rendered token IDs. [Reviewed f16 placement pair](../../../reports/2026-12-06-qwen4-35b-q4-experts4-context1k-offload-f16.json)

| Native arena at 4K | CPU-only placement | CPU with offload | CUDA0 with offload |
|---|---:|---:|---:|
| Attention KV, f16 | 80.00 MiB | 16.00 MiB | 64.00 MiB |
| Sparse-index K, f16 | 20.00 MiB | 4.00 MiB | 16.00 MiB |
| Recurrent state, f32 | 63.09 MiB | 19.12 MiB | 43.97 MiB |

The offload condition left at least **7.77 GiB available RAM**, **6.03 GiB available commit** and **3,707 MiB VRAM** free. The owned process peaked at **6.45 GiB private commit** with the same **4.5 GiB working-set ceiling** and closed normally. Host memory before launch differed between runs. The arena totals measure allocation, while the available-RAM counters also reflect other applications and reclaimable pages. The next comparisons keep the prompt and 4K slot fixed and change q8_0 support or placement. A larger *occupied* prompt inside the same slot and a larger *configured* slot are separate memory measurements.

## Matched q8_0 cache precision on CPU and CUDA

With placement still offload-requested, q8_0 preserved **all four original f16 answers byte for byte**. The same 1,040-token cold, repeat and edit cases passed 7/7 typed facts and 6/6 source mappings. The edit selected the new value, the omission returned `UNKNOWN`, and reused tokens stayed at 0, 1,036, 13 and 0. In this one pair, q8_0 also took less time on all four requests. [Matched precision evidence](../../../reports/2026-12-06-qwen4-35b-q4-experts4-context1k-offload-q8.json)

The forced-CPU q8_0 condition also preserved the four final bodies exactly. This completes the **four-way 4K cache matrix** on the same calibrated inputs. Every condition reused 1,036 tokens on the identical repeat and 13 after the middle edit. [Forced-CPU q8_0 result](../../../reports/2026-12-06-qwen4-35b-q4-experts4-context1k-cpuq8.json)

| Actual case | CPU f16 | Mixed f16 | CPU q8_0 | Mixed q8_0 |
|---|---:|---:|---:|---:|
| Cold, 1,040 input tokens | 299.954 s | 233.031 s | 262.969 s | **205.640 s** |
| Exact repeat, 1,040 input tokens | 72.172 s | 48.437 s | 62.172 s | **44.141 s** |
| Middle edit, 1,040 input tokens | 239.204 s | 218.547 s | 241.312 s | **190.438 s** |
| Omitted history, 67 input tokens | **16.140 s** | 17.203 s | 19.063 s | 16.422 s |

The native 4K attention KV allocation fell from 80.00 to **42.50 MiB** and sparse-index K from 20.00 to **10.62 MiB**. Recurrent state remained **63.09 MiB f32**. Combined allocated KV and state fell from 163.09 to **116.21 MiB**. CUDA's share was 34.00 MiB attention, 8.50 MiB sparse index and 43.97 MiB recurrent state. The q8_0 capture left at least 8.29 GiB available RAM, 6.14 GiB available commit and 3,714 MiB VRAM free under the same working-set ceiling. These host minima include other workloads.

The measured 4K KV arenas imply roughly **800 MiB f16 or 425 MiB q8_0 at 32K** if the same allocation scales linearly, excluding recurrent state, checkpoints and workspace. This estimate is specific to Qwen4's architecture and is distinct from the actual long-prompt test. The next capacity experiment changes the configured slot to 8K while holding the 1K request fixed, then increases occupied input within that slot.

## Working-set comparison on 64 GiB Windows RAM

Increasing the owned llama.cpp working-set ceiling from **4.5 to 5.5 GiB** with the same CPU f16 cache, four GPU expert layers and 4K slot preserved all four final answers byte for byte. The colder 1,040-token request ran **120.173 s faster**, from 299.954 to 179.781 s. Native prefill alone fell from 212.816 to 128.133 s. [Matched working-set evidence](../../../reports/2026-12-06-qwen4-35b-q4-experts4-context1k-cpuf16-ws55.json)

| Case | With 4.5 GiB ceiling | With 5.5 GiB ceiling |
|---|---:|---:|
| Cold | 299.954 s | 179.781 s |
| Exact repeat | 72.172 s | 52.766 s |
| Middle edit | 239.204 s | 188.234 s |
| Omitted history | 16.140 s | 22.687 s |

The 5.5 GiB arm started with 13.20 GiB available RAM and observed a 6.53 GiB minimum. The process reached 5.50 GiB resident working set and 6.46 GiB private commit. GPU memory left at the lowest sample was 3,823 MiB. The cache and state arenas stayed at 163.09 MiB on CPU. Cold-request process page faults fell from about 40.15 million to 22.95 million. That counter includes soft and hard faults. An SSD timing attribution would need a separate I/O trace.

Mixed q8_0 also improved when the owned working-set limit rose from 4.5 to 5.5 GiB. Cold, exact repeat, middle edit and omission took **136.672 / 34.859 / 124.406 / 10.485 s**, compared with **205.640 / 44.141 / 190.438 / 16.422 s**. It returned all four exact reference bodies and retained the 53.12 MiB KV plus sparse-index allocation. Available RAM started at 13.88 GiB and reached a 7.21 GiB minimum. The process peaked at 5.50 GiB resident and 6.41 GiB private commit. The cold process page-fault count fell from 38.61 million to 21.76 million. This is the fastest of the measured 4K inline replays on this host. Coding and the live editor still require their own matched runs. [Mixed q8 working-set comparison](../../../reports/2026-12-06-qwen4-35b-q4-experts4-context1k-offload-q8-ws55.json)

## Isolated coding results

The frozen evaluator extracted each complete answer's original fenced code and ran it without repair. The seven completed answers passed **306 of 306 behavior checks**. Each still failed the original source-only format requirement. The scheduling answer also contains a wrong standalone assertion that the imported-function grader does not run.

| Frozen question | Isolated pass | Evidence |
|---|---:|---|
| Interval subtraction | 105/105 | [Original candidate grade](../../../reports/2026-12-06-qwen4-35b-q4-experts4-intervals3072-isolated-grade.json) |
| Dependency order | 64/64 | [Original candidate grade](../../../reports/2026-12-06-qwen4-35b-q4-experts4-dag3072-isolated-grade.json) |
| Weighted scheduling | 61/61 | [Imported-function grade](../../../reports/2026-12-06-qwen4-35b-q4-experts4-schedule3072-isolated-grade.json) |
| Inventory reservation | 10/10 | [Original candidate grade](../../../reports/2026-12-06-qwen4-35b-q4-experts4-inventory_fix3072-isolated-grade.json) |
| SQL reporting | 20/20 | [Read-only SQLite grade](../../../reports/2026-12-06-qwen4-35b-q4-experts4-sql_report3072-isolated-grade.json) |
| SQL interval merging | 20/20 | [Read-only SQLite grade](../../../reports/2026-12-06-qwen4-35b-q4-experts4-sql_islands3072-isolated-grade.json) |
| TypeScript validation | 26/26 | [Strict compilation and behavior](../../../reports/2026-12-06-qwen4-35b-q4-experts4-ts_validation3072-isolated-grade.json) |

Four of the eleven original questions lacked complete code. The totals apply only to the seven delivered, checked programs. [Configuration table](../../../reports/2026-12-06-qwen4-35b-coverage/README.md)

The unchanged answer at the 512-token reasoning ceiling passed **34/34** on TTL/LRU with the original allowed imports. The unchanged CSV answer passed **75/120**. Every split failed for a trailing LF record, a standalone LF blank record, multiple CRLF records, and a multiline quoted field followed by CRLF and a final delimiter record. Both answers used Markdown fences, which fail the raw-source contract. The isolated grades retain those format outcomes and the unrepaired code. [TTL/LRU grade](../../../reports/2026-12-06-qwen4-35b-q4-experts4-ttl_lru3072-reasoning512-isolated-grade.json) · [CSV grade](../../../reports/2026-12-06-qwen4-35b-q4-experts4-csv_stream3072-reasoning512-isolated-grade.json)

The original two-file answer passed strict JSON delivery. The frozen evaluator stopped at the `type(value).__name__` error-message attribute and assigned no behavior score. An independently sandboxed diagnostic allowed only the original type-name attributes and used the same 15 checks with both code files unchanged. It passed **8/15**. Five half-cent checks failed, including `1.005` producing `100` instead of `101`, and two invoice totals were off by one cent. [Frozen screen](../../../reports/2026-12-06-qwen4-35b-q4-experts4-multi_file3072-reasoning512-isolated-grade.json) · [Narrower diagnostic](../../../reports/2026-12-06-qwen4-35b-q4-experts4-multi_file3072-reasoning512-type-name-diagnostic.json)

## Prompt-batch admission after the owner switch

The 64/32 prompt-batch arm checked resources at 23:37 IST and stopped before opening the weights. It found **6,381 MiB free VRAM** against a **7,000 MiB** start floor, with **11.49 GiB available RAM** and **23.27 GiB available commit**. The later 64/64 and 128/64 arms remained unrun. Ollama reported zero loaded models. The private admission SHA-256 is `51ccd09e1e93d3c9332816e9f9127f37ae318cad4523ad556ca8fe2e6b53615a`. This is a resource disposition with no Qwen4 answer or timing. An independently qualified profile can run while the four-routed-layer arm waits for VRAM. [Resume sequence](2026-12-06-next-phase.md)

## Native reasoning-effort settings

The pinned runtime rendered the requested `reasoning_effort` values `low`, `off` and `xhigh`. The default and repeat both rendered `high`. Each request used the same short prompt with cache reuse disabled and produced `READY`. With effort off, the reasoning field was empty. [Native effort screen](../../../reports/2026-12-06-qwen4-35b-q4-experts4-effort-greetings.json)

| Effort | First visible final | Total | Completion tokens |
|---|---:|---:|---:|
| Default high | 12.750 s | 12.968 s | 27 |
| Low | 8.875 s | 9.094 s | 29 |
| Off | 3.235 s | 3.500 s | 2 |
| Xhigh | 8.250 s | 8.469 s | 24 |
| Default high repeat | 7.922 s | 8.063 s | 27 |

This establishes that the server accepts and renders the settings. The planned dependency-ordering pair and linked-file replay address whether xhigh makes better coding and instruction decisions.

## Hindi and Hinglish instruction checks

On the 4K mixed q8_0 profile, Qwen4 delivered **all eight answers in strict JSON**, with **6/6 deterministic cases** passing. It preserved numbers, negation, exact identifiers, false and zero, absent facts, and changed instruction precedence. The short English translation met all six Codex-reviewed criteria, including the original Devanagari filename and the required action order. The bilingual Python fix passed **9/9 isolated behavior vectors**. The eight requests took **29.969–90.094 s** each. This covers the eight frozen work prompts. [Indic screen](../../../reports/2026-12-06-qwen4-35b-q4-experts4-indic-eight.json) · [Isolated code grade](../../../reports/2026-12-06-qwen4-35b-q4-experts4-indic-code-grade.json)

## Screenshot diagnostics

The archived image request decoded **882 image tokens in 28 completed
batches**. The text-only request decoded zero. The total prompt increased
by 884 tokens, including the image wrapper. Both observations are now
recorded on the original configuration rows.
[Exact input and decoder results](../../../reports/2026-12-13-archived-native-screenshot-delivery.json)

The verified 614,194,208-byte Q8 projector let the same Q4 model read a synthetic diagnostics screenshot. It returned strict JSON with **12/12 exact fields** and `null` for the redacted build commit. The request occupied 968 input tokens and finished in **215.468 s**. The text-only control finished in **88.453 s** and correctly described the missing attachment, then gave a prose explanation and an example instead of the requested single JSON object. Both requests used the 4K slot, mixed q8_0 and a 512-token reasoning ceiling. The projector condition left a minimum of 2,786 MiB VRAM free and reached 7.29 GiB process private commit. This served profile generates text from image inputs. [Screenshot and omission evidence](../../../reports/2026-12-06-qwen4-35b-q4-vision-diagnostics.json)

## 8 December native tokenizer calibration

The pinned b13016 tokenizer read Qwen4's vocabulary in a separate CPU-only directory and skipped the weight tensors. Every token ID matched the archived server output for all eight 1K and 2K cold, repeat, edit and omitted-history controls. The exact default-high single-user render had the same prefix and suffix in all eight requests. The first inspection needed verbose logging to expose the vocabulary-only marker. [Calibration and artifact hashes](../../../reports/2026-12-08-qwen4-35b-q4-8k-vocabulary-only-calibration.json)

| Proposed 8K input | Cold, repeat and changed prompt | Source token offsets in the supplied document | Room after 1,024 output and 128 margin |
|---|---:|---|---:|
| 4K rung | 4,066 tokens each | 198, 1,911, 3,630 | 2,974 tokens |
| 6K rung | 6,144 tokens each | 302, 2,950, 5,603 | 896 tokens |

The omission control is 67 tokens. The prepared raw prompts and rendered prompt hashes are frozen for the next live replay. These counts concern the single-user API fixture. Continue's 6,000-token client setting and its added messages and tools require independent wire verification. The new 4K and 6K inputs have no generation, live cache, retrieval or editor score yet. [8K replay instructions](2026-12-06-next-phase.md#next-execution-order)

The vocabulary-only test also prepared the next four context rungs. It reproduced the prior 4K and 6K inputs using the same document recipe, with a higher process-local filler bound for longer runs. Each rung preserves cold, repeat, changed-middle and omission inputs. The allocation estimates scale the measured mixed attention and sparse-index buffers. They exclude the 63.09 MiB recurrent state, model weights, workspace, checkpoints and runtime overhead. [Exact longer inputs](../../../reports/2026-12-08-qwen4-35b-q4-16k-to-128k-vocabulary-only.json) · [Measured 8K f16](../../../reports/2026-12-06-qwen4-35b-q4-experts4-8k-slot-1k-input.json) · [Measured 4K q8_0](../../../reports/2026-12-06-qwen4-35b-q4-experts4-context1k-offload-q8.json)

| Slot | Verified input size | Room after output and margin | Estimated f16 KV and index | Estimated q8_0 KV and index |
|---|---:|---:|---:|---:|
| 16K | 12,267 tokens | 2,965 tokens | 400 MiB | 213 MiB |
| 32K | 24,570 tokens | 7,046 tokens | 800 MiB | 425 MiB |
| 64K | 49,123 tokens | 15,261 tokens | 1,600 MiB | 850 MiB |
| 128K | 98,332 tokens | 31,588 tokens | 3,200 MiB | 1,700 MiB |

The longest input exceeds the shared harness's 65,536-ID response bound. Verify the server's rendered prompt hash, use the bounded vocabulary counter that already handled this exact text, and confirm the actual input count in native usage. The memory estimates and counts do not establish inference fit or retrieval quality.

## Same Q4 weights on CPU

The separate b13016 CPU-only package serves the same three verified GGUF shards with one 2K slot, q8_0 cache, four threads, mmap and a 6 GiB working-set ceiling. It becomes ready in **4.953 s**. Both exact greetings finish. Effort `off` returns `READY` in **3.563 s** with two output tokens. Default `high` returns `READY` in **9.171 s** with 24 output tokens including reasoning. The CPU-only process uses the Haswell backend and allocates 21.25 MiB for attention KV and 5.31 MiB for the sparse index. Its sampled working set peaks at **6.00 GiB**, private commit at **0.88 GiB**, and available system RAM stays at or above **12.92 GiB**. The full Windows event history is unchanged at shutdown. [CPU qualification and exact settings](../../../reports/2026-12-08-qwen4-35b-q4-cpu-only-2k-short.json)

The first CPU startup rejected the nested `off` effort field during template rendering, before an inference request. The corrected retry uses the top-level `reasoning_effort` field for `off` and the engine default for `high`. Both renders and prompt counts match the prior GPU capture. The CPU test uses nonstreaming requests and a smaller slot. It qualifies a separate CPU option while the GPU load floor does not pass. Coding, context and normal editor performance for this profile are still separate tests.

## Normal VS Code and Continue

**11 December · 8K workbench opened and attachment validation stopped before submit.** All four file pickers selected the exact expected workspace URIs. The flat composer text check then failed at submit. The wire recorder captured **zero model requests**, all ten source hashes remained unchanged, and the owned native Job closed. A fresh retry will verify the four semantic mention nodes and their exact URIs in Continue's document, then check the transmitted source bytes before grading any edit. [Owned workbench receipt](../../../reports/2026-12-11-qwen4-owned-workbench-mention-validation-stop.json)

VS Code **1.149.0** and Continue **2.0.0** used a dedicated profile. The captured requests selected Qwen4, sent the **512-token reasoning ceiling**, and used an actual native 8K slot with a 6,000-token client context setting. The visible greeting returned `READY`. It took **111.181 s** on the wire. Native prefill consumed **86.978 s** across **501 input tokens**, including the automatic workspace rule and editor prompt. The bare API greeting used 29 input tokens.

The follow-up used Continue's normal file picker. Its request contained all four reference files byte for byte, including source indentation. The model correctly named the active and superseded Python rules, explained the falsy-value, unknown-key and nested-mutation defects, and called for assertions on values and mutation isolation. It identified references it had received and acknowledged unread files. The 1,133-token request reused 637 tokens. First visible text came at **128.422 s** and the full reply at **193.326 s**. [Live Continue evidence](../../../reports/2026-12-06-qwen4-35b-q4-normal-continue-references.json)

The separate normal Agent task reached an actual file read and a proposed edit. The first tool response took **593.790 s** with **3,422 input tokens**, zero cached, and **502.444 s** of native prefill. Continue executed `read_file` on the instructed source. In the next request, the exact original file text was verified against the `role:tool` bytes paired to that call ID. That request used **4,056 input tokens**, reused **3,963**, and took **75.227 s**, including **12.496 s** of prefill. The model invoked `edit_existing_file` on `src/config_loader.py` and offered a replacement merging dictionaries and copying nested dictionaries and lists. The owned UI showed edit acceptance controls. I closed the test at the planning checkpoint before accepting the proposal. The original file's SHA-256 was unchanged after closing. The saved edit grade, changed-file follow-up and Copilot evidence remain pending.

The private captures are `qwen4-35b-owned-editor-run-20261206-a/backend/wire/request-0003` and `request-0004`. The exact fourth response SHA-256 is `b18291b8cd66849676e208d5691b651af7145b8572428ab5da58551d93eec5ca`. The source-delivery proof SHA-256 is `3d478175e24f47fc0aff97733eaadbe1f89cfb261eb343f9a2df108a63e0f8fd`. The original and post-close file SHA-256 is `9fa72de9856b1446f041d7f925de606989e15cb87e179660ffa710abd29139ff`. The owned Job was empty, the engine exited and before/after event snapshots matched. [Next edit and freshness test](2026-12-06-next-phase.md#execution-order)

**7 December offline grading.** The unchanged replacement proposed by that real `edit_existing_file` call passes **6/6 isolated merge groups, 12/12 points**. It retains defaults and unknown keys, respects falsy values, replaces dictionary/scalar conflicts, isolates nested mutables, separates repeated calls, and rejects invalid roots. The original VS Code target remains byte-identical. Continue's acceptance, the saved edit, and the follow-up source read have separate pending checks. [Exact proposed code grade](../../../reports/2026-12-07-qwen4-35b-q4-archived-continue-proposal-grade.json)

**10 December editor retry.** The owned backend reached readiness. The UI stopped before dispatch because the Continue frame could not be uniquely identified. The native receipt shows clean shutdown and the recorder contains zero requests. A fresh retry with the same fixture waits for the current inference and grading queue. It checks the selected visible composer before loading the backend. The new selector passed simulated frame readiness and uniqueness checks. [Client stop and retry evidence](../../../reports/2026-12-10-qwen4-continue-frame-admission-stop.json)

**Supplemental TTL comparison.** The same unchanged capped Qwen4 Python that passed 34/34 rejects a NaN TTL with `ValueError`. The same input on Bonsai 2.5 and Dory 4B left the item retrievable after advancing the clock. This is a separate diagnostic with the original frozen scores retained. [Qwen4 NaN](../../../reports/2026-12-07-qwen4-35b-q4-ttl-nan-diagnostic.json) · [Bonsai NaN](../../../reports/2026-12-07-bonsai-2p5-gpu30-ttl-nan-diagnostic.json)

## Checklist before rotation

| Item | Status | Evidence or next step |
|---|---|---|
| Identity and provenance | done | Verified all shards, embedded template, native build and six compatibility controls. |
| Short-request qualification | done | Both exact finals, accepted timing, resource samples and owned closure. |
| Instructions and actual files | incomplete | The two 450 s controls timed out and the uncapped 1,200 s control clipped. The matched 512 reasoning-token run passed 9/9 facts and 8/8 citations with all six required files. Changed-file tool recovery and editor delivery stay open. |
| Executable coding | incomplete | Seven of the eleven diagnostic answers completed and passed 306/306 isolated checks. The seven failed raw source-only formatting and one included a wrong standalone assertion. Capped TTL/LRU passed 34/34 and capped CSV passed 75/120. The capped two-file answer was screened before frozen tests and passed 8/15 in a separate narrowed-screen diagnostic. Worker pool and deep merge still need capped retries. |
| Context and memory | incomplete | 4K and 8K capacity measured at the same 1,040-token input. The corrected 2,024-token replay matched every final. The 4,066-token tier passed cold, repeat and changed-middle with 7/7 facts, 6/6 mappings and zero reuse. Its omitted-source control returned exact `UNKNOWN`. The 6,144-token cold answer matched the original. The rest of the 6K tier, higher inputs, prefix restoration and editor retention remain open. [Closed 4K tier](../../../reports/2026-12-09-qwen4-q4-cpu8k-occupied-4096-closed.json) · [First 6K request](../../../reports/2026-12-09-qwen4-q4-cpu8k-occupied-6144-cold.json) |
| Precision and useful tuning | incomplete | The four-way 4K cache comparison and 0/4/8 routed GPU expert placement screen are done. High/low/off/xhigh are verified on greetings. Larger inputs, batch sizing, other weight quants and high versus xhigh coding remain open. |
| Advertised strengths | incomplete | Eight Indic prompts and screenshot diagnostics ran. Video support still needs a qualified path. The tested endpoint generates text from image inputs. |
| Live VS Code | incomplete | Normal Continue greeting, four attachments, exact tool reads and a real scoped save verified. The exact saved file passed all six isolated merge groups. The fresh-rule follow-up stopped at the busy composer, and a new real changed-rule test remains open. Copilot remains a separate run. |
| Decision and reproducibility | incomplete | Strong linked-file evidence, partial coding and real Continue results. Final selection follows the matched comparison. The Q4 shards are retained. |
