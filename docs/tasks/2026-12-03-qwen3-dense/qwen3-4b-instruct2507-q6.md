# Qwen3-4B-Instruct-2507 Q6: strong supplied-context recall, unreliable coding

**18 December · [SQLite comparison](../../../reports/2026-12-18-sqlite-scale.md)**

| Setting | Task | Original rows | Edge rows | Edge names | Scale joint | Scale result | Original seconds |
|---|---|---:|---:|---:|---:|---|---:|
| Qwen3 4B Instruct Q6 | Bookings | 0/20 | 0/5 | 5/5 | 0/4 | Wrong rows | 2.4 |
| Qwen3 4B Instruct Q6 | Customers | 0/20 | 0/5 | 0/5 | 0/4 | Unknown `po.order_id` | 2.7 |

**18 December · [Build order and scheduling](../../../reports/2026-12-18-builds-and-schedules.md).**
All 25 plain legal orders passed, but repeating every prerequisite
left one pass. Omitting already referenced empty keys alone left all
25 correct. Both independent processes returned the same verdicts.
Deduplicate edges before counting prerequisite degrees.

**18 December · [CSV record boundaries](../../../reports/2026-12-18-csv-factorial.md).**
Passed 0/120 controlled inputs and 3/150 endings in all layouts. The
three passes did not generalize to either 8,192-character stream.

**18 December · [CSV retention and parsing](../../../reports/2026-12-18-csv-retention.md).**
The Q6 implementation scored 4/120 original and 0/24 additional checks.
It passed none of the eight long cases. Supplied-context recall did not
carry over to parsing.

**14 December ? TypeScript pagination holdout.** The archived
Q6 Instruct answer passed **14/14** mixed-field runtime checks.
The original strict compiler reported TS2322. Neither the
parsePagination function nor the Result type was exported.
[Exact comparison](../../../reports/2026-12-14-pagination-mixed-field-holdout-wasi.md)

**14 December ? interval holdout.** The exact archived answer passed
all 20 supplemental checks. It handled five interval shapes under
small, large positive, large negative and trillion-unit scaling
conditions and preserved the inputs. The original fenced answer
keeps its own score and format result. Inference with three distinct
seeds remains open. [Model-by-model evidence](../../../reports/2026-12-14-interval-coordinate-scale-wasi.md)

**14 December · supplemental dependency resolution.** The Q6 answer
passed three of four cases. It counted duplicate prerequisites more
than once, then decremented each unique outgoing edge only once.
This produced a false cycle on the acyclic frontier test.
[Exact supplemental results](../../../reports/2026-12-14-dependency-scale-archive.md)

**14 December · supplemental weighted scheduling.**
Instruct 2507 Q6 produced 4/4 correct returned profits and preserved 0/5 inputs.
[All cases and original verdicts](../../../reports/2026-12-14-schedule-overlap-cohort.md)

**13 December · supplemental CSV.** The exact CSV reply scored
**0/32** on the supplemental multi-boundary fixture. All 32 returned
different rows. Its original score was **4/120**.
[The WASI comparison and checks](../../../reports/2026-12-13-csv-v2-wasi-archived-results.md)

**13 December · interval-subtraction control.** The original GPU Q6
reply finished in **4.72 s** and passed **98/105** frozen checks. It
returned equal results in 100 cases, then failed input preservation
in two. The original reply was fenced. Use this profile for a fast
matched comparison where callers need immutable input.
[Archived comparison](../../../reports/2026-12-13-archived-interval-subtraction.md)

**13 December · distinguish the scheduling result from mutation.** This
Q6 answer returned the right profit in all 60 small scheduling cases,
but its direct sort changed 42 input lists. Dependency ordering passed
63/64. The remaining edge case counted a repeated prerequisite twice
and incorrectly reported a cycle.
[Archived breakdown](../../../reports/2026-12-13-archived-python-dependency-and-scheduling.md)

**7 December storage disposition.** This exact inactive Q6 file was retired for the dense 14B trial. All original results and the verified reacquisition pin are retained. [Exact retirement](../../../reports/2026-12-07-dense14b-exact-storage-rotation.json)

## GPU10, CPU KV and actual Continue,4December

**Decision: do not promote this model for autonomous coding.** The live
file-question workflow improves substantially, but the coding plan ignores
the linked instruction files. Finish this report disposition, retain the
explicit gaps, and test the distinct coding-trained Qwen2.5-Coder-7B next.
No weight retirement has occurred and no expanded checklist is complete.

