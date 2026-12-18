# DeepSeek-R1-Distill-Qwen-14B Q4_K_M on Windows

**18 December · [SQLite comparison](../../../reports/2026-12-18-sqlite-scale.md)**

| Setting | Task | Original rows | Edge rows | Edge names | Scale joint | Scale result | Original seconds |
|---|---|---:|---:|---:|---:|---|---:|
| R1 Distill Qwen 14B | Bookings | 0/20 | 0/5 | 5/5 | 0/4 | Wrong rows | 338.5 |

**17 December · protected Hindi filename.** 0 exact, 0 other completed, 2 ungraded. The 192- and 640-token settings both exhausted their output allowance.
[Matched user message and per-attempt evidence](../../../reports/2026-12-17-exact-hindi-path-across-models.md)

**13 December · unpack the 256-cap TypeScript grade.** The CPU answer
with an 8.5 GiB resident cap passed strict compilation and all four valid
input checks. All 19 invalid-input checks failed, giving 6/26. The
original complete fenced response took 610.484 s.
[Recovered TypeScript checks](../../../reports/2026-12-13-typescript-older-receipt-recovery.md)

A separate owned retry is queued for the exact multi-file prompt and the Hindi literal. It selects an admitted 6.5 to 8.5 GiB working-set ceiling and measures the original literal, a cue at the same 256-token budget, 64 and zero-token cue variants, and an uncapped control at that ceiling. The operating-system, commit and guarded-stop limits are preserved. Keep the resulting performance arm distinct from the earlier 8 and 8.5 GiB admission refusals.

## 10 December isolated grading

The original SQLite and TypeScript replies failed the strict source format. The exact selected SQLite query scored **0/20** and the unchanged fenced TypeScript scored **6/26** using TypeScript **5.9.3**. Both reached all frozen checks. The multi-file and TTL/LRU deadlines remain separate incomplete requests. The native Hindi-budget and higher-residency multi-file retries await fresh RAM admission with the current desktop apps open. [Frozen selections and grades](../../../reports/2026-12-10-three-model-isolated-coding-grades.json)

The first CPU trial uses an **8.5 GiB** process-residency ceiling and a single **4K** slot. The two original requests use their **192-token** allowances entirely in reasoning. The later publisher-style greeting returned `READY` after leading newlines in **140.92 s**. Coding collection has two visible deliveries with format failures and two deadlines. [Original short qualification](../../../reports/2026-12-07-deepseek-r1-distill-14b-q4-k-m-cpu-4k-first-qualification.json) · [First visible greeting](../../../reports/2026-12-10-deepseek-14b-ws8p5-visible-greeting.json)

## Why this model

The exact DeepSeek and Qwen2.5-Coder 14B Q4 files differ by **288 bytes**. Both use the Qwen2 graph with **48 blocks** and **eight KV heads**. This gives us a close storage and CPU comparison between a reasoning-distilled checkpoint and a coding-instruction checkpoint. Training, quantizer and chat template differ. Compare prompt delivery, final code and rule enforcement before choosing a default. [Dense 14B experiment plan](../../model-research/2026-12-07/dense14b-coding-and-reasoning-plan.md) · [DeepSeek publisher card](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B)

## Exact artifact and first profile

