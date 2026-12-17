# Olmo 3 7B Think · first CPU results

**17 December · protected Hindi filename.** 0 exact, 0 other completed, 3 ungraded. Two attempts used all output tokens. The remaining request reached its deadline.
[Matched user message and per-attempt evidence](../../../reports/2026-12-17-exact-hindi-path-across-models.md)

**16 December. Match the next read-only editor request.** The 192-token
response identified the active rule and nested mutation. A shared 1,024-token
allowance tests whether the model can complete the full answer.
[Wire evidence and replay](../../../reports/2026-12-16-continue-matched-read-only.md)

The verified IQ4_XS weight made Olmo 3 7B Think the campaign's **35th response-observed trained identity**. The two short requests streamed actual model text. They reached a 96-token cap at the useful residency setting without a complete answer. The shipped template also omitted an OpenAI `read_file` schema. Those are the first issues to resolve before comparing coding quality. [Matched run evidence](../../../reports/2026-12-07-olmo3-7b-think-iq4xs-cpu-2k-first-pair.json) · [Trial plan](../../model-research/2026-12-07/olmo3-7b-think-plan.md)

## Working-set comparison

Both jobs used the same `b11838-noprefetch-cpu-v1` runtime, two CPU threads, no GPU layers, one 2,048-token slot and RAM f16 K/V. They supplied the same prompts, temperature 0, seed 73, disabled prompt reuse, a 96-token output cap and 55 s per-request deadline with cleanup allowance. Only the process working-set ceiling changed. Both Jobs closed and the complete reviewed Windows event interval was unchanged. [Exact receipt and matched request hashes](../../../reports/2026-12-07-olmo3-7b-think-iq4xs-cpu-2k-first-pair.json)

| Measure | 3 GiB ceiling | 5.5 GiB ceiling |
|---|---:|---:|
| Peak process residency | 3.00 GiB | 4.58 GiB |
| Minimum host RAM available | 7.86 GiB | 7.64 GiB |
| Peak observed process page fault count | 47.32 million | 1.21 million |
| First `content` event on `READY` | 15.375 s | 7.734 s |
| Greeting ending | Deadline after partial stream | 96-token output cap in 30.734 s · 4.13 tok/s |
| Hindi path ending | Deadline after partial stream | 96-token output cap in 37.969 s · 4.03 tok/s |

Both larger-residency streams used the normal `content` field for deliberation and reached the output cap before closing the thought. Neither delivered the requested literal as its final answer. The higher ceiling helps residency and timing on this PC. The Windows counter includes soft faults, so these numbers cannot measure disk reads directly. [Latency, SSE and memory evidence](../../../reports/2026-12-07-olmo3-7b-think-iq4xs-cpu-2k-first-pair.json)

## Model and KV details

