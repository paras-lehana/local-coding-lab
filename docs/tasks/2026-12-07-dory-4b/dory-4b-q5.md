# NVIDIA Dory 4B Q5_K_M · Windows CPU comparison

**18 December · [Cache clock checks](../../../reports/2026-12-18-ttl-translated-clock.md).** The Q5 CPU cap256 answer passed 12/12 traces and 5/5 clock checks. It rejected Boolean capacity and retained a value with a NaN lifetime. It was the only unfenced implementation among the 20 selected replies. The original 34/34 score stays separate. This was a replay of returned code.

**17 December · protected Hindi filename.** 0 exact, 0 other completed, 6 ungraded. All six loop controls hit their output cap. Compare time to first usable text before extending the allowance.
[Matched user message and per-attempt evidence](../../../reports/2026-12-17-exact-hindi-path-across-models.md)

**16 December.** The exact source-only cache rejects Boolean and float
capacity and honors fractional expiry. It accepts a NaN lifetime and
still returns the stored value after the clock advances.
[Constructor comparisons](../../../reports/2026-12-16-ttl-constructors-across-archive.md)

**16 December. Match the next read-only editor request.** Dory's recorded
384-token answer reached its cap after three correct items. Repeat with the
shared 1,024-token allowance and fresh chat when the exact weight and profile
qualify. [Wire evidence and replay](../../../reports/2026-12-16-continue-matched-read-only.md)

**14 December ? replay the TTL cache at three capacities.**
The exact Q5 reply passed all nine larger-cache checks. Its 16 inserts used
1,264 traced lines at capacity 32 and 16,624 at capacity 512. The separate
NaN result remains a valid failure.
[Per-deployment capacity and behavior results](../../../reports/2026-12-14-ttl-live-capacity-growth-aot.md)

**13 December · verify the existing Continue trial.** The four
attachments reached the model byte-for-byte. Dory identified the active
rule and both falsy-value and unknown-key defects before reaching its
384-token output limit. Its later edit request stopped with zero tool
calls and no changed files. The live editor checklist now reflects these
attempts. [Wire and unchanged workspace evidence](../../../reports/2026-12-13-continue-four-attachment-wire-comparison.md)

**13 December · frozen cache benchmark.** The original Q5 CPU reply
was the only unfenced **34/34** implementation among 57 archived
deployments. It took **211.67 s** and failed the separate NaN case by
retaining the value after elapsed time.
[Cache comparison](../../../reports/2026-12-13-archived-ttl-cache.md)

**13 December · verify the file order in the 525-second archive.** Dory
asked for the root, then the two instruction routers, then the three
policies. Six exact file returns reached acknowledged requests, with three
carried into finished responses. A final-answer grade remains unset after
the deadline. All six paths appeared in the opening question.
[Wire evidence](../../../reports/2026-12-13-file-probe-archived-route-order.json)

**13 December · verify which file returns reached a terminal turn.** In the
original 525-second, two-loop f16 workflow, all six exact tool returns appeared
in requests with a native stream event. Only the root and two instruction
returns appeared before a native finish marker. The last three policy source
returns reached the interrupted request. The archived run remains unscored.
[Exact request and stream review](../../../reports/2026-12-13-file-probe-followup-delivery-controls.json)

**10 December · exact weight retired.** The inactive **3.42 GiB** Q5_K_M file passed a fresh full hash and restore-range check and was removed to stage Sarvam-M. The CPU runtime and measured results remain available. Full workflow completion, the remaining context/tuning arms and the save test need the exact pinned GGUF again. [Retirement and restoration receipt](../../../reports/2026-12-10-dory4b-retirement-for-sarvam-m.json)

Dory is the campaign's **36th response-observed trained identity**. The pinned publisher weight and independent Windows CPU build give this host a way to compare one to four recurrent model passes with the same weights. The first condition returned exact `READY` in **25.407 s**. The linked-instruction and coding comparisons remain open. [First native receipt](../../../reports/2026-12-07-dory-4b-q5-cpu-2k-loop1-per-loop-f16.json) · [Source and test plan](../../model-research/2026-12-07/dory-4b-source-plan.md)

## Exact model and runtime

