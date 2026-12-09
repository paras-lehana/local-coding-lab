# LiquidAI LFM3-1.7B

**Disposition.** The Q4_K_M transfer is queued. Source, weights and expected SHA-256 are pinned. Bounded range reads verified the embedded template and the declared 262,144-token capacity. The model has yet to return a lab reply. [Publisher card](https://huggingface.co/LiquidAI/LFM3-1.7B/tree/f382538cba9c99c6706a608e91c567c7b530b751) · [Official GGUFs](https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/tree/cd0c74c575b5c416f3011b5b4c298077f26ca8c2)

LiquidAI documents 13 short-convolution layers, five local-attention layers and six global-attention layers, and includes Hindi among 16 languages. This 256K text checkpoint targets tools and structured output. The publisher cautions against complex coding agents at this size. On this PC it earns a place only if it can reliably route to exact files, abstain on absent evidence and preserve paths. Use the same frozen coding and saved edit as a boundary check. [Model details and caveats](https://huggingface.co/LiquidAI/LFM3-1.7B#model-details)

| Precision variant | Exact bytes | Expected SHA-256 |
|---|---:|---|
| Q4_K_M | 1,099,627,808 | `3793e1e6e2266919d6e015287221b41100175a98eddaba92e111aed3b05c93c4` |
| QAD Q4_0 | 1,049,615,680 | `43a7d09a0e9cba91b63eb7052488b9564569bddfd65754d2e426465e572a7452` |
| Q6_K | 1,427,638,304 | `54e1bd947c77167823d45bf495f1c3e2d226ca7fb242f83cfa141ee3a6ab55c6` |
| Q8_0 | 1,846,238,496 | `8f6b24182258205e9e01e21f1f24a1f208c1e8115578825d202ce39976af20b6` |

The installed b13016 source includes the `lfm3` architecture. Test native loading and the actual chat template before drawing any compatibility conclusion. A separate NVFP4 file belongs to the publisher's NVFP4 variant. Ampere lacks the Blackwell FP4 path highlighted by the publisher, so Q4_K_M is the first comparison. The LFM Open License v1.0 governs the release. [Runtime source](https://github.com/ggml-org/llama.cpp/blob/fac2b1567e5ad734819fb2d30287d7e64721255d/src/llama-arch.cpp#L2424-L2428) · [Quantization notes](https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF#nvfp4-gguf)

## Deferred tool rendering

An 8 MiB bounded prefix held the Q4 metadata and confirmed that its 12,129-byte chat template is identical to the pinned publisher template. Offline b13016 rendered the same frozen file question in four conditions. Deferring the reader and an unused tool reduced initial prompt text from **2,220 to 1,765 bytes**. A typed reference added only the reader to the tool response with the system prefix unchanged. A text-only search response still withheld the reader. These observations cover rendering. Token savings, tool-use success and cache reuse remain open. [Exact render and GGUF checks](../../../reports/2026-12-09-lfm3-17b-deferred-tool-render.json) · [Liquid AI tool-search documentation](https://docs.liquid.ai/lfm/key-concepts/tool-use#defer-loading-and-tool-search)

The size sweep added only unused synthetic schemas. At **16 tools**, the eager first prompt was **6,133 bytes** and both deferred prompts together were **4,031 bytes**, counting the full search follow-up. At **8 tools**, those two deferred prompts used 306 more bytes than the single eager prompt. Test small and large tool catalogs before choosing defaults. The search turn also has a generation cost, and the byte crossover does not measure model tokens or overall latency. [Five catalog sizes](../../../reports/2026-12-09-lfm3-17b-deferred-tool-render.json)

The b13016 CPU tokenizer counted the same renders from the exact GGUF vocabulary, with no weight tensors loaded. At **3 tools**, eager used 523 initial tokens and the two deferred prompts used 900 tokens combined. At **8 tools**, eager used 903 tokens and the two deferred prompts still used 900. At **16 tools**, eager used 1,511 tokens, against 900 deferred. With six canned file returns, the final-turn prompts were 1,587 and 1,566 tokens for eager and deferred at three tools and 2,575 and 1,566 at 16 tools. All four reserved 1,024 output tokens within the planned 8K slot. The forced transcript established capacity and framing. Live search generation, long-turn cache reuse and accuracy still need measurement. [Exact token counts and request hashes](../../../reports/2026-12-09-lfm3-17b-deferred-tool-token-counts.json)

The queued first CPU run measures the four prompts through the owned server's template and tokenization endpoints. For the model-choice comparison, hold the file fixture, tool catalog, sampling, native context and deadlines constant. Compare eager tools with deferred tools on real file retrieval. Score the final facts and exact read receipts, and measure the search turn cost, total input and cached tokens, first visible text and total completion time. The stable system prefix only creates an opportunity for caching. Native cached-token counts determine whether the server used it.

Queued the four full retrieval arms behind the already-owned Qwen4 context jobs. Each arm has a 1,200-second ceiling, one 8K slot, seed 73 and the same output allowance and source fixture. The 3-tool pair starts eager and the 16-tool pair starts deferred. Only the catalog loading flags differ within a pair. A deferred read requires a successful tool search. The harness only reads exact frozen inputs, and unavailable paths or unsupported tools return errors as evidence. Mock transport tests verified request construction before queueing.

The offline grader waits for the closed retrieval Job. It requires the exact tool-return bytes in a subsequent request with matching native input accounting before awarding a file read or grounded citation. Six simulated cases checked delivery, altered and missing sources, duplicate JSON keys, strict boolean/integer types and incomplete output.

1. Qualify a single 4K CPU slot with exact `READY`, an occupied Hindi path prompt and real memory samples. Verify the prompt render and first visible text with thinking enabled and disabled. Use seed 73 at temperature 0 for the matched control, then the publisher's temperature 0.1, top-k 50 and repeat penalty 1.1.
2. Measure the existing six-file and 12-code suites, preserving source delivery, tool errors and unsupported controls. Test use of the exact active and changed rule, then normal Continue and an isolated grade of the saved source.
3. Measure cold, unchanged, edited and omitted-history cases as actual input grows. Check native cache occupancy, resident working set and recurrent state. Compare the same task with ordinary eager tool schemas and with deferred tools if the installed template and client support both.
4. Rotate through the verified QAD and higher quants with the same prompts and profiling after the baseline's report. A held-out user task and seeds 74 and 75 determine whether useful accuracy survives.

Vision, audio and image output are inapplicable to this text checkpoint. The LFM3 family lists other checkpoints for those modalities. Native, file, coding, occupied-context, precision, editor and held-out trials here are pending.