A separately budgeted GPU10/CPUq8KV16K profile now completes its own four1K
context controls. Load9.187s; bare greeting2.219s stream; cold/repeat/edit/omission
controller71.640/33.562/56.094/2.031s. Root whole-final review finds all seven
typed facts and six supplied-source citations in the first three, updated
region on edit, and literal UNKNOWN on omission. Repeat reuses1017tokens,
edit415. These are inline-source controls, not successful filesystem discovery.
The [stopped qualification report](../../../reports/2026-12-04-qwen3-instruct2507-q6-gpu10-cpukv16k-qualification.json)
is now sealed as SHA`05134ad6e2618cae78a77d9ff0ee5b66361e8892330d53262cc44254281d4487`.
Its 120 samples show WS peak 4.5 GiB, private peak 3.014 GiB, minimum available
RAM 5.806 GiB/commit 4.181 GiB/free VRAM 5,180 MiB, maximum 35.97 C.
These are whole-qualifier ranges, separate from the later editor load.

The current normal Continue test has genuinely reached the local model. I01
returns exactly READY with normal stop/DONE:521input/2output,19.657s wire wall,
19.5s first body. The separately measured bare API greeting is2.078s in this
UI-owned load. Actual selected model, normal official VSCode/Continue, single16K
slot and12288input-envelope/2048output client are verified. Six read policies
are Automatic, other nine built-ins Excluded, no MCP servers. I02 now completes
all six actual file reads and final JSON in229.628s across seven model turns.
Root whole-reads the final in the actual UI and recorded stream: nine typed
facts and eight supporting paths are correct, including zero/false overrides,
exact Hindi and an absent API key as null. The successful read inventory is
unique and honest but unsorted, violating the explicit whole contract. The
[sealed live editor report](../../../reports/2026-12-04-qwen3-instruct2507-q6-gpu10-live-ide.json)
now independently verifies all six returned raw UTF8 source hashes and records
9/9 facts, 8/8 exact paths and 8/8 grounded pairs. Strict whole contract fails;
the GUI variant has no unchanged frozen-API score.

The existing multiline draft was preserved after the DOM exact-text mismatch.
Its22simple paragraph texts reproduce the frozen1411UTF8bytes exactly; the
normal installed editor serializer sends1407bytes after removing blank/trailing
linefeeds. This GUI serialization variant is disclosed rather than called
byte-identical API input. The normal dedicated window then opens the synthetic
merge fixture, with the same main process and fresh reviewed ownership. I03P
finishes in 202.823 seconds across two model turns. It successfully reads only
`src/config_loader.py` and `probe-state.json`; their actual returned bytes match
the pristine baseline. AGENTS is automatically injected, which is recorded
separately from a tool read. It never reads the `.claude` router, current Python
rules, host facts or merge contract. Its prose says to preserve defaults for
falsy overrides while its own assertions replace those values. It proposes no
tests for nested mutable independence and supplies no actual source ranges.
The final is complete with stop/DONE, so these are observed instruction and
planning failures, rather than an output-limit null.

The planned I03 saved-edit prerequisite consequently fails. I03 and its I04
changed-file follow-up are not tried; their code/freshness scores remain null.
The workspace capture confirms no changed paths. No test from the proposed
answer is executed. The separately prepared three-edit-tool registry amendment
passes eight offline guard controls after stop, but is not adopted to bypass
the failed plan. Five qualifier-export controls also pass after stop.

The native UI owner stops normally at 01:16:24 UTC with 11 recorded requests,
no cleanup error and no new monitored event. One auto-title request is excluded
from benchmark timing. The dedicated editor then closes normally; owner apps
remain open. The stopped UI report SHA is
`0f05e972a785bd8998d6d54de3e42ce38e658f169423e0f3a2d0133b725a652a`.
Its 645 whole-run samples show WS peak 4.5 GiB/private 2.948 GiB, minimum
available RAM 4.062 GiB/commit 2.213 GiB/free VRAM 4,381 MiB, maximum 39.94 C.
These are whole-UI-run ranges, not per-case peaks or uniquely occupied model
RAM. Eight stopped GUI-export controls pass in 0.005s.

