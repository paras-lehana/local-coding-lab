# Sarvam-M 24B · local multilingual control

**17 December · protected Hindi filename.** 1 exact, 1 other completed, 0 ungraded. Thinking off copied the path in 24.09 s. The raw thinking-on reply contained additional text.
[Matched user message and per-attempt evidence](../../../reports/2026-12-17-exact-hindi-path-across-models.md)

**17 December. Rotate the exact IQ2_XS file for the stock Bonsai packing.**
The file's full SHA-256, published revision and restore range were verified
after the paired native coding cases were reported. Removing that one file
freed 6.71 GiB. Higher quant, live editor and held-out tests stay open.
[Exact-file retirement and restore](../../../reports/2026-12-17-sarvam-m-retirement-for-bonsai-stockq2.json)

**17 December. Finish the matched thinking-on coding attempt.** The mode
toggle kept the same files, sampling, output cap and 4K CPU profile. At the
1,200-second deadline, Sarvam-M had emitted 1,779 visible thought characters
with no closing marker or complete code. The off arm's inner fragment still
scores 1/6. Both retain their distinct native results. [Matched thinking test](../../../reports/2026-12-17-sarvam-m-four-attachment-thinking-on.md)

**17 December · complete the four-source coding request.** Thinking off
on IQ2_XS CPU 4K F16 finished the four-source merge in 347.97 seconds.
The reply failed the raw Python syntax check. Its exact inner text
passed 1/6 isolated checks and still performed a shallow copy and dropped
unknown keys. The separate native Hindi literal remains a pass. Q4 and
thinking-on coding, linked rules and saved editor changes remain open.
[Full code and fragment results](../../../reports/2026-12-17-sarvam-m-iq2-four-attachment.md)

**14 December · verified final-start latency.** The unchanged thinking-on
Hindi reply emitted text at **11.94 s**, its correct literal suffix
started at **403.17 s**, and it finished at **417.30 s**. Thinking off
started the exact literal at **10.47 s** and completed in **24.09 s**.
See the paired greeting result and independent field reconstruction.
[Exact stream comparison](../../../reports/2026-12-14-sarvam-m-param2-literal-stream-replay.md)

Sarvam-M is Sarvam AI's instruction-tuned derivative of Mistral Small 3.1 24B Base. It gives the lab a comparison between a multilingual post-training choice and the Mistral Small/Devstral family on the same Windows host. The publisher documents binary thinking for the local checkpoint. Its hosted API labels `low`, `medium` and `high` all enable the same mode. Start with native off/on and matched deterministic sampling before trying the publisher's two temperatures. [Publisher card and sampling](https://huggingface.co/sarvamai/sarvam-m)

| Step | Condition and score |
|---|---|
| First transfer | Verify the exact 7,207,034,944-byte IQ2_XS and retain the 12.5 GiB E: reserve. It needs 19.21 GiB free for a cold transfer. |
| First native comparison | Windows llama.cpp b13016 no-prefetch mmap, one 4K CPU f16 slot, four threads, seed 73 and 512 output tokens. Run identical English and Hindi literal pairs with `enable_thinking` off/on and temperature 0. |
| Publisher sampler | On the same artifact and context, compare temperature 0.2 off and 0.5 on with the deterministic controls. Track first visible answer and marker parsing independently. |
| Real instructions | Supply the exact six frozen sources and grade nine facts, eight citations and the absent field. The inspected Q2 and Q4 chat templates have no native tool syntax. Report any client-mediated file read separately from a supplied-source replay. |
| Coding and languages | Preserve identifiers such as `logs/आज.txt` and test local-language comments without renaming APIs. Use isolated tests for the bilingual Python, TypeScript and SQL tasks. Repeat with the pinned Q4_K_M if space permits. |
| Context and editor | Measure 4K occupancy first and then native repeat, changed-middle rule and omitted-source cases. A saved edit through the dedicated workbench requires actual source delivery and disk evidence. |

The owned LFM3 QAD Job closed before the transfer. Retiring one inactive Dory Q5_K_M file raised E: free space from **15.92 to 19.34 GiB**. Dory's full file hash and pinned restore range were checked before removal. Its outstanding comparisons stay in its model report. [Exact Sarvam weights](../../../reports/2026-12-10-indic-lower-quant-and-patram-artifacts.json) · [Template details](../../../reports/2026-12-10-indic-gguf-template-and-context-preflight.json) · [Dory rotation and restore](../../../reports/2026-12-10-dory4b-retirement-for-sarvam-m.json)

## First native results

Sarvam-M became the 46th checkpoint with a local response. The complete IQ2_XS was SHA-256 verified. At 4K on b13016 with four CPU threads, f16 KV reserved **640 MiB**, the model became ready in **8.25 s**, peak resident memory was **3.50 GiB** and minimum available host RAM was **3.71 GiB**. All four requests finished with a stop and the owned Job closed. [Exact arguments, counters and scores](../../../reports/2026-12-10-sarvam-m-iq2-cpu4k-first.json)

| Prompt | Thinking | Total | Output tokens | Decode | Raw visible answer exact | Publisher suffix exact |
|---|---|---:|---:|---:|---|---|
| English `READY` | Off | 11.33 s | 3 | 0.364 tok/s | Yes | Yes |
| Hindi `logs/आज.txt` | Off | 24.09 s | 6 | 0.367 tok/s | Yes | Yes |
| English `READY` | On | 269.70 s | 90 | 0.344 tok/s | No | Yes |
| Hindi `logs/आज.txt` | On | 417.30 s | 144 | 0.353 tok/s | No | Yes |

Thinking-on streamed the thought segment and answer through the same visible content field. Both replies contained one `</think>` and no `<think>` opener. The publisher's documented split recovered both exact answers. The raw endpoint scores **2/4** and the publisher split is a separate **4/4** diagnostic. The pinned native parser reproduced the exposed closing marker in an offline synthetic stream under `auto`, `none`, `deepseek` and `deepseek-legacy` with the same prompt hash. Switching one of those flags is therefore a poor next fix. Use thinking off for exact output until an explicit client parser or a corrected template is independently verified. File retrieval, instruction precedence and code quality still need tests. [Publisher card](https://huggingface.co/sarvamai/sarvam-m) · [Native parser comparison](../../../reports/2026-12-10-sarvam-m-native-reasoning-format-probe.json)

One eight-second decode window averaged **7,217 bytes/s** of E: reads while the process stayed at 3.50 GiB resident. The volume counter is system-wide and the process's page-fault counter includes soft faults. This sample leaves prefill and other drives unmeasured. Next isolate generation threads (four versus six) and then prefill threads (four versus eight), keeping the weight, context and prompts fixed. The supplied six-file replay, higher precision and editor checks remain open. [Counter window](../../../reports/2026-12-10-sarvam-m-think-on-counter-window.json) · [Offline C++ probe source](../../../scripts/sarvam_m_reasoning_wire_probe.cpp)