The publisher Q5_K_M file is **3,673,288,864 bytes**, SHA256 `96080be49ffd67b916018b7bdef8c484762576fb52780e10ab98ac4978a660e0`, from revision `df53755cb8741843af8e019e088819fbef17e29b`. It embeds a **262,144** token trained context, **16 input, 40 recurrent and 16 output blocks**, four KV heads of dimension 256 and a **1,024** token sliding attention window. The artifact defaults to four per-loop passes. NVIDIA's example launches two. The first local comparison explicitly used one. The publisher identifies English text as its supported input and output. [NVIDIA GGUF and license](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-GGUF/tree/df53755cb8741843af8e019e088819fbef17e29b)

Each pair of alternating attention and feed-forward sublayers corresponds to one layer in NVIDIA's 8/20/8 description. The native one-loop measurement confirms 36 attention-bearing layers, nine global and 27 sliding, and the pinned BF16 configuration lists 72 sublayers. [Publisher architecture](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-GGUF#model-summary) · [BF16 configuration](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16/blob/ee517dd388a9b348890ae1e00dacc5eb4d0c750d/config.json) · [Runtime Dory graph](https://github.com/brianchmielNV/llama.cpp/blob/98a74c97ea09ac72f6ceda1559808fc0a2f447ce/src/models/dory.cpp)

The static Windows build uses publisher commit `98a74c97ea09ac72f6ceda1559808fc0a2f447ce`. Its server has SHA256 `ced90791105e4b7031ec5c42fb8408c097a9c1e7f464fdd9c3915501fce0d68a`. The loaded process showed only the reviewed executable and system modules. The first run uses the owned loopback endpoint, one 2K slot, two CPU threads, batch and microbatch 16, f16 CPU K/V, mmap and Flash Attention off. Prompts used temperature 0, seed 73, no prompt reuse and 192 output tokens. The exact WHEA history remained unchanged through owned shutdown. [Static build and imports](../../../reports/2026-12-07-dory-4b-windows-cpu-build.json) · [Exact launch options](../../../reports/2026-12-07-dory-4b-q5-cpu-2k-loop1-per-loop-f16.json)

## Matched loop and cache measurements

| Case | Actual input | First reasoning | First visible final | Result |
|---|---:|---:|---:|---|
| Exact `READY` | 24 | 1.860 s | 25.032 s | Exact final in 25.407 s, 136 output tokens and 5.73 tok/s |
| Exact Hindi path | 64 | 3.688 s | None | 192-token reasoning cutoff in 38.453 s, 5.49 tok/s and no final |

Native 2K allocation was **72 MiB** for nine global layers and **135 MiB** for 27 sliding layers. The sliding arena reserved **1,280 cells** under the tested batch and backend. Peak process residency was **3.08 GiB**, private commit **0.47 GiB** and minimum available host RAM **9.42 GiB**. Load to native readiness took **5.031 s**. The short trials establish these allocations. Occupied context and edited-source retention still require longer requests. [RAM, cache and request timings](../../../reports/2026-12-07-dory-4b-q5-cpu-2k-loop1-per-loop-f16.json)

The request payloads matched byte for byte across the loop profiles. The cache-mode pairs differ in their `recurrent_kv_cache_mode` value. All six Jobs closed with the Windows event inventory unchanged.

| 2K CPU f16 condition | Global KV | Sliding KV | Peak private commit | Exact `READY` total | Hindi path |
|---|---:|---:|---:|---:|---|
| 1 loop, `per_loop` | 72 MiB | 135 MiB | 0.474 GiB | 25.407 s | Reasoning reached cap in 38.453 s |
| 2 loops, `per_loop` | 112 MiB | 210 MiB | 0.695 GiB | 34.453 s | Reasoning reached cap in 51.938 s |
| 2 loops, `last_loop` | 72 MiB | 135 MiB | 0.582 GiB | 37.203 s | Reasoning reached cap in 51.968 s |
| 3 loops, `per_loop` | 152 MiB | 285 MiB | 0.917 GiB | 61.516 s | Reasoning reached cap in 69.219 s |
| 4 loops, `per_loop` | 192 MiB | 360 MiB | 1.137 GiB | 64.453 s | Reasoning reached cap in 84.984 s |
| 4 loops, `last_loop` | 72 MiB | 135 MiB | 0.799 GiB | 39.688 s | Reasoning reached cap in 83.782 s |