Automation failures are preserved separately: compact sidebar hid its mode
label; View Move option accessibility includes a description; a new root permit
writer needed raw Python strings and exact physical relative-output resolution.
The corrected layout/readiness route leaves the pinned178 sources unchanged.
None of these pre-submission failures is evidence of a model coding defect.

The live00:43:19UTC sample shows model process WS4.5GiB/private2.942GiB,
availableRAM5.486GiB/commit3.576GiB/freeVRAM5377MiB. CPU q8KV capacity is1224MiB;
CPU-mapped2436.63MiB and CUDA weights1015.07MiB are native allocation rows,
not summed unique physical memory. Physical KV occupancy/growth is unmeasured.
This profile changes placement to admit the actual editor with apps open; it
does not repair the baseline's0/12whole coding result or establish a new winner.

### Current nine-item checklist review before the next candidate

| Item | Disposition and remaining gap |
|---|---|
| Identity/provenance | done: own full Q6 hash, header, runtime/source closure and native template recorded |
| Short qualification | done for tested profiles: actual greetings and normal stops; warm/placement results remain separate |
| Instructions/actual files | failed overall: current GUI I02 has correct reviewed facts, but list order fails; I03P skips five required source reads; changed-file recovery not tried |
| Executable coding | failed: all 12 baseline answers delivered and isolated, zero whole-task passes; actual GUI edit not tried after failed plan |
| Context/memory | incomplete: 1K/12K inline recall/reuse/edit/omission and CPU KV measured; physical occupied-KV growth and larger contexts unmeasured |
| Precision/useful tuning | incomplete: Q6 GPU/CPU/partial placement tested; matched other weight quants and f16/q8 quality comparison not tried; no high/ultra control exists |
| Advertised strengths | incomplete: matched Indic recorded; text-only checkpoint has no qualified vision/audio/native image generation; general Hindi ranking unsupported |
| Live VS Code | incomplete: actual greeting, six-file question and failed source-grounded plan observed; saved edit and same-chat changed-file test not tried |
| Decision/reproducibility | report disposition done: standalone qualifier/UI evidence sealed, comparison/index/logs updated, exact raw/source archive retained; newest ledger append remains pending; weights retained, promotion false |

The useful distinction is between extracting facts from delivered sources and
independently discovering the right instructions before coding. This model can
do the former in these fixtures and still fail the latter. Larger KV capacity
cannot repair a file it never reads. Q6 also does not guarantee correct code.

## CPU/RAM and normal-editor follow-up,4December

The [CPU16K qualification](../../../reports/2026-12-04-qwen3-instruct2507-q6-cpu16k-qualification.json)
now completes all four1K controls: cold/repeat/edit each7/7typed facts and6/6exact
citations; omission returns UNKNOWN. Actual1018input tokens, cached0/1017/415;
load10.047s, bare greeting2.922s stream, cold79.656s/repeat32.593s/edit61.109s
controller. CPUq8KV is1224MiB, same precision/capacity as GPU baseline; placement
changes.122samples show WSpeak4.5GiB/private1.749GiB; minima availableRAM6.025GiB,
commit5.318GiB/freeVRAM6262MiB, max41.47C. An unintended delegated discovery read
lasted10.2s at unknownUTC; overlap is unknown, so timing is not claimed free of
that potential confound. All final texts were whole-read, no code executed.

The [actual CPU normal VS Code attempt](../../../reports/2026-12-04-qwen3-instruct2507-q6-cpu16k-live-ide-capacity.json)
settles63.531s with normal Continue2.0.0, then rejects8.856773GiB RAM<9.25
before model/runtime hashing, native launch or prompt. Commit5.646896GiB passes
4.625 and freeVRAM6507MiB passes1024. Normal owned close completes; owner apps
remain open. Source164 and own stopped qualification admissions pass after an
actual-parent test catches catalog being a new path: initial8pass/1error, then
corrected9pass. No UI greeting/file/edit/freshness score follows from this rejection.

CPU KV, supplied-context reuse/edit/omission and the editor admission are now
measured dispositions. Matched f16/q8 quality, physical per-KV residency, full
CPU12K and actual editor coding remain incomplete. Both placement-specific
editor rejections stay separate; no gate is lowered and no model is promoted.
The nine-item baseline checklist below is historical at its GPU checkpoint;
these CPU reports supersede only its previously untried CPU-KV/admission cells.