IQ4_XS is **4,001,192,896 bytes** from quantizer revision `d5a1bf052bdb80f09cd79eee4d2037c3f8ced190` with SHA256 `8837762404945879ef3e7379d1f7a8bfc5c6935b581e8f8e31dbd9ac587dcaef`. The GGUF uses the `olmo2` loader for the Olmo 3 graph and embeds the byte-exact Ai2 template. It retains the configured **65,536-token** limit and pattern of **24 sliding and eight global attention layers**. Native logs show **3,812.44 MiB** mapped model buffers, **256 MiB** global and **768 MiB** sliding KV in RAM for the tested 2K slot. The observed reservation is **1 GiB** at 2K. The longer configured capacity, high-occupancy retention and physical cache-page growth still require measurement. [Model source](https://huggingface.co/allenai/Olmo-3-7B-Think) · [Verified local allocations](../../../reports/2026-12-07-olmo3-7b-think-iq4xs-cpu-2k-first-pair.json)

The first Windows process inventory check exceeded its prelaunch timeout and started no server. The retry passed a fresh inventory and produced actual streams. The initial template probe rendered identical prompts with and without `read_file`. No actual file call was sent through that template. [CPU setup and tool-format evidence](../../../reports/2026-12-07-olmo3-7b-think-iq4xs-cpu-2k-first-pair.json)

## Native reasoning controls

The same 82-token greeting rendered identically with the default format, explicit `reasoning_format: deepseek` and that format plus `reasoning_budget_tokens: 32`. All three delivered byte-identical `content`, zero separate reasoning characters and the same finish reason of `length` at 96 output tokens. The two explicit requests finished in **30.343** and **31.234 s**. Neither option changed handling by this build and shipped template. [Matched request and output hashes](../../../reports/2026-12-07-olmo3-7b-think-iq4xs-native-reasoning.json)

An alternate template closes an empty thought before decoding. The greeting then returned exactly `READY` in **8.063 s** with two output tokens. The Hindi-path request still failed after spending 96 output tokens in **38.015 s**. The only rendered difference added three tokens, and the original user prompts and sampling stayed identical. [Matched prompt suffix and short results](../../../reports/2026-12-07-olmo3-7b-think-iq4xs-preclosed-short.json)

## Frozen Python TTL/LRU

The stock template reached its **1,024-token output limit** in **307.781 s** on the unchanged TTL/LRU coding question. Native prefill used **227 tokens** and decode averaged **3.56 tok/s**. There were source-like snippets in the incomplete stream, with no standalone `TTLCache` class header or closed thought. The empty-thought template began a fenced implementation, then reached the same cap in **296.235 s** with the fence still open. Both are output-limited and unscored. [Stock cutoff](../../../reports/2026-12-07-olmo3-7b-think-iq4xs-cpu-2k-ttl-stock.json) · [Empty-thought cutoff](../../../reports/2026-12-07-olmo3-7b-think-iq4xs-cpu-2k-ttl-preclosed1024.json)

The attempted **1,792** output allowance failed preflight because 230 rendered input tokens plus the 128-token reserve gave a total of 2,150. A separate verified **1,680** allowance fit in the same 2K slot with the same prompt and sampler. The final used **1,553** output tokens and finished in **421.515 s**. It contained one syntactically valid Python fence surrounded by prose and failed the source-only requirement. The unchanged implementation passed **0/34** isolated checks. [Extended coding, reserve and grade evidence](../../../reports/2026-12-07-olmo3-7b-think-iq4xs-cpu-2k-ttl-preclosed1680-graded.json)

All 34 checks failed at construction because the class omitted the required injected clock. The code uses `time.time()`, never invokes its expiry purge, reinserts linked nodes without detaching them, and reads the eviction key after changing the tail pointer. The isolated traces could not reach those later defects. On the same frozen task, Param-1 Q4 passed 4/34 and Qwen4 Q4 and Bonsai PTQ1_0 passed 34/34 on their separate profiles. [Param-1 report](../2026-12-07-param1-instruct/param1-q4.md#python-ttllru) · [Qwen4 and Bonsai comparison](../../model-comparison.md#7-december--compact-agent-versus-qwen4)

## Supplied-context replay at 1,015 actual tokens

The preclosed template saw the same three-section fixture at **1,015 tokens** for cold, exact repeat and a changed middle value. The cold and edited replies each preserved **7/7** typed values inside a JSON fence, including zero, `false` and the changed region. Both failed the whole-response JSON contract. They prefixed every citation path with `File: `, so the separate fenced diagnosis still matched **0/6** exact citations. The 123-token omission control returned exactly `UNKNOWN`. [Cold, repeat, edit and omission results](../../../reports/2026-12-07-olmo3-7b-think-iq4xs-cpu-2k-1k-context.json)

The cold response took **139.516 s**. The exact repeat reprocessed its entire prompt and exceeded its **90 s** request allowance. The edited prompt used **zero** cached tokens and finished in **136.609 s**. Native logs attributed both reprocessing events to unavailable sliding-window or recurrent cache state. The configured f16 KV stayed at **1,024 MiB** with condition peak residency at **4.58 GiB**. [Native and rubric receipts](../../../reports/2026-12-07-olmo3-7b-think-iq4xs-cpu-2k-1k-context.json) · [llama.cpp SWA design](https://github.com/ggml-org/llama.cpp/pull/13194) · [Checkpoint design](https://github.com/ggml-org/llama.cpp/pull/15293)

Adding only `--swa-full` retained **1,014/1,015** tokens for the exact repeat and **443/1,015** for the changed middle. The repeat delivered first text in **0.375 s** and finished in **44.500 s**. The middle-edit response finished in **95.109 s** and copied the updated region. Cold, repeat and edit each passed seven values inside fences and failed the exact citation syntax. Omission still returned `UNKNOWN`. Native KV and measured peak process residency stayed at **1,024 MiB** and **4.58 GiB** at this 2K slot. Measure allocation again at larger slot sizes. [Full-SWA replay receipt](../../../reports/2026-12-07-olmo3-7b-think-iq4xs-cpu-2k-1k-context-swa-full.json)

Two checkpoints recovered **1,010/1,015** repeat tokens and finished in **42.828 s**, with first text at **1.375 s**. The middle edit lost the cached prefix and took **135.625 s**. Native process residency rose to **5.32 GiB** and the largest logged checkpoint was **379.137 MiB**. The cold fenced object had six exact paths. The repeat and edit both kept seven exact typed facts and added `File: ` to each path. All three still failed the whole-response JSON requirement. Prefer full SWA for this tested 2K edit profile. Checkpoint behavior can still be useful when repeat reuse matters and the full SWA cache at a larger slot exceeds the memory budget. [Two-checkpoint replay](../../../reports/2026-12-07-olmo3-7b-think-iq4xs-cpu-2k-1k-context-swa-checkpoints2.json)

### f16 and q8_0 with Flash Attention enabled

The paired launches changed only K and V cache types. All four request payloads matched exactly across arms. Both used `--swa-full`, one 2K slot and CPU-only execution. Native logs confirmed Flash Attention enabled. Both owned Jobs closed with the full Windows event inventory unchanged.

| Measurement | f16 K/V | q8_0 K/V |
|---|---:|---:|
| Global KV in RAM | 256 MiB | 136 MiB |
| Sliding KV in RAM | 768 MiB | 408 MiB |
| Peak resident process memory | 4.58 GiB | 4.11 GiB |
| Peak private process commit | 1.11 GiB | 0.64 GiB |
| Cold request | 146.172 s | 152.516 s |
| Exact repeat | 44.297 s | 46.375 s |
| Middle edit | 104.203 s | 109.313 s |
| Exact repeat / middle edit reused tokens | 1,014 / 443 | 1,014 / 443 |
| Middle edit exact citations inside the returned fence | 6/6 | 0/6 |

Both arms delivered **7/7** typed facts inside all three fences, included the updated middle value and answered `UNKNOWN` when history was omitted. All six whole replies failed raw JSON. The q8_0 middle-edit reply added `File: ` to each citation path. At this precision and batch size, choose f16 for the measured edit shape when memory permits. The 480 MiB saving is a measured allocator difference. The two process peaks include weights and overhead, and the Windows sampler did not isolate KV pages as the prompt filled. [f16 receipt](../../../reports/2026-12-07-olmo3-7b-think-iq4xs-cpu-2k-1k-context-flash-f16.json) · [q8_0 receipt](../../../reports/2026-12-07-olmo3-7b-think-iq4xs-cpu-2k-1k-context-flash-q8-0.json)

## Actual file return through the manual adapter

The publisher template rendered the manually supplied function schema. The model requested `AGENTS.md` as a JSON array inside a Markdown fence. The exact tag-only parser refused the envelope. The same request produced byte-identical text after an alternate adapter allowed one exact JSON fence. That adapter verified the sole allowlisted file path and delivered the frozen contents. [Exact manual function-call and read receipts](../../../reports/2026-12-07-olmo3-7b-think-iq4xs-manual-file-adapter.json)

With the file returned, Olmo stated `.github/copilot-instructions.md` and `.claude/CLAUDE.md` exactly as object names. It failed the requested array of strings, even after extracting the unchanged fenced JSON. The first tool call took **20.843 s**, and the source answer took **42.907 s** from 357 input tokens. Only `AGENTS.md` was read. The experiment exercised a manual bridge and a single file. Its result leaves the standard six-file and native editor-tool scores open. [Shape and latency evidence](../../../reports/2026-12-07-olmo3-7b-think-iq4xs-manual-file-adapter.json)

The frozen six-file question used that same read-only function format and 433 input tokens. The first request reached its 95 s deadline before returning a complete body. An identical request with 175 s allowed stopped naturally after **101.062 s** and **247 output tokens**. Olmo made **zero actual file reads**, claimed it read `AGENTS.md`, and received credit for **2/9** typed facts and **0/8** grounded citations. It produced a JSON object with the wrong schema. This was a manual adapter result. The stock OpenAI-facing route still lacks the tool schema. [Exact deadline pair and six-file grade](../../../reports/2026-12-07-olmo3-7b-think-iq4xs-six-file-adapter.json)

## Normal VS Code and Continue

The owned editor displayed exactly `READY` in **44.598 s** with an automatic workspace rule. The four-attachment question sent **961 actual input tokens**, including byte-exact Python code, Claude router, active Python instructions and the merge contract. Its response identified the active and superseded paths and recognized mutation of nested inputs. It misdiagnosed the false/zero branch and skipped the unknown-key defect. The source inventory was incomplete when the answer hit the **192-token** output cap after **141.351 s**. The source files retained their original hashes. [Actual wire, attachments and visible response](../../../reports/2026-12-07-olmo3-7b-think-iq4xs-normal-continue.json)

## Checklist

| Area | State |
|---|---|
| Provenance | **Verified.** Exact IQ4_XS bytes, source geometry and embedded template. |
| Short requests | **Measured.** The stock template hit a deadline or cap. The empty-thought variation passed `READY` and failed the exact Hindi path. |
| Real instructions and file tools | **Failed in the six-file manual arm.** Zero actual reads, false `AGENTS.md` claim, 2/9 facts and 0/8 grounded citations. The one-file manual control delivered `AGENTS.md` successfully. Standard native tool support remains unavailable on this runtime/template. |
| Executable code | **Measured for TTL/LRU.** Two 1,024-token cutoffs kept unscored. The complete 1,680-cap replay scored 0/34 and failed source-only output. Other code checks remain open. |
| Context and cache | **Partial.** Measured native 2K global/SWA split, 1,015-input recall, full SWA, two checkpoints and paired f16/q8_0 allocations and outcomes. Larger occupied inputs and physical KV growth remain open. |
| Quantization and tuning | **Partial.** Matched working-set, reasoning-request, template, SWA, checkpoint and KV controls. Larger weight quants exceed current E headroom with the transfer reserve. More CPU threads and alternate sampler are untried. CUDA remains under its recorded recovery hold. |
| Advertised strengths | **Partial.** Thinking template delivered deliberation. Reasoning quality, code and exact Hindi final remain open. This checkpoint processes text. |
| Normal VS Code | **Partial.** Delivered a correct greeting and four verified attachments. The capped response found nested mutation and missed two requested bugs. A saved edit, freshness and Copilot remain open. |
| Decision and reproduction | **Comparator only.** Use this evidence for CPU reasoning, context and routing comparisons. The unchanged Python candidate and six-file workflow fail the user's coding requirements. The pinned inactive weight is eligible for exact storage rotation for Dory. The higher-precision, larger-context, saved-edit, freshness, Copilot and full suite rows remain open. [Exact artifact and run plan](../../model-research/2026-12-07/olmo3-7b-think-plan.md) |

The narrow strength here is typed recall when the client actually supplies the text and leaves enough generation budget. The file tool and coding results do not support using this quant and runtime for autonomous edits. The larger working set reduces paging and f16 full SWA preserves useful prefix reuse. Both observations can guide future profiles even though this checkpoint stays a comparator. [Current model comparison](../../model-comparison.md)

The verified local **4,001,192,896-byte IQ4_XS** file was retired after checking seven deployment projections, the published model report and its exact SHA256. This freed approximately **3.73 GiB**. The report, source pins and runtime remain available for reproducible follow-ups. [Retirement receipt](../../../reports/2026-12-07-olmo-iq4xs-dory-storage-rotation.json) · [Pinned weight for reacquisition](https://huggingface.co/bartowski/allenai_Olmo-3-7B-Think-GGUF/tree/d5a1bf052bdb80f09cd79eee4d2037c3f8ced190)