`last_loop` saves **115 MiB** of KV versus `per_loop` at two passes. It keeps the same visible English literal and produces seven more output tokens. The raw response changed under the same request. The source confirms that recurrent layers overwrite their current chunk and retain prior tokens' final-loop KV. Use a matched longer file and code test before choosing this cache mode for work. [Two-loop per-loop receipt](../../../reports/2026-12-07-dory-4b-q5-cpu-2k-loop2-per-loop-f16.json) · [Two-loop last-loop receipt](../../../reports/2026-12-07-dory-4b-q5-cpu-2k-loop2-last-loop-f16.json) · [Pinned graph](https://github.com/brianchmielNV/llama.cpp/blob/98a74c97ea09ac72f6ceda1559808fc0a2f447ce/src/models/dory.cpp)

Each added loop in `per_loop` increases native reservation by **115 MiB** in this fixture. Four loops with `last_loop` save **345 MiB** and return exact `READY` with **90** output tokens instead of **149**. Both four-loop arms decode at approximately **2.5 tok/s**. The smaller output explains most of the wall-time difference. All Hindi requests hit the reasoning cap. Use the source and coding cases to evaluate the effect of extra compute and changed attention history on correctness. [Three-loop receipt](../../../reports/2026-12-07-dory-4b-q5-cpu-2k-loop3-per-loop-f16.json) · [Four-loop per-loop receipt](../../../reports/2026-12-07-dory-4b-q5-cpu-2k-loop4-per-loop-f16.json) · [Four-loop last-loop receipt](../../../reports/2026-12-07-dory-4b-q5-cpu-2k-loop4-last-loop-f16.json)

The shipped template serialized a `read_file` schema in the render probe. The default, `none`, `high` and `xhigh` request fields produced identical `/apply-template` bytes for the tested message. `force_nonempty_content` also made no difference in the two tool renders. Actual API behavior still needs separate requests. The shipped template source exposes `enable_thinking`, and the 192-token cap measured above is a total output cap. Recurrent loops and generated reasoning length are independent controls. [Rendered prompt fingerprints](../../../reports/2026-12-07-dory-4b-q5-cpu-2k-loop1-per-loop-f16.json)

## Frozen source workflow at 4K

Dory opened `AGENTS.md` first, then the exact GitHub and Claude routers, then the runtime policy, host note and local override. This delivered **6/6 files** through real native tool calls. Each numbered source response was verified in a subsequent serialized request and backend prompt, with a model stream from that turn. The first three responses finished with tool calls at **630, 1,205 and 1,602** input tokens. Their cache reuse was **0, 0 and 1,314** tokens. The first follow-up explicitly reprocessed its prompt. [Frozen workflow and exact source delivery hashes](../../../reports/2026-12-07-dory-4b-q5-cpu-4k-loop2-linked-files.json)

The fourth request rendered at **2,208** input tokens and reached the **525 s** whole-workflow deadline before completing the final. Scores for typed facts and citations stay open for this condition. This two-loop f16 `per_loop` arm reserved **434 MiB** of KV and peaked at **3.32 GiB** process residency. The next arm caps thinking at 128 tokens per turn and enables full SWA while keeping the same 4K slot and original question. [Deadline and actual cache measurements](../../../reports/2026-12-07-dory-4b-q5-cpu-4k-loop2-linked-files.json)

Full SWA plus the 128-token thinking cap reserved **896 MiB** of KV and avoided the logged full-prompt reprocessing. The four follow-ups reused **785, 1,183, 1,686 and 2,300 tokens**. Dory again received all six distinct files, then reread the last three. It requested further tool calls and the next render reached **4,134** input tokens. The capacity check refused that turn in **516.234 s** before dispatch. Fact and citation grades remain open. This pair measures the combined change. The rendered loop shows that a smaller thinking budget alone does not establish better tool decisions. [Exact nine deliveries and cache evidence](../../../reports/2026-12-07-dory-4b-q5-cpu-4k-loop2-linked-files-budget128-swa-full.json)