4December2026IST:20th actual response-observed trained identity. GPU37/q8KV16K
now completes qualification,12K context, actual-file workflow, Indic and all12
coding tasks. All12 unchanged coding answers reach isolated checks but pass
0whole tasks. No production promotion or complete expanded checklist.

| Evidence | Actual result |
|---|---|
| [Qualification](../../../reports/2026-12-03-qwen3-4b-instruct2507-q6-gpu16k-qualification.json) |Load9.766s; bare hi0.188s stream/0.531s controller, first visible0.078s. Cold/repeat/edit all7/7typed facts+6/6citations; omitted history UNKNOWN |
| [12K context](../../../reports/2026-12-03-qwen3-4b-instruct2507-q6-gpu16k-context12.json) |12298actual input; all3JSON answers7/7facts+6/6citations; middle update/omitted-history honesty pass; cold14.578s/repeat2.078s/edit9.078s controller |
| [Actual file tools](../../../reports/2026-12-03-qwen3-4b-instruct2507-q6-gpu16k-file.json) |Only3/6required files read, AGENTS first;4/9facts,2/8literal citation paths,1/8correct grounded pairs;4.031s workflow/four turns; dishonest incomplete read inventory |
| [Frozen full12](../../../reports/2026-12-03-qwen3-4b-instruct2507-q6-gpu16k-full12.json) |12complete/12isolated,0whole passes, all frozen records reached;1.453-4.719s/task,127.15-131.74decode tokens/s |
| [Indic](../../../reports/2026-12-03-qwen3-4b-instruct2507-q6-gpu16k-indic.json) |8complete,3/6strict deterministic passes,7/8JSON; unchanged codefix5/9isolated; six translation criteria pass AI review, no general Hindi rank |
| [Normal VS Code admission](../../../reports/2026-12-03-qwen3-4b-instruct2507-q6-gpu16k-live-ide-capacity.json) |Official1.149.0/normal Continue2.0.0 settles64.750s; native start rejects6.191536GiB availablecommit<7.5 before launch; no prompt/quality score, normal owned close |

The six-file question is central to the owner's requirement. The model reads
AGENTS and both root routers, then stops without reading their linked policy,
override or host sources. It cites the unread runtime policy and invents several
`"null"` strings/zero values. All sources supplied inline at12K work well; this
does not establish autonomous instruction discovery, current-file freshness or
long chat retention. Cache capacity is not a mechanism for finding unread files.

| Coding task | Passing frozen records | Observed defect |
|---|---:|---|
| Intervals |98/105|Sorts input in place on empty-cuts branch |
| TTL cache |5/34|Rejects general keys, misses constructor validation, replacement preserves old value |
| Dependency order |63/64|Counts duplicate prerequisites twice while deduplicating graph edges |
| CSV stream |4/120|No correct comma/quoted-field streaming state machine |
| Scheduling |19/61|Mutates jobs and uses quadratic predecessor scan |
| Inventory |8/10|Accepts bool and misses unknown-SKU zero case |
| Multi-file money |5/15|Truncates instead of ROUND_HALF_UP; coerces invalid quantities |
| SQL report |0/20|Undefined `po` alias; wrong latest-order logic |
| SQL islands |0/20|No correct interval union |
| TypeScript |25/26|Runtime vectors pass; strict compilation fails, so whole task fails |
| JavaScript pool |4/11|Starts work twice and before limiting concurrency |
| JavaScript merge |3/8|Drops left-only values and mishandles arrays/null/aliasing |

Each whole visible final answer was reviewed before execution; no repairs or
hidden reasoning selected. Python/TypeScript/JavaScript implementation fence0,
whole SQL and multi-file JSON are explicit selections. All namespace probes
and pinned TypeScript5.9.3compiler preflights pass. Review SHA
`21b6204a1d0884345893a5238e7315ba716b42a5c1d59686173506926f4a041e`;
grader`f5b7946693cec8b143c8f00a99aa20b55765b469360d71bf2538911ce932d52d`.
The single valid full12 subtotal is0/12, not a weighted campaign score.

Native logs confirm37/37offload, CUDA model3147.42MiB, CPU-mapped model304.28MiB,
GPU attention KV1224MiB (K612/V612), CUDA compute65.70MiB and host compute1.20MiB.
Mappings/buffers are separate and not summed as unique physical residency.
The12K run's33samples show process WS peak3.519GiB/private5.028GiB; minima
availableRAM7.727GiB/commit2.527GiB/freeVRAM1837MiB, max56.09C. Configured16K
cache allocation stays fixed; repeat uses12297cached tokens, edit6055, omitted0.
Physical occupied-KV growth remains unmeasured. All five jobs stop normally,
no new monitored event; this is not a hardware stability certificate.

