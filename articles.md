# Article ledger: claims, evidence and experiments

## 28 December · Eight readings, two figures and the completed Qwen4 pair

[Reordered plan and decision rules](docs/tasks/2026-12-28-local-models/2026-12-28-muse-and-strata-v0.13.16.md) · [Strata settings and both charts](docs/strata-config.md) · [File pins](reports/2026-12-28-candidate-pins.json) · [Measured Qwen comparison](reports/2026-12-28-qwen4-paired.md)

The owner provided eight text extracts and two charts. These are paraphrases. Figures from individual articles stay separate from our measurements. The two Glimmer stories describe the same release and overlap on benchmark sources. Their agreement does not constitute two replications.

| # | Article and claim | Evidence, limitations and corrections | Tried here | Improvement or next test |
|---|---|---|---|---|
| 1 | Cody Sandahl, [Just When I Had Given Up on Local AI](https://www.codysandahl.com/2026/12/18/just-when-i-had-given-up-on-local-ai-everything-changed/). Halogen moved a 128 GB Ryzen AI Max+ 395 from 450 to 3,000–3,500 prefill t/s and 70 to 115–130 decode. Four users felt viable. | [Halogen](https://github.com/peonist-ai/halogen-flash-server/blob/8c6f390dff666060dea030ce918382da26467296/docs/qwen4-35b-a3b.md) specializes in AMD gfx1151 and its own weights. The rates are not guaranteed per user. [Cody's public sweep](https://github.com/codysandahl/ai-benchmarks/blob/f8d2961abb459e6656092d50ee344a0a1a2bc4aa/run-qwen4-benchmarks.sh) targets Lemonade, ROCm/Vulkan and Qwen4 MTP. | Identified a different NVIDIA host. Built an [offline sweep and comparison script](scripts/tune_local.py) and ran it on Qwen4. | Keep llama.cpp plus a separate Strata arm. Split cold prefill, first answer, generation and total time. Preserve one slot and idle sleep for this PC. |
| 2 | Rost Glukhov, Muse Glimmer 1.5 vs. Qwen4. RTX 5090, NVFP4 + DFlash-2 depth 15, two slots, about 200 t/s and 20,183 MiB. | 250K was shared capacity. The captured request used 7,889 input and 12,219 output. Quant, slots, drivers and tasks differed. A 22% acceptance figure alone says little. | Verified Meta's INT4 text header and 52-layer attention layout. Measured the [saved input costs](reports/2026-12-28-muse-glimmer.md). | Start draft-free on Ampere. Later compare depths 3/7/15, emitted tokens per verification, time per correct task and memory. |
| 3 | Caspar, Wait, JetBrains Just Released a Very Good Local Coding Model. Mellum2.1 Instruct targets fast fixes, Thinking harder work. | [JetBrains Instruct](https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Instruct) reports 40.4 on SWE-bench Verified versus 20.2 previously. Function calling and repository results vary by test. Its estimated 8 GB speed was speculative. | [Both 7.52 GiB versions](reports/2026-12-28-mellum.md) had different templates, 64 experts and 131,072 context. | Compare the two checkpoints, Qwen3.5 9B and Qwen4 on Python, TypeScript, SQL, voluntary tool reads and saved edits. Omit the optional head first. |
| 4 | Manjunath Janardhan, Bonsai 2 vs the author's Qwen3.8 MLX builds. Roughly 36 t/s on M4 Max and small accuracy spreads on 114 knowledge and 100 math items. | Mac-only timing. Completed-only accuracy hides cutoffs. Seven Bonsai knowledge answers exhausted 8,192 tokens and only Bonsai received longer retries. Loader, bundled online tools, questionable keys, temperature and background load mattered. | Checked the [stock Q2_0 alternative](reports/2026-12-28-bonsai2.md), the older Prism trials and the 2.5 regressions. | Retry with compatible Hadamard handling. Compare empty versus actual schemas, multiple seeds, balanced longer budgets, completion coverage and unseen code cases. |
| 5 | Caspar, Muse Glimmer 1.5 Is the Best Local Model Under 32GB. Reports AA v5.1 of 31 vs Qwen4's 24, less output per task, strong vision, but weaker automation and more invented answers than Nano. | Scores across index versions are incompatible. 74.5K versus 278.7K output on an external suite is a hypothesis for coding. [Meta's guide](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md) describes separate formats and cache requirements. | Combined with #2. Confirmed effort markers and measured schema overhead. | Test stale rules, no-current-rule, invented paths, negative citations, total work and vision input independently. |
| 6 | Loengnavy, The Graphics Card Isn't the Ceiling. MoE routes a subset of weights, so RAM or SSD can hold the rest. | The largest example used 768 GB Optane. Different CPUs, draft settings, packing and SSDs preclude a GPU ranking. Dense models cannot use this expert split. | Inspected live commit, RAM, VRAM and engine inventory plus actual Qwen working sets. | Measure CPU experts vs layer placement, GPU cache hit rate, file traffic and remaining capacity under normal apps. |
| 7 | Anup Das, Qwen's 125B AI Model Now Runs on a 12 GB Graphics Card. Q2_0 for prompt cost, IQ3_XXS for accuracy, budget the answer too. | See [both charts and settings](docs/strata-config.md). Full precision, quantizer scores and another user's 3060 timing are three different sources. A warm turn need not reuse the prompt. | Checked historical Strata controls, release 0.2.33 sizing against free RAM, the 128K cache arithmetic and the new llama.cpp cache flag. Two Qwen4 repeat greetings reused zero tokens. | Compare same weights, exact routing, cold and changed prefixes, cache sizes and real slots. Keep prior crash profiles closed. |
| 8 | Gamechangers excerpt, author unavailable. About 20/50/60 t/s for layer split, tensor with internal reductions and tensor plus NCCL on two GPUs. | [llama.cpp documents](https://github.com/ggml-org/llama.cpp/blob/master/docs/multi-gpu.md) experimental tensor parallelism and interconnect sensitivity. The log peak is not the average. | One physical NVIDIA GPU enumerated. No genuine two-card run here. The script exercises the conditional plan for zero, one and two devices. | Apply to each supported finalist on two GPUs, with model support, matched build flags, precision and interconnect verified first. Measure both prompt and decode time. |

## 23 December · NVIDIA Qwen4-35B-A3B-NVFP4

| Source | Claim | Evidence and correction | Tried here | Next |
|---|---|---|---|---|
| Owner's newsletter and [NVIDIA release](https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4#evaluation) | Expert W4A4 saves storage and may improve code. A reader questioned long prompts. | 58.75% smaller than BF16. Terminal-Bench rose 1.96 points. [AA-LCR](https://artificialanalysis.ai/articles/announcing-aa-lcr) rose 0.03 on document collections averaging 100K tokens. Our Q4 was absent from the comparison. | Pinned the four source files. Checked seven [conversion samples](reports/2026-12-23-qwen4-nvfp4.md) and 110 paired editor requests. | First eligible A/B on changed rules, saved code and actual long inputs. Keep Blackwell results separate. |
| [Community GGUF](https://huggingface.co/axiomofmind/Qwen4-35B-A3B-NVIDIA-NVFP4-GGUF) and [Basalt packaging](https://huggingface.co/ezboarderz/Qwen4-35B-A3B-NVFP4-Basalt) | NVFP4 variants can be used in other engines. | The GGUF stores a larger FP8 table. This Basalt pack replaces it with Q8. Similar names do not guarantee identical weights, activations or drafts. | The text GGUF is 34.68% larger than installed Q4_K_M. [Explicit linked reads](reports/2026-12-23-linked-revision.md) preserved old rules in retained conversations on both templates. | Validate the GGUF first, without draft or vision. Keep Q8 and Basalt as independent controls. |

**18 December · Editor follow-up.** The [eleven blog summaries](research/reviews/2026-12-17-december-article-recheck.md)
now link to [fresh-chat recovery](reports/2026-12-18-undo-recovery.md) and
[post-Undo token counts](reports/2026-12-18-undo-context.md). A fresh
conversation removed the discarded rule in all four clients.
The linked instruction bodies still needed explicit reads in Continue.

**18 December · [Twelve coding tasks](reports/2026-12-18-twelve-coding-tasks.md) · [Cache and streaming evidence](reports/2026-12-18-cache-and-streaming.md)**

| Claim to check | Measured here | Next use |
|---|---|---|
| A bigger thinking allowance always improves delivery. | Both Flint CSV replies and one Qwen cache reply stopped after 16,384 output tokens with no visible code. | Compare output allowance and reasoning effort separately on the same task. |
| Original passing checks establish input safety. | Four cache answers passed all 34 original tests but accepted NaN. The strongest CSV answer buffered every character. | Keep adversarial input and resource measurements beside correctness. |

**18 December · [Worker failure and compiler tests](reports/2026-12-18-javascript-typescript-replay.md) · [Ten coding tasks](reports/2026-12-18-ten-coding-tasks.md)**

| Question raised by the local coding guides | What we found | Next check |
|---|---|---|
| Does working code justify unattended use? | Three pools passed 11/11 but all three dispatched work after a synchronous exception. | Record which actions started after failure and whether any were duplicated. |
| Does compiling guarantee correct input handling? | Correcting Gemma 12B's type still left two null cases broken. Qwen3.6 IQ3 passed 37/37 at runtime but failed strict compilation. | Require both strict compilation and mixed valid and invalid fields. |

**18 December · [SQLite scale tests](reports/2026-12-18-sqlite-scale.md) · [Seven-task summary](reports/2026-12-18-seven-coding-tasks.md)**

| Coding claim to test | Observed result | Practical follow-up |
|---|---|---|
| A passing query is ready for the application. | Gemma 26B returned every correct booking row under two wrong names. Gemma 12B's later customer query returned 1,370 cents instead of 435. | Validate column names and duplicate line items alongside rows. |
| Slower generation produces more efficient programs. | Qwen4 passed the customer task. A [reviewer rewrite](reports/2026-12-18-qwen4-sql-review.md) reduced measured work from 97,700 to 10,200 steps on 32 customers. | Compare generated statements on identical data and indexes. Keep reviewer changes separate. |

**18 December · [Remote file delivery](reports/2026-12-18-remote-editor-drafts.md)**

| Deployment question | SSH evidence | Practical check |
|---|---|---|
| Does more context resolve conflicting instructions? | After Undo, all four sessions still sent the discarded rule in their history. The current read was correct. | Ask for the revision, check it against disk and require the edit to use that exact revision. |

**18 December · [Graph and scheduling controls](reports/2026-12-18-builds-and-schedules.md) · [Five-task summary](reports/2026-12-18-five-coding-tasks.md)**

| Question from the coding guides | Local evidence | Practical next step |
|---|---|---|
| Does an overall coding score transfer to a repository? | Qwen3 4B and Qwen3.5 2B tied on 336 of 384 graph cases. Repeated prerequisites broke the former and implied prerequisites broke the latter. | Use both graph representations and repeat the same source in fresh processes. |
| Should we choose by token rate? | November Flint returned five correct raw answers but needed over 20 minutes twice. Gemma 12B was fastest across the five and failed the invoice. | Compare elapsed time to working code and raw output separately. |

**18 December · Coding guides and editor setup**

| Article theme | Observed locally | Next test |
|---|---|---|
| Qwen4, Inkling and local deployment | [Selected draft text](reports/2026-12-18-editor-drafts.md) entered Copilot history before a read. Both clients could return unsaved policy content. | Record selection, latest tool bytes and saved files before comparing engines. |
| How much precision matters for coding | [Qwen3.6 Q4](reports/2026-12-18-interval-output-and-mutation.md) missed the final range and wrote into caller data. IQ3 kept all cells on the new grid but left adjacent parts split. | Retain both defects as regression tests for matched settings. Different budgets and single answers cannot settle precision. |

**18 December · [Comparing task fit across models](reports/2026-12-18-archived-invoices-and-stock.md).**

| Article theme | Additional local evidence | Next evaluation |
|---|---|---|
| Qwen4 coding and the December guide | The six additional stock solutions passed every transaction. Four of the six invoice pairs passed all helper cases. October Flint met both output formats under the original deadline. | Test each archived setting against the same business rules and file format. Require discovery and a saved diff separately. |
| Quantization choice | Flint UD-IQ3_XXS passed both tasks. Qwen3.6 UD-IQ3_S omitted the cents conversion. The deployments differ in model and settings. | Keep a matched precision crossover on the plan. A bit-width cutoff alone cannot rank these answers. |

**18 December · [Qwen4 coding articles and the December guide](reports/2026-12-18-csv-factorial.md).**

| Question | Local result | Practical change |
|---|---|---|
| Was Hindi or emoji responsible for the mixed CSV error? | The Qwen4 program passed 32 mixed LF inputs and failed all 32 with CRLF between rows. Each symbol substitution left the verdict unchanged. | Test ASCII twins and change one separator at a time. Keep language ability separate. |
| Does a high coding score ensure an efficient program? | The selected Gemma 12B answer led both matrices and kept all 8,192 characters in a list, even for 512 completed rows. | Check prefix growth on many rows and one field of the same total length. |

**18 December · Two controls for the Qwen4 and local agent articles.**

| Claim to check | Observation | Next comparison |
|---|---|---|
| A fresh editor session should refresh instructions | Six [Copilot read results](reports/2026-12-18-editor-deleted-policy.md) returned old bytes after deletion, including one new chat. | Check the index revision and target independently before any write. |
| Coding pass counts predict useful implementations | Gemma 12B passed 120/120 yet held all sampled characters. Qwen4 and Qwen3.6 Q4 passed 18/24 [additional cases](reports/2026-12-18-csv-retention.md) with different defects. | Record per-case failures, retained input and the exact block selected from a multi-draft answer. |

**18 December · Qwen4 reasoning and local hosting.**
The [Strata threshold test](reports/2026-12-18-strata-answer-room.md)
found an automatic wrap-up threshold at 6,144 of 8,192 output tokens.
A total cap below 1,024 disabled this automatic behavior. A separate
repetition cutoff produced the same length finish. Keep explicit
budget, total room and visible completion separate when evaluating
the articles on thinking time and model speed.

**18 December · Follow-up to the Qwen4 hosting and Strata articles.**
[The same five-turn edit](reports/2026-12-18-matched-editors.md) held
the questions, replies, files and changes fixed. Copilot dropped
the question in three 16K probes. Continue preserved the task at 16K.
[Strata Control 0.1.83](reports/2026-12-18-strata-083-effort.md)
mapped Qwen4 medium to high and max to xhigh in all 64 cases per level.
Check the actual template before attributing a score to effort.

**18 December · Evidence for the hosting and Strata articles.**
The [real picker](reports/2026-12-18-copilot-tool-picker.md) changed
the skill and agent lists as well as the tool count. On the busiest
reduced Flash-Next request, [Strata saved 36 tokens](reports/2026-12-18-flash-strata-editor.md).
Two repeated updates cost 21,026. Record the editor payload before
drawing conclusions about runtime speed or effective context.

**18 December · [Measured context across 58 models](reports/2026-12-18-editor-slot-budget.md).**
The local hosting guides recommend checking runtime context. On our
remote coding trace, 44 complete templates with reference slots
ranged from 66,614 to 84,071 peak input tokens. Tool selection and
repeated skill updates deserve separate controls before changing KV.

**18 December · Remote coding follow-up**

| Articles | Measured locally | Consequence |
|---|---|---|
| Qwen4 deployment, the sizing guide and context advice | Two [identical repeated updates](reports/2026-12-18-copilot-catalog-cost.md) accounted for 23,236 estimated tokens in a single request. | Check catalog growth and actual input limits before attributing latency to weights or cache. |
| Strata, Tandem and alternative hosting | [Two remote editor sessions](reports/2026-12-18-copilot-remote-editor.md) used a Windows recorder through SSH and completed the delayed reply. | Verify the actual connection origin and visible final for each runtime. Keep transport controls separate from model timing. |

**18 December · What the new hosting checks change**

| Articles | Local evidence | Consequence |
|---|---|---|
| Qwen4 sizing, Mac runtime and deployment guide | [35 Copilot greetings](reports/2026-12-18-copilot-local-delivery.md) included six displayed responses without the actual question. | Check input allowance and delivered text at each setting. Record the tool list. |
| Qwen4 versus Inkling and the compact guide | The [scripted Local Agent save](reports/2026-12-18-copilot-project-edit.md) passed a changed-policy control. | Compare real model edits against the same verified source transitions. |
| Strata and Tandem hosting | [Both remote paths](reports/2026-12-18-copilot-ssh-backend.md) failed with the Windows destination closed and passed with a controlled listener. | Record server availability, remote reachability and generation timing separately. |

**18 December · Additional controls for the Qwen4 deployment articles.**

| Question | Result on this PC | Next comparison |
|---|---|---|
| Would a bigger context fix the missing rule? | The [same sections](reports/2026-12-18-continue-locate-policy.md) fit both slots after a local lookup. Search alone never supplied the numeric limit. | Check actual text delivery before comparing KV settings. |
| Does a file read prove project awareness? | [Fourteen of 20 relative reads](reports/2026-12-18-continue-multi-root.md) silently returned the wrong project. | Pin the authorized project, verify every source and repeat separately on remote clients. |

**18 December · Reading the compact coding and hosting claims.**

| Articles | Additional evidence | Implication |
|---|---|---|
| Qwen4 versus Inkling, compact Bonsai and the December guide | [Five different programs](reports/2026-12-18-merge-copy-work.md) passed the same 12 JSON cases. Only Inkling skipped an obsolete subtree in both answers. | Count work in generated code as well as time to produce it. Keep actual file use separate. |
| Qwen4 deployment and Strata reuse | [Seven editor sessions](reports/2026-12-18-continue-saved-rules.md) showed that an in-editor root save could bring in both fresh rules without dropping the previous exchange. | Verify the current prompt before assessing cache reuse or new-chat speed. |

**18 December · [One decision per article](reports/2026-12-18-rtx3080-decision.md#the-eleven-articles-in-one-minute).**
Compare cold and repeated conversations after checking the actual
instruction revision. [Window refresh controls](reports/2026-12-18-continue-instruction-refresh.md) show
why a fresh conversation can still begin with an outdated rule.

**18 December · Applying the app and context advice to real editor traffic.**

| Question from the hosting articles | Local finding | What to measure next |
|---|---|---|
| Does a larger window preserve a long policy? | [At 4K and 128K](reports/2026-12-18-continue-linked-rules.md) both full-file reads missed a late change. Only the smaller profile returned a size error. Both line reads recovered the update. | Verify the requested source revision and end of the file before comparing model recall. |
| Can a simple greeting generate more work? | [Two matched greetings](reports/2026-12-18-continue-title-and-fresh-read.md) gave identical main requests. The default client sent a separate 91-token title prompt after the reply. | Separate title traffic, cold prefill, reasoning and first visible text on a real model. |

**18 December · Does the 268 MiB overlay fix excessive thinking?**

| Article | What the underlying data show | Local decision |
|---|---|---|
| Your Local AI Is Thinking Too Much | [Recounted all 731 original pairs](reports/2026-12-18-flash-loop-output-limits.md). Seventeen of 18 new LiveCodeBench successes followed a stock length stop. HumanEval+ direct regressed by seven. The card and score file disagree about sampling. | Test stock and looped generation with fixed budgets and a second, longer control. Keep direct coding separate. The H200 suite used 34.2% fewer tokens and saved 2.1% elapsed time. |

**18 December · What the hosting and long-context articles leave open.**

| Claim to test | Local check | Decision |
|---|---|---|
| More context should help a repository agent | [22 model conversations](reports/2026-12-18-lantern-read-repetition.md). With the same missing index Qwen3.5-0.8B Q6 made 9 identical calls at 4K and 33 at 8K. | Inspect actual returned text, repeated arguments and progress before allocating more cache. |
| The right editor and runtime can change what reaches the model | [22 Windows Continue checks](reports/2026-12-18-continue-search-and-read.md). A separator change recovered five visible cases. Neither search found the hidden rules. | Give the main file path and verify the working copy. Test remote discovery separately. |

**18 December · Local hosting and line-based retrieval.**
A [12-session follow-up](reports/2026-12-18-continue-line-ranges.md) found that
two equally large closed files could fail by silent truncation or
an explicit token error. The experimental range reader delivered
all four valid multi-line spans exactly. A request beyond the end
repeated the final real line. Check citations before attributing a
failure to model precision or context length.

**18 December · Two qualifications for the December articles.**
The [Qwen4, Inkling and Bonsai comparison](reports/2026-12-18-ttl-translated-clock.md)
found two large-clock failures in a Qwen4 answer that previously passed every
cache check. It also had the strictest input validation. For local hosting,
[six more Continue sessions](reports/2026-12-18-continue-unsaved-sources.md)
showed that the explicit read could include unsaved text. None of the
opening requests contained the markers. Keep editor source delivery
separate from weight precision, inference speed and context capacity.

**18 December · A separate limit before model inference.**
The large-context advice in the December articles assumes the
client sends the entire source. [15 Continue tests](reports/2026-12-18-continue-read-boundaries.md)
found silent prefixes, explicit token errors and single-space
responses. An open document restored two truncated sources when
explicitly read again. Check which file bytes reached the next turn
before comparing model reasoning or buying additional memory.

**18 December · Continue displayed the obsolete file value.**
In [four real editor sessions](reports/2026-12-18-continue-provisional-file-answer.md) using recorded
Q8 responses, forwarding text beside a read left the old value
visible and sent it back in both follow-ups. Withholding that text
removed it in both sessions. A failed read also conflated an
absent file with an inaccessible one. No model score was added.

**17 December · what an agent actually returns.** The coding and
small-model articles raise the question of tool reliability. In our
[tool-order test](reports/2026-12-17-qwen35-0p8b-competing-tools.md),
Q8 passed 8/8 with two tools when a call was required. With one
voluntary tool it made no call. In [Sarvam's budget test](reports/2026-12-17-sarvam30-official-q4-required-read.md)
an explicit zero budget recovered four file answers but none met the
90-second limit. Compare the first tool decision and final answer
under the intended client settings before choosing a larger quant.

**17 December · where a long wait starts.** A real [Continue replay](reports/2026-12-17-qwen4-continue-residency.md)
needed 433 seconds to process 1,399 input tokens at the smallest tested
resident ceiling, then 186 seconds to ask for the first file. A later
turn reused 94% of its input but still did not finish. The
[Tandem comparison](reports/2026-12-17-upstream-tandem-cache-switches.md#why-available-memory-belongs-in-the-comparison)
explains why we record available RAM, first response and correct completion
as separate measurements.

**17 December · file freshness and repeat requests.**
The [eleven December article summaries](research/reviews/2026-12-17-december-article-recheck.md)
cover Qwen4, Inkling, Flash recurrence, Strata, Tandem and compact models.
The local repeat tests found two distinct effects. Reusing 153 prompt
tokens let Bonsai complete a repeated request in 21.13 s instead of
67.20 s. With a different model and prompt caching disabled, Qwen3.5
0.8B Q4 still repeated a stale value from the visible conversation
when the source changed or disappeared. Requiring a fresh read and then
constraining the tool-free final answer passed all four file states
on Q4, Q6 and Q8. Automatic routing across those packs opened 2/12
requested paths. The latest upstream expert-cache tuner also changes
the lookup path while tracing. Retest the selected settings untraced.
Keep measuring cache reuse and source freshness separately.
[Bonsai measurements](reports/2026-12-17-bonsai-stockq2-context-reuse.md) ·
[File access results](reports/2026-12-17-qwen35-0p8b-tool-freshness.md) ·
[Two-turn experiment](scripts/protected_path_protocol.py) ·
[Upstream and Tandem controls](reports/2026-12-17-upstream-tandem-cache-switches.md)

**16 December · measure long-prompt prefill and checkpoint memory.**
The 30,724-token cold run reached 28,880 processed tokens at 900 seconds.
Its 108 MiB KV allocation stayed fixed while a recurrent checkpoint added
about 19.3 MiB of private memory. The matched 18,421-token batch trial
changed both CPU batch settings from 16 to 32 and finished about 42 seconds
sooner with the same reply. These observations qualify the local guide's
context and speed heuristics on this Windows CPU profile.
[Long-context memory](reports/2026-12-16-qwen35-q4-slot32k-occupied30724.md) · [Batch comparison](reports/2026-12-16-qwen35-q4-18421-batch32.md)

**16 December · verify fit and delivery for compact Inkling and Bonsai.**
The pinned Inkling 32K package needs 19.82 GiB free in this staging plan.
The earlier Inkling IQ2_XXS model reached visible Python but passed only
its constructor checks. The same 2K literal profile comes first for the
new pack. Bonsai's longer coding arm had one eligible commit sample and
sent zero requests. [Exact next profiles and storage receipt](reports/2026-12-16-inkling32-storage-and-bonsai-admission.md)

**16 December · compare Bonsai drafting on the RTX 3080 workstation.**
On the guarded CPU profiles, one proposal accepted 15/15 and reduced
total time from 116.53 to 104.32 s. Three proposals accepted 22/24 and
took 104.20 s overall. All four controls produced identical visible
bytes. The larger head runtime footprint and slower first text remain
important for the compact Bonsai article's fit and agent claims.
[Four-arm telemetry](reports/2026-12-16-bonsai-four-short-streams.md)

**16 December · test the effect of KV precision on code quality.**
With fixed Qwen3 Q8 weights, F16 KV increased the 2K cache from 119 to
224 MiB and lifted the frozen inventory median from 2/10 to 6/10. The
carried-stock cases stayed at 3/18. On LFM3 QAD the reverse cache swap
preserved 9/10 and 13/18 while changing answer length. Storage precision
and cache precision each need their own quality comparison.
[Qwen3 matched seeds](reports/2026-12-16-qwen3-q8-inventory-f16-kv-native.md) · [LFM3 matched seed](reports/2026-12-16-lfm3-qad-inventory-q8-kv-native.md)

**16 December · separate Bonsai weight size from Windows commit.**
The third plain CPU admission peaked at **9.322 GiB** available commit,
below the measured startup comparison's **9.5 GiB** requirement. It
sent zero generation requests. A separate Windows sample showed zero
resident models and **3.06 GiB** of reclaimable standby pages already
included in available RAM. These readings narrow the resource issue for
the under-6-GB article without adding a quality or speed score.
[Bonsai admission](reports/2026-12-16-bonsai-plain-after-q4-inventory-admission.json) · [Windows counters](reports/2026-12-16-available-ram-standby-sample.json)

**16 December · measure whether a compact Bonsai pack can actually start drafting.**
On our patched Windows CPU runtime, the PTQ1_0 target and one-proposal
MTP head initialized. Available commit crossed the 8 GiB guard before the
sequence request. The under-6-GB article's file size leaves runtime and
head allocations to measure. The next paired trial requires 9.5 GiB
available commit at entry with the existing stop floor.
[Local startup evidence](reports/2026-12-16-bonsai-one-proposal-startup.md)
[December article table](#december-article-by-article-review)

**15 December · follow up on the Bonsai under-6-GB article.** The two
dry scheduler reservations reconstruct exactly from the pinned Prism
source. A guarded single-CPU patch predicts about 622 MiB less fixed
allocation for the target and draft together. The matched Windows build
and weighted comparison are pending. The Qwen4 experimental DLL lacks
seven functions required by Prism, including the PTQ1_0 quantizer.
The stock Prism runtime passed all 16 arithmetic and graph-reset checks.
The linked candidate matched both predicted arenas, a measured 622 MiB
reduction in scheduler allocations at the two archived capacities.
The matched dry model runs used 825.63 MiB stock and 172.77 MiB patched.
[Source evidence](reports/2026-12-15-bonsai-prism-compact-scheduler-preflight.md)
· [ABI comparison](reports/2026-12-15-bonsai-prism-stock-abi.md)
· [Stock arithmetic](reports/2026-12-15-bonsai-prism-stock-arithmetic.md)
· [Linked candidate](reports/2026-12-15-bonsai-prism-compact-scheduler-built.md)
· [Matched dry model runs](reports/2026-12-15-bonsai-prism-patched-paired-dry.md)

**15 December · compare actual JavaScript output across repeated merges.**
Qwen4 Q4 passed all six application checks on its archived implementation.
It still returned a Markdown fence. The fastest route to usable code depends
on both the implementation and whether the client receives the required
format. The two Phi-4-mini settings that scored 7/8 on the original merge
each scored 3/6 on these additional checks. [Application benchmark](reports/2026-12-15-js-merge-reapplication.md)
· [December decisions and rankings](docs/tasks/2026-12-11-december-article-review/2026-12-14-post-article-status.md)

**14 December · check a portable Inkling alternative to LookAtMyQuant.**
Three smaller GGUFs have published Windows fit results. Our header reads
confirmed the original expert scales and Q2_0 expert-down tensors. The
released examples all reached the coding output limit, so check exact
final delivery with a verified reasoning ceiling before extending context.
[Primary sources, memory checks and recommended test order](reports/2026-12-14-inkling-mini-8gb-ladder-windows-preflight.md)

**14 December · verify the complete draft behind Bonsai's speed comparison.**
Prism's three draft-enabled formats share the complete 238,983,168-byte
draft payload. The installed PTQ1_0 backbone reproduces the exact publisher
MTP checksum with its header and ranged draft. Use the same verified MTP
file for the explicit plain, head-loaded and active-draft controls.
[Complete payload and source checks](reports/2026-12-14-bonsai-complete-mtp-draft-and-controls.md)

**14 December · verify the Bonsai under-6-GB packing claim on actual data.**
The PTQ1_0, PQ2_0 and Q2_0 samples agree after decoding, including scale and
sign. Four sampled backbone ranges and one range in each of the 15 draft
tensors match in the corresponding MTP comparison. The benchmark should
compare runtime and allocation with matched inputs and hold the draft file
fixed when changing depth. [Sample evidence and experiment order](reports/2026-12-14-bonsai-three-packing-byte-witness.md)

**14 December · verify Tandem's comparison settings in source.** The newer
release adds frequency-based eviction and a 512 MiB default trim value for
the exclusive prefill arena. v0.6.1 introduced adaptive slot lending.
The release also identifies the older MTP head by checksum. Test the
individual settings within v0.7.0 and keep the same-GGUF stock comparison
separate. The speed figures in the article still need a matched Windows run.
[Pinned settings and required measurements](docs/tasks/2026-12-11-december-article-review/2026-12-14-post-article-status.md#tandem-and-the-small-model-follow-ups)

**14 December · pin how Qwen4's Windows KV cache uses RAM.**
On the installed HotRod source, the INT8 attention payload at 128K is
**1,320 MiB**. The optional pinned host copy is allocated for the whole
window at startup on Windows. The automatic policy's RAM check and
the model's full load footprint are separate. The 2K first native
test keeps INT8 KV on the GPU.
[Exact source and context ladder](reports/2026-12-14-hotrod-qwen4-readiness-and-kv-budget.md)

**14 December · measure the Qwen4 lookup cache independently of inference.**
The actual HotRod direct reader needed **408** reads for the frozen
prompt's first gather. Its repeat needed zero with the row cache,
and 408 with the cache disabled. All values matched ggml. This
confirms a benefit from weight-row reuse and leaves the claims on
conversation cache and end-to-end latency for native trials.
[Windows lookup timings and comparison conditions](reports/2026-12-14-hotrod-qwen4-ple-io-witness.md)

**14 December · test the HotRod deployment claim against the Windows build.**
The pinned Qwen4 fork accepts the corrected serve arguments. Its production
layout reader resolves all **120** expert projections, including one layer
split across shards. This validates artifact routing on the RTX 3080 host.
The speed claims still need a native run with cold and reused prompts.
[Command and layout results](reports/2026-12-14-hotrod-native-command-qualification.md)

**14 December · verify what can run on the workstation now.** The eleven December
reviews retain their individual decisions. Qwen4 leads the measured linked-rule
and saved-edit workflow. The new check found **3.07 GiB** available RAM and
roughly **5.6 GiB** free VRAM while the verified native head remained below
its **10 GiB** load floor. A verified lower-RAM Node grader has added scoped
JavaScript results while the engine and higher-precision comparisons wait.
[Ranked resume order](docs/tasks/2026-12-11-december-article-review/2026-12-13-article-decisions-and-current-ranks.md)
· [Native and archived grading status](reports/2026-12-14-worker-pool-native-windows-preflight.md)

**14 December ? stress-test the Python coding claims.**
Qwen4 Q4 and Coder 14B Q4 both pass the archived inventory follow-up
with retained stock. Several models lost later valid reservations after
a failed call. Short single-call scores leave that defect hidden.
[Both replay modes and model results](reports/2026-12-14-inventory-transaction-holdout-wasi.md)

**13 December · screen an alternate Qwen4 precision family.** Three
AgentionAI Q4/Q5/Q6 headers share a template and omit the lookup table.
The released Q8 table is 20.27 GiB. The smaller IQ4 table is a separate
loader qualification. Publisher KL comparisons motivate a later screen.
[Exact header and disk checks](reports/2026-12-13-qwen4-ap-alternate-precision-range-preflight.json)
· [Eleven article decisions and task ranks](docs/tasks/2026-12-11-december-article-review/2026-12-13-article-decisions-and-current-ranks.md)

**13 December · verify the coding claims on exact local tasks.** The
Qwen4 articles motivate testing coding beyond short puzzle scores.
Qwen4 Q4 passed **10/10** atomic inventory checks. Its separate raw
two-file JSON reply failed the frozen source screen. Coder 14B Q4
led invoice behavior at **14/15**, while Qwen3 14B IQ3_XXS led
the raw-format subset at **11/15**. Keep correctness, payload format
and editor acceptance as separate comparisons when evaluating the
articles' newer models and settings.
[Task-level results and original configs](reports/2026-12-13-archived-python-inventory-and-invoice.md)

**13 December · priorities after checking all eleven December pieces.** Qwen4's verified Continue save is the editor baseline. Qwen3.5-9B is the faster file-grounding reference, and GPT-OSS 20B medium is the strict SQLite control. The Bonsai and Inkling articles motivate a held-out test in which the first tool call fails and the model must recover before saving an edit. The batch-size article also motivates a prefill budget: on our exact CPU baseline prompt processing took 92.2% of the turn. Compare fresh and cached input before giving extra weight to decode rates. [Current ranks and next runs](docs/tasks/2026-12-11-december-article-review/2026-12-11-december-article-review-v0.13.1.md#latest-status-and-resume-order) · [Prefill requirements by actual input length](reports/2026-12-13-qwen4-prefill-deadline-budget.md)

**13 December · Inkling's 5.4 GB label now points to different weights.** The
publisher updated all 24 packed layers and reports **942/1,206** on its
CUDA suite, up from **766/1,206** for the previous build. The nearly
unchanged size masks **5.35 GB** of changed large files. Use the newly
pinned pack for the separate Windows CUDA qualification. Real code saves
and grounded tool results remain to be measured on this PC.
[Publisher scorecard](https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB/blob/c01757b7d4d203673df142b123dbe1869e7c63ec/README.md)
· [Exact revision delta](reports/2026-12-13-inkling-lamq-5p4gb-v4-publisher-delta.json)

**13 December · align the reasoning article with the pinned overlay scorecard.** The article's LiveCodeBench figures belong to its cited sample. At the pinned merged-adapter revision, the publisher's 40-case thinking subset moves from **23/40 to 32/40** while its 164-case direct HumanEval+ subset moves from **156/164 to 154/164**. Keep hard reasoning and quick direct coding as separate comparisons. The file manifest and sidecar still match the earlier pin. Inkling's publisher also says its lowest effort retains some reasoning. Label that arm minimum in comparisons against Qwen4's explicit off mode. [Pinned Flash overlay scorecard](https://huggingface.co/sliderforthewin/Looped-Qwen3.8-Flash-Next/blob/c707de020992f96d20171addb696cf5a1b5938a2/README.md) · [Inkling model card](https://huggingface.co/thinkingmachines/Inkling-2-Mini)

**13 December · match source delivery and distinguish three kinds of cache.** From the December compact-model recommendations, LFM3 Q6 at a 1.0 GiB resident ceiling returned a supplied history label after idle sleep with zero cached input tokens. It reused 37 of 81 before sleep. The request that omitted the history returned `UNKNOWN`. These observations cover the native attention cache and exact request history. Strata conversation snapshots and Tandem expert weight residency still need their separate tests. The six-file Qwen3 controls preserved every source body and still failed grounded output, reinforcing the need for the article plan's scored source and editor tests. [Idle and history results](reports/2026-12-13-lfm3-q6-ws1-native-idle-and-history.json) · [File-delivery results](reports/2026-12-13-six-file-final-delivery-native-qwen3-q4.json)

**12 December · publisher corrections and next comparisons.** The article's 5.4 GB Inkling test used Apple Silicon. The current pack and pinned LookAtMyQuant runtime also document CUDA, with Windows loader and 3080 execution still unqualified. The text tree needs 17.51 GiB free before runtime scratch. The current ggml-org Qwen4 tree omits Q6_K despite the launch guide. Use the pinned Unsloth shared-table Q6 for the controlled precision test. All eleven summaries and their local evidence remain in the article table below. [Current status, ranks and run order](docs/tasks/2026-12-11-december-article-review/2026-12-11-december-article-review-v0.13.1.md#current-checkpoint-and-resume-order) · [Publisher artifact and source pins](reports/2026-12-12-inkling-lamq-cuda-and-qwen4-publisher-inventory.json)

**12 December · Windows changed-prefix evidence.** Bolt E4B on the matched 8K, f16 CPU profile gave byte-identical visible answers in all four cases with zero and four saved checkpoints. With one rule edited inside the 5,687-token prompt, four checkpoints reused 2,728 tokens and cut native prefill from **109.93 s to 58.44 s**. Exact repeats already reused 5,686 tokens in both arms. This isolates checkpoint retention from weight placement, KV precision and reasoning effort. The source was supplied in the request. A saved change and reread in VS Code remain the decision test for Qwen4 and each alternative engine. [Matched responses and passive RAM samples](reports/2026-12-12-bolt-e4b-5687-checkpoint-pair-complete.json)

**12 December · decisions from the eleven supplied articles.** The [updated checkpoint](docs/tasks/2026-12-11-december-article-review/2026-12-11-december-article-review-v0.13.1.md#12-december-continuation-checkpoint) gives local leaders and exact next tests. Qwen4 has the best linked-rule result and one independently graded Continue save. The Windows Tandem fork linked, so the next useful milestone is stock cache off/on versus Tandem with the same GGUF and GPU cache budget. Inkling IQ2 read all six files but never produced a final for that workflow. Use a portable higher-precision arm before deciding what its architecture buys. Treat Bonsai's smaller packing, sparse attention and later fine-tuning as separate experiments. [Article-by-article judgments](#9-december-2026--eleven-articles-on-local-coding) · [Tandem build](reports/2026-12-12-tandem-windows-fork-linked-and-passive-ram.json) · [Inkling local results](docs/model-research/2026-12-02/inkling.md)

**12 December · Bolt E4B thinking-mode comparison.** The same coding prompt and **2 GiB** residency ceiling yielded approximately **574,000** process faults/s with thinking off and **542,000** with thinking on in nearby sampling windows. E: served **192 KiB** and **64 KiB** of reads, respectively. The thinking-on stream had reasoning and no visible code at the sampled age. Process faults include soft faults, and the short volume samples cover the full system. The completed reply and grade will decide the usefulness of the extra reasoning. [Matched native stream and memory counters](reports/2026-12-12-bolt-e4b-ttl-thinking-mode-matched-paging.json)

**12 December · process faults and storage reads during Bolt E4B decode.** Its 2 GiB CPU coding stream incurred about **574,000 process faults/s** in an owned-request sample. E: recorded **192 KiB** of volume reads in **15.45 s**. The volume reading covers every process using E:. Compare the same prompt at a larger admitted resident ceiling before ranking this deployment by speed. [Owned request and memory counters](reports/2026-12-12-bolt-e4b-frozen-ttl-live-residency.json)

**12 December · 1.25 GiB replay tested.** The modest residency increase restored Q4 SQLite decode to **16.94 tok/s**, up from **2.35 tok/s** under the 1 GiB cap. It used only **1.23 GiB** sampled residency and reproduced the earlier 4 GiB reply byte for byte. All three runs failed to finish the task. This gives the workstation a useful lower resident ceiling for this particular prompt and model. It also gives a reason to keep final-answer correctness in every speed comparison. [Matched cap replay](reports/2026-12-12-lfm3-q4-sqlite-1p25-gib-closeout.json)

**12 December · Windows paging and output limits.** The earlier article on slow local inference recommends separating prefill from decode. The matched LFM3 Q4 replay shows a further distinction. The larger resident ceiling decoded at **15.57 tok/s**, compared with **2.35 tok/s** at 1 GiB on the same prompt. The 1 GiB run hit the time limit and the larger-cap run hit the output limit. Both ended without a final query. Matching paging samples counted process faults while E: volume reads stayed at zero. A process fault count alone cannot identify SSD traffic. The queued **1.25 GiB** replay tests a smaller ceiling above the old **1.23 GiB** observed peak. [Supplied article table](#supplied-articles-and-reports) · [Matched residency](reports/2026-12-12-lfm3-q4-1gib-vs-4gib-sqlite.json) · [Paging counters](reports/2026-12-12-lfm3-q4-q6-sql-paging-volume-witness.json)

**12 December · Qwen4 GSQ-RCO follow-up.** ISTA tested its IQ3_XXS weights with the BF16 lookup table and `xhigh`. Its Q8_0 table is the smaller published option. The lab also reports quality loss with Q4 attention KV on these low-bit weights. The published Q8_0 table has the same size and SHA-256 as Unsloth's stock Q6_K_XL and Q8_K_XL table shards. That gives the campaign one exact artifact to reuse if either stock trunk is tested. The BF16 result and lower-KV experiments still require native trials. [ISTA table guidance](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/discussions/14) · [ISTA KV observations](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/discussions/35) · [Artifact and disk preflight](reports/2026-12-12-qwen4-gsq-publisher-table-and-kv-preflight.json)

**12 December · turn the coding claims into an exact comparison.** Qwen4 Q4 and GPT-OSS 20B medium both passed the same **20/20** SQLite fixtures. GPT-OSS also passed the raw query-only contract. Flint 1.1, Bolt 74B and Mistral Small returned bare queries that failed all 20 fixtures under the tested profiles. Score behavior and delivery in the Qwen4, compact-model and engine experiments. Tandem's Windows fork is now linked, with the stock/cache/Tandem GPU performance comparison still open. [Eight verified SQLite runs](reports/2026-12-12-sql-islands-source-and-behavior-cross-model.json) · [Tandem build](reports/2026-12-12-tandem-windows-fork-linked-and-passive-ram.json)

**12 December.** The active **1 GiB** LFM3 Q6_K TTL/LRU run held **1.83 tok/s** through the sampled window. It incurred about **583,000 process page faults/s**. Windows recorded about **0.91 page reads/s** and the E: volume recorded **zero logical read bytes** across the sample. The same weights previously decoded **12.68 tok/s** at a **2 GiB** ceiling on a different typed-source workload. A same-prompt repeat is registered with **2.0, 1.5 or 1.25 GiB** resident, depending on fresh admission. [Native counters](reports/2026-12-12-lfm3-q6-low-residency-decode-counters.json) ? [Same-prompt retry](reports/2026-12-12-lfm3-q6-ttl-higher-residency-registered.json)

**12 December · Tandem closes its first timed CUDA build slice.** This pass kept **85** actions. A dry run confirms **172** actions remaining, including linking the server. The next slice waits behind the current model queue. The paired engine performance test still needs a runnable fork. [Build receipt and handoff](reports/2026-12-12-tandem-deadline-and-coder-handoff.json)

**11 December · verify the remaining Tandem build.** Stock SM86 is linked and all nine pinned runtime files reverified. A stock Ninja dry run lists six UI provisioning and relink actions. Preserve the existing verified files for the pair. Tandem has **257** remaining actions, beginning with mmvq.cu. The resume waits for the exact 4.5 GiB DeepSeek follow-up to close or defer, then checks for an idle engine and existing compiler or WSL workload. It uses one Ninja job with GPU execution masked, 3 GiB available RAM at entry and a 2.5 GiB RAM stop. E: retains the existing 5 GiB compile reserve. The build and all paired GPU measurements remain open. [Verified upstream files](reports/2026-12-11-tandem-stock-complete-and-canvas-linux-controls.json) · [Tandem build and replay preflight](reports/2026-12-11-tandem-targeted-cuda-and-wire-collector.json)

## 9 December 2026 · eleven articles on local coding

**17 December · check what a very fast reply can do in a real workspace.**
The Qwen3 0.6B control completed all three Continue requests within 22
seconds. Each request had the same verified root attachment and two tools.
The model echoed the task and failed all three policy routes. These controls
give the Bonsai and Inkling agent claims a practical comparison target.
[Live Continue retrieval evidence](reports/2026-12-17-qwen3-lantern-live-continue.md)

**17 December · test two claims from the Inkling and Strata articles.**
Inkling Compact32 passed the 34 frozen cache checks, but spent its
entire 384-token reply allowance on reasoning in both six-file runs.
This puts repeatable instruction delivery ahead of weight size when
choosing an editor model. Strata's patched CUDA run reached expert-pool
allocation. The pinned GGUF route sends overflow to a host arena even
with the SSD option enabled. Test the native SQ-10 reader separately
to evaluate the article's SSD-tier claim on this machine.
[Inkling instruction results](reports/2026-12-17-inkling32-cpu3k-six-supplied-instructions.md) ·
[Strata startup results](reports/2026-12-17-strata-inkling-borrow-expert-allocation-stop.md)

**15 December · reread all eleven and check current releases.** The
[article table](#december-article-by-article-review) records the claims,
limitations and local decision for each article. The apparent **435B**
title describes the already-tested **Qwen4-35B-A3B**. Qwen lists a 35B
trunk, about 3B active, a separate 20B lookup and a 2B draft head.
The published Q5 and Q6 GGUFs exist. Use the same IQ4_NL lookup for the
trunk comparison, since the stock higher-precision packages also change
the lookup. [Official model card](https://huggingface.co/Qwen/Qwen4-35B-A3B)
· [Exact shard and table plan](reports/2026-12-10-qwen4-constant-engram-precision-preflight.json)

Strata 0.2.31 says the app now loads an installed model in place and
improves the v2 to v3 update. Changes to context, KV, drafting or Loop
still trigger a preparation step. We verified the two small release
manifest hashes and resolved the exact Windows Control ZIP from the
release metadata. The earlier 0.2.30 plan defects remain valid for that
version. Exercise recorded local inventory, versioned package selection
and download accounting before a weighted 0.2.31 run.
[Release notes](https://github.com/Niko1221/Strata/releases/tag/v0.2.31)

**16 December loader check.** The pinned Control 0.1.80 fixture reports
the saved Qwen4 context and the app chooses direct load for an unchanged
configuration. All 32 selected publisher checks and seven app route
checks passed. The zero model-download estimate still carries a separate
engine offer, and an unexpected inventory error can be reported as a
usable engine. Verify the actual signed engine before a weighted run.
[Exact fixture outcomes](reports/2026-12-16-strata-0180-load-and-update-controls.md)
· [Lab follow-up](docs/tasks/2026-12-11-december-article-review/2026-12-14-post-article-status.md#decisions-from-the-recheck)

An independent H100 study saw MTP gains on several engines and did
not reproduce a gain in its llama.cpp condition. Its KV formats and
throughput belong to that hardware and runtime. Keep no draft as the
3080 baseline, then try one and two proposals with the exact same
prompt, budget and draft head. Grade useful code and final delivery
alongside prefill and generation. [H100 study](https://arxiv.org/abs/2612.17856v1)

**15 December · test Tandem's Windows policy claims.** The pinned v0.7.0
source accounted for all routed experts in 20 CPU policy cases. Frequency
based fetch can help a hot set survive cold scans. The gain disappeared on
the shifted working set. The optional expert arena returned false in the
Windows build, so the arena-trim prediction moves to Linux. The article's
tokens-per-second result still needs a same-model Windows benchmark.
[Measured Windows behavior and revised cases](reports/2026-12-15-tandem-v070-windows-cache-policy.md)

**14 December · revise the Tandem and reasoning experiments.** Tandem
v0.7.0 changes expert eviction and prefill memory handling and bundles
a newer Qwen4 draft route. Keep the linked v0.6.0 baseline. Run v0.7.0
on the same Q4 GGUF with drafting off, then isolate eviction, arena
trimming and the draft head. One published 8 GB configuration benefited
from the new eviction policy. Measure the actual Windows 10 GiB profile
before carrying over that result. The exact two-turn sync history also
shows why live effort arms need independent sessions. Switching Qwen4
high to xhigh left only nine shared input tokens in the matched final
request. [Tandem changelog](https://github.com/ewhacc/tandem.cpp/blob/e3c76c5b21c74beb215fbae27c4e229fa22587e4/CHANGELOG.md#v070-2026-12-14)
· [Measured template replay](reports/2026-12-14-sync-planner-native-token-budget.md)

**14 December · verify the long Qwen4 input path.** The pinned HotRod
Windows parser preserved the exact 49,123- and 98,332-token vectors
from the cold, repeated and edited source histories. This clears the
native pipe step for the article's prefill and runtime comparisons.
Full model grading and KV measurement still require weighted runs.
[Exact pipe evidence](reports/2026-12-14-hotrod-occupied-stdin-witness.md)

The compiled Windows CPU loader later accepted the published Swift Q4
directory with the installed stock lookup. It found 912 tensor descriptors
and matched the 11-token stock witness. Repeating without a table produced
the expected missing split error. This qualifies the vocabulary-only path.
[Swift native metadata and cleanup](reports/2026-12-14-swift-qwen4-fixed-table-native-metadata.json)

**14 December follow-up.** All eleven articles have an updated summary and a
test decision for the RTX 3080. HotRod's first model request now has a verified
installed pack. Swift Qwen4's Q4_K_M trunk header passed a bounded read, and its
IQ4_NL lookup shard has the same publisher hash as stock Unsloth Qwen4.
[Article-by-article decisions and resume order](docs/tasks/2026-12-11-december-article-review/2026-12-14-article-followup-and-resume.md)

**14 December · Strata launch identity and disk cost.** The faster-than-Ollama
article's one-command launch is convenient for a first install. During a
matched settings sweep, a Windows Strata 0.2.30 user reported a **38.2 GB**
official-pack fetch after changing a single setting on a local Qwen4 build,
including in plan mode. Another reported a failed v2-to-v3 rebuild after
the downloaded hash matched. We checked the signed Control ZIP separately:
an unexpected engine inventory error can leave the plan reporting
`engine_usable: true`, and a model inventory error returns an unknown
download size. A zero model-download estimate and an engine status are
also separate fields. Capture the complete loaded package identity and
explicitly account for every missing component before changing context,
KV, drafting or vision. [Launch report](https://github.com/Niko1221/Strata/issues/9511)
· [Windows rebuild report](https://github.com/Niko1221/Strata/issues/9653)
· [Local controls](reports/2026-12-14-strata-plan-package-integrity-controls.json)

**13 December follow-up on Nemotron Lightning 30B.** Its pinned Q4_0
metadata works with the native CPU tokenizer. The guide's candidate
carries the six frozen file returns in 1,887 input tokens. Thinking
on/off changes the template, and the four tested named effort labels
produce identical renders. Use the 4K source-grounding plan once
full-weight storage and inference admission are available.
[Measured template and vocabulary](reports/2026-12-13-nemotron-lightning-native-vocabulary.md)

**13 December follow-up on long-input hosting.** The original Qwen3.6
Q4 expert-cache deployment delivered a complete 640-record result in
365.38 s and reused 51,565 of 51,660 tokens on the first follow-up.
The dense Gemma 31B follow-up carried the original file and reused zero
tokens in its 120-record test. Flash-Next on Strata passed at 120
records in 219.01 s. On the 640-record test its final request reused
51,481 tokens and stopped without a visible answer. Replay the actual
changed-file request
when comparing engine settings, and keep history delivery, prefill,
generation and file-instruction accuracy as separate measurements.
[Historical source and timing audit](reports/2026-12-13-archived-long-history-verification.md)

**12 December · latest matched results.** On Bolt E4B, the fresh 16/16 and
64/64 batch arms delivered identical answers on the same 5,687-token request.
The latter saved **31.14 s** in prefill and **34.97 s** overall. This supports
testing physical microbatch locally. Qwen4, GPU placement and longer occupied
prompts still need their own controls. The GPT-OSS tool-free final had **109**
fewer input tokens and stopped at its RAM guard before output. This separates
a smaller request from a measured time to a correct answer. The
[updated research and execution status](docs/tasks/2026-12-11-december-article-review/2026-12-11-december-article-review-v0.13.1.md#latest-status-after-the-bolt-and-sarvam-publication)
links every current disposition. [Bolt matched batch](reports/2026-12-12-bolt-e4b-b16-u16-fresh-baseline-verified.json) ·
[GPT-OSS paired evidence](reports/2026-12-12-gpt-oss-harmony-post-read-pair-verified.json)

**12 December follow-up on Inkling.** Strata publishes an Inkling SQ-10 text pack of **10.47 GB** and a separate **0.637 GB** vision file. The engine advertises 4 GiB minimum startup and recommends 12 GiB for SQ-10. We pinned the exact files and verified the text pack's 4 KiB header. A full transfer needs about **22.25 GiB** free with the current disk reserve, against **12.86 GiB** measured. Qualify the exact NVIDIA engine and text pack at 4K with drafting off, then reuse the same pack for DSpark on/off. Use the released three-pass graph and preserve the separate native IQ2_XXS and conventional-precision controls. [Strata Inkling model card](https://huggingface.co/strata-engine/Inkling-2-Mini-Strata) [Pinned pack and preset evidence](reports/2026-12-12-inkling-strata-and-bonsai-mtp-publisher-preflight.json)

**12 December follow-up on Bonsai.** Prism's released RTX 4090 MTP preset almost doubled decode, while its released build reduced 2K prefill from **3,137 to 2,468 tok/s**. Our RTX 3080 has no matching publisher result. Pin the same PTQ1_0 MTP file for off/on and compare both a long prompt with a short final and a coding request with a longer final. The portable Q2_0 file remains the stock-versus-Prism control. Neither transfer fits the current disk reserve. [Prism's pinned CUDA preset](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF/blob/28a7093cc25bc151cc2b284c5570f12ce343fdcf/presets/llama.cpp/mtp-cuda.json)

**11 December · verified read evidence and scoped the batch test.** The Canvas workbench now preserves separate evidence for a source attachment, a verified model-requested read and the exact saved script. The checker reproduced a real Continue read from archived traffic, passed two authored turns and rejected six negative controls. The 3080 prefill claim adds a separate logical- and physical-batch sweep after the stock CUDA baseline. The larger batch still has to fit and return a correct changed-rule answer on this machine. [Editor capture controls](reports/2026-12-11-canvas-editor-wire-evidence-controls.json) · [Eleven-article review and experiments](docs/tasks/2026-12-11-december-article-review/2026-12-11-december-article-review-v0.13.1.md)

**11 December · timing hypothesis for the thinking article.** Qwen4's old-reasoning switch saved **612 input tokens** on each of two offline next-user prompts. On the archived post-edit input, it also removed **1,322 tokens** of possible common-prefix overlap. The prior request stopped without a response and does not prove those tokens were resident. Test the switch on the same cold and warm changed-rule tasks and compare useful latency only when the answer cites and applies the updated source. [Native text and token replay](reports/2026-12-11-qwen4-continue-native-reasoning-context-cost.json)

**11 December · measured which editor settings use the context budget.** The same archived Agent prompt saved about 1.1K input tokens when Continue advertised two tools instead of ten. The recorded file result reached both dense model templates without modification. The 4K run still needs to prove a saved edit and fresh-rule use. Both Tandem build plans now exist. The first stock build stopped cleanly on its RAM guard and has no comparable inference result yet. [Editor context evidence](reports/2026-12-11-dense32-continue-wire-context-budget.json) · [Tandem build attempt](reports/2026-12-11-tandem-windows-matched-configure-and-build.json)

**11 December · decisions for this PC.** The next editor run prioritizes a verified changed-rule save. Follow it with matched Qwen4 effort, KV placement and fixed-table quant comparisons. Benchmark stock expert cache versus Tandem at the same cache budget, then report Strata separately if it requires different weights or a different lookup table. Keep the Flash and Qwen4 recurrence adapters separate from native Inkling three-pass evidence. The checklist ties these decisions back to the article claims and keeps unrun cases open. [Execution checklist](docs/tasks/2026-12-11-december-article-review/2026-12-11-december-article-review-v0.13.1.md#execution-checklist-and-decision-rules)

**11 December · matched cache control.** Tandem's accepted `--moe-cache-cpu-share` flag is unused by its cache. Its native environment setting expresses the upload fraction, while upstream's flag expresses the CPU fraction. The first comparison now fixes upload-only misses, one slot and equal cache budgets. Generate both full engines before counting tokens. [Build and control preflight](reports/2026-12-11-tandem-stock-sm86-configured-and-cache-control.json)

**11 December · native Tandem build preflight.** This PC compiled and linked a small SM86 CUDA program using nvcc 13.5.37 and MSVC 19.50. Both exact source archives are staged. Their listed source files total **388.38 MiB** before compiler scratch. Full runtime builds and same-weight inference are still pending. [Compiler and source archive receipt](reports/2026-12-11-tandem-win-sm86-toolchain-and-source-budget.json)

**11 December · new portable candidates with exact range checks.** A community Qwen4 pair packages the lookup table and MTP head with the text model. IQ2-code is **19.97 GB**, about **39%** smaller than the installed 32.90 GB Q4. Q4-code is **29.96 GB**. The converter changes the precision of both the lookup table and trunk, so test them as whole packages. Its small published study reports lower HumanEval at IQ2 and more hard-task completions at low effort. Keep both conditions in a matched local test. The portable Inkling Q4 is **16.61 GB** and needs its own native three-pass baseline. Full transfers wait for recorded space. [Exact candidate checks](reports/2026-12-11-december-quant-candidate-ranges.json) · [Converter results](https://huggingface.co/Gamb3/Qwen4-35B-A3B-GGUF)

**11 December · added a measured context follow-up.** Dropping prior reasoning left all four captured requests from one Continue user turn byte-identical in the offline renderer. A synthetic next user turn removed three old reasoning blocks, totaling **2,748 UTF-8 bytes**, with the visible messages and tool returns intact. The next matched run will measure native prefill, cache reuse and whether the current rule still wins. Strata's documented Inkling dynamic-GPU-cache path adds a separate comparison against preallocation. [History render](reports/2026-12-11-qwen4-continue-prior-reasoning-render.json) · [Updated plan and all eleven reviews](docs/tasks/2026-12-11-december-article-review/2026-12-11-december-article-review-v0.13.1.md)

**11 December · scoped the December guide's Nemotron Lightning recommendation.** The exact GGML Q4_0 weighs **18.90 GB** and its bounded header declares a **262,144-token** window. Six attention blocks project **24 MiB f16 attention KV at 4K**, plus recurrent and runtime buffers that still need measurement. Add it as a long-session and tool-use candidate behind the existing native queue. [Lightning plan and exact pins](docs/model-research/2026-12-11/nemotron-lightning-30b.md)

**11 December · verified Qwen4 downloads against the publisher's file list.** The GGUF revision `a13293c9` currently publishes Q2_K, Q4_K_M and Q8_0. Its `Q4_K` names duplicate `Q4_K_M` byte-for-byte, and all three Q4 hashes match our recorded baseline. The launch post mentions Q6_K, which is absent from this repository revision. Use the pinned Unsloth set and hold the IQ4_NL table fixed for the higher-precision comparison. The Q2_K text set saves only **5.03 GB (15.3%)** versus Q4, including all shards. It is a secondary memory-pressure control. [GGML file list](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/tree/main) · [Pinned artifact and space evidence](reports/2026-12-11-qwen4-ggml-current-quant-inventory.json) · [Separate-table comparison](reports/2026-12-10-qwen4-constant-engram-precision-preflight.json)

**11 December · Qwen4 article follow-up on Windows prefill.** A 20.91 s sample of a real Continue request advanced 128 input tokens with **6.79 GB** of reads on E:. The CPU server mapped **30.63 GiB** of weights under a **3 GiB** resident ceiling. The 8K q8_0 slot used **106.25 MiB** of attention cache plus sparse index, and **63.09 MiB** of recurrent state. The drive counters cover the full volume. Repeat with the same on-wire input and a higher admitted resident ceiling before attributing any speedup to RAM residency, cache precision or the model. [Exact input-phase sample](reports/2026-12-11-qwen4-continue-cpu8k-first-prefill-window.json)

**13 December · Windows recurrence follow-up.** The verified CPU release
contains separate Qwen4 two- and three-pass bundles. Both converted exactly
from the pinned publisher exports. Sixteen shared tensors are identical.
The shared first-pass slice changes in all ten pass-conditioned tensors.
Report the official pair as a comparison of learned configurations. Use an
explicitly derived same-coefficient pair for a depth-only diagnostic.
The CPU executable reported its version and recurrence flags. Model loading,
actual latency and coding quality remain open.
[Local evidence](reports/2026-12-13-qwen4-windows-loop-release-closure.json) ·
[Windows release](https://github.com/internet-projects/looped-qwen4/releases/tag/llama-4066b9d-loop5)

**11 December · updated engine and loop decisions.** Tandem v0.6.0 became a full llama.cpp fork and now documents native Windows builds. The pinned base and fork expose the expert-cache size flag. This opens a same-host CUDA comparison with the installed Qwen4 weights. The automatic launcher and fast SSD path still require Linux. The separate Qwen4 v2.2 recurrence release reported a statistical tie with stock xhigh at a matched budget. The pinned artifact's range and tensor header show 51.25 MB of F32 data plus header, against 24.4 MB in the card. Try recurrence only after the stock editor and fixed-budget controls. [Per-article decisions, results and test order](docs/tasks/2026-12-11-december-article-review/2026-12-11-december-article-review-v0.13.1.md) · [Source and artifact preflight](reports/2026-12-11-qwen4-recurrence-v22-tandem-v060-preflight.json)

**11 December follow-up on learned reasoning depth.** The verified Flash-Next overlay is **280,990,760 bytes** plus a **920-byte** sidecar. Its 863 tensors are F32 and its default applies two passes to layers 16 through 31. The adapter changes the learned computation as well as the depth. Where the loader supports it, include three conditions: original model at one pass, adapter at one pass, and adapter at two passes with drafting off. If the one-pass adapter skips all overlay computation, record that from the loader and use a two-arm comparison. The 10 GiB machine still needs an admitted base pack and verified fork runtime before any score. [Exact artifact and header](reports/2026-12-11-flash-loop-adapter-pinned-preflight.json) [Pinned fork](https://github.com/alesha-pro/Strata/tree/d16b9bb920a648328437424c3fd496b28634b715)

**11 December follow-up on compact models.** Bolt E4B Q4 finished the six-file workflow in **98.66 s** with thinking off, **7/9 facts** and **6/8 grounded citations**. Its read inventory and absence answer failed. With all six of the same source bodies and the same 173 MiB f16 KV reservation, thinking on hit the 1,024-token limit after **308.45 s** without a visible answer. The December guide's compact recommendation now has a measured file baseline. The saved edit is still pending. [Matched Bolt evidence](reports/2026-12-11-bolt-e4b-8k-actual-tools-pair.json)

**11 December · matched Devstral disk-traffic check.** During decode of the same 1,451-token, six-source final request, E: averaged **832 MiB/s** of reads at **1.5 GiB** resident. The 20.75-second sample at **4.5 GiB** recorded **zero reads**, with **12.27 million process page faults** and continued stream output. Available RAM was higher in the second window. The counters help distinguish live disk traffic from fault counts when comparing the articles' RAM-versus-SSD claims. [Paired observations](reports/2026-12-11-devstral-matched-final-residency-volume.json)

**11 December · decisions after rereading all eleven pieces.** The Flash-Next loop article says 17 of its 18 newly solved LiveCodeBench cases had previously run out of tokens. Count those recovered finals separately from gains where both runs finish. Its reported average coding latency moved only from 198 to 191 s because another layer pass costs work on every token. For Qwen4, our matched middle-edit trial already shows a meaningful prefix-reuse gain. Test that improvement in a real saved edit before making the model's nominal million-token window or decode speed the deciding factor. [Article decisions, updated ranking and pending tests](docs/tasks/2026-12-05-qwen4-35b-plan/2026-12-11-article-decisions-and-handoff.md) · [Flash loop release card](https://huggingface.co/sliderforthewin/Looped-Qwen3.8-Flash-Next)

**11 December follow-up on interpreting disk pressure.** During the same model's TTL/LRU decode at **1.5 GiB resident**, a 20.10-second window recorded **248 KiB** and **four reads** across E:. Windows reported **9.18 to 9.23 GiB** available, and process page faults still increased by **11.03 million**. The earlier six-file window recorded **832 MiB/s** at roughly 4.3 GiB available. Workload and desktop memory differed between the two windows. The process fault counter alone cannot measure storage traffic. [Measured volume sample](reports/2026-12-11-devstral-ttl-lighter-memory-volume-window.json)

**11 December follow-up on actual memory headroom.** On Windows, most of the **7.37 to 7.52 GiB** available during this trial was standby. Devstral's working set remained 1.5 GiB. Compare available RAM and commit before launch, then separate process residency from context allocation and physical disk reads while the request runs. [Windows counter evidence](reports/2026-12-11-devstral-windows-memory-counter-window.json)

**11 December follow-up on apparent thinking delays.** The concise explicit system message changed native input from **124 to 21 tokens** for READY and from **145 to 42** for the Hindi path at the same 1.5 GiB cap, 2K slot and 128-token reasoning budget. The greeting improved from **181.77 to 22.16 s**. Hindi improved from a **600 s** reasoning-only deadline to an exact path in **33.30 s**. The default system text asks for [THINK] blocks. The concise replacement omitted that instruction and both concise replies stayed in the visible channel. [Matched Magistral evidence](reports/2026-12-10-mistral-m40-cpu2k-1p5-system-pair.json)

**11 December · Mistral Small short-system comparison.** At the same **1.5 GiB** resident ceiling and **320 MiB f16 CPU KV**, adding the concise system message kept both replies exact. Greeting input fell from **565 to 21 tokens** and latency from **116.42 to 21.84 s**. Hindi input fell from **586 to 42 tokens** and latency from **137.86 to 45.19 s**. These short prompts establish template overhead on a second model. Coding and linked-file quality remain open. [Matched Mistral evidence](reports/2026-12-10-mistral-m39-cpu2k-1p5-system-pair.json)

**10 December follow-up on compact Bonsai and very long sessions.** A new community sparse-attention derivative keeps the ternary base and adds learned indexers. The author's matched 128K recall fell from **225/240 to 201/240**, although the 8K Python and tool checks matched. The RTX 3080 trial should keep the installed dense profile as the quality control and compare both attention routes on the same patched engine. The patch passes a dry check on two exact Prism revisions and fails on the stock source. [Bonsai case and planned controls](docs/tasks/2026-12-05-qwen4-35b-plan/bonsai-2.5.md) · [Developer's results](https://huggingface.co/sahenjp/Ternary-Bonsai-2.5-27B-QSA-GGUF#benchmarks)

**10 December follow-up on apparent thinking delays.** At the same 2K CPU memory ceiling, Mistral Small spent **108.10 s** on greeting prefill and delivered the exact Hindi filepath. Magistral's greeting prefill was **25.43 s**, but its capped reasoning Hindi turn took **401.72 s** and translated the protected path. On another model, adding explicit system text exposed a separate reasoning field where the original request had none. Its subsequent publisher sampler raised the exact count from **0/4 to 1/4**. These results justify timing prefill and first visible final separately and protecting literal filenames in the grade. [Mistral pair](docs/model-research/2026-12-10/mistral-family-low-bit.md) · [Param2 controlled comparison](docs/model-research/2026-12-10/param2-17b-low-bit.md)

**10 December follow-up on compact Inkling.** Unsloth's **8.49 GB IQ2_XXS** and ISTA's **8.98 GB IQ2_S** returned valid bounded GGUF headers with 24 physical blocks and matching tokenizer identifiers. On Windows, the fully verified 8.49 GB file passed the exact greeting and Hindi path at minimal effort and a **1.5 GiB** working-set ceiling. Its three-pass 2K slot allocated **264 MiB** of f16 attention KV and **3.66 MiB** of recurrent state. The low resident limit still leaves the mapped file and its page reads. The release uses a different format from the article's compact Apple pack. Code and higher-effort comparisons need their own grades. [Windows Inkling evidence](docs/model-research/2026-12-02/inkling.md) · [Pinned portable options](reports/2026-12-10-inkling-mini-compact-preflight.json) · [Upstream CUDA change](https://github.com/ggml-org/llama.cpp/pull/33925)

**10 December follow-up on slow first replies.** Devstral's default template grew a bare READY request to **1,233 input tokens**. A short explicit system message rendered the same greeting in **19 tokens**. At the same 1.5 GiB cap the matched greeting reduced prefill from **246.75 to 7.95 s** and total time from **253.74 to 14.03 s**. Both greeting and Hindi path stayed exact. Use this check to diagnose template overhead before comparing reasoning levels. Keep the full rule set in project tasks. [Matched native pair](reports/2026-12-10-devstral-iq2-cpu-1p5-pair.json) [Native renderer evidence](reports/2026-12-10-devstral-implicit-system-prompt-overhead.json)

**10 December follow-up on editing between turns.** The Qwen4 CPU comparison supplied four turns with a changed rule in the middle. Four snapshots spaced 1,024 tokens apart kept a 3,009-token prefix and reduced prefill to **449.45 s**, compared with **769.84 s** with two snapshots at the same spacing. Both retrieved the correct updated rule and returned the same visible JSON. The extra retained snapshot memory was **126.19 MiB**. This is evidence for reusing a stable prefix as a separate test from increasing the KV slot, changing weight precision or adding drafting. [Four matched settings](docs/tasks/2026-12-05-qwen4-35b-plan/qwen4-35b-q4.md)

**10 December follow-up on compact assistants.** LFM3 completed both generic JSON finals in under 48 s by echoing an earlier file response. The same model received all six exact source files in both inputs and earned **0/9 facts and 0/8 citations**. Recommended sampling and capped thinking also left five of six frozen coding attempts at the output limit. RAM fit and grammar compliance are useful setup checks. The decisive comparison remains a correct answer and saved code on the same fixture. [JSON replay evidence](reports/2026-12-10-lfm3-final-only-vs-json-object.json) · [Publisher sampling comparison](reports/2026-12-10-lfm3-publisher-sampling-capped-reasoning.json)

**10 December follow-up to the Strata article.** v0.2.29 now documents Qwen4 on Windows with a newer MTP head and opt-in DFlash2. The publisher's RTX 3060 comparison used an earlier MTP head, so run both current drafters on the same set of supplied files. Compact's 11.49 GB trunk also needs an 11.52 GB lookup table. The ISTA IQ2_S's 13.39 GB trunk needs a separate 21.76 GB Q8 table in the checked combination. Neither standalone size describes a working deployment on this PC. The pinned launcher selects Compact at 10 GiB. Its normal install adds the vision file even for text-only use. [Release](https://github.com/Niko1221/Strata/releases/tag/v0.2.29) · [Exact complete pack and runtime checks](reports/2026-12-10-strata-029-qwen4-baseline-preflight.json) · [10 GiB fit review](reports/2026-12-10-strata-029-10gib-source-fit-review.json)

**Follow-up on the December recommendations.** LiquidAI's exact LFM3-1.7B Q4 is 1.10 GB. Its text checkpoint is a candidate for deferred tools, Hindi paths and instruction retrieval. NVIDIA's Bolt E4B text file is 6.18 GB and has a separately pinned projector. Test text tool use first and measure any image contribution with an omitted-image control. Both models have source-pinned roster entries. LFM3 Q4 returned exact `READY` with both thinking modes. The Hindi-path request reached the 512-token output limit. [Measured LFM3 baseline](reports/2026-12-10-lfm3-q4-cpu2k-first-qualification.json) [LFM3](docs/model-research/2026-12-09/lfm3-17b.md) · [Bolt E4B](docs/model-research/2026-12-09/nemotron-bolt-e4b.md)

Read ten supplied articles in full and the Strata article supplied in the message. Numbers in the second column belong to the cited author or publisher. The third column records what we measured here or could verify from the implementation. The last column gives the test that could change a deployment decision. [Campaign status, ranking and run order](docs/tasks/2026-12-11-december-article-review/2026-12-11-december-article-review-v0.13.1.md#12-december-status-and-changes-from-the-articles)

**14 December · Windows checks from the article proposals.** HotRod's
native lookup reader needed zero repeat reads on a repeated 49K-token
input with 32,768 rows. The varied input of similar length used
492,422 repeat reads at that setting and 351,442 with 262,144 rows.
Compare cold, repeated and edited histories before drawing
conclusions from a large advertised context. LFM3's fast greeting
also has a concrete coding counterexample. Its saved worker-pool
draft validates limits, then starts no callback. Stock Qwen4 still
leads the linked-rule and saved-edit tests. Its changed-rule edit,
Copilot save and matched Windows engine tests remain open.
[Current plan](docs/tasks/2026-12-11-december-article-review/2026-12-14-article-followup-and-resume.md) ·
[Variations in lookup cost](reports/2026-12-14-hotrod-varied-64k-native-ple-witness.md) ·
[Node replay](reports/2026-12-14-lfm3-worker-pool-draft-windows-node.md)

**14 December · compare the Windows mapping path.** The same build
completed three varied-history phases in 11.84 s with mapped
prefetch and 129.45 s with direct lookup and 131,072 cache rows.
Mapped lookup peaked at about 384 MiB of working set versus 62.39 MiB
for direct. Windows kept its file cache and the lookup shard shares
109 expert projections. Test full-model wall time and memory before
promoting the mapped profile.
[Native reader measurements and limits](reports/2026-12-14-hotrod-qwen4-mapped-lookup.md)

**14 December · test the portable Inkling alternative.** The 32K, 48K
and 64K GGUFs preserve the original expert scales and use different
choices for other tensors. On Windows, the installed CPU backend
reproduced the reference dot products for the sampled Q2_0 rows across
all three files. This supports a mixed-placement trial on the 3080.
Full-model behavior for the compact packs and the separate 5.4 GB
runtime still needs live grading.
[CPU control and exact ranges](reports/2026-12-14-inkling-compact-q2-cpu-experts.md)

**15 December · check the Windows release behind the Flash-Next adapter.**
Strata merged the work upstream. In the pinned Windows package, the main
engine contains the loop controls. Verified all adapter bytes and found
that an explicit depth-one request bypasses the learned computation. The
local comparison now includes that control before crediting any accuracy
or reasoning-time change to a second pass.
[Windows artifact checks and next trials](reports/2026-12-15-flash-loop-windows-release.md)


**Publisher corrections.** Qwen Cloud now lists the hosted 35B model mentioned
in “Will Qwen 435B Run on Your PC?” The article's no-hosted-API statement was
time-specific. For Bonsai, distinguish the three packings of the same trained
ternary weights from changing quantization precision. The publisher recommends
medium or xhigh effort. Low may render on this template, and Prism says its
behavior is close to xhigh. Score an actual native low response only if testing
that fallback. [Qwen Cloud model catalog](https://docs.qwencloud.com/developer-guides/getting-started/text-generation-models) ·
[PrismML model card](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)

### December article-by-article review

**17 December · recheck all eleven entries against the local evidence.**
The [article notes](research/reviews/2026-12-17-december-article-recheck.md)
connect each claim to what the RTX 3080 has measured and what remains
open. The 731-item Flash-Next study used the original Alex A adapter.
The later merged adapter has a different artifact and scorecard. The
exact Compact32 32-token retry now has its own 6/6 code grade.
[Run order](docs/tasks/2026-12-11-december-article-review/2026-12-17-recheck-and-execution.md)

**17 December · validate the small-model guide on a real screenshot.**
The CPU Bolt E4B Q4 projector reproduced both original request packets.
The attached image finished with 11/12 fields in 233.64 s and the
omission invented two diagnostics. Qwen3.5 Q6 and Q8 passed both under
the typed severity setup. Equalize the request schema before assigning
the difference to weights. [Bolt screenshot replay](reports/2026-12-17-bolt-e4b-screenshot-retry.md)

**17 December · control expert placement in the Tandem comparison.**
The maintainer documents greedy variation when automatic routing sends
different cache misses to the CPU. Match one slot and the exact GGUF,
repeat each automatic arm and add a fixed CPU-share control. The
publisher's Qwen4 speed result uses MTP. Qualify drafting in its own
comparison. [Tandem implementation and limitations](https://github.com/ewhacc/tandem.cpp#limitations)

| Supplied article | What the author reports | What it means on our RTX 3080 | Experiment or decision |
|---|---|---|---|
| **Can Your Mac Run Qwen4–35B-A3B?** | At a suitable precision the MoE decodes around three times faster than dense 27B on the author's Mac. Choice of app affects whether the n-gram table consumes active memory or can stay file-backed. | Windows has separate system RAM and 10 GiB VRAM. File mapping can still consume physical RAM through the page cache. Shard totals, runtime, cold page reads and prefix reuse all matter. New publisher shards allow a fixed n-gram table during the Q4/Q5/Q6 comparison. [Exact local and publisher table layout](reports/2026-12-10-qwen4-constant-engram-precision-preflight.json) [Model and deployment guide](https://unsloth.ai/docs/models/qwen4) | Keep the installed Q4 control. Consider UD-IQ4_XS at the next storage rotation. Measure working set, commit, disk reads, prefill and visible decode for cold, repeat and middle-edit requests. |
| **Qwen4-35B-A3B Hands-On**, Cissy | An AMD ROCm machine served two shards of UD-Q4_K_XL, about 36.2 GB, with a 64K context, one slot, q8 KV and a rendered tool template. OpenCode built a Canvas game. | A working coding demo suggests a good acceptance test. Its shown command doesn't establish that MTP was active. Our Continue wire capture already shows the difference between a proposed change and a saved file. [Unsloth GGUFs](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF) | Add a held-out browser task with keyboard input, reset and state assertions. Score the actual saved project. Keep loopback, a single slot and identical task bytes. |
| **Qwen4 Is Finally Open**, Gian Luca Bailo | Twelve Python exercises twice in each of six configurations gave 89% vs 76% for Qwen3.6. Qwen4 decoded 10–30% slower. At low effort one dual-GPU setup completed 24/24 in under four minutes with a 16,000-token cap. Thinking off had a 3,000-token cap and scored 20/24. Two MTP proposals helped, a third added little. | A lower decode rate can still buy more correct changes per hour. Quant, partial residency, prompt processing and reasoning controls affected the figures. Locally Qwen4's uncapped CSV produced zero visible source and its capped answer passed 75/120 tests. [Local coding results](docs/tasks/2026-12-05-qwen4-35b-plan/qwen4-35b-q4.md) | Compare low/high/xhigh where rendered, then no drafting versus depths 1, 2 and 3 with a pinned head. Keep the target, prompt, output allowance, slot and deadline fixed. Score code and peak memory as well as time. |
| **Qwen4 against Inkling-2-Mini**, Minyang Chen | On 1,310 questions per model the two were close overall. Qwen4 had two workers and Inkling four. Inkling hit 47 output limits. The author found scoring errors and six Qwen4 Strata snapshot crashes and reports success disabling the conversation cache. | Output caps can change scores. Partially parsed answers deserve review. The Strata conversation-snapshot setting differs from attention KV precision and from Windows' graphics timeout. [Inkling publisher](https://huggingface.co/thinkingmachines/Inkling-2-Mini) | One slot, same output allowance and original-output review. Try cache enabled/disabled only on a reproducible snapshot failure. Run Inkling with its released three-pass configuration first. |
| **3B Active, 57B Inside**, aklus | Describes the 35B main model, 20B lookup table and 2B draft module. Uses published benchmark comparisons and token-agreement results to argue competitive coding quality. | The architecture explains the footprint. Top-token agreement and selected benchmarks do not establish Sonnet parity for our editor work. We verified 32,897,838,496 bytes for the installed Q4. [Qwen model card](https://huggingface.co/Qwen/Qwen4-35B-A3B) | Rank effort and precision variants on held-out instructions, actual edits and tests. Record table and MTP separately for each runtime. |
| **Will Qwen 435B Run on Your PC?**, Loengnavy | The body describes Qwen4 **35B-A3B**. It derives about 94 input tokens per output token from 16.4B input and 175M output tokens in one evaluation. | This is the model already installed. Alibaba's open-weight release list gives Qwen4-35B-A3B, and the article supplies no separate 435B checkpoint. The ratio includes cached input and is workload-specific. [Alibaba release list](https://github.com/QwenLM/Qwen4#news) Our Continue Agent mode switch presented 3,497 tokens with zero reuse and spent 417.759 s in prefill. [Actual editor timings](reports/2026-12-08-qwen4-35b-q4-8k-cpu-live-continue.json) | Count input, cached input, prefill seconds and first visible text per tool turn. Run the same fixture with stock tools and a small tool list before choosing a faster decoder. |
| **Your Local AI Is Thinking Too Much**, Loengnavy | A 280,990,961-byte adapter for Flash-Next repeats a group of layers. Across the reported suite it used 34% fewer reasoning tokens and cut wall time only 2.1%. LiveCodeBench moved from 77.7% to 85.7%, with regressions on some easy tasks. Of 18 newly solved coding cases, 17 previously exhausted their output while thinking. | Extra computation per token can consume the apparent savings. Compare time to a correct result and count completion separately. The article estimates 24 to 32 KB per token with the loop active. Measure the actual allocation at matched context. The 731-item H200 FP8 study used Alex A's original adapter. Qwen4's loop, Inkling's native loop and the merged Flash-Next adapter have different artifacts. [Original adapter and scorecard](https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next) · [Merged adapter](https://huggingface.co/sliderforthewin/Looped-Qwen3.8-Flash-Next) | Pair stock Flash, the adapter at one pass and the adapter at two passes with the same quant, effort, seed, cap and hard tasks. Include a short greeting, easy code and edited-history retrieval. Consider a third pass if the two-pass version improves held-out work. |
| **Ollama Is Good, But This Local AI Alternative Is Faster**, Joe Njenga | Strata places MoE experts across VRAM, system RAM and disk, can use a draft head, and connects to coding clients through local APIs. Its demo uses Claude Code. | The demo supplies no controlled Ollama timing. The current catalog includes Inkling 2 Mini and Tencent Hy4-Flash alongside Qwen. Conversation snapshots, KV and expert weight caches have different effects on a second turn. [Strata model catalog](https://github.com/Niko1221/Strata#models) | Pin build and pack. Run a real client against the same loopback tasks, then compare cold, unchanged, edited and restarted sessions. Record cache hits, actual file reads, first visible response and correct save. |
| **Best Local LLMs in December**, Dreamfind | Recommends models by available memory, from small LFM and Gemma variants to gpt-oss, Inkling and Qwen4. Calls out LFM3-1.7B and Nemotron Bolt E4B for smaller devices. | Both are distinct candidates. The old LFM2.5 entry and large Bolt entry cover different checkpoints. LFM3 Q4's exact embedded template supported selective tool discovery through the offline b13016 renderer. With 16 tools the two deferred prompts totaled 4,031 bytes versus 6,133 bytes eager. At eight tools the eager request used fewer bytes. This is a framing result. In native tests LFM3 retrieved all six files but hit the final output cap. Bolt passed both short greeting settings and the Hindi literal at 77 MiB KV. [Bolt run](reports/2026-12-10-nemotron-bolt-e4b-q4-first-cpu-qualification.json) · [LFM3 live tool results](reports/2026-12-10-lfm3-q4-eager-deferred-real-grounding.json) · [LFM3 local checks](reports/2026-12-09-lfm3-17b-deferred-tool-render.json) · [NVIDIA model](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB) | Use LFM3 to measure actual tool and context overhead and Bolt E4B to compare small vision/tools. Run both on the file/edit suite after native qualification. LFM3 QAD also reached 15/15 on two invoice drafts within one stream. Both omitted required helper reuse and the reply exhausted its output budget. [Invoice draft diagnostic](reports/2026-12-14-lfm3-invoice-draft-wasi-comparison.md) |
| **Tandem.cpp vs Official llama.cpp**, Loengnavy | Tandem runs some expert-cache misses on CPU while others are fetched to GPU. On the cited 5070 Ti, Tandem/Strata scored 50.9/30.8 tok/s at a 32 GB RAM budget and 76.5/86.3 at 64 GB. | The ordering reverses with RAM. Recent upstream expert-cache controls also deserve a tuned baseline. A separate Windows route, moe-cache v0.3.9.2, ships a CPU/Vulkan kit with Qwen4 support and an exact-mode control. Its publisher reports no matched speed gain for this release. Keep an identical-weights stock versus plugin comparison separate from Tandem and Strata. [Pinned Windows engine check](reports/2026-12-10-windows-moe-cache-and-tandem-preflight.json) On our actual 10 GiB GPU and 31 GiB WSL guest the v0.5.3 launcher chose mmap, CPU experts and a GPU expert cache for both candidate packs. Fourteen selected launcher tests passed. No Tandem tokens were generated. [Pinned implementation](https://github.com/ewhacc/tandem.cpp/tree/59551209cc29eae785cc09cf1d9d78a4ea755acc) | Compare upstream cache off/on to the fork with the identical GGUF in the same OS, drafting and approximate routes initially off. Match cache bytes, occupancy and source workload. [Local preflight and measurement design](docs/tasks/2026-12-05-qwen4-35b-plan/2026-12-09-research-and-resume.md#engine-comparison) |
| **Two 26B-Plus Models Under 6GB**, Anubhav | Bonsai's trained ternary PTQ1_0 is about 6 GB. The 5.4 GB custom Inkling build peaked at about 6.4 GB in the reported Apple test. The stronger Bonsai agent claim concerns recovering from failed tool results. Inkling's compact tests cover math and short Python, with a larger loss on Python. | Bonsai's three base packings store the same trained ternary weights. Our Bonsai passed 34/34 isolated cache behaviors, accepted a NaN TTL and miscopied one Devanagari value. The ordinary Mini IQ4_NL artifact is 17.63 GB. [PrismML](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF) · [Compact Inkling pack](https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB) · [Windows candidate](https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF/tree/0bdc580634ceac4c4d921f452777bf44228de9af) | Compare PTQ1_0, Q2_0 and PQ2_0 with one slot, equal output budgets and verified request sampling. Add a separate publisher-preset rerun: Prism recommends medium or xhigh and documents low falling back near xhigh. Retest literal paths, the saved diff and recovery from a failed read. Require a repeated residual error and disjoint held-out set before fine-tuning. |

On December 17 the separate 7.32 GB Compact32 Inkling pack produced
the frozen SQLite answer in 125.02 seconds. The 8.49 GB portable pack
needed 282.94 seconds with the same frozen 137-token input and a
128-token reasoning cap. Both passed 0/20. This adds a Windows CPU
coding measurement with a different compact artifact from the
5.4 GB pack mentioned in the article.
[Matched local grading](reports/2026-12-17-inkling32-compact-frozen-sql.md)

The same Windows four-source Python task passed **6/6** on all three
Bonsai packings, with byte-identical completed answers. The draft-free
PQ2_0 batch-16 request ran out of time. Raising only batch and microbatch
to 64 completed the request in **1,149.83 s** and advanced first code by
39.27 s. Use the small files for fit testing and measure time to correct
code before choosing a daily profile. The 5.4 GB Inkling cited in the
article and our tested Compact32 remain separate deployment conditions.
[Windows packing and coding results](reports/2026-12-17-bonsai-pq2-batch64-four-source.md)

On the six-file task, Compact32 Inkling completed at 32 reasoning
tokens with 7/9 facts and 6/8 citations. Doubling the reply allowance
while keeping the 128-token reasoning setting still left a partial
answer. The run that passed 34/34 cache checks used a separate coding
fixture. This puts a reasoning-budget check ahead of a longer context
or a fine-tune for Inkling's file work.
[File results](reports/2026-12-17-inkling32-linked-budget-output-controls.md) ·
[Coding result](reports/2026-12-17-inkling32-cpu2k-frozen-ttl-cap128.md)

The local Bonsai plain and one-proposal MTP pair returned identical
788-token code and independently passed all 34 frozen cache checks.
One proposal reduced total time from 39m 15s to 26m 26s. The output
format and both constructor defects persisted. This supports trying
drafting for long outputs. The three packings still need the same
grounding, tool recovery and saved-edit comparison.
[Matched Bonsai comparison](reports/2026-12-17-bonsai-plain-extended-frozen-ttl-lru.md)

The staged Strata CUDA engine also opened the exact Compact32 artifact
in a CPU-only metadata trial, peaking at 3.928 GiB of working set.
The signed engine then stopped on the host RAM guard. The patched
engine borrowed 2.03 GiB of trunk data and reached the resident expert
allocation before it exited. Neither completed the four-token smoke.
A Strata SQL result still needs an admitted generation run.
[Strata loader](reports/2026-12-17-strata-233-inkling-compact32-metadata.md) ·
[Exact-input registration](reports/2026-12-17-strata-233-inkling-exact-prefix-registration.md) ·
[Patched CUDA outcome](reports/2026-12-17-strata-inkling-borrow-expert-allocation-stop.md)

In the December 16 implementation replay, moving the instruction root
first did not repair the merge on Qwen3.5 0.8B Q4. It returned the buggy
file byte for byte. Stock LFM3 Q6 produced a matching partial code prefix
4.31 times sooner at a 1.50 GiB working-set cap than at 1.25 GiB, and both
windows stopped on available RAM. The compact Qwen3 Q8 16K sync probe
then showed a different failure: it tried to read and overwrite the rule
file in its opening turn. These observations distinguish source order,
memory pressure and tool behavior when testing claims about coding agents.
[Matched implementation](reports/2026-12-16-qwen35-attachment-implementation.md)
· [Native tool opening](reports/2026-12-16-qwen3-q8-native-sync-16k-stock.json)

### Engine release follow-up

**17 December.** Strata 0.2.33 fixes a case where a Qwen4 tier's
DFlash2 selection ran MTP. It also makes calibrated expert order
the default for NVIDIA GGUFs. On the publisher's 3060 it improved
decode and changed some top-token choices. The separate exact-kernel
change excludes this 10 GB 3080. We verified the signed Windows
release feed. The benchmark now pairs flat versus calibrated expert
order with drafting off before comparing the two drafters.
[Locally verified release pins](reports/2026-12-17-strata-233-qwen4-release-pins.md)

The installed Qwen4 is a three-shard `ggml-org` build whose first
shard contains zero tensors. The pinned preparation tool opens one
input shard. A new trunk would also exceed the available space.
The installed Compact32 Inkling takes a direct single-file route
and its expert types appear in the CUDA dispatch. Use an owned
metadata check on the signed engine to qualify the layout.
[Local GGUF comparison](reports/2026-12-17-strata-233-installed-gguf-preflight.md)

- **The Windows follow-up to the Mac app comparison.** On the same
  49,510-token history, standalone mapped lookup with prefetch took
  11.84 seconds across three phases, and direct lookup took 129.45.
  A separate test with expert loads reading that same shard showed a
  2.16–2.34× slowdown at depth 48 while the mapped view stayed open.
  Carry both observations into the full-model comparison and record
  file-cache conditions. [Windows lookup measurements](reports/2026-12-14-hotrod-qwen4-mapped-lookup.md)

- **16 December · compare useful work per turn.** Keep the headline model
  ranking tied to six real source reads, two saved edits across a changed
  rule, and the executable checks. For the engine and loop comparisons,
  record request ingestion, first visible text, correct finished output,
  and repeat/edit prefix reuse independently. The compact q8/q8 run kept
  the 32K reservation at 204 MiB from 4,129 to 18,421 occupied tokens.
  Every K/V format missed the exact citations after the short source edit.
  An allocated context window and an accurate fresh citation are separate
  outcomes. [Current decisions and benchmark ranks](docs/tasks/2026-12-11-december-article-review/2026-12-16-decision-and-ranking.md)

- **Tandem's suggested free setting.** The article relays an upstream
  expert-cache comparison on a T4 where a separately budgeted 8 GB cache
  raised decode from about 24 to 42 tok/s while prefill stayed near
  300 tok/s. On the 10 GiB RTX 3080, size a cache from free headroom after
  the runtime, display and KV allocations. Use a cache-disabled control
  and log expert misses, disk reads, prefill and decode. A newer upstream
  guide describes a constrained in-graph microbatch path, so the article's
  prefill result belongs to its reported build and settings. Its text also
  prints 7.8 GB for the Flash-Next IQ3 size in one paragraph while the
  actual Tandem benchmark lists 78 GiB with MTP. Use the pinned file list.
  [Upstream expert-cache guide](https://github.com/ggml-org/llama.cpp/blob/master/docs/moe-cache.md)
  · [Tandem benchmark artifacts](https://github.com/ewhacc/tandem.cpp/blob/main/docs/results.md)

- **Treatment for capped reasoning.** The loop article also reports an
  external stock-medium comparison and differing sampling settings. Make
  stock medium and stock xhigh explicit controls for the flash adapter
  experiment. First compare stock xhigh and two-pass xhigh at identical
  seed and sampling. Then compare stock medium at the same total budget
  and repeat a failed code case with a larger cap. Record finished code
  and hard-task correctness separately from reasoning tokens. Adapter and
  effort should receive separate rows. The rechecked merged revision
  lists `ckpt_final.safetensors` at 280,990,760 bytes and its matching
  configuration at 920 bytes. Keep the separate direct-code variant out
  of the paired thinking comparison. [Pinned adapter files](https://huggingface.co/sliderforthewin/Looped-Qwen3.8-Flash-Next/tree/c707de020992f96d20171addb696cf5a1b5938a2)

- **16 December · verify the Strata 0.2.32 Windows route and disk requirement.**
  Control 0.1.82 and the Qwen4 component 0.1.81 are pinned by signed feed
  157. The CUDA 13 package supports SM86 and the installed driver. The
  new NVIDIA route invokes `strata.exe` from a package whose name contains
  `q4-lite`. No reusable Compact weights or lookup of the pinned sizes
  appeared in the lab model directories. Fresh text-only Compact v2 needs
  38.87 GiB free in the staged comparison. E had 12.73 GiB available.
  [Verified Windows route and storage](reports/2026-12-16-strata-232-windows-route-and-storage.md)

- **16 December · stage Tandem v0.7.2 for Windows.** Verified all 4,858
  release files against the pinned Git tree, then reverified them after
  compressing the lab-owned source directory. The SM86 configure recipe
  matches the earlier control. Building still waits on available commit.
  [Source and storage receipt](reports/2026-12-16-tandem-v072-windows-source-stage.md)

- **16 December · local MSVC check.** A syntax-only test reproduced the
  v0.7.0 missing-header error. The v0.7.1 and v0.7.2 release fragments passed.
  Across the three tags, the expert-cache source and extracted policy
  fragments were byte-identical. Keep the existing CPU fixture and qualify the
  full v0.7.2 Windows server separately before the matched engine experiment.
  [Local compiler results](reports/2026-12-16-tandem-v072-msvc-header.md)

- **16 December · Strata 0.2.32.** The main 0.1.81 NVIDIA engine now handles
  the Qwen4 packs previously routed to the lite binary. The release adds four
  ISTA K-quant variants whose complete app downloads are 37.1–43.6 GB before
  a separate draft head. The maintainer tested some of these on a 12 GB
  RTX 3060 at 128K. Our 10 GiB result remains pending. First qualify the main
  engine with an existing Compact pack and drafting off. Then compare MTP
  and DFlash2 explicitly on the same target. The repository's asset list
  still includes standalone CUDA lite packages, so verify the selected
  executable even when the app advertises the new route.
  [Strata release](https://github.com/Niko1221/Strata/releases/tag/v0.2.32)
- **16 December · Tandem Windows build.** Source tag v0.7.1 fixes a build
  failure involving a Linux-only header in the MSVC path. v0.7.2 adds memory
  reservation for long ROCm prompts and an allocation retry. Qualify v0.7.2
  for the next full Windows build and keep the linked v0.6.0 as the existing
  control. A locally compiled v0.7.0 policy fixture did not exercise the
  failing portions of the full build.
  [Pinned changelog](https://github.com/ewhacc/tandem.cpp/blob/8a4d3518991f087e087a18d7a988af05f3be41bc/CHANGELOG.md#v072-2026-12-15)
- **16 December · repeatability on Tandem.** The maintainer documents that
  timing-dependent CPU/GPU expert placement can change greedy output because
  the two backends round differently. Include three clean repeats of the
  default route and a fixed CPU-share control. Compare code tests, grounded
  paths and output hashes. Score Windows mapped reads separately from the
  direct SSD implementation the maintainer documents for Linux.
  [Tandem runtime limits](https://github.com/ewhacc/tandem.cpp#limits)
- **16 December · lookup versus chat reuse.** The local Qwen3.5 message-boundary
  trial held weights and KV allocation fixed. It reused 1,951 tokens after a
  source edit and still scored 0/6 on citation paths. For the Strata and
  Qwen4 follow-ups, record chat reuse and citation correctness as separate
  outcomes, including for the changed-rule turn.
  [Local message-boundary result](reports/2026-12-16-qwen35-q4-4129-context-split-q8.md)
- **16 December · Qwen4 drafting artifacts.** Unsloth publishes DFlash2
  drafters in Q4_K_M (240,357,440 bytes) and Q8_0 (431,124,544 bytes). These
  are small files alongside the main weights and lookup table. Measure
  accepted and attempted draft tokens, prompt overhead and exact source
  results against the draft-off control with one occupied context. Add a
  separate draft-precision comparison once that route is verified locally.
  [Pinned publisher files](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/3260a77d6f04ad2a5b227b1915b6a1d148140fad/MTP)

- **Tandem article.** The newer v0.6.1 reduces the number of expert-cache slots it keeps per group when the automatic prefill reservation falls short. An explicit keep setting fixes that floor. The code patch applied to a disposable copy of the exact local v0.6.0 source and reproduced the publisher file byte for byte. The compiled baseline is still v0.6.0. Compare upstream cache off/on and v0.6.0 first, then test the lending fix with matching 4K and near-16K occupied prompts. [Pinned source change](https://github.com/ewhacc/tandem.cpp/commit/6bf15136c20b06490b2b4073669fcb0521132b56)
- **Strata article.** Strata 0.2.30 adds Compact and Balanced v3 and prefers a RAM-expert route when a supported NVIDIA card cannot hold the pack. The publisher's RTX 5070 comparison reports **2.0–2.2×** prompt throughput with the new pack and route, while very short-context decode fell to **0.82×**. Pin the pack, table, engine and active draft head. Compare routes on the same pack where possible. Compact v3 plus its Q4 lookup requires **24.94 GiB** just for those two artifacts. [Release](https://github.com/Niko1221/Strata/releases/tag/v0.2.30) · [Pinned publisher files](https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata/tree/7075570aadec5c33168c9295521d032bc2b83c48)
- **Qwen4 quantization.** The public ggml-org GGUF catalog remains at the existing revision, with Q2_K, Q4_K, Q4_K_M and Q8_0. The Unsloth Q6_K_XL publisher pair remains a higher-precision candidate. The Strata Q8 lookup and the Unsloth second shard have different exact fingerprints. Only reuse a table after verifying compatibility and the intended file identity. [Artifact and storage preflight](reports/2026-12-13-article-engine-release-preflight.json)

### Windows Strata deployment check

The signed 0.2.30 feed declares the 0.1.79 component's main-route
capability. The pinned launcher source selects `strata.exe` or
`strata-q4-lite.exe` from that component. The CUDA 13
variant lists SM86 and a 580.65 minimum NVIDIA driver. The workstation
reported SM86 and driver 621.47. The package prefix and three model
section-zero manifests were read with bounded ranges. All three model
manifests identify Qwen4, and their recorded section digests matched.

The launcher's main-route estimate reads **total installed RAM**. It can
choose the main route on a 64 GiB machine while running apps leave too
little available RAM for this lab. For Compact v3 at 8K, with pictures and
drafting off, the publisher formula gives **19.62 GiB** with all 10 GiB
of VRAM usable and **23.34 GiB** with the sampled free VRAM. These are plan
estimates with the publisher's system reserve. The separate Q4 lookup
table is **10.73 GiB** on disk. The 8K same-pack comparison needs about
**43.0 GiB** free under the conservative staging calculation, before extra
scratch. Measure the peak during an admitted native run.
[Signed feed, real headers and exact input sizes](reports/2026-12-13-strata-230-signed-windows-route-and-memory.json)
· [Strata release](https://github.com/Niko1221/Strata/releases/tag/v0.2.30)

**Can the existing Qwen4 replace the official Strata pack?** The pinned
intake reads the whole three-file family. The stock splitter reads only the
first shard and produced an empty tensor directory with exit code zero.
The proposed split needs a **19.90 GiB** trunk and a separate dense pack.
The source permits reading the **10.73 GiB** lookup table from the second
shard. Windows direct I/O on that file still needs a live check. Required
Q8_0-to-BF16 packing changed **3,953 of 4,096** sampled values. The official
Compact v3 pack remains the first route comparison with matched weights.
[Local splitter and conversion witness](reports/2026-12-13-strata-installed-qwen4-gguf-reuse-preflight.json)

### 13 December follow-up

The input-processing article also motivates reducing avoidable tool payload.
An offline replay matched all six archived GLM, Kimi and Qwen3-Coder
count-request lengths. Removing tool-added ordinals saved 623–1,206 tokens
without removing records, source markers or blank separators. Removing
blank separators as well saved 742–1,444. The next matched inference
comparison will test whether the model's logical count also improves.
[Measured input costs](reports/2026-12-13-ledger-transport-token-budgets.md)

The rows above summarize all ten attachments and the pasted Strata article.
The [current plan and rank by task](docs/tasks/2026-12-11-december-article-review/2026-12-11-december-article-review-v0.13.1.md)
carry the test decisions forward.

- **Qwen4 hosting and coding.** The Mac hosting article's small lookup table
  and the ROCm demo's 64K setting motivate two different controls. On this
  PC, measure lookup-table page reads at a fixed quant first. Separately
  verify one exact saved browser edit. The Qwen3.6 comparison's low-effort
  result motivates matching total output budgets before comparing effort or
  draft depth. The 57B headline counts auxiliary components and the 435B
  title refers to the published 35B release. [Publisher architecture and limits](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **Inkling and the loop adapter.** The headline Inkling comparison's mixed
  worker counts and truncation make raw ranks fragile. Locally IQ2_XXS
  delivered all six file bodies before its final-answer deadline. It later
  returned SQL that scored 0/20 under a longer allowance. Give the released
  three-pass graph a higher-precision matched arm before judging the
  checkpoint. The Flash-Next loop should earn its place on complete correct
  responses per hour, including easy tasks and prompt processing. [Inkling review](docs/model-research/2026-12-02/inkling.md)
  · [Flash loop card](https://huggingface.co/sliderforthewin/Looped-Qwen3.8-Flash-Next)
- **Strata and Tandem.** Keep the Ollama article's cold/warm client distinction.
  Score Qwen4 across a restart and a real file edit before crediting snapshot
  reuse. Tandem and its upstream Windows baseline are both linked. Their
  matched RTX 3080 trials remain open. Start with stock expert cache off/on
  and Tandem at the same effective cache capacity and exact route. Report
  cold prefill, decode, resident memory, I/O and result repeatability. Test
  Linux direct SSD I/O separately. [Strata catalog](https://github.com/Niko1221/Strata#models)
  · [Tandem platform limits](https://github.com/ewhacc/tandem.cpp#limits)
  · [Windows build receipt](reports/2026-12-12-tandem-windows-fork-linked-and-passive-ram.json)
- **Small candidates.** The December guide's LFM3 pick now has a matched
  three-package file-tool follow-up. The under-6-GB article's Bonsai and
  custom Inkling still merit separate precision rows. The local Bonsai
  known-path comparison leaves autonomous discovery open. Run root-only,
  failed-read recovery, Unicode paths and a saved edit before deciding
  whether fine-tuning is warranted. [LFM3 registration](reports/2026-12-13-lfm3-matched-package-real-tools-queue.json)
  · [Matched known-path evidence](reports/2026-12-13-bonsai-qwen4-known-path-file-route-comparison.json)

**12 December · deployment implications.** Test Qwen4 logical batch and physical microbatch in separate sweeps on actual cold inputs. Strata lists Compact for 12 GiB and makes a 6 GiB startup claim. The 11.49 GB v2 trunk still needs the 11.52 GB Q4 lookup table. The newer v3 QAT trunk is 15.26 GB and needs loader verification before transfer. Qualify the exact pack at 10 GiB with a fixed context and an exact-route, no-draft baseline. Strata 0.2.29 can replace the Qwen4 draft head on startup, so verify the actual loaded file before measuring a draft configuration. Within the matched stock/Tandem comparison, include a repeated fixed CPU-share probe because Tandem documents timing sensitivity even with greedy sampling. [Revised plan](docs/tasks/2026-12-11-december-article-review/2026-12-11-december-article-review-v0.13.1.md#12-december-status-and-changes-from-the-articles) · [Strata release](https://github.com/Niko1221/Strata/releases/tag/v0.2.29) · [Tandem source](https://github.com/ewhacc/tandem.cpp)

**15 December. Weighted Bonsai follow-up.** The same 5.994 GB PTQ1_0
file hit the physical RAM guard while the shipped CPU loader began
mapping. Disabling initial mmap prefetch in the isolated Prism build
enabled startup. Disabling separate slot snapshots allowed the exact
short reply at 0.41 decode tok/s with the same guard limits. The next
CPU comparison still needs matched drafting and source-grounded code.
[Three-run evidence](reports/2026-12-15-bonsai-prism-weighted-loader-controls.md)

**11 December · compact baseline refinement.** Prism publishes six Bonsai 2.5 GGUFs across three same-weight packings and their MTP counterparts. All six headers have matching trunk shapes and the same template. The MTP files add one declared prediction layer. Test the same plain Q2_0 in both runtimes first, then the three plain packings in one supported Prism build. Use the same MTP-bearing file for draft off and on. Keep the known Hindi, NaN and source-freshness checks. That order can identify runtime and inference problems before proposing fine-tuning. [Exact publisher metadata](reports/2026-12-11-bonsai25-packing-draft-publisher-pins.json) · [Bounded headers](reports/2026-12-11-bonsai25-packing-draft-header-preflight.json) · [Prism format documentation](https://github.com/PrismML-Eng/Bonsai-demo/blob/main/MODEL-FORMATS.md)

**11 December · native route for repeated layers.** The cited 268 MB overlay is for Flash-Next. Qwen4 has a distinct loop and a pinned Windows CPU fork. The exact release adapter's 40-byte info tensor gives zero extrapolation for all pass counts, with three passes over layers 12–27 by default. The fork rejects MTP during looping. Test one, two and three passes with drafting off, explicit zero extrapolation and the same target weights, text and budgets. Test drafting separately at one pass. [Qwen4 loader pins](reports/2026-12-11-qwen4-loop-windows-loader-route.json) · [Exact adapter metadata](reports/2026-12-11-qwen4-windows-loop-gguf-range-preflight.json)

**12 December · what we reproduced.** The distinction between reading the prompt and writing the answer held up. Qwen4 spent **1,070.45 of 1,161.26 s** in cold prefill on a **12,267-token** CPU request. Four checkpoints saved **320.39 s** of middle-edit prefill in a separate matched replay and doubled retained snapshot storage to **252.376 MiB**. The latest Continue retry and both GPT-OSS post-read replay arms sent zero model requests after RAM admission deferred. The previous accepted Continue edit remains the quality evidence. [Cold request](reports/2026-12-10-qwen4-q4-cpu16k-occupied-closed.json) · [Checkpoint comparison](reports/2026-12-10-qwen4-multiturn-6236-cp4-spacing1024-closed.json) · [Latest admission outcomes](reports/2026-12-12-qwen4-editor-and-gpt-post-read-admission-closeout.json)

## 8 December · decisions for the RTX 3080

| Source | What holds up | What to try next |
|---|---|---|
| Caspar on Bonsai 2.5 | Training tailored to agentic work makes the roughly 6 GB ternary pack worth testing. Its 54.2 versus 60.5 coding average is a publisher aggregate. Our pack got all six source reads and full frozen Python behavior credit, then missed a Devanagari literal and accepted a NaN TTL. The reported 8 GB laptop result combines a separate GPU, MTP and q4_0 cache. [Publisher card](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF) · [3080 evidence](docs/tasks/2026-12-05-qwen4-35b-plan/bonsai-2.5.md) | Recheck tool-error recovery, fresh source and the saved edit with one slot. On an admitted profile, pair drafting off/on on the same pinned file. Test q4_0 cache separately at a context both sides can fit. |
| Anubhav's hardware and quant charts | Q4_K_M is a repeatable starting point. The fixed-slot CPU trace found the complete KV arena resident before any request. At each tested size, q8_0 lowered that reservation 46.875%. The client's tool payload and whether it can reuse the old prefix still drive time to first text. [Matched CPU matrix](reports/2026-12-08-qwen3-06b-cpu-kv-residency-matrix.json) | Run actual 4K/6K occupancy first and work up to the guide's 64K target. Verify the exact instruction bytes, output room and changed-source behavior. Adopt QAT, a higher quant, a different app or a sampling workaround when its own paired test supports it. |
| Alibaba's Qwen4 release | The 35B model includes a separate 20B n-gram table and 2B MTP module in the architecture. The installed full Q4 set is 32.90 GB. Qwen4's measured source accuracy is promising. Flash-Next has yet to run the exact saved-edit and reread workflow alongside it on this hardware. [Publisher card](https://huggingface.co/Qwen/Qwen4-35B-A3B) · [Qwen4 local evidence](docs/tasks/2026-12-05-qwen4-35b-plan/qwen4-35b-q4.md) | Use the installed Q4 first. Compare saved code, fresh rules and source-grounded answers on Flash-Next and Bonsai before ranking. Verify drafting changes with the original target weights fixed. [Resume plan](docs/tasks/2026-12-05-qwen4-35b-plan/2026-12-08-owner-switch-plan.md) |

## 6 December · what the supplied articles change

The Olmo q8_0 replay adds a concrete limit to hardware-only recommendations. At a fixed 2K CPU slot the KV reserve fell from 1,024 to 544 MiB and the same prompt tokens were reused. All typed values survived inside the unchanged fences. On the middle edit, exact paths went from 6/6 in f16 to 0/6 in q8_0 after the model prefixed each path. A fitting profile still needs typed values, literal paths, strict output and executable tests. [Matched Olmo cache report](docs/tasks/2026-12-07-olmo3-7b/olmo3-7b-think.md#f16-and-q8_0-with-flash-attention-enabled)

The hardware guide's prefill explanation also applies to hidden editor context. Dory received 467 tokens for the visible greeting and 3,212 for an Agent edit. Rendering the same edit with two tools drops the input by 1,189 tokens. The normal edit was cancelled during prefill, so test a fresh two-tool session before crediting a speedup or an improved patch rate. [Normal Continue evidence](reports/2026-12-07-dory-4b-q5-normal-continue.json)

| Input | Measured finding or correction | Next comparison |
|---|---|---|
| **Bonsai 2.5 article** | The largest reported training gains concern tool use and coding. PrismML reports 54.2 compared with 60.5 for FP16 on its three-benchmark average. The verified 5.994 GB PTQ1_0 ran in a 4K slot on the 3080. The model accessed all six exact files and made one repeat read. A single Devanagari substitution failed the value and grounded citation checks. [PrismML card](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF) · [Local file evidence](reports/2026-12-07-bonsai-2p5-ptq1-gpu30-linked-files.json) | Test a failed-file recovery, changed file, correct save and frozen isolated tests. Compare the qualified 30-layer setting with higher admitted placement. Run matched drafting and cache-placement controls with fixed inputs. [Bonsai trial](docs/tasks/2026-12-05-qwen4-35b-plan/bonsai-2.5.md) |
| **Hardware guide and charts** | The first Agent turn in real Continue prefills **3,422 tokens in 502.444 s**. The next tool turn reuses **3,963 of 4,056 tokens**, with **12.496 s** of prefill. At constant 8K capacity the Qwen4 f16 KV reserve stayed **200 MiB** when actual input rose from ~1K to ~2K. In the Param-1 diagnostic, a **0.50** frequency penalty changed the repeated text and the request still timed out. [Editor and cache results](docs/tasks/2026-12-05-qwen4-35b-plan/qwen4-35b-q4.md) · [Param-1 sampler pair](reports/2026-12-07-param1-2p9b-q6-cpu-2k-ttl-frequency-pair.json) | Measure actual 4K/6K in the 8K slot before going to higher slot capacities. Cache stable instructions where supported and verify freshness on edited rules. Judge a repetition penalty by whether it rescues a valid final or correct tool workflow, with a model-specific control. [Next-phase runbook](docs/tasks/2026-12-05-qwen4-35b-plan/2026-12-06-next-phase.md) |
| **Alibaba release and new quant files** | Qwen's official chronology lists open weights on 4 December. The 35B/3B label leaves the separate n-gram and MTP components outside its main count. The installed Q4 total is 32.90 GB. Strata's 11.49 GB Compact listing needs an additional 11.52 GB or 21.76 GB table. ISTA low-bit weights likewise need a separate table. [Qwen architecture](https://huggingface.co/Qwen/Qwen4-35B-A3B) · [Strata pack](https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata) · [ISTA files](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/tree/main) | Finish the existing Q4 and use the identical linked-rules-plus-edit workflow against Flash-Next. Compare a higher quant on fixed settings where fit permits. Record the actual runtime and table. [Full weight and space table](docs/tasks/2026-12-05-qwen4-35b-plan/2026-12-06-next-phase.md#weight-and-engine-choices) |

### Follow-up for the RTX 3080

| Claim to carry forward | Decision for the lab |
|---|---|
| Bonsai's agent-focused post-training gets more out of the same ~6 GB format. | Treat it as the compact quality challenger. PrismML's mean is 54.2 versus 60.5 for FP16, with 77.2 versus 77.7 on tools. Those are publisher aggregates. On this machine the complete linked workflow took 765.468 s and missed one exact literal. Reproduce recovery from a missing path, Unicode preservation and correct code save at fixed settings. [Publisher evaluation](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF) · [Recorded local run](reports/2026-12-07-bonsai-2p5-ptq1-gpu30-linked-files.json) |
| The charts recommend a 64K context, Q4_K_M and ample GPU residency. | Q4_K_M is our reproducible comparison point. Measure selected capacity, rendered and occupied tokens, and source recency independently. A temperature setting changes sampling. Placement, parallel slots and context buffers determine the reserved footprint. Compare Q5/Q6, calibrated low-bit variants and trained ternary weights on the same original tasks. The Qwen4 short screen already found four GPU expert layers faster than eight, so test useful placement and paging before maximizing occupancy. [Qwen4 placement](reports/2026-12-06-qwen4-35b-q4-expert-placement.json) · [Context guidance](https://docs.ollama.com/context-length) |
| Slow first text and slow decoding have different causes. | Account for model load, prompt prefill, visible versus reasoning tokens, tools and final completion. The CPU q8_0 physical trace shows fully resident cache pages before the first request on one 4K profile while prefix reuse still changes. Change cache precision, placement and allocation independently, then compare identical input, edited input and omitted history. [CPU residency trace](reports/2026-12-07-qwen3-06b-kv-residency-4096-q8-0-trace-extended.json) · [Resume plan](docs/tasks/2026-12-05-qwen4-35b-plan/2026-12-06-next-phase.md#next-execution-order) |

## 5 December · two supplied articles and the Qwen4 release

| Source and claim | What we learned or corrected | Local evidence so far | Planned experiment |
|---|---|---|---|
| Caspar, *Bonsai 2.5 27B: The Best Local Coding Agent for Your 8GB GPU*, 26 November. The roughly 6 GB ternary release recovers much of the parent’s agent score and can reduce wasted tool turns. | PrismML’s 90% is a ratio of benchmark averages. The compact PTQ1_0 and stock-compatible Q2_0 files have different sizes and runtime requirements. Published gains on a 4090/5090 or a Mac do not forecast 3080 speed. The article also flags instruction-following regressions and unmeasured multi-hour workloads. [Publisher card](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF) | The predecessor's full-GPU router hit 1,200 s after a tool turn. Bonsai 2.5 with 30 GPU layers delivered the linked workflow at 765.468 s. It scored 8/9 exact facts and 7/8 grounded citations. The question, runtime profile and checkpoint have distinct evidence, so the results cannot isolate a training effect. [Linked-file outcome](reports/2026-12-07-bonsai-2p5-ptq1-gpu30-linked-files.json) · [Headers](reports/2026-12-06-bonsai-2p5-ptq1-q2-header-plan.json) | Track useful tool calls, repeated mistakes, time to final, code correctness and changed-file fidelity at fixed context. Compare plain decode and verified drafting in separate conditions. [Bonsai trial card](docs/tasks/2026-12-05-qwen4-35b-plan/bonsai-2.5.md) |
| Anubhav, *The Best Local LLM for Every Mac and GPU in 2026, From 8GB to 128GB*, updated 1 December, including four supplied charts. Use hardware fit, file format, adequate context and early-versus-late latency to choose a runtime. | The PC rows bracket this 10 GB card with 8 and 12 GB recommendations. 64K is a trial target. Context must fit real input plus tools/output and retain updated facts. QAT, a higher quant, 100% GPU placement and a penalty of 0.3 each need their own evidence. Mac unified-memory advice does not size a discrete Windows GPU. Effort labels depend on the actual model. [Ollama context documentation](https://docs.ollama.com/context-length) | On Qwen4, mixed q8 reduced the 4K slot's attention plus sparse-index storage from 100.00 to 53.12 MiB and preserved the exact answers across the four cache settings. On dense Sarvam-1 at a configured 8K and 7,642 actual tokens, q8 reduced the cache from 896 to 476 MiB. RAM q8 was about six times slower than CUDA q8 for the cold request. Every arm reused the same prefix and still missed the exact Unicode path. [Qwen4 cache record](docs/tasks/2026-12-05-qwen4-35b-plan/qwen4-35b-q4.md) · [Sarvam-1 cache record](docs/tasks/2026-12-07-sarvam1/sarvam1-iq4xs.md) | Measure loading, prefill, first visible text, decode and whole task within one slot. Check actual context sizes and tool overhead at each rung. A 64K editor claim requires real retrieval and edit replays at that setting. Try a penalty against a reproducible loop with an unchanged control. [Procedure](docs/tasks/2026-12-05-qwen4-35b-plan/plan.md) |
| Alibaba, 3 December Qwen4-35B-A3B release. The 35B/3B-active release is positioned near 125B Flash-Next on publisher evaluations. | Open weights and GGUF shards now have verifiable revisions. The n-gram table adds disk demand and has its own placement. Native 1M, a selected editor window, and accurate retrieval are three different measurements. [Qwen release](https://huggingface.co/Qwen/Qwen4-35B-A3B) | Four routed GPU expert layers gave 13.984 s cold and 5.672 s repeat first visible text on the short screen. The matched file retry with a 512-token reasoning ceiling scored 9/9 facts and 8/8 citations in 832.016 s. Default high on the coding queue used the entire output allowance before any visible answer on both CSV and two-file tasks. Flash still needs the identical file workflow. [Qwen4 measurements](docs/tasks/2026-12-05-qwen4-35b-plan/qwen4-35b-q4.md) | Compare the 512 ceiling on the failed coding cases, high versus xhigh, actual longer inputs and ordinary VS Code. A good file answer and a fast greeting leave executable coding and editor reliability open. [Candidate and decision rule](docs/tasks/2026-12-05-qwen4-35b-plan/plan.md) |

5December Gemma placement lesson, now with selected coding: GPU35/RAMq8
[TTL4/34 in7.844s](reports/2026-12-05-gemma3-4b-qat-gpu35-cpukv-ttl.json),
[JS4/8 in4.594s](reports/2026-12-05-gemma3-4b-qat-gpu35-cpukv-js-merge.json) and
[SQL0/20wrapper errors in3.828s](reports/2026-12-05-gemma3-4b-qat-gpu35-cpukv-sql-report.json)
remain whole-task failures. These coding answers differ from CPU outputs even
at T0/seed73; backend/placement and2versus7GiB cap also differ. Faster serving
does not establish correct code, QAT superiority or an isolated quality cause.
All raw formats fail; GPU SQL alias issues are ungraded source observations,
not the earlier CPU inner-query grade. Separate lifetimes/grades, no full12 or
new article/model identity. Earlier acquisition rows below retain their cutoff.

Follow-up to the SQLite-wrapper caveat: the [separate unchanged inner query](reports/2026-12-05-gemma3-4b-qat-sql-inner-diagnostic.json)
also gives0/20 wrong-result fixtures. Wrapper formatting and actual query logic
both fail, under distinct recorded selections. No repaired answer or additional
model generation was used, and the canonical0/20 remains exactly preserved.

5December cache/placement and interface correction:
[same-input Gemma GPU weights with RAM KV](reports/2026-12-05-gemma3-4b-qat-gpu35-cpukv-hi-and-context.json)
reduces the supplied1K wire70.672→6.422s and greeting4.125→0.828s, with the
same answer/format failure. Both RAM cache arenas stay119.53125MiB; placement,
runtime/backend and process cap differ. Memory placement can improve serving
without repairing model output or proving long-context growth/retention.
[Actual tool render](reports/2026-12-05-gemma3-4b-qat-default-tools-render-only.json)
omits the tool definition and rejects history400; more RAM or a larger context
does not fix that tested template interface. PTQQ6 now has its own verified
artifact/header with a smaller vocabulary than QAT, so a later comparison must
also retain training/converter/tokenizer confounds rather than claiming pure bits.

5December precision lesson: community QATQ4_0 does not guarantee correct code.
[Selected Gemma CPU tests](docs/tasks/2026-12-05-gemma3-4b/2026-12-05-gemma3-4b-qat-v0.13.12.md)
give TTL4/34 and JS3/8. SQL0/20 is dominated by an unrecognized sqlite fence;
preserve that format/extractor effect before separately grading the inner query.
This does not establish QAT versus PTQ superiority or predict Q6 performance;
matched comparisons remain planned. Allocated119.53125MiB global/local KV also
does not establish growing physical memory.

M50 sealed CPU4K checkpoint —5December09:16UTC.

[Own stopped report](reports/2026-12-05-gemma3-4b-qat-cpu4k-hi-and-context.json) binds greeting4.125s and1030input/177output
70.672s. Canonical fenced JSON fails;7/7facts6/6maps are a separate
unchanged-inner-text diagnostic. Positive top CPU9module proof and
separate HTTPnull coexist. Allocated compact/local+global q8cache
119.53125MiB is not physical growth. Earlier default-render failure
remains unscored; actual files/code/Indic/long-context/normalIDE/
vision/tuning remain pending. One conservative Gemma3family counts,
not each QAT/PTQ/quant. Current30observed/52targets/22unobserved/
0expanded-complete; canonical105groups1009configs861seals154metrics/
32dimensions228columns unchanged until a separate M50 append.
Older dated statuses and original planning tables retain their cutoff.

## 5 December: new Gemma QAT source evidence

| Claim / question | Actual evidence | Interpretation / correction | Next |
|---|---|---|---|
| Moving model weights to GPU guarantees better code | [Own QAT GPU subset](docs/tasks/2026-12-05-gemma3-4b/2026-12-05-gemma3-4b-qat-v0.13.12.md):TTL4/34, JS4/8, SQL0/20wrapper, much shorter wire times than CPU; all raw formats fail | Same questions/T0/seed do not guarantee identical code across backends. Outputs/cap differ; no pure quality cause, semantic SQL score or pooled full12 follows | Remaining frozen tasks, Q6 coding, real source use/normal editor and context/Indic/vision; preserve both conditions |
| Filename quant means every tensor uses that precision | [Own acquired Gemma3-4B QAT](reports/2026-12-05-gemma3-4b-qat-acquisition.json):234Q4_0 matrices, fourQ4_1 FFN-down matrices, oneQ6_K embedding and205F32 norms | A quant label can describe mixed tensor storage. Own size/typed tensor inventory matters; no syntax or accuracy guarantee follows | Same frozen file/code tasks and matched PTQ/Q6 contrasts, preserving training/converter differences |
| Local/global attention changes long-context memory needs | Own34-layer header/window1024 and pinned runtime period6 default derive29local/5global; declared131072context | Two cache arenas require architecture-specific accounting. Their forecast119.53125MiB q8 at4K is not a native allocation or a retention score. Full-SWA does not turn local attention global | First actual native buffers/BOS/EOG/usage, then cold/reuse/early-edit tests |

## 5 December: final GPUq4 versus RAMq8 long-context diagnostic

| Article claim / question | Actual local evidence | Interpretation / correction | Next |
|---|---|---|---|
| RAM cache is always the right way to use64GB | [GPUq4/29K](reports/2026-12-05-qwen3-8b-q4-ws4p5-gpuq4kv-context29k-replay.json):1296MiB CUDA cache,46.406s cold/3.343s repeat/28.797s edit versus CPUq8 2448MiB and469.890/56.469/334.218s | Both pass strict7facts/6maps, middle update and omission. RAM expands storage options but the GPU condition is much faster here. Cache precision AND placement change; no isolated causal result | Record Gemma's own global/local cache geometry and compare useful admitted settings |
| Lower KV precision necessarily forgets the middle | GPUq4 supplies the correct changed middle fact and all exact maps at actual29666input tokens | No loss observed on this finite deterministic fixture; no guarantee for long code, arbitrary instructions or all cache precisions. Weight quantization is a separate setting | Preserve actual-file/coding checks and broaden across models rather than treating a context fixture as code accuracy |
| Free RAM/VRAM or slot counters directly measure KV pages | GPU whole-process private peak6.4605GiB/WS4.5GiB; minimum system RAM6.4348GiB/commit12.6739GiB/device freeVRAM937MiB; fixed1296MiB arena and logical24→29810→29810→29811→58 | Other applications and buffers affect totals; reserved arena, logical token list, cached-prefix reuse and unique resident pages differ. No isolated physical KV-growth measurement | Keep these counters separate in every report; no claim of durable history after stop |

## 5 December: actual29K RAM-cache experiment

| Article claim / question | Actual local evidence | Interpretation / correction | Next |
|---|---|---|---|
| KV allocation must grow for every message | [29K replay](reports/2026-12-05-qwen3-8b-q4-ws4p5-cpukv-context29k-replay.json): fixed2448MiB CPUq8 arena; logical slot24→29810→29810→29811→58; actual29666input | Used logical context grows/shrinks inside a fixed arena. Slot prompt list can include output; private7.617→7.649GiB is whole process, not isolated KV. No unique physical-page growth claim | Keep allocation, actual input, reuse, logical slot and process/system counters separate |
| RAM cache necessarily loses middle-file facts | Same run: cold/repeat/middle-edit each strict7/7facts6/6maps; omissionUNKNOWN; cached3/29665/14737/0 | Finite supplied29K retention and source mapping pass, including middle update. No actual file discovery or general coding/instruction reliability follows | Final conditional GPUq4-cache contrast, then model rotation |
| Cached history makes every answer instant | Cold469.890s vs repeat56.469s; prefill415.928s vs.548s, decode~2.6tok/s on both | Prefix reuse removes most repeat prefill, while RAM-attention decoding still costs~54–56s for145tokens. Large context capacity does not imply fast full replies | A1296MiB GPUq4 cache may fit; support/fit/quality must be measured and cannot be promised |


## 5 December: additional precision and input-delivery evidence

These are local measurements, not additional external articles.

| Claim / question | Sealed evidence | Finding | Remaining |
|---|---|---|---|
| Higher weight precision guarantees correct coding | [Own Q6GPU28/OFF TTL](reports/2026-12-05-qwen3-8b-q6-gpu28-hi-and-ttl.json):4/34checks in36.687s; values discarded and expiry returned. Separate [Q6ON](reports/2026-12-05-qwen3-8b-q6-gpu28-native-on-ttl.json):34/34in782.953s with fenced-source format failure | More bits alone did not repair the OFF contract; native thinking changes this task outcome. Placement, sampler, context, budget and unverified converter parity prevent a causal quant ranking | No full12precision result or general correctness guarantee; Q4ON passes the same34checks in66.796s |
| A large context setting proves equally long retained history | [Actual4118token replay](reports/2026-12-05-qwen3-8b-q4-gpu-context4k-replay.json): three strict7/7facts6/6maps, cache3/4117/1963; UNKNOWN without history. New [actual8201token run](reports/2026-12-05-qwen3-8b-q4-ws4p5-gpukv-context8k-replay.json) also passes, repeat8200cached | Useful supplied retention and prefix reuse.12K slot/918MiB allocated cache is not12Kretention or physical KV growth | Larger actual input under independently bounded profiles; no128K inference from these results |
| Moving KV to RAM preserves accuracy and frees GPU capacity | Matched [GPU4K](reports/2026-12-05-qwen3-8b-q4-ws4p5-gpukv-context4k-replay.json) and [RAM4K](reports/2026-12-05-qwen3-8b-q4-ws4p5-cpukv-context4k-replay.json): same strict7/7facts6/6maps/UNKNOWN; cold6.063vs22.765s, repeat1.860vs9.938s | Native918MiB moves from CUDA to CPU; weights stayCUDA4455.34MiB/CPU333.84MiB. Quality holds on this finite fixture while latency increases. Cache location can also affect attention compute; no all-attention-GPU claim | Measure actual larger inputs, split capacity/live tokens/WS/private/system counters; no fixed percent slowdown or unique physical KV claim |
| A correct editor draft proves code reached the model intact | [Normal Continue D](reports/2026-12-05-qwen3-8b-q4-normal-editor-d-code-and-freshness.json): Python input378to299bytes, indentation lost despite exact draft; unchanged returned code1/6groups | Compare actual serialized requests/tool returns with frozen files. Preserve this altered-input diagnostic and null clean-source accuracy | New verified delivery method; no retroactive input/output repair |

## 5 December: Qwen3-8B measured corrections

04:06UTC local evidence update; these are measured controls, not new external articles.

| Claim / question | Sealed evidence | Interpretation / limitation | Next |
|---|---|---|---|
| Prefix reuse means durable or unlimited memory | [GPU1K replay](reports/2026-12-05-qwen3-8b-q4-gpu-context1k-replay.json): three strict7/7facts6/6maps; omissionUNKNOWN; cache3/1021/14/0, cold/repeat2.641/1.688s | Cache14 agrees with deliberately changed early native token14. Useful process-local reuse, not actual-file access, long retention, surviving unload or physical KV growth | Longer actual-input and editor freshness remain required |
| Fast Hindi answers or working extracted code pass the full contract | [GPU Indic8](reports/2026-12-05-qwen3-8b-q4-gpu-indic8.json):8delivered in0.672–1.031s, strict3/6/JSON5/8; separately decoded fenced code9/9isolated and translation6/6Codex criteria | Fences fail negation/precedence/code format; false/zero mishandles note:null/default. Diagnostic code behavior does not repair canonical format. Translation has no independent human/all-eight score | Preserve finite outcomes; reliable source/code/editor workflow remains incomplete |

Current canonical863configs/728seals,29observed/52targets/0expanded-complete
remain unchanged; the original editor read loop and Q6 quality gaps remain.

Further03:48UTC: [normal Continue I02](reports/2026-12-05-qwen3-8b-q4-normal-editor-i02-loop.json)
performs nine successful reads but only four unique required paths, repeatedly
cycling runtime/host/local policy and skipping the hidden instruction routers.
Ten model requests finish; the next is interrupted at the original finite
window,475.345s after workflow start. There is no final answer or numeric
accuracy score. The last complete input is2423tokens in a16K server, with2289
cached tokens: this is observed routing failure despite prefix reuse, not
evidence that context capacity is full. The displayed connection error follows
the owned timed cancellation. No new monitored event; clean empty/exited Job.

Later03:28UTC checkpoint; earlier rows below preserve their original cutoff.

| Claim / question | New sealed evidence | What matters / limitation | Next |
|---|---|---|---|
| A fast complete answer proves correct coding | [GPU partial12](reports/2026-12-05-qwen3-8b-q4-gpu37-fixed12-partial.json) and [fresh tail8](reports/2026-12-05-qwen3-8b-q4-gpu37-tail8.json):10numeric whole-task failures; CSV length; pool unscored | Pool exits0 without grading JSON; source never resolves its empty promise. TS3/26 includes TS2322/TS2339. Preserve nulls and no merged full12 score | Reviewed finite code/precision controls; no automatic promotion |
| Shorter thinking keeps the same accuracy | [Uncapped ON TTL](reports/2026-12-05-qwen3-8b-q4-gpu37-12k-native-on-ttl.json)34/34 in66.796s versus [matched2048-block cap](reports/2026-12-05-qwen3-8b-q4-thinking-budget2048-ttl.json)5/34 in24.906s | Actual payloads differ only by budget; native forced-end observed. One seeded pair, not a universal trained effort scale. Both fail raw-source format | Retain both outcomes; real instruction-heavy checks still needed |
| Unicode escaping explains every instruction error | [Readable inner tool JSON](reports/2026-12-05-qwen3-8b-q4-readable-tool-file.json):same six decoded files, facts7/9 and grounded5/8; Hindi/cache become exact | Original5/9/3of8 stays immutable. Zero/false precedence, service/absence citation and sorted inventory still fail | More source-grounded reasoning and actual editor file checks |
| Higher precision is automatically a useful upgrade | [Own Q6 CPU16K hi](reports/2026-12-05-qwen3-8b-q6-cpu16k-hi.json):57.5s, WS5.5,1224MiB CPUq8 | File plus KV exceeds imposed WS forecast; SSD traffic/full residency unproved. No Q6 coding score or new trained identity | Separate larger-WS/precision conditions; no quality promise |
| Editor greeting passes the whole integration | [Normal Continue I01](reports/2026-12-05-qwen3-8b-q4-normal-editor-i01.json):visible READY,525in/2out,42.062s main wire; separate4.5s title | Automatic rule makes it non-bare-hi. Original window expires; I02 unsubmitted/null, code/edit/freshness untested | Fresh normal UI2 with source prerequisites and unchanged owner drafts |

Native12K CUDAq8 allocation918MiB with160-token TTL input is capacity evidence,
not12K retention or physical growth. Exact report hashes live in the
[M32 model record](docs/tasks/2026-12-05-qwen3-8b/2026-12-05-qwen3-8b-q4-v0.13.9.md).
These are local evidence updates, not new externally supplied articles.

| Claim to test | Actual local evidence | Interpretation / limitation | Next |
|---|---|---|---|
| Q4 coding is inherently unusable, or more bits guarantee correctness | [CPU file/coding](reports/2026-12-05-qwen3-8b-q4-cpu16k-file-and-selected-coding.json): TTL34/34 frozen behavior, merge3/8, SQL0/20 | Q4 can pass a finite behavior contract while other tasks fail; TTL also violates raw-source-only format. No full12 or universal precision conclusion | Matched higher-quant cases, full12 and held-out tests |
| Reading every instruction guarantees using it correctly | Same report: six real reads, AGENTS first, facts5/9 and grounded fact/path pairs3/8 | Retrieval completion and source-grounded decisions are separate. Zero/false overrides, Hindi/cache literals and absence citations matter | Native ON, readable inner tool JSON and actual editor freshness |
| Maximum thinking always resolves instruction errors | [Native ON replay](reports/2026-12-05-qwen3-8b-q4-native-on-final-history.json): facts7/9, paths8/8, grounded6/8 in649.484s; Hindi/cache still wrong | Native boolean ON has no high/ultra effort ladder. Sampling, allowance and supplied cold history also changed; no new discovery credit or mode-only causal claim | Meaningful GPU reasoning and representation controls |
| Cache in RAM must allocate more bytes with every message | Native CPUq8 allocates306MiB at4K and1224MiB at16K; logical file-history prefix reuse is observed | Fixed allocation capacity, tokens stored, resident pages and private commitment are different. Physical KV growth remains unmeasured | Longer actual-input replay/edit/omission and separately budgeted placement |
| The3080 is unused or fast answers prove good code | [GPU37](reports/2026-12-05-qwen3-8b-q4-gpu37-hi-and-jsmerge.json):37/37CUDA,4455.34MiB weights,306MiB cache;hi0.469s,merge3.703s/~98tok/s but4/8checks | Real GPU use substantially improves this serving configuration's timing; code still fails. Whole-system freeVRAM minimum1256MiB includes desktop/apps, not a model-only counter | Fixed12 GPU collection, accuracy/precision/cache/editor checks |

Earlier tables retain their original dated cutoffs. These new observations are
reported separately and do not revise old frozen scores or import themselves
into the canonical configuration ledger.


### 5 December: Phi precision, real GPU coding and client history

| Claim / question | Sealed local evidence | What changed in our analysis | Limits / disposition |
|---|---|---|---|
| Higher quant reliably fixes coding | [Identical print checker](reports/2026-12-05-phi4-mini-instruct-matched-print-ttl-diagnostics.json): Q4/Q6/Q8=33/34,4/34,8/34. [Q4 selected code](reports/2026-12-05-phi4-mini-instruct-q4-selected-coding.json) JS7/8,SQL0/20,TS9/26strict compile pass; [Q8](reports/2026-12-05-phi4-mini-instruct-q8-selected-coding.json)1/8,0/20,20/26strict compile fail | Remove the evaluator's print/stdout confound without repairing original source. Different task outcomes defeat a simple precision-ranking claim | Original Q4/Q6 frozen0/1 screens and Q8frozen8/34 remain separate; all whole tasks fail. Q4 expiry uses correct `>=`; trace12root cause is not isolated. No pooled score or conversion-input parity. |
| Using VRAM should improve usable coding | [Actual Q4 CUDA33/GPUq8 merge](reports/2026-12-05-phi4-mini-instruct-gpu-cpu-js-merge.json):2.187s wire/.328s first content,168.724native tok/s,7/8checks | GPU execution is real and fast on this small example, while primitive-array handling still fails | CPU/GPU runtime, placement/cache and generated source differ. Not a pure KV or general causal speed/accuracy comparison; no long-session stability claim. |
| A model remembered the prior session, so KV survived | [Normal editor F](reports/2026-12-05-phi4-mini-instruct-normal-editor-and-freshness.json): correct current revision2/retries0, earlier1/3 and marker absent from newest prompt;1843in81out,0cached,181.734s wire after native restart | Client saved and resent older messages. Useful chat continuity does not require KV surviving model unload | No actual tool reads or physical KV growth measured. I02invents access; E's verbatim code raises NameError before6groups and its partial episode stays unscored. F did not request JSON-only format. |

All8Phi Indic questions have diagnostic coverage across recorded conditions,
not a canonical matched full8 or independent human validation. All9report areas
are reviewed; expanded testing and a complete source-grounded editor workflow
remain incomplete. Wider Cartesian tuning is deferred because measured semantic
and file-use prerequisites fail;131K is not inferred while native SWA/RoPE and
12Ksuccess remain unvalidated. [Q6/Q8 exact retirement](reports/2026-12-05-phi4-mini-q6-q8-storage-retirement.json)
released7.24GB after report review; keep inactive Q4. Next is official Qwen3-8B,
now full-hash verified but not yet response-qualified: a new thinking/tool-template hypothesis,
not a universal quant upgrade or a proven winner. Earlier tables below retain
their dated research state.

| New precision / placement finding | Actual local evidence | Interpretation | Limits / next |
|---|---|---|---|
|Higher weight precision automatically fixes coding/contracts|[Matched Q4/Q8 replay](reports/2026-12-05-phi4-mini-instruct-q4-q8-cpu4k-context-replay.json) has identical four finals and the same three fenced-format failures. Q8 TTL passes8/34 frozen checks, still whole-task fail|Precision and task intelligence are separate; higher quant is not a guarantee of correct syntax, contracts or repository reasoning|One synthetic replay and finite coding checks, no broad causal accuracy claim. Keep restricted-loader failures separate from behavior scores |
|All available VRAM should be filled|[Own Q4 CUDA33](reports/2026-12-05-phi4-mini-instruct-q4-cuda33-cpuq8-hi.json) proves2368.57MiBGPUweight buffer,33/33layers and0.703shi; desktop-inclusive freeVRAM minimum3434MiB|This small model can fully offload without consuming the entire card. Extra capacity is useful for KV/compute/desktop, not an intelligence control|One ten-token greeting, no coding/long-context/IDE result. Current separate CPU-versus-GPU KV trial changes only cache placement |
|Model file size equals private RAM usage|Same CPU replay: Q4/Q8 sampled WS2.665/4.146GiB, private0.377/0.378GiB, both static272MiBq8KV|Mapped weights can be resident without becoming equivalent private commitment. Cache allocation/token reuse/physical occupancy are different measures|System minimum available RAM also depends on other apps; unique physical model/KV bytes remain unmeasured |

| New local tuning evidence | Measured result | What it means | Limits / next |
|---|---|---|---|
| Physical prompt microbatch, beyond a larger logical batch flag | [Matched Phi16K replay](reports/2026-12-04-phi4-mini-instruct-q6-matched-prefill-batches.json): actual16/16→64/64→128/128;1K58.813→50.359→47.766s,4K275.781→225.953→208.359s; source bodies and outputs unchanged | Larger microbatches improve observed CPU prefill here without fixing output-format or citation defects | One ordered pair per arm; no randomized causal/general claim. Same1088MiB CPUq8 capacity/2GiBJob. KV occupancy and code/IDE quality remain separate |

| 4December later local follow-up | Local evidence | Interpretation | Next experiment |
|---|---|---|---|
| RAM KV should grow with context | [Phi static16K diagnostic](reports/2026-12-04-phi4-mini-instruct-q6-static16k-partial-long-input.json): fixed1088MiB allocation; actual1012/4085/8182input; processWS about4.08GiB/private1.18GiB during cases | These measurements do not establish physical occupied KV growth. Reserved capacity, token use, residency and Windows private commitment differ | Preserve physical-growth null; measure cache counters and repeated/changed/omitted inputs separately |
| More allocated context guarantees instruction retention | Same report: inner facts7/7each, literal source paths5/6,6/6,0/6; all strict JSON responses fail; nominal12Kdeadline | Supplied facts can survive while exact citations and format fail. This is not actual repository access or a full context score | Exact saved1K/4K prefill-batch comparisons, then useful longer-input/cache and live editor checks |
| CPU long-context speed | First content34.421/226.312/692.843s; whole wire60.656/263.625/739s; later12K shares1600s action budget | Increasing input and sequential cache state confound causal comparisons. Concurrent source reads have unknown case alignment; no universal CPU/GPU speed claim | New matched b16/u16 versus64/64and128/128 replay cohort with actual native readback; keep memory caps and accuracy grading |

| 4December local follow-up | What was measured | What it supports | What remains unproved |
|---|---|---|---|
| KV quantization in RAM | [Same4K Phi conditions](reports/2026-12-04-phi4-mini-instruct-q6-cpu4k-six-greeting-controls.json): f16/q8/q4 allocation512/272/144MiB, private peaks0.612/0.377/0.251GiB | Native allocated cache capacity already exists for tiny hi; lower cache precision reduces this allocation pressure | Physical occupied KV growth, long-context accuracy and an automatic extension of history. Fixed16K/increasing actual input is next |
| High weight precision guarantees correct code | [Nine additional Q6 cases](reports/2026-12-04-phi4-mini-instruct-q6-remaining-nine-coding.json) all fail whole tasks; strict TypeScript compile fails | Precision alone is insufficient; architecture/training, semantics/types, tools and actual inputs matter | A universal quant threshold or a pure causal Q4/Q6 comparison |
| Hindi instruction/code reliability | [Remaining06/08](reports/2026-12-04-phi4-mini-instruct-q6-indic-remaining.json): strict format fails both; unchanged inner code8/9 failsNone; inner translation6/6review | A useful translation can coexist with response-format and coding-contract defects | Independent human validation or a general Hindi ranking; diagnostics do not repair canonical failures |
| Q4_K_M is one four-bit tensor format | [Own Q4 header](reports/2026-12-04-phi4-mini-instruct-q4-artifact-and-header.json):80Q4_K/32Q5_K/17Q6_K/67F32 | Read actual artifacts and tensor layout before placement/precision assumptions | No native Q4 fit or quality result yet;67matching F32 payloads do not prove full conversion equivalence |

**4December continuation learning:** [Phi's remaining nine coding checks](reports/2026-12-04-phi4-mini-instruct-q6-remaining-nine-coding.json)
all fail whole tasks despite Q6 weights and approximately6tok/s CPU delivery.
TypeScript strict compilation fails and multi-file code cannot load; SQL has
aggregation/dialect defects. High weight precision alone does not guarantee
syntax, types, correct algorithms or real instruction-file reads. These are
local observations for one artifact/request cohort, not a universal quant rule.
KV precision, longer inputs and actual editor tools still need separate tests;
do not attribute pre/postreboot timing differences to model settings.

**Current 2 December checkpoint:** use the [new article review](research/reviews/2026-12-02-articles.md)
and [model comparison](docs/model-comparison.md) for current dispositions.
The older dated notes below preserve what was known then. Flint's collected
TS/SQL/history and coding answers have now been graded; a missing final router
answer still prevents a complete replacement ranking. The model-finder's
[source/arithmetic audit](research/reviews/2026-12-02-fit-calculator-calibration.md)
is complete. Dhir Q4/Q8 are measured small-model controls, not evidence for
the large-model throughput claims in the articles.

### 4 December: precision, tool templates and actual delivery

| Learning source | Claim or question | Local evidence | Correction/limit | Next useful check |
|---|---|---|---|---|
| Phi measured RAM-KV reuse | Does cache in RAM keep long instructions correct and make repeats faster? | [Replay](reports/2026-12-04-phi4-mini-instruct-q6-cpu4k-context-replay.json): input1012/1012/1012/48, cached1/1011/412/0; first text38.594/.219/24.656/1.640s. CPUq8 allocated272MiB | Prefix reuse is real; all3source-bearing finals fail strict format and edited citations are wrong. Capacity, occupied tokens and physical growth differ. UNKNOWN tests missing-current-context honesty | Longer input and editor source delivery remain untried; no permanent memory claim |
| Phi Q6 coding and actual editor | Can higher precision and spare VRAM solve repository coding? | [DAG](reports/2026-12-04-phi4-mini-instruct-q6-cpu4k-dag.json)1/64, JS4/8, TTLdiagnostic4/34 wholefail. [Normalfrontend](reports/2026-12-04-phi4-mini-instruct-q6-normal-editor-capacity.json) qualifies63.656s/model selected/6readtools; commit4.457523<4.5 refuses native | Algorithms and source-use defects persist at Q6. Configured editor is not model UI success. Available commit differs from10.526GiB freeRAM and6230MiB freeVRAM | All9report dispositions reviewed; not selected. Unrun tuning stays explicit; next M32dense8B control compares identity and thinking, not an assumed quant upgrade |
| Phi4-mini Q6 dense/RAM-KV control | Does higher precision plus CPU q8 cache fix literal instructions and coding? | [Own protocol](reports/2026-12-04-phi4-mini-instruct-q6-cpu4k-hard2g-protocol.json): hi2.094s, supplied1012tokens76.625s, CPU272MiB q8 KV. [Strict review](reports/2026-12-04-phi4-mini-instruct-q6-context1k-review.json): forbidden fences; strict semantics null, diagnostic inner facts7/7 and paths6/6 | Q6 does not guarantee output contracts. TTL frozen grader hits print exclusion before behavior; separate unchanged-source print-capable diagnostic reaches34checks/4pass with actual expiry/eviction failures. Do not merge the two results or call the screen a syntax error | Independently qualified16K baseline completes with1088MiBCPUq8KV, but file0reads/falseAGENTSclaim. Rendered tool block absent; inspect publisher/native template mismatch before attributing no calls solely to model capability. Normal editor/GPU remain untried |
| Phi actual16K admission and memory | Is freeRAM or spareVRAM sufficient, and does cache allocation equal chat memory? | [First attempt](reports/2026-12-04-phi4-mini-instruct-q6-cpu16k-file-capacity.json) refuses before loading at commit4.039<4.5GiB withRAM9.100GiB. Later unchanged condition starts after natural recovery; stopped41samples showWS4.081/private1.177GiB peaks and literal1088MiBCPUq8 allocation | Natural desktop variation is not a cleanup/tuning intervention. No physical KV growth/unique residency is established by allocation or RSS.4096-to16K may change native RoPE factor choice, so this is not a pure cache-only causal contrast | Keep original refusal, fresh authority and completed file condition separate. Preserve stop floors, bound actual input and prove reuse/edit/omission rather than inferring permanent chat memory |
| LFM2.5-1.2B Q6 architecture control | Does high precision plus compact RAM KV ensure instruction-heavy coding works? | [Baseline actions](reports/2026-12-04-lfm25-12b-q6-hard1g-baseline-actions.json): file0reads/false claim,1/9facts/0grounded pairs, TTL4/34 and JSmerge0/8. [Remaining ten](reports/2026-12-04-lfm25-12b-q6-remaining-ten-coding.json) all fail whole tasks; multi-file is0/1load check of15expected | Q6 does not guarantee correct syntax, source use or logic. Twelve question diagnostics are not a matched full12 score. CPU16K attention192MiB/recurrent0.16MiB are capacities; physical growth unknown | Normal editor qualification fails before a prompt; no model-quality credit. All nine report dispositions recorded; no promotion. Phi4-mini acquisition started |
| LFM cacheTTTF replay | Does requesting prefix caching preserve context or speed a repeat? | [Replay](reports/2026-12-04-lfm25-12b-q6-context1k-replay.json): cold/repeat/edit/omit all complete;7/7inline facts/4of6citation mappings, changed region correct, omissionUNKNOWN; native cached tokens0for all four | Flags are not measured reuse. New coldfalse-to-TTTF condition and desktop variation prevent a causal timing ratio. Inline text is not actual file access; UNKNOWN is not proof of physical erasure, and configured16K is not tested16Kinput | Keep allocated192MiB versus occupied/resident KV distinct. Preserve longer-context, q8KV and checkpoint tuning as untried rather than inferred successes |
| LFM exploratory Hindi/strict instruction contracts | Does fast completion mean reliable literal Hindi and false/zero precedence? | [Six-case report](reports/2026-12-04-lfm25-12b-q6-indic-six.json): six complete, strict0/6; one valid JSON/schema answer fails policy precedence | Five format failures keep schema=null/semantic ungraded; literal inner observations do not repair strict grades. Hindi is outside advertised languages;512output is not native effort. Codefix06/translation08 not tried | Keep strict format, exact identifiers, semantic facts and executable behavior separate; no multilingual total or unsupported-language claim |
| LFM publisher template versus embedded template | Will a tool-history compatibility correction make the model read instruction files? | [Two-arm report](reports/2026-12-04-lfm25-12b-q6-publisher-template-file.json): corrected native mapping/string history and single-BOS proofs pass, but unchanged unforced file question still returns0calls/reads in15.625s | V1 stopped before generation on an overstrict raw5487B/served5486B comparison. Pinned native lexer removes one finalLF; separate hashes preserve identity. Compatibility does not prove generated tool use or cure the first-turn decision. No effort selector is established | Test source delivery and truth separately from template rendering. Preserve V1 null quality and V2 observed failure; do not repair old answers or claim a precision effect |
| Actual original0.6B normal frontend capacity | Does a tiny model or spare VRAM guarantee an editor can start its backend? | [Frontend report](reports/2026-12-04-qwen3-06b-q8-cpu-subset16k-frontend-capacity.json): official VS Code opens/inspects/closes normally; settled availablecommit1.584GiB is below native3.5GiB floor despite RAM9.516GiB/freeGPU6363MiB | Frontend memory and Windows commit are independent costs.13-process private/WS sums do not measure unique physical memory. Native/model selection, prompts, edits and freshness remain unrun; refusal is not a quality score | Recheck paired capacity on each actual model's own bounded profile with owner apps open. Do not lower an unbounded gate or treat a working API as editor proof |

### 3 December: measured speed, memory and accuracy

4December follow-up: the earlier Q8 acquisition-only and checkpoint-pending
notes below describe their dated state. The following stopped measurements
supersede those statuses without changing the original article claims.

| Learning source | Claim or question | Local evidence | Correction/limit | Next useful check |
|---|---|---|---|---|
| CPU-only dense control and RAM-KV claims | Can a CPU-only backend clarify available memory and context costs? | [OriginalQwen3-0.6B Q8 twohi](reports/2026-12-04-qwen3-06b-q8-cpu-subset-hi.json):0.594/0.438s,CPUq8KV119MiB,mapped604.15MiB,22sampleprivate0.225887GiB/WS0.778091GiB,threeownedCPUmoduleproofs | File-backed weights are not inherently equal privatecommit. This is not a matched causal CUDA comparison or code/IDE result. Dense16KKV forecasts952MiB,more than hybrid0.8B's102MiB; weight size alone misleads. Repeat is13total input,12cached+1new | Independently budget16K using actualprivatepeak plus extraKV/margins; preserve2Kgate. Granite's new hardJob caps must bound actual allocations and use its own protocol,not transferQwenfit |
| Qwen3.5-0.8B high-precision CPU reference | Does an easily fitting Q8 model with RAM KV reliably use instruction files? | [Own1K qualifier](reports/2026-12-04-qwen35-0p8b-q8-cpu0-context1k.json):7/7typedfacts,2/6exactpaths,changed/UNKNOWN correct; CPUWS1.240/private0.842GiB peaks. Actualfile0reads/false6claims. [Full12](reports/2026-12-04-qwen35-0p8b-q8-cpu0-full12.json):8gradedwholefailures,3length/null,1isolatedheap/null | Q8 and small memory footprint are not coding/intelligence guarantees. CPUKV102MiB/RS19.27MiB are capacities; actualcache0. Global availablecommit can refuse a later editor start despite11.47GiBfreeRAM. No composite,physicalKVgrowth or editor pass | Keep original GPU/editor refusals and all pending arms. Compare architecture/training and actualsource use; independently qualify the existing CPU-only runtime lane without lowering old gates or closing apps |
| [Next-model architecture review](research/reviews/2026-12-04-next-candidates.md) | Does Granite's hybrid cache necessarily save RAM versus current2B? | Source16K f16 attention+state forecast183.37MiB versus2Bq8 capacity121.27MiB; conditional Graniteq8 forecast123.37MiB | Earlier savings were versus4B geometry. These are capacities, not measured residency or quality. Granite's Q4 weights are also larger; no native result | After M27, independently qualify Granite for different instruction/tool behavior, then Phi-mini/Gemma3-4B. Derive GPU placement from actual tensors; no generic28-layer or borrowed admission |
| Qwen3.5-2B own Q8 precision screen | Does higher weight precision repair syntax, file grounding or coding? | [Own Q8 file screen](reports/2026-12-04-qwen35-2b-q8-hi-context1k-file.json): hi0.203s, supplied facts7/7 but literal paths0/6; actual-file0reads while claiming6. [Unchanged isolated code](reports/2026-12-04-qwen35-2b-q8-context12-coding-pair.json): TTL0/34, merge3/8; neither whole task passes | Exact seed/condition only; Q6 OFF actually read6files. Q8 is no guarantee of correct code, source use or absent-fact verification. No extra trained identity or full12 score | Reject this finite2B candidate for promotion; preserve vision/editor/context gaps and proceed to an independently qualified candidate |
| Qwen3.5-2B Q6 recurrent checkpoints | Can RAM state snapshots reduce repeated prefill while preserving supplied facts? | [CP2 12K](reports/2026-12-04-qwen35-2b-q6-cp2-context12k.json):12252of12256 input tokens reused, native prefill17.908830s cold/0.043340s repeat. One serialized state19.266MiB; facts7/7, paths0/6. Middle edit reprocesses | Logical cached tokens and serialized state bytes do not measure physical KV growth. Default snapshots are too late for this changed prefix. State reuse does not deliver missing files, extend16K or survive shutdown | Keep earlier Dhir/4B geometry-specific findings distinct; test useful checkpoint placement on stronger candidates instead of assuming larger cache fixes reasoning |

| Learning source | Claim or question | Local evidence | Correction/limit | Next useful check |
|---|---|---|---|---|
| Qwen3.5-2B Q6 nativeON actual-file contrast | Does enabling native thinking repair instruction-file facts or citations? | Same16K/GPU25/CPUq8KV: [OFF](reports/2026-12-04-qwen35-2b-q6-file.json)6reads/4turns/10.953s versus [nativeON](reports/2026-12-04-qwen35-2b-q6-nativeon-hi-file.json)7reads/5turns/50.141s. Both retain7/9inner facts,0/8per-field citations, forbidden fences, wrong cache/Hindi and an honest unsorted inventory. ON hi4.969/2.281s,109output each/cache0 | NativeON has its own open suffix but no trained high/ultra effort.2048output is per request/tool turn;600seconds covers the whole file workflow. Longer reasoning did not repair these file defects. No ON coding aggregate or normal-GUI fix follows;102MiBKV/19.27MiBRS remain capacities | Q8 is verified-download only; measure its own matched quality before making a precision claim. Keep earlier GUI failure and remaining vision/cache/editor gaps visible; no model promotion or completed checklist |
| Coding-trained Coder7 Q4 versus instruction-heavy workflow | Does coding specialization make actual linked-file use reliable? | OwnGPU5/CPUq8KV16K: hi2.781s, inline1Kfacts/paths correct inside forbidden fences; actualfile makes0reads and invents inventory. Indic0/6strict,JSON1/8; full12graded0whole passes. Later nativePSMFIM-b6/11behavior groups in12.516s; valid syntax/import but a set rejects required lists/dictionaries. [Own model record](docs/tasks/2026-12-04-qwen25-coder7/2026-12-04-qwen25-coder7-v0.13.7.md), [FIM evidence](reports/2026-12-04-qwen25-coder7-fim.json) | Actual raw FIM support is now proved for one task, not general editor/coding quality. Normal UI and FIM-a RAM refusals retained; later required-tool preflight also refuses7.938961<8.5, unscored. Q4causation unproven;476MiB KV is capacity, not growth | Preserve failed behavior versus syntax and admission separately.12K/UI/GPU16/Q6 pending; next small Q6 gets its own header/budget, no guaranteed precision cure |
| Actual normal Continue Instruct2507 Q6 follow-up | Does CPU KV or an entrypoint rule guarantee linked instructions are used before coding? | GPU10/CPUq8KV16K: six-file question finishes229.628s with correct reviewed facts but unsorted inventory; coding plan202.823s reads implementation/probe only and skips five required instruction-source reads. [Model record](docs/tasks/2026-12-03-qwen3-dense/qwen3-4b-instruct2507-q6.md) | AGENTS is auto-injected, but linked files still need delivery. Successful supplied-context recall and fixed1224MiB cache capacity do not prove instruction discovery, saved edits or physical KV growth | Test coding-trained7B with the same actual-file/editor contracts; retain unrun edit/freshness nulls after failed prerequisites |
| Thinking2507 Q6 and CPU-KV follow-up | Will trained thinking or RAM KV fix code and make physical memory grow with every token? |Uncapped2048/8192 code no final; cap512 TTL4/34,merge5/8. GPU10/CPUq8KV publisher context cold288.813s complete, repeat601.906s deadline, edit/omission unrun. Actual1224MiB CPU KV/GPU weights1015.07MiB; own UI prerequisite fails. Separate InstructCPU all four1K controls complete, repeat1017/edit415cached tokens |Pinned CPU backend clears full KV allocation up front. Logical occupancy is distinct from allocation, process residency and private commit. Exact per-KV physical residency remains null; more thinking is not guaranteed code correctness; placement+sampling changed together | Independently budgeted nonthinking GPU10 normal editor and coding-specific7B next; precise residency requires proven address instrumentation, not RSS subtraction |
| New4B-Instruct2507 GPU37/q8KV16K | Does good long supplied-context recall imply reliable instruction-file coding? |All1K/12KJSON variants7/7facts+6/6citations; actualfile3/6reads/4of9facts/1of8grounded;12complete code answers0whole passes |Unread linked instructions never enter context. Inline retrieval, autonomous discovery and exact executable contracts are separate. Q6 and spareVRAM do not fix short-input defects | Actual normal VS Code; independently qualified higher precision/trainedThinking2507, retaining baseline |
| Original1.7B ON/request512 full12 | Does capping thinking leave useful final code? |10finals complete versus0uncapped; native12/12budget enforcement. Nine numeric outcomes fail; two lengths and one missing grader output remainnull | Per-block512 is separate from2048whole output and trained effort. More delivered answers did not establish whole-task correctness | Preserve exact cohorts; don't tune endlessly before testing distinct instruction checkpoint |
| Original Qwen3-1.7B Q6 fullGPU controls | Do high precision, actual file reads and more thinking guarantee coding? | OFF full12 completes/0passes; actual6files but4/9facts/1of8grounded; ON all12length2048/no final.12K retrieves7/7facts, citations inconsistent | Syntax/precision, source delivery, factual precedence, exact citations and completion are different. No final code means null quality, not a wrong implementation | Explicit512reasoning-block cap, preserving2048whole reply; next instruction-specific checkpoint |
| Original dense16K memory and real frontend admission | Does cache occupancy grow with context and spareVRAM imply fit? | Fixed1792MiB GPU KV allocation, actual cached prefixes1021/12301; normal VS Code settles then native rejects6.182GiBcommit<7 despite6543MiBfreeVRAM | Logical cache occupancy/reuse is not growing physical RSS or guaranteed long-term chat memory; Windows commit is an independent capacity gate | Q8 KV on independently qualified next dense model; maintain explicit paired editor admission |
| Stopped4B Q6 GPU33 screen | Can more GPU use improve this apps-open profile? | TTL34/34 in14.640s; intervals67/105,merge4/8; pool length2048. Complete-task decode32.27–33.43tokens/s | Throughput and one passing implementation do not establish overall coding quality. Different placement also changes numerical execution | Fresh full12 collecting; preserve original CPU and GPU2 scores |
| Stopped normal Continue4B workflow | Does a working endpoint imply instruction-file reliability? | READY works; two source workflows loop on `.clau`; short literal/forced-tool controls preserve full paths | Early cancellation is unscored; no universal parser, Q6 or KV cause established. Logical prefix reuse occurs in appended tool history | Bounded explicit-path recovery, then actual edit/freshness if source grounding succeeds |

Availability refresh10:42UTC: the bounded official Qwen4 listing is still empty,
while Qwen3.8 lists six repositories including FP8 variants. The publisher
describes hosted Qwen4-Max and forthcoming smaller open releases. Community
names and an experimental architecture tag are insufficient new-release proof;
[source record](docs/model-research/2026-12-02/qwen4.md),
[exact listing receipt](reports/2026-12-03-qwen-release-discovery.json).
No weights, hosted comparison, new model response or quality score follows.

| Related claim | Local evidence | Interpretation / next control |
|---|---|---|
| Higher thinking or high-precision weights necessarily repair coding |4B Q6 CPU4K ON/request512 delivers TTL13/34 and merge3/8,0/2whole-task passes. Uncapped gives the same13/34TTL and no final merge after451.734s/2048output; [512](reports/2026-12-03-qwen35-4b-q6-cpu4-thinking-cap512-ttlmerge.json),[uncapped](reports/2026-12-03-qwen35-4b-q6-cpu4-thinking-uncapped-ttlmerge.json) | Actual stopped log shows512 activations/exhaustion/forced endings. This per-block budget improves delivery on this pair, not whole-task correctness. Uncapped missing final remains unscored; neither mode is a trained high/ultra effort setting. Independent1024-output greetings are not matched to oldOFF64-output hi |
| An identical request necessarily reuses hybrid KV, or slow repeats prove forgotten facts | [4B Q6 CPU16K](reports/2026-12-03-qwen35-4b-q6-cpu16-context.json): nine complete cases,8Krepeat deadline, six unrun. Seven JSON finals each7/7facts but0/6exact citations (`File: `prefix). All cached0; actual log explicitly forces hybrid/recurrent full reprocessing with checkpoints disabled | Retention, exact citation format and cache reuse are separate.8Kcold592.453s includes526.325s prefill. Test checkpoint0→2 separately: source predicts about100.5MiB recurrent payload for two snapshots, not another512MiB attention cache. No checkpoint experiment or physical KV-growth result yet |
| Any partial GPU offload accelerates an otherwise identical request |4B Q6 GPU2/4K cold/repeat hi6.547/5.235s versus CPU4K3.406/3.438s; actual offload is one repeating block plus output,581.43MiB CUDA weights | One serial short pair, not a general GPU conclusion. Intermediate transfers and placement matter; collect coding and fuller GPU placement separately. A universal28-layer limit from another model is invalid |
| A capped thinking block necessarily makes code worse, or a larger output cap is itself reasoning effort | Qwen9 nativeON cap512/4096 completes TTL34/34 in442.656s and merge4/8 in389.782s; cap1024/4096 returns34/34 and5/8 in560.750/543.016s. Unrestricted4096 TTL reaches1200.031s without final code; merge unrun | Both capped selected-two subtotals are1/2. More thinking has not established a reliable gain;1024 timing has an incidental desktop CPU confound. OldON2048 changes total allowance too. Matched OFF4096 remains pending; no trained ultra-effort scale |
| Different hybrid geometry could improve long-context capacity | Independent [Granite4H-Tiny source review](docs/model-research/2026-12-03/granite4-h-tiny-plan.md): four attention blocks plus36Mamba2;16Kf16 attention128MiB plus one55.37MiB F32 recurrent row. No weights/native result | Conditional next architecture, not an intelligence/fit result. IBM specifies128K while the inspected NoPE converter writes1M. Verify actual template/tools/header, start f16, then matched q8/Q6/context/live-file controls; no native thinking-effort switch found |
| A responsive high-precision small model is ready for autonomous coding |4B Q6 original-order full12 attempts all12: ten completed finals fail whole-task checks, CSV/pool length2048 remainnull. Multi-file JSON is malformed (0/1load check), strictTS23/26, inventory9/10. Barehi3.813s | Keep delivery, format and behavior separate. Neither Q6 nor a quick greeting guarantees syntactically valid JSON or correct code; full12 subtotal remainsnull. [Reviewed attempt](reports/2026-12-03-qwen35-4b-q6-cpu4-full12.json) |
| A high-precision compact model guarantees exact source use or correct defaults | Qwen3.5-4B Q6 reads6/6files but gets7/9facts and6/8correct grounded fact/citation pairs. Its two-line code fix passes7/9isolated vectors, missing required missing/None defaults | Quantization alone does not certify code or retrieval. These are separate4B/9B checkpoints and placements, not a matched precision experiment. Keep short-input errors separate from context exhaustion; [4B measured record](docs/tasks/2026-12-03-qwen4/2026-12-03-qwen35-4b-v0.13.2.md) |
| More GPU use or higher weight precision fixes coding | Dhir2B GPU Q4 greetings0.109/0.078s, but common coding0/4whole tasks. CPU Q4/Q8 also0/4, with different defects | Speed and precision are separate from correct source-grounded behavior. No universal minimum-bit guarantee follows |
| Free VRAM establishes that a model fits | Q8 GPU replies complete, then available system commit reaches0.995GiB; freeVRAM never below2171MiB | Budget Windows commit independently. Keep the failed qualification and use separately justified admission estimates |
| KV allocation must grow with each message | Dhir4K reserves448MiB at load; CPU16K q8 reserves952MiB. The separate4B read-only slot observation grows909to969logical retained tokens within4K capacity while sampled WS stays near3.833GiB; physical occupied KV bytes remainnull | Test allocation, logical tokens, physical occupancy, residency, reuse and answer accuracy separately. Flat residency is not a physical-growth measurement; [reviewed sidecar](reports/2026-12-03-qwen35-4b-logical-context-growth.json) |
| All CPU model memory equals GGUF size | Dhir5B Q4 CPU4K logs1771.88MiB CPU_REPACK plus280MiB KV. A separate no-repack hi control removes repack and changes sampled private peak2.134→0.399GiB, RSS4.753→2.086GiB; both greetings complete | Measured short-run saving, not a bound on another architecture. The subsequent16K f16 ladder completes through8199input tokens with sampled private1.231GiB; KV precision and occupied tokens remain separate |
| Quantized KV always improves long-context usability | Matched Dhir5B Q4/no-repack16K CPU controls reserve1120MiB f16 versus595MiB q8. Both pass the1K/4K fact/citation probes;4Kcold takes76.781s versus189.922s. f16 completes8K in181.281s; q8's8Kcold reaches600s unfinished | Savings and latency must both be measured. Prefer f16 for this measured CPU pair when admitted; q8 remains useful under tighter capacity. One run per arm is not a general CPU/GPU speed conclusion |
| More context or higher quant is the only route to correct file use | Qwen3.5-9B Q4 at4K reads6/6sources and returns9/9facts,7/8citations; Dhir5's supplied-context success did not transfer to tool discovery | Model behavior, delivery and citations need direct tests. Qwen's deletion-rule citation is still wrong; larger actual-input, completed native-on coding and Q5 inference remain pending; CPU16first1K is reported below. Native262K is not exercised retention |
| Every literal-check miss proves a copying defect | Qwen Indic command includes ` .`, which is present in its prompt but excluded by the frozen expected value | Keep its frozen4/6 strict score and label the ambiguity. Correct wording in a future cohort; do not silently repair a question or inflate this run's score |
| A small codefix or correct file answer proves broader coding reliability | Qwen9 Q4 reads6/6files and its smallfix passes9/9; common-four TTL passes34/34 but merge4/8fails, intervals reaches2048output limit and pool has no valid frozen result | Preserve tasks independently. Post-review pool diagnostic finds a sync-worker TypeError and unresolved async result; it does not backfill the frozennull. Extend intervals as a separate output-budget cohort, then test held-out coding |
| Keeping KV in RAM makes context memory grow with chat and preserves omitted instructions | Qwen9CPU0/16K reserves512MiB CPUattentionKV+50.25MiB recurrent state at load. Retained-token proxies change22→1189 and1190→58; physical occupied growth remainsnull. Missing-history request correctly returnsUNKNOWN | Allocated capacity, occupied state, resident pages, private commit and supplied history differ. Test actualinput growth/shrink and append-only refresh; RAM placement does not grant filesystem access or permanent memory |
| A larger context setting guarantees useful long-context performance | Qwen9CPU16first1K supplies only1029tokens, passes7/7facts and6/6inline mappings across cold/repeat/edit, with correct omission honesty | Promising small-input qualification, not16K/128K retention. No actual file-read credit from inline text. Extend calibrated input sizes under unchanged resource floors before promotion |
| Repeat requests always reuse KV or yield warm speedup | Qwen9CPU16 cold/repeat/edit report0cached tokens and roughly108–113s. Earlier append-only file-tool turns cache658/866 and1604/1820tokens | Request shape, hybrid recurrent checkpoints and controls matter. Keep positive append-only reuse and failed rewound reuse distinct; no universal cache conclusion |
| Spare GPU memory makes a larger profile immediately usable | Qwen9GPU2/16K N01 rejected at4.391GiB available commit below5.5GiB gate despite5475MiB freeVRAM. Separate CPU0/16K control later qualifiesfirst1K | Windows commit and placement must be measured. CPU-only success is not evidence of efficientGPUuse; tune placement when the exact newly budgeted profile is admitted |
| A successful API greeting proves the IDE is fast and fully integrated | Actual Continue GUI READY carries1088input and completes62.437s; bare API greeting has13input and takes about4s. First HTTP body30.296s is keepalive; first content-bearing chunk61.640s | Measure actual client prefix, text and final delivery separately. I01 greeting passes narrowly; file/edit/freshness remain untried until isolated GUI routing and unambiguous tool policy are available |
| One passing stateful implementation establishes model reliability, or a changed result proves a placement effect | OriginalQwen9 GPU2/4K TTL passes34/34; laterCPU0/16K off TTL fails4/34, with30operation traces raising KeyError. Merge stays4/8 and byte-identical source. Both later answers complete; selected-two subtotal0/2 | Preserve both configurations. Context/placement and desktop/cache histories differ; do not attribute the changed TTL source causally to CPU residency. Native-on pair now reports0/2finals with null behavior, so repeated/held-out tasks, useful output budgets and higher quant remain needed |
| A small output cap is a low reasoning effort, or streamed activity means the answer is visible | Qwen9CPU16native-on256cap spends107.156s on256tokens with no final text; separate1024cap cold/repeat deliver final greetings in149.937/172.906s, first final146.750/169.391s,369output tokens each | Native template thinking=true is verified; no trained high/ultra scale. A shared generation cap can exhaust reasoning before final output. Keep separate caps, first event and first final text distinct; native-on coding remains unscored |
| A reasoning-enabled run's RAM footprint equals reserved KV or combined RAM+VRAM capacity | Qwen9native-on1024arm147samples show private peak1.361866GiB, RSS5.5GiB, minRAM4.821117GiB/commit3.371449GiB/freeVRAM4732MiB. Log reserves512MiBCPUattention plus separate50.25MiBrecurrent capacity | Do not add unlike measures or treat reserved cells as physical occupied growth. Native16K and successful bare greetings do not demonstrate16K retention. Higher-quant inference, delivered native-on code, actual-input growth and held-out checks remain required |
| Enabling thinking automatically fixes code, or exhausted reasoning can be graded as the final implementation | Qwen9CPU16native-on TTL/merge each hit2048output tokens with empty final:931.859/867.312s,2.218/2.375tok/s. Both are output-limited; owned server stops normally;0/2finals and0/2behavior-graded | Preserve private reasoning without executing it. All behavior/subset/full12/weighted scores remainnull. OFF's delivered but incorrect implementations remain separate. Compare larger output caps in a new diagnostic; no trained effort scale, mode-only intelligence conclusion or promotion follows |

These are small-model controls, not a reproduction or refutation of Strata's
125B throughput. Exact raw/HotRod and approximation controls remain separately
planned. [GPU evidence](reports/2026-12-03-dhir-cpu-gpu-greetings.json) and
[Dhir memory plan](docs/model-research/2026-12-03/dhir5-memory-controls.md).
Qwen follow-up: [common coding](reports/2026-12-03-qwen35-9b-q4-common-coding.json),
[CPU16 first1K](reports/2026-12-03-qwen35-9b-q4-context16k-cpu0.json),
[pool diagnostic](reports/2026-12-03-qwen35-9b-q4-pool-post-review.json) and
[GPU16 admission](reports/2026-12-03-qwen35-9b-q4-n01-admission.json).
[CPU16 off TTL/merge](reports/2026-12-03-qwen35-9b-q4-cpu16-off-ttlmerge.json)
and [actual GUI smoke](reports/2026-12-03-qwen35-9b-q4-live-ide-smoke.json) retain
the later completed controls separately from the original coding sample.
The [native-on256cap](reports/2026-12-03-qwen35-9b-q4-thinking-hi256.json) and
[native-on1024cap](reports/2026-12-03-qwen35-9b-q4-thinking-hi1024.json)
reports are separately stopped greeting diagnostics with null quality scores.
Q5 copy verification is complete, but no native Q5 result is claimed.
The [native-on coding-pair report](reports/2026-12-03-qwen35-9b-q4-cpu16-on-ttlmerge.json)
now records both incomplete finals and a metadata-only no-source grading receipt;
no generated code was executed. Current canonical coverage is96candidate groups,
346configurations,224sealed attempts,153metrics and32dimensions across227table
columns, preserving213prior seals/329prior configuration-cell records/
80historical reference rows/frozen CSV. These counts include4B greeting/file/
Indic/common4/full12,9B thinking controls, logical sidecar and the stopped4B
CPU16K context rows. GPU2's newly graded coding remains separately reported,
not an assumed ledger backfill.
Earlier checkpoints remain historical. Candidate
groups are not trained model identities:18are inference-observed and0expanded
model checklists are complete.

### 3 December: Flint 1.1 allocation source follow-up

This is a primary-source follow-up, not a new supplied article or a model run.
The [public feasibility audit](docs/model-research/2026-12-02/flint-v11-feasibility.md#3-december-source-audit-no-extra-repack-saving)
retains the proposed6.5GiB available-commit gate for a4K/cache0/resident2 screen.

| Source | Claim or proposed improvement | What the source and existing measurements establish | Next experiment |
|---|---|---|---|
| [Pinned Flint-capable llama.cpp](https://github.com/ggml-org/llama.cpp/tree/4231b23dc2c46661d01157aac5245bdcf03ce4b1), [old prefill controls](reports/2026-11-09-flint-prefill-controls.json) | Further reduce memory with no-repack, smaller residency, lazy experts or no GPU expert cache | Old Flint controls already use no-repack. Resident1/3 private peaks remain about3.907GiB. Flint experts lack the graph flag required by lazy-mode. Cache0 truly disables the cache object; a tiny positive cache can fail. Neither Dhir's repack saving nor GPU-buffer bytes can be deducted directly from Flint system commit | Qualify the separately budgeted4K/cache0 screen only when fresh gates pass. CPU-only and checkpoint0 remain distinct unmeasured proposals; no lower gate or new fit claim follows |

### 10 November: Flint completion follow-up sources

These primary-source follow-ups are distinct from the supplied article list.
The active 16K-output measurements remain unchanged; new controls are prepared,
not run. No code is graded while inference is active.

Flint's native72K history case now completes908.469s: correct120record count,
all three earlier markers, actual changed-runtime read and correct new zero
value/revision. It reuses9499/9584 and10183/10224input tokens in the final two
turns. This supports prefix retention plus source refresh on this10K-input
fixture, not72K capacity or universal accuracy. The native router remains
output-limited; TS/SQL is delivered/source-reviewed but awaits isolated grading.

| Source | Claim | Local evidence / limits | Next experiment |
|---|---|---|---|
| [Official Flint INT4 export](https://huggingface.co/RecursiveSI/flint-int4-gguf) | Trained INT4 with mixed storage types | Unrun; Apple recipe is not3080 evidence | Inspect tensor placement; [review](research/reviews/2026-11-10-release-and-tuning.md#flint-int4-placement-follow-up-10-november-evening) |
| [Official Flint generation guide](https://huggingface.co/RecursiveSI/flint#recommended-generation-settings) | Hard problems should receive at least 32,768 output tokens including reasoning; preserve reasoning between tool turns | Our frozen public/coding request limit is 16,384. Native router exhausts it after 3,049.297s with no visible answer. Both public clients preserve returned reasoning; this is not evidence of missing history transport | Fresh same-profile router with 32,768 output; separate matched 8,192 reasoning-cap arm. Preserve original incomplete result; larger-output controls are diagnostic |
| [First-person llama.cpp discussion 31093](https://github.com/ggml-org/llama.cpp/discussions/31093) | An 8GB laptop user reports useful Flint Q4 throughput and avoids empty answers with a 1,024 reasoning cap | Different quant, machine, residency and large batching; reported speed is not transferable. Our earlier capped trials already exist. A cap is a completion hypothesis, not guaranteed correctness | Compare actual delivered answers and full wall time with identical sampling/profile; do not copy its large batch blindly |
| [llama.cpp issue 31000](https://github.com/ggml-org/llama.cpp/issues/31000) | A Flint NVFP4 user observes literal tool XML remaining in reasoning with finish=stop | Their original raw wire stream is unavailable and cause unisolated. Our router ends with length, after seven successfully dispatched source reads: different observed signature | Keep finish reason, actual structured calls and raw streams; investigate this signature only if reproduced. Do not relabel output exhaustion as a proven parser bug |
| [GLM, Kimi and Llama official-card screening](research/reviews/2026-11-10-release-and-tuning.md#broader-family-screening-10-november-afternoon) | Current cards distinguish total weights, active parameters and their context limits | GLM5.3Flash320B/18B, KimiK3.1Pro2.8T/104B, Scout109B/17B. Active size does not establish storage fit. Kimi's nominal4bit weights exceed this entire E: drive; the others have no qualified local artifact/profile here | Preserve screened/unrun status and capacity rationale. Finish current smaller candidates; no cloud score, quant estimate or context headline becomes a local coding result |


10November14:40IST follow-up: Gemma12's completed72K CPU-KV/off profile
scores42/60public,13/36private,5/12coding. The private audit supplies2052input
tokens and receives no file-tool calls, despite a claimed linked-file inventory.
More context capacity did not solve retrieval. The complete47.39%extended composite
does not promote it. [Evidence](reports/2026-11-10-gemma12-complete-off72.json).

10November daytime addendum: the owner resumes model work with GPU diagnosis
assigned elsewhere. Gemma12's native-off public suite now completes47/60:
Python39/40,TS/SQL4/12,history4/8. Its changed-file failure occurs below10K
input, so it is not evidence that more KV memory is needed. Native-on fails
to deliver the router within16Koutput. A4096-token cap finishes49/60, but
still fails SQL and changed-file refresh; it takes2472.140s versus706.281s
off. See the [capped export](reports/2026-11-10-gemma12-public-budget4096.json).

Additional primary-source lead (not a supplied article):
[Strata's RTX5070 DFlash2 community measurement](https://github.com/Niko1221/Strata/issues/5687)
reports85.3tok/s median short-chat decode, but explicitly no correctness check,
Linux,12GiB GPU and roughly61GiB free host memory. This does not transfer to the
apps-open3080/10GiB profile. The small tuned drafter is
[pinned for a matched experiment](experiments/strata/dflash2-pins.json), now
downloaded and hash-verified; native inference remains unrun. Verify the actual frontend/native draft flags and total
GPU allocation before crediting any accepted-draft percentage as speedup.

10November continuation: [release and tuning review](research/reviews/2026-11-10-release-and-tuning.md)
checks current official Qwen/Recursive/Google catalogs, Strata0.2.13 controls,
and an observed VSCode search-process burst. These are primary-source follow-ups,
not additional owner-supplied articles. The fourteen supplied-source rows below
remain intact. Gemma residency/KV/effort diagnostics are complete; a new Flash
FECS event stops later controls. [Incident](reports/2026-11-10-flash-fecs-stop.md).

**Post-restart finding, 9 November:** article-driven Flash Q2 growth reached
0.23 / 0.33 / 0.52 GiB allocated GPU KV, but the 33K request was interrupted by
a confirmed GPU timeout-recovery crash. There is no qualified growth/trim or
coding result. [Configuration, evidence and limits](reports/2026-11-09-flash-q2-gpu-restart.md).

Updated 10 November 2026. This is the maintained index of the owner's supplied
research, not a collection of benchmark endorsements. Full third-party pastes
stay private. Links below lead to attributed reviews, primary sources and our
measurements. A published throughput number is never a local quality score.

Our target is correct coding grounded in `.github`, `.claude`, linked rules,
source files, documentation and changing chat history on a Windows RTX 3080
10 GB / Ryzen 7 5800X / 64 GB desktop **with applications open**. A plain `hi`
must finish within 600 seconds. Accurate file-heavy work may take longer;
extended results remain separate from the frozen 1200-second comparison.

## Supplied articles and reports

| ID / source | What it says | Our assessment / corrections | What we actually tried or found | Improvement / next decision |
|---|---|---|---|---|
| A01. [Gemini research](https://share.gemini.google/LadMuhd0ajY0), received 14 Oct; [preserved review](research/reviews/2026-10-14-gemini.md) | Retain Qwen as reference; try Gemma26QAT and GLM, q8 KV, attention/expert placement and prompt-cache changes | Its claimed8GiB prompt-cache problem contradicts the launcher's existing cache-ram0. Suggested speed figures were estimates, Gemma/Kimi block counts needed correction, and preserved thinking does not guarantee recall. GLM Q5 later loaded, contradicting a guaranteed-shutdown claim | The [complete matrix](docs/tasks/2026-11-03-master-summary/2026-11-03-all-models-and-combinations-v1.0.md) records the proposed families. Q4 private31 versus matched Q6XL28; Qwen CPU/GPU cache probes recovered facts near120K input but failed bare-JSON formatting. No universal winner | Keep compatible profiles separate; finish the exact reference profile's coding component. Test cache/placement changes separately, not the report's bundled speed promise |
| A02. “Is Strata Really 6x Faster Than llama.cpp? I Checked the Numbers”, Loengnavy, 4 Oct; [review](research/reviews/2026-10-18-strata-claims.md) | Investigate large Strata speed claims and their comparison conditions | Supplied paste ends mid-sentence. No hard 12 GB minimum in the pinned engine. Faster execution does not establish equivalent outputs or agent success | Same Qwen 32K workflows completed faster in single Strata runs, but SQL failed where the llama control passed. Flash-Next fit 10 GB with controls but had deadlines / an empty history answer | Test current Windows VRAM accounting and expert-pack loading; preserve exact engine identity and reject silent native restarts |
| A03. “An Inference Engine Nobody Has Heard Of, Runs Qwen 3.8–27B at 207tok/s on One RTX3090Ti, Full262k Context”, Andrew Zhu; received 19 Oct; [provenance](research/raw/2026-10-19-azllm/README.md) | azllm / TurboQuant and drafts provide high dense-model speed and large context | The all-GPU body alone requires about 11.35 GiB here. The 24 GB-card headline cannot be reproduced by calling a different partial-offload engine the same experiment | Six separate llama.cpp-tq3 probes achieved 1.49–2.09 tok/s; linked-file coding was interrupted by restart and remains unscored | Revisit only as a labelled dense capacity/quality experiment, with hardware checks and complete output; no 207 tok/s local claim |
| A04. “The Censorship Switch Strata Hid in Its Own Repo”, Andrew Zhu, 2 Oct; [seven-article review](research/reviews/2026-10-26-qwen-articles.md) | A projection marketed around speed changes refusal behavior and can bias comparisons | Output-distribution changes belong in a different experiment. Refusal has not been demonstrated as our main coding failure | Baseline plans explicitly disable projection and route-tail skipping; no projection quality trial | Keep off for correctness comparisons; do not credit changed answers as a pure engine speedup |
| A05. “Qwen3.8–27B with NVIDIA RTX 3090: Best Time To Be Alive”, Jatin Prasad, 15 Aug; [dense report](docs/tasks/2026-10-26-qwen38-dense/2026-10-26-qwen38-dense-v0.10.0.md) | Dense 27B offers strong coding with thinking controls and MTP on 24 GB | Plausible quality candidate; full-GPU performance does not transfer to 10 GB. Native effort is xhigh / medium / low, not an arbitrary ultra string | Historical Q6 and TQ3 are slow/incomplete; a Q4 candidate is metadata-pinned, not downloaded or scored. The later catalog Q6 is the same already-tested artifact, not a new revision | Q4 before repeating Q6, explicit native effort, plain greeting first; qualify accuracy before a larger-quant download |
| A06. “I Read Qwen’s 28-Page Report So You Don’t Have To: Why RAM Now Matters More”, Loengnavy; [review](research/reviews/2026-10-26-qwen-articles.md#flash-next-architecture-versus-the75gb-claim) | Flash-Next host/SSD n-gram lookups make large models feasible; cites roughly 75 GB combined capacity | PLE is model storage, not chat KV. The deployment guide recommends 96 GB headroom. Our nominal 74 GB does not mean 74 GB is available. Paper module speedups are not whole-agent speedups | Earlier IQ3_XXS fit with SSD/host placement; 128K/int8 cache allocated 1.55 GiB host KV, but the long workflow returned an empty final. New Q2 shards are verified and packed; static32K greetings now31.813/9.437s after an isolated frontend ACL correction | Static32K completed; dynamic GPU KV grew, but33K prefill ended in0x116. Preserve incomplete recall and shrink coverage. A `/slots` token counter alone cannot prove allocated cache growth |
| A07. “Qwen3.8–27B, 177 Tokens Per Second, One RTX 3090”, Andrew Zhu, 15 Sep; [review](research/reviews/2026-10-26-qwen-articles.md) | Patched vLLM / HyperQwen, drafting, KV formats and prefix reuse raise throughput | Current repository and article recipe differ. Single-user decode, concurrent throughput and cached-prefix rates are different measurements; 24 GB residency is material | Source and capacity review only; HyperQwen not run on this 3080 | Retain as a reference for compatible hardware; do not sacrifice target precision or silently substitute a modified checkpoint |
| A08. “Can the New King of Open Source — Qwen3.8–27B — Really Run in 3GB of VRAM?”, Gavin Li, 19 Aug; [review](research/reviews/2026-10-26-qwen-articles.md) | AirLLM streams BF16 layers with about 3.33 GB peak VRAM | Demonstrates a capacity technique, not instruction-heavy correctness or acceptable whole-task latency. Disk, transfers, cache and Windows support still need checking | Not installed/tested here; source/capacity assessment only. BF16 plus split storage is well beyond current free E: space | Consider only after disk budgeting and a bounded greeting; keep high-precision streaming separate from efficient resident inference |
| A09. “Qwen3.8-Flash-Next: Which Quant to Run From 16GB to 128GB in 2026”, Ankit Agrawal, 9 Oct; [Flash report](docs/tasks/2026-10-26-flash-next/2026-10-26-flash-next-v0.10.0.md) | GSQ-RCO / Unsloth quant tiers, Strata placement and memory-size recommendations | Prior lab Flash was already GSQ-RCO IQ3_XXS. Q2 is a capacity control, not a precision upgrade. Categorical platform/model restrictions were stale at review | Q2 transformer 37.624 GB plus common PLE shard 28.800 GB; full hashes verified 3 Nov, native-view pack built in 9.327 s. New Q2 static32K greetings complete; native64K growth interrupted at33K by0x116; 8K/17K answers preserved unscored, no coding score | Static qualification passed with1294MiB minimum free deviceVRAM; growth allocated0.23/0.33/0.52GiB before0x116; quarantine the profile, retain observations without a score |
| A10. “A 27B Model at 92 Tokens a Second on a 16 GB Gaming Card”, Micheal Bee, 10 Sep; [review](research/reviews/2026-10-26-qwen-articles.md) | Embedded MTP, batches and KV compression accelerate a 5070 Ti | Recipe uses a modified IQ3_S checkpoint and custom sm120 kernels; RTX 3080 is sm86. About 12.12 GB weights cannot be assumed to fit 10 GB | Repository / artifact review, no local reproduction | Only test after compatible kernels and capacity are established; record changed weights separately from inference flags |
| A11. [Three-model token fusion](https://levelup.gitconnected.com/i-fused-3-tiny-local-models-to-beat-single-model-limits-without-weight-merging-b17bba9c7e45), Nikhil Varma; shared 21 Oct; [detailed review](research/reviews/2026-11-09-fusion-and-speed.md) | Three Qwen2.5 7B specialists use entropy-gated weighted log probabilities; claims normalization fixes mismatched logit scales | Full historical article recovered and read9Nov. In this weighted product, log-softmax subtracts a vocabulary-constant term: final softmax/argmax is identical to weighted raw logits, so it does **not** fix cross-model scale. No task-result table supports the recipe | Analytical code review only, no ensemble inference. Three4-bit7B bodies need about10.5GB before overhead and three KV caches; actual free VRAM was about6.3GiB. The auxiliary loop has no explicit parallel dispatch | First verify tokenizer/template compatibility and a bounded tiny control; compare each member and fusion on fixed tasks, with catch-up time and aggregate memory. Do not download three7B models on the strength of the headline |
| A12. [Introducing Flint](https://recursive.com/updates/introducing-recursive-flint), Recursive, 18 Oct; [model report](docs/tasks/2026-10-23-flint/2026-10-23-recursive-flint-v0.8.0.md) | 40B total / 2.5B active model, strong coding, optimized local execution, large context | Vendor speed uses different hardware and stack; its agentic evaluation permits five hours. `rec` is an engine, Flint a model. Distilled NVFP4 differs from generic GGUF quantization | IQ3_XXS: private29/36, router39/40, eleven completed coding passes, CSV incomplete. Q3XL router caps1024/8192:38/40 vs37/40, 38 vs91minutes. Q3XL72K/cap1024 private25/36 in2h53m; tuned native31/36 in1h46m,6/6merge groups, all15sources. Instruction omissions remain; multiple controls changed | No higher-quant promotion. Measure useful placement/cache controls before remaining code cases; a cap is not a trained effort mode |
| A13. [Why Is My Local LLM So Slow? Half of It You Can Fix Tonight](https://medium.com/data-science-collective/why-is-my-local-llm-so-slow-half-of-it-you-can-fix-tonight-da7283a8adf6), Anubhav, 21 Sep; supplied9Nov | Separate prefill/decode; inspect placement/cache; increase microbatch; try speculation where beneficial | Useful measurements, overbroad prescriptions. Partial offload is intentional. Larger microbatches can exceed headroom or bypass a cache path. First visible text also waits for reasoning; bandwidth arithmetic is not a diagnosis | Fifteen Flint performance runs complete safely. Combined microbatch128/cache1536/resident3 cuts cold wall267.437→128.406s; microbatch4 slows it to514.454s. Larger cache alone improves decode but slows microbatch16 prefill; newer runtime gives no material gain. The matched2K full-SWA control reuses962tokens after a middle edit versus zero for windowed, costing46.484MiB more KV. [Measurements](reports/2026-11-09-flint-prefill-controls.json) | Native72K private audit completes31/36 in6386.703s after greetings57.907/37.672s. Residency3/6/3complete; cached repeats improve, cold gain remains inconclusive. Short output hashes differ; no numerical-equivalence claim. Full-SWA changes cache retention, not the trained attention window; short-context reuse does not qualify72K full-SWA capacity |
| A14. Earlier owner-pasted AI advice about weight quantization, RAM KV and CPU offload (conversation source, no article URL supplied) | Claims sub4-bit causes syntax errors, Q6 guarantees correct code, Coder30B is dense, and `--offload-kqv` puts KV in RAM | These are incorrect or unsupported absolutes. Coder30B-A3B is MoE; no quant guarantees correct code. In the inspected llama.cpp controls, `--no-kv-offload` selects CPU KV; enabling KQV offload is not a RAM-placement command. Native context is model-specific, not a fixed file count | CPUq8 KV and GPUq8 variants were actually measured; Q4/Q6 and IQ3 variants all had distinct reasoning/code failures. IQ3 also passed substantial checks. RAM/cache allocation and retained facts were tested separately | Use exact model metadata, effective command and delivered source bytes; inspect memory buffers and recall instead of inferring failure from a quant label or a fixed twenty-file rule |

## What the evidence changes for our setup

Additional primary-source corrections to A14, checked9November:

- Original Qwen3-Next80B Instruct declares262144positions, not a32K native
  limit. Its48layers use full attention every fourth layer, with2KV heads of
  width256. Ideal f16 full-attention KV at32K is therefore about0.75GiB
  (two K/V arrays ×12layers ×2heads ×256width ×32768tokens ×2bytes).
  This is architecture arithmetic, not a total-memory measurement: recurrent
  state, checkpoints, batches and runtime overhead remain additional. It
  disproves applying a blanket16GiB KV estimate to this checkpoint.
  [Official configuration](https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct/blob/main/config.json).
- GLM-4.5-Air is106B total/12B active according to its publisher. Ideal4-bit
  weights alone are roughly53GB before overhead, so the pasted28GB Q4 plan
  is not a valid size budget. It is a different candidate from the tested
  GLM-4.7-Flash; this is not a new inference or permanent fit exclusion.
  [Official model card](https://huggingface.co/zai-org/GLM-4.5-Air).
- In the pinned llama.cpp default layer assignment, GPU placement starts at
  the later layers/output end, not the first28layers described in the pasted
  advice. Tensor/expert overrides then change placement further; ordinary
  partial offload is not automatically layer streaming every token.
  [Pinned loader source](https://github.com/ggml-org/llama.cpp/blob/e6192de0a62b73f566f825ecb531f7e4fe699eae/src/llama-model.cpp#L1602).

**9November08:25IST follow-up:** the tuned native Flint audit completes31/36
in6,386.703s versus the earlier capped25/36 in10,380.106s. Its delivered merge
passes6/6isolated groups; first visible answer arrives after5,995.230s.
All15sources are supplied, yet instruction-chain/adapter omissions remain.
This tests A12/A13's practical relevance but changes several settings together;
it does not prove a pure reasoning or quantization effect. See the
[new measurement](reports/2026-11-09-flint-native-private72k.json).
The table's earlier collecting checkpoints are superseded by this result.
The3/6/3GiB residency comparison now completes: cached repeats improve at6GiB, while cold/changed gains remain smaller than baseline drift.

The earlier AI advice also assigns fixed intelligence levels to active
parameter counts and quant labels. Our results do not support such rules.
MoE versus dense, weight precision, KV format, placement and trained reasoning
controls are separate variables. Neither Q6 nor a large context setting
guarantees syntax, correct logic, valid citations or reliable middle-of-file
recall. GPU layer count also cannot be interpreted without tensor/expert
placement: the measured all-layer-attention profiles keep routed experts on
CPU and an explicit GPU expert cache.

The owner's other9November attachment is Claude's4November handoff, not a
benchmark article. Its claims and merge decisions are tabulated in the
[merged report](docs/tasks/2026-11-09-merged-research/2026-11-09-merged-models-articles-and-experiments-v0.11.0.md#what-was-read-and-reconciled):
completed downloads/packing and code preparation are retained, while unrun
queues, low historical memory floors and unverified performance claims remain
distinct from measured results. New tests below supersede its stopped status.

**9November measured follow-up to A12/A13:** Flint Q3XL72K/cap1024 completes
the private audit in2h53m and scores25/36; all15sources were delivered but its
merge logic still overwrites null and aliases mutable values. Eight of eight
continuations reuse the full available prefix. Prefill takes102.34minutes and
generation70.60minutes: whole-history re-prefill does not explain this run's
delay. This is a single-seed extended result, not a quantization or cap ablation.
See the [measurement](reports/2026-11-09-flint-q3xl-private72k.json).
Fifteen fixed-prefix controls have now completed, including a baseline repeat,
two combined profiles and a matched2K full/windowed-SWA pair. The best combined
profile halves short cold-input time; full-SWA retains useful earlier state for
a middle edit at an allocation cost. Outputs also differ, and no quality gain
follows from timing alone. The native72K audit subsequently completed31/36 with unchanged
frozen questions/sources, no engine reasoning ceiling and separately measured
reasoning/content/tool-event timing. It is not a reasoning-only ablation: cache,
microbatch and resident settings also differ from the completed capped audit.

A separate15second passive sample during that native audit observes
142.19–159.88MiB/s E: reads and0.114–0.134ms average read latency. It is
whole-drive telemetry, not model-exclusive I/O or proof of SSD saturation.
Process page faults also include soft faults. See the
[raw-counter summary](reports/2026-11-09-flint-paging-observation.json) and
[memory interpretation](docs/memory-and-context.md). A resident6GiB A-B-A
follow-up completed:6GiB improves cached repeats, but cold gains are smaller than baseline drift.

9November additional reading of the preserved Qwen technical report (§2.3,
§4–5 and long-context/MTP evaluation): its headline model comparison is for
**base checkpoints**, not our quantized tool agent. Larger n-gram tables lower
training loss without consistently raising downstream scores. Their placement
in layer2 enables host lookup prefetch to overlap layer1 computation; this
does not establish the cost of our SSD-backed PLE route. Long-context tests
also remain imperfect: the reported eight-needle MRCR score at512K is40.53.
Thus native long context is a capability budget, not guaranteed retention.
The report's MTP acceptance result is not a whole-workflow speedup. These
points reinforce testing actual file reads, retained facts and total time.
[Pinned paper](https://github.com/QwenLM/Qwen3.8-Flash-Next/blob/69885871a64393807d988b27b1b5e380e8f28526/tech_report.pdf).
The previously extracted local text was used after the browser could open the
GitHub wrapper but could not parse the raw PDF response; this is selected
section review, not a claim to have read every training derivation/reference.

9 November recovery also confirms the original Next80 Instruct's exact IQ3_M
artifact and 18 syntactically valid completed Python outputs. Its interval/CSV
bugs were semantic. The [publisher](https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct)
specifies non-thinking Instruct and 262,144 native context; the old advice
confused our configured 32K with the model's native capacity. See the
[historical model record](docs/tasks/2026-11-09-qwen3-next80-instruct/2026-11-09-qwen3-next80-instruct-v0.11.0.md).

| Question | Conclusion supported so far | What remains unproven |
|---|---|---|
| Is an old model still occupying all the RAM? | 9 Nov recovery found no llama/Strata engine and Ollama's loaded inventory was empty. Available RAM was 7.856 GiB, later 9.644 GiB without closing apps | This does not identify every consumer or prove a leak. Standby is already included in available RAM; summing working sets double-counts shared pages |
| Does higher quantization fix coding? | No automatic guarantee. Qwen Q4's matched private score was 31/36, Q6 XL 28/36; different native Q4 coding still exposed interval/CSV/JS defects | A single seed does not prove Q4 intrinsically smarter. Quant, placement, sampler, precision recipe and incomplete outputs must remain distinguishable |
| Can RAM KV preserve every file forever? | CPU KV and q8 reduce VRAM demand. Context capacity, actual occupied tokens and allocated/resident memory are separate. Sleep discards KV; clients must resend history | Larger context does not guarantee retrieval or instruction adherence. Source delivery and changed-file invalidation need direct tests |
| Should we fill every spare MB of VRAM? | Some additional offload/cache can help, but prefill scratch, KV, drafts, desktop use and WDDM commit need headroom | Reported free VRAM from an allocator can differ from physical device availability. Do not size solely from CUDA's Windows free-memory number |
| Is more reasoning always better? | Flint's two capped router answers passed the same six behavior groups; 8192 took 2.4x longer with no demonstrated score gain | Private audit / broader coding may behave differently; no universal optimum or trained ultra-effort label established |
| Are speculative tokens or MTP free speed? | Prior local draft/MTP tests did not establish a broad gain; they consume memory and may reduce the expert cache | A modern same-weight runtime may improve results. Measure accepted tokens **and** net wall time, with output equivalence controls |

## Primary-source anchors and limitations

### Which memory grows?

| Mechanism | What changes as work grows | What it does not establish |
|---|---|---|
| Weight mmap / resident cap | Windows faults weight pages into RAM and can evict them; a low cap can increase repeated page traffic | Weights are not conversation memory; process fault counts include soft faults |
| Ordinary llama.cpp KV arena | Capacity is commonly allocated at load; occupied cells increase as prompt/output tokens accumulate. CPU residency can change separately | A stable allocation does not mean context stopped growing; a large allocation does not prove recall |
| q8 / q4 KV | Cache cells use fewer bytes, with block metadata and architecture-specific overhead | No universal "32K equals16GB" or "128K equals8GB" formula; no guaranteed accuracy equivalence |
| `--cache-ram` and checkpoints | Additional prompt-cache/state reuse may retain reusable computation across requests | This is separate from a model's primary KV placement and cannot recover files the client omitted |
| Strata `--kv-grow` in the reviewed native code | GPU KV backing grows in steps and can evict GPU expert-cache slots | It is not the same mechanism as pinned-host-KV streaming; stable total VRAM can hide the trade |
| Idle model unloading | Weights and in-memory KV are released; a later request reloads the model | The client must resend needed history/files; the model does not retain permanent chat memory |

Our current Flint72K profile allocates 1,071 MiB global-attention GPU KV plus
27.89 MiB sliding-window KV at load. That is a model-specific observation, not an estimate for Qwen,
GLM or Dory. The subsequent Flash growth test recorded allocation events and two completed
fact answers, then crashed during33K prefill; its qualification is incomplete.

For this exact Flint allocation, the logged4KV heads and128-dimensional K/V
heads let us reconcile the buffers directly. q8_0 uses34bytes per32values,
including its scale. Full-context storage is
`73728 × 14 × 2 × 4 × 128 × (34/32) = 1071 MiB`; the sliding-window arena is
`768 × 35 × 2 × 4 × 128 × (34/32) = 27.890625 MiB`.
Together they are about1.073GiB, before other runtime buffers.768is the
allocated sliding-window cell count, not the full model context. These are
the actual recorded shapes, not a generic RAM estimate. Moving that KV to CPU
would change placement, not its configured token capacity or guarantee recall.

Further corrections to A14's earlier pasted advice:

- The [GLM-4.5-Air card](https://huggingface.co/zai-org/GLM-4.5-Air) describes
  106 billion total parameters and 12 billion active. Even the simple nominal
  four-bit calculation is about 53 GB before overhead, so the quoted 28 GB Q4
  recommendation is not a credible artifact-size estimate. GLM-4.7-Flash is a
  different model, which we actually tested.
- Fixed claims such as "MoE needs Q6 to equal dense Q4" or "80B-A3B is as
  smart as a 30B model" are not established by parameter counts. Our local
  precision trials are task-specific counterexamples to a universal ranking.
- Layer offload normally places selected weights and their computation on
  CPU/GPU. It is not automatically a streaming scheduler that copies every
  layer into VRAM for every token. Tensor overrides also require actual tensor
  names; a guessed router regex does not prove the intended placement.
- Context size is a token budget shared by instructions, files, tools, history
  and output. KV quantization reduces storage per cache cell; it does not force
  an editor to send omitted files, guarantee recall, or preserve state through
  model unloading. Long-context correctness still needs direct tests.

9 November source clarification: Strata0.1.50 `--kv-grow` grows **GPU** K/V
backing in steps while trading GPU expert-cache slots. Its eligibility check
requires `kv_resident <= 0`, so it is distinct from the older pinned-host-KV
streaming experiment. Neither that flag nor stable total VRAM establishes
dynamic RAM-KV allocation. The planned comparison must inspect native mapped
cells, cache slots, fresh allocations and recall, not only Task Manager.
CUDA VMM support was queried successfully3Nov; that capability query loaded
no model and is not proof that Strata activated growth.

Further source review9Nov adds two checks for that future experiment. The
elastic controller must actually start with more than128eligible cache slots
after the prefill loan; passing the initial VMM capability check is insufficient.
At its expert-cache floor, growth can allocate fresh GPU memory. It therefore
does not guarantee flat VRAM use. A shorter request also need not immediately
return every allocation: trimming has a two-step hysteresis and accounts for
parked conversations. Require the native start/grow/trim logs alongside memory
and recall measurements; do not infer behavior from the flag alone.

The b12069 cache-shift check is a capability restriction, not proof that every
hybrid model fails it: this source's recurrent memory returns true and hybrid
memory delegates to attention. A useful cache-reuse experiment must still
measure changed-prefix behavior and preserved output; ordinary full-prefix
hits do not demonstrate that a new reuse setting helps.

Early9November checkpoint, superseded by the completed result above: Flint's first three
completed continuations report cached counts3,082/14,114/21,833, exactly equal
to the preceding reported KV length in each case. They process10,653/7,472/2,859
new tokens. Thus the observed wait in these turns is new-file prefill and
generation, not a full-prefix cache miss. This timing reconciliation neither
certifies recall nor predicts editor traffic. The later completed answer scores25/36.

Later in that audit, all15source documents were reached and the original three
read errors were recovered. Turn06 then exhausted the1024reasoning-block cap
and redundantly reread one delivered line. Keep this separate from the earlier
router result: a useful ceiling on one task is not established as optimal for
another. This b11838 sampler can re-arm on a new reasoning start tag, so the
ceiling is not an aggregate thinking budget for the full tool workflow.


- [Pinned llama.cpp server documentation](https://github.com/ggml-org/llama.cpp/blob/e6192de0a62b73f566f825ecb531f7e4fe699eae/tools/server/README.md): physical microbatch and logical batch differ; cache reuse depends on KV-shift support. Local source additionally checks `llama_memory_can_shift()` before enabling reuse.
- [Qwen technical report](https://github.com/QwenLM/Qwen3.8-Flash-Next/blob/69885871a64393807d988b27b1b5e380e8f28526/tech_report.pdf): the prior review read the introduction and relevant architecture/long-context sections, not every page. Native context and module speedups do not measure our agent workflow.
- [Windows memory accounting](https://learn.microsoft.com/en-us/windows-hardware/test/assessments/results-for-the-memory-footprint-assessment) and [our WDDM observations](docs/memory-and-context.md#vram-allocations-also-consume-windows-commit): physical availability and commit are independent launch gates.
- [Claude's re-prefill audit](reports/2026-11-03-reprefill-audit.json) is a historical log analysis: 805 timed turns, 762 matched to server tasks; no new model run. Four editor divergences cost an estimated 578 seconds. This does not rule out a fresh editor transport/context failure.
- [New runtime control](reports/2026-11-09-b12069-prefetch-controls.json): stock, modified-default and opt-in produce identical tiny-model greedy output on CPU and GPU. This is limited compatibility evidence, not full-model equivalence or a throughput improvement.

All recommendations remain hypotheses until their individual rows gain an
actual receipt. New articles append rows; corrections are dated, and old
measurements remain available. No model is promoted by adding a research link.

### 10 November measured follow-ups

| Article/theme | What we actually tested | Result and correction | Next useful check |
|---|---|---|---|
| RAM residency and slow local inference | Gemma12 QAT, same32GPU/32Kq8 profile, resident2to3GiB | Identical complete greeting messages;112.875/120.844s becomes18.828/20.281s. Paired observation suggests cap-induced churn; page faults are not direct SSD-byte measurements | Return-to-resident2 greeting control; actual CPU-KV placement |
| Always use maximum thinking | Same frozen merge diagnostic, native Gemma thinking on/off | Both5/5independent behavior groups;636.437vs82.797s. Both miss exact three-assertion format. More reasoning is not automatically more accurate | Harder source-grounded tasks and additional seeds; retain native modes rather than invented ultra knob |
| Cache reuse fixes slow prompts | Flash Q2/new Strata0.1.59, cold/repeated/edited2462token input |305.813/15.750/302.422s at an intentional32token output ceiling. Repetition helps substantially; edited prefix costs return. Unscored timing only | Residency/prefill/host-KV controls, then complete code/file answers |

Evidence: [Gemma controls](reports/2026-11-10-gemma12-tuning.json),
[Flash controls](reports/2026-11-10-flash-tuning.json). Neither is a new full-suite
leaderboard or a proof that the earlier hardware fault is fixed.


### Historical 9 November pre-serving checkpoint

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


### Flash qualification and active KV diagnostic

### Final 9 November disposition

Static Q2 greetings completed after the isolated frontend ACL correction;
dynamic64K GPU KV then grew0.23/0.33/0.52GiB before a0x116 system crash
during33K prefill. Its first two five-fact answers are observations, not a
qualified recall/coding score. The shrink request and128K private audit did
not run. See the [incident](reports/2026-11-09-flash-q2-gpu-restart.md).
All15Flint performance controls completed earlier; native private31/36 is
retained. Current pending work and publication checks are in the merged report.
Detailed chronological checkpoints remain in docs/tasks.md and Git history.


## 10 November: measured implications for the article claims

| Claim area | What we measured | Correction / next useful trial |
|---|---|---|
| A13 residency and latency | Gemma12 resident2/3/2 reproduces roughly110–121s /19–20s /110–117s greetings | More permitted physical residency can matter enormously; do not confuse working-set cap, private commit and total weights. Apps/caches still confound universal speed claims |
| A14 maximum reasoning | Same merge task: on636.437s/off82.797s, both5/5 independent behavior groups | Extra reasoning did not improve this task; exact assertion-count instruction missed in both. File-heavy work still needs native-mode comparison |
| A14 RAM KV and GPU utilization | All-CPU q8 KV frees about337MiB of GPU allocation at32K; CPU32 merge82.297s, CPU34 113.890s | More occupied GPU memory did not demonstrate a speed gain. Token outputs differ; no full-output equivalence claim. Longer-context recall remains untested |
| A14 generated tests and correctness | CPU34 implementation passes5groups but its own later-mutation assertion fails | Compile success and model-written tests are insufficient. Independent alias/null/scalar/list checks matter |
| A14 maximum reasoning, full file workflow follow-up | Native-off Gemma12 public47/60; native-on router consumes16K output and2723.766s without final text. Budget4096 completes49/60 in2472.140s; native-off706.281s | Final native router request has1873input tokens. All modes miss changed-file refresh; extra KV cannot fix the missing tool call. Cap restores a delivered router answer; no native-on /60total or full three-suite winner |
| A13 cache reuse and chat latency | Gemma history second turn: off reuses9607/9709input tokens,2.305snew prefill;on reuses79/9779,90.651sprefill | The template drops old reasoning with preservation false, changing the prefix. Cache reuse, KV capacity and file freshness are separate; preservation control is still unrun |
| A06/A09 Flash capacity and stability | New static32K/resident3 run logs FECS during hi, despite free RAM/commit/VRAM above floors | Neither nominal74GB capacity nor small context guarantees a stable run. Exact cause unresolved; remaining flags, higher quant and standard llama route remain unrun |

Further primary-source lead, not another owner-supplied article:
[Recursive's official INT4 GGUF](https://huggingface.co/RecursiveSI/flint-int4-gguf)
stores trained INT4 codes as Q4_1 with FP16 scales/offsets and floating F32
tensors. Its25.99GB file is separately pinned, not downloaded or measured.
This adds a useful quantization-pipeline comparison with Unsloth's mixed
Q3XL and the already pinned official NVFP4; a filename bit count alone does
not establish coding quality. Complete the retained model's missing suites
before rotating it. Publisher Metal/Blackwell measurements are not3080 results.

| Additional primary source | Claim | Our interpretation | Trial status |
|---|---|---|---|
| [Unsloth Gemma4 QAT conversion analysis](https://unsloth.ai/docs/models/gemma-4/qat) | BF16-trained quantization scales do not map losslessly to ordinary GGUF FP16 scales; their dynamic12B conversion reports88.76%top1 agreement versus74.08%for naiveQ4_0 | These are publisher distribution/agreement metrics, not coding success rates, and do not establish that our exact Google artifact causes the observed bugs. Quantizer/pipeline matters as well as bit count | Distinct6.716GB dynamic-QAT artifact identified; not downloaded. Non-QAT Q6 remains a separate requested comparison |
| [Strata0.2.13 release](https://github.com/Niko1221/Strata/releases/tag/v0.2.13) | DFlash2 defaults improve some measured configurations; release explicitly notes output differences for one configuration and unremeasured final0.1.59packages | Require matched local settings, actual native drafter activation and answer checks; a faster draft is not itself a smarter model |339.695MBpack downloaded/hash-verified; four actual legacy-frontend argument-transform checks pass. No DFlash2 inference yet |

| Article-driven hypothesis | Newly tested | Interpretation / next step |
|---|---|---|
| A14: more context and reasoning improve file-heavy coding |72K CPUq8/off completes all suites but private13/36 with no reads and public42/60; prior32Kcap49/60 remains separate |Capacity is necessary when input is large, but cannot guarantee retrieval or honest citations. Try stronger retained native reasoning model before high-quant promises |
| A13: throughput alone can mislead |Gemma72coding median80.563s,5/12task passes; CSV19m03s passes frozen120checks then fails3edge cases |Measure usable complete output and correctness. Keep new edge diagnostics separate from frozen scores |

Additional source review during Flint collection (10 November; no new Strata
inference in this interval):

| Source | What it says | What matters here | Evidence / next action |
|---|---|---|---|
| [Strata pinned 0.2.13 engine details](https://github.com/Niko1221/Strata/blob/v0.2.13/docs/DETAILS.md#rtx-30-series-sm_86-and-tesla-p100-sm_60-bitwise-decode-switches-on-by-default) | An RTX 30-series default set already enables several decode optimizations, including an AVX2 CPU expert path. Different CPU group arithmetic can still change greedy answers when drafting or residency changes | Do not count an already enabled flag as a newly discovered speedup. DFlash comparisons need answer checks, not just accepted-token percentages | Source/header read; the historical short-run logs did not yield an explicit default-set confirmation. Verify fresh effective native settings. No added IQ arithmetic override or claim of local byte parity |
| [Strata older-GPU notes](https://github.com/Niko1221/Strata/blob/v0.2.13/docs/OLDER_GPUS.md) | Pascal/Volta/Turing have architecture-specific experimental kernels and precision choices; some need more VRAM or have changed rounding | The 3080 is Ampere. Copying P100/P40 tuning indiscriminately is unsupported and can add allocations or change arithmetic | No clocks, drivers, kernel rebuild or old-GPU switches changed. Keep the planned bounded cache/KV/prefill/drafting comparisons for this card |

Strata's same pinned details document also reports weaker long-agent results
with resident-expert routing bias. The prepared accuracy controls already set
route prior, resident biases and tail skipping to zero. Keep that baseline;
do not trade instruction accuracy for a speed-only headline. This is publisher
evidence supporting the experiment design, not a new local quality score.

## 2 December: new supplied articles and HotRod review

**14 December · test pack storage on Windows.** The Qwen4 HotRod pack
now reuses **506** spans from the installed GGUFs. Its new dense
file uses **370.72 MiB** and the full byte comparison passed against
the original packer. The result establishes the storage saving for
this layout. The article’s decode and long-history performance claims
still await a matched native run here.
[Actual pack and remaining build steps](reports/2026-12-14-hotrod-qwen4-direct-pack.md)

**14 December · Qwen4 on HotRod.** The new branch reports **110–138 tok/s**
on short exact-answer requests using MTP on one Linux RTX 3060. Its
own reduced-resource simulation documents wrong digits with expert
stand-ins. On Windows we verified that the new packer recognizes the
installed Q4 layout, that the QKV and beta/alpha splits match the
existing runtime, and that one Q8_0 projection conversion changes
values. Qualify a text-only route with exact expert routing first and
keep the publisher's throughput as a separate reference.
[Pinned publisher readme](https://github.com/sangharshadhyeta/Strata-HotRod/blob/e7de63f2f414c92acfd33ae74932b7ee993a1b0d/README.md#qwen4-35b-a3b)
· [Local Windows evidence](reports/2026-12-14-hotrod-qwen4-windows-packer-preflight.md)

The earlier dated rows remain intact. This addition reviews four new supplied
articles and the forwarded HotRod article against primary sources. It adds no
inference result. Full claims, citations and controlled experiments are in the
[December review](research/reviews/2026-12-02-articles.md). Raw pastes remain private.

| ID / source | What it says | Primary-source assessment / correction | Local evidence | Next experiment |
|---|---|---|---|---|
| A15. Andrew Zhu, “Strata: Run Qwen3.8-Flash-Next120 tokens/s Just One Gaming RTX GPU”,28Sep; [review](research/reviews/2026-12-02-articles.md#a15--strata-at120-tokens-per-second) |100–120decode t/s on5090; CPU/GPU expert overlap and MTP | Hardware, quant, actual input and speculation differ. Current upstream table shows decode declines with input growth. Expert count is per MoE layer;12GB is not a universal hard minimum | Source review only; existing Flash probes remain separately dated and incomplete for long coding | Exact-routing qualification, whole-workflow correctness and actual-input ladder |
| A16. Vijayasekhar Deepak, “Run70B+ LLMs on a4GB GPU”,10Aug; [review](research/reviews/2026-12-02-articles.md#a16--airllm-and70b-on4gb-vram) | AirLLM streams layers and can retain high weight precision | Capacity is real in source; disk traffic, split storage and growing KV still matter. Article API snippet is not a verified OpenAI tool server | No new install/inference; source review only, cross-linkA08 | Tiny same-checkpoint proof, cleanup/prefetch controls, then supported dense BF16 if storage admits |
| A17. Sumit Pandey, “I Build a Tool to Compare Open Source AI Models to Find One Best For Your Laptop”,18Nov; [tool](https://thinkidiot.com/tools/local-model-finder) | Fit estimates and benchmark catalog | Uses FP16 KV and excludes partial offload; installed64GB is not currently free64GB. Current76models versus article71 is a dated snapshot | [FND01 source/arithmetic audit](research/reviews/2026-12-02-fit-calculator-calibration.md): nominal51.2GiB RAM budget versus9.307GiB actually available and2.317GiB commit; Dhir absent, Flash artifacts differ. No UI test or fabricated prediction-error rate | Exact-artifact prediction/admission matrix; never bypass live resource gates |
| A18. Caspar Bannink, “Everyone Missed This New ‘Small’594B Open Weight Model”,17Nov; [review](research/reviews/2026-12-02-articles.md#a18--inkling2small594b) | Inkling2Small594B/17Bactive,1Mcontext and server-scale deployment | Primary identity/artifacts require the separate candidate receipt. Naive4-bit total storage alone is297GB decimal; active size does not determine all stored weights | Article/capacity screening only; no local quality result | Verify official identity/runtime/disk; do not substitute Mini or download based on active parameters |
| A19. Owner-forwarded sumitssodhi88 HotRod article,3Nov/supplied19Nov; [repository](https://github.com/sangharshadhyeta/Strata-HotRod), [review](research/reviews/2026-12-02-articles.md#a19--strata-hotrod) |50–71t/s short outputs on3060/12GBLinux; learned prediction, pinned RAM, substitute experts, cached long-context turns | Configured262K examples contain8,554 or45,398input tokens. Warm0.4–0.5s is reuse. Small hand grades are not coding noninferiority; masks/tail defaults need audit and predictor study uses abliterated weights. SSD fallback exists, but specific prefetch/RAM-release optimizations are Linux-only | [Pinned Windows/WSL source addendum](research/reviews/2026-12-02-articles.md#2-december-follow-up-ssd-tiers-are-real-windows-behavior-differs): no build/load/score; about6GiB free commit remains unqualified. Existing66.424GB shards exceed54.104GB free disk if duplicated | HR00–05: exact-routing native files-only versus bounded tier first; separately qualify WSL/Linux I/O, then approximation/precision/context arms |

For this setup, the useful new hypothesis is better storage/prefetch behavior
without losing source-grounded correctness. HotRod approximations may alter
answers; AirLLM high precision may cost substantial I/O. Both need actual
time-to-correct-code measurements, independent source/code checks and recorded
memory placement. No article throughput or fit estimate changes the historical
frozen1200 scores, extended status or unfinished-model coverage.

### 2 December measured follow-up: precision is not a correctness switch

The new [Dhir Q4/Q8 comparison](docs/tasks/2026-12-02-dhir/2026-12-02-dhir-v0.13.0.md)
tests the earlier supplied claim that a higher quant fixes syntax and reasoning.
The matched CPU Indic screen improves from2/6 to3/6 strict contracts, while both
code fixes pass5/9 vectors and strict JSON falls from5/8 to4/8. This is one small
development sample, with matching architecture/template but unproved calibration
equivalence; it is not a general ranking of quantization recipes.

On actual source reading, Q4 completes with3/9 visible facts after5/6 required
files were read. Q8 reads6/6, then consumes its4K context in repeated calls and
ends incomplete. Those are different failure modes: missing/ignored sources
versus a workflow that uses up its allotted context. Neither observation proves
that a larger KV allocation alone will produce correct repository code. The
planned controlled context ladder and larger-context file retry remain separate.

### 3 December follow-up: completed controls and new source-derived proposals

| Claim or source | What was actually established | Interpretation / next action |
|---|---|---|
| Higher weight precision repairs coding | Dhir2B CPU Q4/Q8 each complete four common coding answers but pass0/4 whole tasks. Q8 improves interval checks11/105 to39/105 while pool checks fall9/11 to6/11 and merge3/8 to2/8 | More bits are not a correctness guarantee. Preserve separate task denominators; do not pool them into a model intelligence percentage. [Measured comparison](docs/tasks/2026-12-02-dhir/2026-12-02-dhir-v0.13.0.md) |
| Larger KV keeps source references correct | Dhir CPU16K/q8 reserves952MiB at load. At actual4,089input tokens it recovers7/7 facts but0/6 exact source mappings;12Kcold prefill times out at600s | Allocated capacity, token occupancy, prefix reuse and citation correctness are distinct. The earlier4K/f16 arm changes two factors; matched16K f16/q8 GPU controls remain pending |
| mmap and CPU placement might admit a larger model while apps stay open | Pinned Flint source permits a separate CPU-only/no-prefetch/no-repack4K path. Vocab-only tokenizer and no-allocation fit estimation can precede loading; neither is an inference pass | [CPU qualification proposal](docs/model-research/2026-12-02/flint-v11-feasibility.md#3-december-proposed-cpu-qualification-stages). Isolate the CPU dependency set and validate bounded commit enforcement first; do not silently lower the older GPU profile's admission gate |
| Qwen4 released therefore local quants should exist | Official Qwen publisher query still returns HTTP200 and an empty model list at3December01:21IST | Hosted release and local artifact availability differ. [Dated primary-source refresh](docs/model-research/2026-12-02/qwen4.md#3-december-ist-availability-refresh); no local quant or model score invented |

## 10 December additions on expert pruning

| Source | What it reports | What matters on the 3080 | Planned control |
|---|---|---|---|
| [Flint 1.1 REAP50 derivative](https://huggingface.co/anik-jha/Flint-v1.1-8GB-GGUF/blob/da05e329748e8fe11a9a974cb68f3bf4811627ca/README.md) | Retains half the routed experts and lists 6.13 GiB IQ2 and 9.52 GiB Q3 files. With identical IQ2 precision, pruning costs 11 HumanEval+, 53 MBPP+ and 15 LiveCodeBench solves in the author's runs. | The smaller file leaves more memory for cache. The author's data gives a concrete code-quality cost and leaves instruction trees, citations and Hindi identifiers unmeasured. Desktop VRAM occupancy also changes fit. | Pair the intact and pruned IQ2 on fixed local code, six exact source files and a changed rule, with presence penalty tested independently. [Pinned local plan](docs/model-research/2026-12-10/flint11-reap50-and-intact.md) |
| [Half the Experts, All the Code](https://arxiv.org/abs/2607.16721) | The preferred prune strategy differs between Qwen3.6 and Gemma 4. The equal-memory benefit appeared in the smallest quantization regime, and first-shot scores missed some recovery on a repair turn. | Accuracy, access to the right files and the ability to repair a saved edit need their own lower-bit tests. Measurements on the paper's two models do not establish a Flint result. | First grade the original answer, then preserve one separate repair attempt on the same execution feedback. [Flint-specific controls](docs/model-research/2026-12-10/flint11-reap50-and-intact.md) |