The separate final-only replay supplied the actual six file returns from the first workflow, disabled further calls, started with a cold slot and capped reasoning at 128 tokens. It processed **2,208 input tokens** in **264.625 s**, then generated **463 tokens** at **2.60 tok/s**. First visible text came at **313.828 s** and the final at **442.250 s**. The original JSON earned **9/9 typed facts and 8/8 grounded citations**. It preserved the exact Hindi text and reported the absent key as null. All six read paths were listed and the required sort order failed. This condition measures use of supplied tool history. Successful autonomous completion stays open. [Exact replay and grade](../../../reports/2026-12-07-dory-4b-q5-cpu-4k-six-file-final-only.json)

## Frozen Python TTL/LRU

The two-loop Q5_K_M reference saw the unchanged **178-token** question and spent all **1,536** generated tokens in the reasoning field. It reached the output cap after **418.859 s** at **3.80 tok/s** with zero visible code. The Job closed cleanly under the same event inventory. The separate retry uses the same input, model, context, total allowance and sampler with a **256-token reasoning cap**. Until a complete code answer arrives, the behavior score stays empty. [Exact Python reference receipt](../../../reports/2026-12-07-dory-4b-q5-cpu-4k-ttl-lru-reference.json)

The capped arm returned plain Python after **80.328 s** to first visible text and **211.672 s** to final. It used **761** total output tokens and passed **34/34** unchanged isolated checks. The native commands differed by the reasoning-budget flag, and the two serialized request payloads matched exactly. Dory injected the clock, purged expired entries before eviction and returned false and `None` values correctly. The original implementation scans entries on insertion and moves keys in a list, which can make cache operations linear in the number of entries. A separate networkless run of the same source accepts `NaN` as TTL and keeps the entry after the clock advances by 1,000,000 units. The original 34 checks retain their score. [Exact capped code and isolated grade](../../../reports/2026-12-07-dory-4b-q5-cpu-4k-ttl-lru-budget256.json) · [Held-out NaN result](../../../reports/2026-12-07-dory-4b-ttl-lru-nan-diagnostic.json)

The four-loop arm kept the same request and reasoning budget. CPU KV measured **744 MiB** at 4K. First visible text arrived at **134.281 s**. Capture stopped at **159.219 s** with a **208-character** code prefix and no terminal event. The native log's last counter was 309 generated tokens at 2.35 tok/s. Recovery found the same Windows boot and hardware-event history. The process was gone and the Job left no completion receipt. The cause is undetermined and the code is unscored. [Interrupted run evidence](../../../reports/2026-12-07-dory-4b-four-loop-coding-interruption.json)

## Normal VS Code and Continue

| Owned editor step | Actual wire result | Outcome |
|---|---|---|
| Greeting | **467 input tokens**, **85.579 s** wire | Continue displayed exact `READY`. The first load had been refused at 10.645 GiB of available RAM. The fresh admitted attempt had 11.812 GiB. |
| Four attachments | **1,037 input tokens**, **552 reused**, **191.431 s** wire | All four source files arrived byte for byte. Dory identified both Python rule paths and explained false/zero and dropped unknown overrides. At the 384-token cap it stopped while explaining the shallow copy, before the complete mutation, test and source-inventory sections. |
| Edit request | **3,212 input tokens**, 10 tools offered, **1,515** tokens processed before the test window closed | The native log shows cancellation during prefill. No tool call, generated answer or saved patch was collected. The isolated workspace remained byte-identical and both owned resources closed. |
| Same edit request, render-only | **2,023 input tokens** with only `read_file` and `edit_existing_file` | The tool list accounts for **1,189 tokens** in this controlled rendering difference. The actual edit retry should start in a fresh job with that limited tool set. |

The editor runtime used two passes, a 96-token native reasoning ceiling and a 4K slot. Full SWA allocated **896 MiB** of CPU f16 KV. Peak model process residency was **3.77 GiB**, with minimum host available RAM of **6.45 GiB** during the run. The attachment question is a normal Chat request and the edit attempt uses Agent mode. Code acceptance, isolated behavior, changed-file freshness and Copilot remain open. [Normal editor evidence and exact render comparison](../../../reports/2026-12-07-dory-4b-q5-normal-continue.json)

## Next weight precision comparison