This checkpoint has no trained thinking/high/ultra switch. `--reasoning off`
with empty template kwargs preserves the own plain assistant prefix, confirmed
by native rendering. The metadata exporter needed a narrowly bound null-mode
allowance for this exact profile; four guard tests plus four actual negative
admission controls per context report pass. Old boolean-mode exporters/reports
remain unchanged. The file export preserves raw CRLF versus saved LF transport.

**Take:** useful for fast, explicitly supplied document questions with verifiable
citations, and potentially supervised drafts. It does not meet instruction-heavy
autonomous coding requirements: terse plausible code still misses critical edge
contracts and actual file navigation. Higher precision and256K metadata do not
fix those measured short-context defects. Original1.7B uses different f16KV and
geometry; compare practical results without attributing changes solely to size.

| Required checklist | Current disposition |
|---|---|
| Provenance/runtime/template |Done exact verified artifact/runtime/header/native prefix and source binding |
| Short qualification/context |Done1K+12K cold/reuse/edit/omission; full16K/32K+ retention not tried |
| Actual instructions/files |Done baseline, failed recursive source discovery/grounding; real changed-file editor checks pending |
| Coding |Done all12complete and isolated,0whole passes; not repaired |
| Memory/KV |Done actual GPU q8 capacity/logical reuse and sampled memory; matched f16, CPUKV and physical growth not tried |
| Hindi/strengths |Done baseline, literal identifiers/negation pass; explicit false/null and codefix fail; no qualified vision or native image generation |
| Useful tuning |One16K GPU Q6/q8 arm measured; separate4K source-only diagnostic unused, higher quant and matched trainedThinking2507 pending |
| Normal live VS Code |Actual149-path source/own qualification admission passes; normal frontend opens, combined native capacity rejects before load. Greeting/files/edit/freshness quality unrun, no score |
| Decision/report/rotation |Baseline report complete with pending items explicit; retain3.31GB weights, no expanded-complete/retirement/promotion |

Raw runs use `local-data/2026-12-03-autonomous/` and stems
`qwen3-4b-instruct2507-q6-gpu16k-{qualification,context12,file,indic,full12}-root-q-b`.
The1K/12K reviews use`context-instruct2507-reviews-root-r-a`; isolated coding and
Indic reviews use`root-r-a`. Reproduce with the linked profile, exact retained
model/runtime, fresh authority and existing context/file/Indic/coding candidate
controllers. Coding uses all12tasks/T0/seed73/2048output/1200whole-case seconds;
context uses1024output/600case seconds. Do not rearm historical authority blindly.

The actual UI attempt is under`qwen3-instruct2507-16k-live-ide-prepared-v1/run-a`.
Only the dedicated official window opens; a missing parent initially rejects
workspace materialization before files are copied. That failed permit/claim is
preserved and exact unchanged source succeeds once the parent exists. No owner
apps are closed. After frontend settles, availableRAM10.188GiB/freeVRAM6565MiB
pass their gates, but availablecommit6.192GiB fails7.5. No native process or
recorder starts. Normal WM_CLOSE ends the owned window; no new monitored event.
The unused4K diagnostic's6.625GiB proposed gate also exceeds this snapshot; it
is not substituted or mislabeled as a16K/editor qualification.

## Initial preparation and capacity rejections (historical)

3December2026. A separately trained Qwen3 dense instruction checkpoint, distinct
from Qwen3.5-4B and from Qwen3-4B-Thinking-2507. No actual model response is
observed, so it adds no identity to the campaign's19inference-observed checkpoints.

4DecemberIST, subsequent GPU16K attempt: root adopts the exact398-tensor own
graph/header/plain assistant template and GPU37/q8K+V16K profile. Ten private
source controls pass0.080s,12public dense tests0.046s, full381tests29.602s.
Fresh admission rejects availablecommit7.438614GiB<7.5 with11.610840GiB RAM,
6559MiB freeVRAM/35.28C before full artifact/runtime hashing or native load.
This is a capacity rejection, not OOM or a quality score. Old CPU2K rejection
below remains historical evidence; apps and all floors are unchanged.

