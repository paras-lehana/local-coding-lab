# LiquidAI LFM3-1.7B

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