The Unsloth GGUF is **8,988,109,984 bytes** at revision `7b05b58b41f623e66fc74cd27b35475267b2f3e3`. Its verified full SHA256 is `67a7933cf2ad596a393c8e13b30bc4da2d50b283e250b78554aed18817eca31c`. The file has **579 tensors** and advertises **131,072 tokens** in its header. The trial qualifies one 4,096-token slot. It uses `b11838-noprefetch-cpu-v1`, two CPU compute and batch threads, a 16-token batch, mmap and f16 KV on CPU. No CUDA model or KV placement is used. [Pinned GGUF](https://huggingface.co/unsloth/DeepSeek-R1-Distill-Qwen-14B/tree/7b05b58b41f623e66fc74cd27b35475267b2f3e3)

| First profile observation | Result |
|---|---|
| Startup | Ready in **6.938 s**. The owned Job closes with the same reviewed Windows events. |
| Greeting | **10 input tokens**, 192 generated, **97.172 s**, **2.03 tok/s** native decode. It reaches the output cap before sending any answer text. |
| Hindi path | **78 input tokens**, 192 generated, **114.063 s**, **1.88 tok/s**. It also reaches the output cap in reasoning. |
| RAM | **768 MiB** native CPU KV, **8.50 GiB** observed peak residency, **0.93 GiB** peak process private commit and at least **3.71 GiB** sampled available host RAM. |
| Effort and tools | The default, `none`, `high`, `xhigh` and tested tool variants render the same bytes. The effective prompt ends at the native assistant marker, and the test `read_file` schema is absent. The server still parses generated thinking into its own channel. |

The matched greeting changes only the requested **16-token reasoning budget**. The native sampler activates that budget, forces the end of thinking and completes the forced sequence. Visible text starts at **13.843 s**. It continues with meta-analysis of the prompt in the answer channel, and reaches the same 192-token total in **105.593 s** with no exact `READY` final. The setting changes channel allocation. This trial shows no practical greeting improvement. DeepSeek's publisher recommends a separate user-only, temperature 0.6 arm with an explicit thinking start. [Native cap evidence](../../../reports/2026-12-07-deepseek-14b-q4-greeting-native-cap-16-ws8p5-s73.json) · [Publisher sampling guidance](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B#usage-recommendations)

Both stock assistant-continuation modes parse but add extra thinking tags to the served greeting. The reviewed harness stops before inference for that condition. A separate pinned Jinja override changes only the final generation branch, so its rendered prompt can be checked against the original user bytes plus a single `<think>` start. [Stock renderer control](../../../reports/2026-12-07-deepseek-14b-q4-greeting-publisher-ws8p5-s73.json)

### Publisher-prompt result

The stock assistant-continuation variants inserted extra thinking tags, so neither sent a native request. A separately pinned template changes only the opening of the generated assistant turn. The preflight verified the original user text and exactly one thinking start. With temperature 0.6 and seed 73, the native request had 12 input tokens and used all 192 output tokens in **92.000 s**. It returned no visible final. The owned Job closed with the same Windows events, and sampled RAM stayed at or above **7.13 GiB available**. The fixed render verified prompt delivery. A bounded publisher-style arm and the frozen coding questions are still pending. [Stock render capture](../../../reports/2026-12-07-deepseek-14b-q4-greeting-publisher-ws8p5-s73.json) · [Pinned-template request](../../../reports/2026-12-07-deepseek-14b-q4-greeting-publisher-ws8p5-s73-template.json)

**10 December · first visible answer.** The **6 GiB** arm activated its 256-token reasoning budget and reached its 600-second deadline. The last native counter showed **152 generated tokens** at **0.25 tok/s**, with reasoning on the stream and no visible reply. The **8.5 GiB** arm used the same publisher render without a reasoning cap. It reached `stop` with `READY` after two leading newlines in **140.92 s**, using **295 output tokens** at **2.13 tok/s**. The raw literal check fails and the whitespace-trimmed check passes. Both Jobs closed cleanly. The second arm qualifies as an observed model reply and the Hindi literal is next. Available RAM and commit are sampled independently before each launch. [6 GiB deadline](../../../reports/2026-12-10-deepseek-14b-ws6-capped-greeting-deadline.json) · [8.5 GiB visible greeting](../../../reports/2026-12-10-deepseek-14b-ws8p5-visible-greeting.json)

**10 December · Hindi literal.** At **8.5 GiB** the sampler exhausted the 256-token reasoning allowance and forced the transition into visible output. The visible text continued discussing alternatives and included the exact path within a longer passage. It exhausted the **640-token** total limit in **302.17 s** without a completed exact answer. The Job closed cleanly and the TTL/LRU case started. [Hindi output-limit receipt](../../../reports/2026-12-10-deepseek-14b-ws8p5-hindi-output-limited.json)

The follow-up keeps the same **80-token** Hindi render, sampling, output allowance and **8.5 GiB** ceiling. Its first arm adds only a short cue to switch to the requested final-answer format when the reasoning budget is exhausted. Further arms try the same cue at 64 and zero reasoning tokens, plus the uncapped publisher control. The owned server rendered all four to the same initial tokens. The cue adds 21 tokens before the forced closing tag if the sampler invokes it. These are queued completion tests. [Wire and render preflight](../../../reports/2026-12-10-deepseek-hindi-budget-cue-preflight.json) · [Pinned runtime sampler schema](https://github.com/ggml-org/llama.cpp/blob/4231b23dc2c46661d01157aac5245bdcf03ce4b1/tools/server/server-schema.cpp#L367-L380)

**10 December · frozen TTL/LRU.** The first coding case used **157 input tokens**, a **256-token reasoning cap** and a **2,048-token output allowance**. Native logs confirmed a forced thinking closure. Visible text started at **151.11 s** and continued discussing implementation choices through the **1,200 s** deadline. No Python implementation arrived. The last native counter showed **1,947 generated tokens** at **1.65 tok/s** cumulative decode, with **0.81 tok/s** over its last reported three-second window. There is no behavior grade. The single 4K slot allocated **768 MiB** of f16 KV on CPU. The process peaked at **8.50 GiB** resident and available host RAM reached a sampled low of **3.68 GiB**. The owned Job closed and the SQLite case began at the same 8.5 GiB ceiling. [Exact TTL/LRU outcome](../../../reports/2026-12-10-deepseek-14b-ws8p5-ttl-capped-closed.json)

**10 December · frozen SQLite.** The same CPU profile received **103 input tokens** and completed in **338.53 s** and **686 generated tokens**. The reply contains deliberation and a literal `</think>` before its query, so the original SQL-only format fails. The query's running minimum retains the first start across disjoint intervals, and it emits a row for each valid input. On two bookings `[1,2)` and `[3,4)` for the same resource, the source predicts `[1,2)` and `[1,4)`. This is a hand trace. The exact unchanged suffix passed **0/20** frozen checks in isolation. [Exact query selection and trace](../../../reports/2026-12-10-deepseek-14b-ws8p5-sql-capped-source-review.json)

**RAM after closure.** At the TTL/LRU and SQLite handoffs the two owned processes had exited, and available RAM rose by **8.50** and **8.56 GiB** before the next launch. Both preceding process samples were **8.50 GiB** resident. Sample intervals were about 26 seconds. Windows file and standby caches and other activity contribute to the differences. [Handoff evidence](../../../reports/2026-12-10-deepseek-14b-ram-between-jobs.json)

**10 December · frozen TypeScript.** The unchanged 8.5 GiB profile completed in **610.48 s** using **178 input and 1,251 output tokens**. The original text contains discussion, a thinking tag and a code fence, failing the source-only contract. The selected code calls `Number.isInteger` and accepts values above `Number.MAX_SAFE_INTEGER`. It returns full error messages in place of field names and omits exports. These are source findings. With TypeScript 5.9.3, the unchanged fence passed **6/26** frozen checks in isolation. The final multi-file request started at **6 GiB** after **12.37 GiB** was available before load, below the **12.50 GiB** admission for 8.5 GiB. [TypeScript evidence](../../../reports/2026-12-10-deepseek-14b-ws8p5-ts-capped-source-review.json)

**Six-GiB multi-file telemetry.** Three read-only samples during the same owned request show **433,091–492,067** process page faults per second, roughly two logical cores busy and zero measured reads on the physical disk containing E. This is consistent with a large share of faults being resolved in RAM in those windows. The counters cover different scopes and cannot establish the full-run cause. Repeat the same frozen prompt at **8.5 GiB** if fresh admission permits. The matched repeat is queued after the isolated grading lane. It requests **8.5 GiB**, or uses **8 GiB** when that preserves the four-GiB admission margin. Both require 12 GiB available commit. [Counter evidence](../../../reports/2026-12-10-deepseek-14b-ws6-page-counter-samples.json) · [Windows working-set behavior](https://learn.microsoft.com/en-us/windows/win32/memory/working-set)

**10 December · multi-file deadline and handoff.** The admitted **6 GiB** profile used **228 input tokens** and produced **285 generated tokens** at **0.25 tok/s** by the last native counter. First visible prose arrived at **1,089.45 s** after the forced thinking close. Neither implementation arrived before the **1,200 s** cutoff. Collection closed with two complete format-failing replies and two deadlines. Both completed replies have isolated grades. LFM3 has qualified on CPU. [Multi-file deadline](../../../reports/2026-12-10-deepseek-14b-multi-file-capped-closed.json) · [LFM3 result](../../../reports/2026-12-10-lfm3-q4-cpu2k-first-qualification.json)

## Checklist

| Area | Status |
|---|---|
| Identity and provenance | **Done for Q4.** Publisher card, exact artifact, full SHA, complete header, template render, native arguments and loaded CPU module proof are recorded. |
| Short-request qualification | **Partial.** The default replies, 16-token native budget and 192-token publisher-style arm reach their output limits without an exact greeting. The larger publisher-style arm returns whitespace-trimmed `READY` within 600 s. The exact warm repeat and Hindi completion remain open. |
| Instructions and actual files | **Pending.** The tested native prompt omits the file tool schema. Test allowlisted source returns and ordinary VS Code attachments under a separate profile. |
| Executable coding | **Partial.** The 8.5 GiB TTL/LRU run reached its deadline without source. SQLite delivered a query with a source-reviewed interval error and failed strict format. TypeScript also completed with source-level contract violations. The 6 GiB multi-file arm reached its deadline before either file. The isolated SQLite grade is 0/20 and the TypeScript grade is 6/26. The matched multi-file retry still requires fresh admission. |
| Context and memory | **Partial.** A measured 4K f16 allocation and host sample exist. Larger actual inputs, explicit reuse/edit/omission and a q8_0 comparison remain open. |
| Precision and reasoning | **Partial.** The tried effort labels yield identical prompts. The native 16-token cap is verified and shifts reasoning-like prose into the visible response. The exact publisher prompt uses the 192-token budget entirely in reasoning. Compare bounded thinking, code outcomes and Q6 on matched inputs. |
| Advertised strengths | **Partial.** Hindi reasoning is visible, with no final path. Measure multilingual fidelity, long reasoning and final answer correctness. This is a text checkpoint. |
| Live VS Code | **Pending.** Use the owned synthetic workspace, exact bytes, normal analysis, a saved edit and freshness. |
| Decision and reproducibility | **Keep as a comparison profile.** The first workload confirms service and reasoning delivery, while practical completion and coding quality remain open. Retain all original evidence. |