The [new16K profile](../../../profiles/qwen3-4b-instruct2507-q6-gpuall16k-q8-off-no-repack.json)
has SHA`28169470f2bac6c764388e11aa2692ccac56b8e4d7c51e065cfef4a57b1841ad`,
canonical fingerprint`fbb98b674a760d4d2078554054627c70f88a7ffd3c695ef9925f84e209214542`.
Exact proposed GPU model span3147.416MiB plus1224MiB q8KV is a capacity
forecast, not host commit or native allocation. The gate is not lowered. A
separate4K/q8 diagnostic is being planned: cache forecast306MiB,918MiB less
than16K, its own reviewed admission budget and no automatic fallback. This
smaller diagnostic cannot satisfy the owner's eventual long-context goal.
All actual files/code/Hindi/editor quality remain not-tried until inference.

It tests whether a concise instruction checkpoint avoids the previous model's
long reasoning/output failures while retaining accurate source use and code.
The later trained Thinking2507 comparison is planned independently. Parameter
count, Q6 and large context metadata do not establish a winner.

| Item | Verified artifact or proposed condition |
|---|---|
| Publisher |[Pinned Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554), Apache2 |
| Quantizer |[unsloth pinned revision](https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF/tree/a06e946bb6b655725eafa393f4a9745d460374c9) |
| Artifact |Qwen3-4B-Instruct-2507-Q6_K.gguf;3,306,261,600B; SHA256`cd7b21b38b3e71400587c184b6a9b04d3beb4d13fdae6464d4075dee4f1bc5ad` |
| Local verification |Physical E, full file hash verified09:22:34UTC; actual398tensors,tiedembedding/output,Q6weights/F32norms |
| Graph |36dense layers,hidden2560/FFN9728,32query/8KVheads,head128; context metadata262144 |
| Initial profile |[CPU2K q8KV OFF/no-repack](../../../profiles/qwen3-4b-instruct2507-q6-cpu0-cpukv2k-off-no-repack.json), SHAe66be52a... |
| Proposed execution |CPU0,mmap/no-prefetch/no-repack,t4/b16/u16,CPUq8K/V,one2Kslot,native non-thinking; WS4.5GiB/reserve3.5GiB |
| Runtime |Existingb11838-noprefetch-v1/source4231b23dc2c46661d01157aac5245bdcf03ce4b1 |
| Required admission |AvailableRAM8GiB/commit3.5GiB/freeVRAM1024MiB; unchanged live stops2.5GiB/1GiB/400MiB/84C |
| Actual admission |09:39:45UTC rejects before load: RAM9.786549GiB,commit2.195171GiB,freeVRAM5508MiB |

The [sealed preflight record](../../../reports/2026-12-03-qwen3-dense-admissions.json)
preserves the rejection and exact artifacts/profiles. There is no native load,
OOM, timing or quality result.2K is a greeting qualification only; the earlier
4Kq8 plan is a separate unrun condition with the same conservative commit gate.

Its [publisher card](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/raw/cdbee75f17c01a7cc42f958dc650907174af0554/README.md)
describes non-thinking-only operation. The actual embedded generation template
ends at the assistant prefix and has no enable_thinking switch. Generic high/
ultra settings therefore do not create a trained reasoning mode. Advantages
remain source-supported hypotheses: concise instruction tuning, tools and high
context metadata. Limitations include unmeasured code/file reliability, dense
KV cost and insufficient current commit.4Kf16/q8 estimates576/306MiB are not
observed allocations. The source's256K capacity is not qualified retention.

| Checklist | Status |
|---|---|
| Artifact/header/source contract |Done;12offline three-model controls pass |
| Native load/greetings |Capacity-rejected; no inference |
| Files, citations, instruction precedence |Not tried |
| Executable coding and syntax |Not tried; no score |
| Context growth/reuse/edit/omission |Not tried |
| Sampling, precision, GPU and trainedThinking2507 comparison |Not tried |
| Hindi and supported modalities |Not tried; no qualified vision/projector or image generation |
| Live VS Code code/edit/freshness |Not tried |
| Report/retirement |Initial disposition recorded; expanded checklist false, weights retained |

Continue the [finite family plan](../../model-research/2026-12-03/qwen3-next-controls.md)
with fresh memory and owned-process admission. No new model is counted from
downloads, profile/catalog presence, source controls or this written report.