The official Q5_K_M keeps `token_embd.weight` and `output.weight` in BF16. The current parsed header measures **1,342,177,280 bytes** for those two tensors together. That explains why the Q6_K community file is smaller than the NVIDIA Q5_K_M. The community quantizer uses stock quantization recipes with importance calibration, and stores Dory's one-dimensional scales in F32. Its reported perplexity and CUDA speed results came from its own calibration and hardware. Compare the complete packages locally. [Quantizer's method and limitations](https://huggingface.co/cloudnathan5/Dory1.0-4B-GGUF#differences-from-nvidias-gguf)

| Same-base community file at `9abcb0453c0382e6852fb57893102a7ed0fe17be` | Bytes | SHA256 |
|---|---:|---|
| `Dory1.0-4B-Q4_K_M.gguf` | 2,431,669,408 | `7c70b0d949722201a5af6bc42c1d2552a300901d93d194f13c3fe1fb1cea3cab` |
| `Dory1.0-4B-Q5_K_M.gguf` | 2,839,303,328 | `fc7cb1b9235f31e4a666b493307cd85e5dea6b3b08d4e746ca0ade766bbe0545` |
| `Dory1.0-4B-Q6_K.gguf` | 3,272,414,368 | `81308c5aeb89403c2f8fbd567788a243835f53e8ff30aa09427af7d040dc204d` |
| `Dory1.0-4B-Q8_0.gguf` | 4,234,892,448 | `9344fa95375c74e433facd7692869cf2906de5b7f5174fa3953fc34f3c95d1b4` |

Open with the matched two-loop CPU f16 recipe. Verify each GGUF's tensor shapes, effective template and loop/cache overrides before recording it. Compare community Q5 and Q6 at the same 256 reasoning-token budget, then Q4 and Q8 if storage permits. Replay TTL/LRU, NaN, the six linked rules and a separate TypeScript or SQLite task. Test actual retention at the same occupied prompt. A CUDA repeat needs its own approved hardware and memory scope. [Pinned quantizer files](https://huggingface.co/cloudnathan5/Dory1.0-4B-GGUF/tree/9abcb0453c0382e6852fb57893102a7ed0fe17be)

An exact 8 MiB Q6 header range matched all **507 tensor names and shapes**, the embedded chat template and the `dory.*` architecture fields. The community file uses Q6_K for the two large tables and F32 for the inspected output scale. The full weight and native replay still need separate verification. [Q6 header receipt](../../../reports/2026-12-07-dory-4b-community-q6-header.json)

## Checklist

| Area | State |
|---|---|
| Identity and runtime | **Verified.** Pinned publisher Q5_K_M, exact header, static binary and observed CPU modules. |
| Short replies | **Measured at one to four loops.** English literal passed across six profiles. The Hindi-path prompt reached the reasoning cutoff in each. |
| Linked instruction files | **Partial.** Both profiles deliver 6/6 exact files, starting at `AGENTS.md`. The reference reached its deadline during reasoning. The tuned arm reread three sources and reached the capacity check. The final-only replay grades 9/9 facts and 8/8 citations, with an unsorted read list failing the strict schema. |
| Executable coding | **Partial.** Two loops and a 256-token cap yield strict Python and 34/34 frozen TTL/LRU checks. The separate NaN case fails. The uncapped arm hit 1,536 tokens in reasoning. The four-loop stream was interrupted before a final. Higher-loop grading and independent coding tasks remain open. |
| Context and cache | **Partial.** Measured global and sliding K/V arenas at 2K and the 115 MiB `last_loop` saving. Occupied context, edits and q8_0 pending. |
| Tuning and model strength | **Partial.** One through four separate-cache passes measured, plus shared cache at two and four passes. Verified effect of a 256-token reasoning ceiling on the frozen Python prompt. Dedicated reasoning-off sampling, higher-loop coding and community Q4 through Q8 remain open. |
| VS Code | **Partial.** Continue displays `READY`, delivers four exact attachments and cuts off partway through the correct bug analysis. The Agent turn reached 1,515 of 3,212 input tokens and saved no change. Retry with the measured smaller tool list in a fresh session. Save, freshness and Copilot remain open. |
| Decision | **In evaluation.** The English reply and small CPU footprint justify continuing. The exact Hindi path and user coding goal remain open. |
