# Dense 14B coding and reasoning comparison

After Gemma 3 12B, test **Qwen2.5-Coder-14B-Instruct** (M36). It answers the original request for the 14B coder and provides a direct scale comparison with the measured Qwen2.5-Coder-7B. Use **DeepSeek-R1-Distill-Qwen-14B** (M41) next for the reasoning comparison. Their pinned Q4 files differ by just **288 bytes**, so any result should be judged on delivered files, final code, and time spent in reasoning. Their template, training and quantizer can each change behavior. Both are text models. [Qwen publisher card](https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct) · [DeepSeek publisher card](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B) · [Campaign roster](../../../catalog/candidate-roster-50.json)

## Transfer order and space

| Exact weight | Bytes | Minimum free with transfer reserve | Expected SHA256 |
|---|---:|---:|---|
| Qwen official `qwen2.5-coder-14b-instruct-q4_k_m.gguf` | 8,988,110,272 | 20.88 GiB after rounding up | `c1e659736d89ac1065fb495330fb824d94001974a4bfa78e7270e43476a8d940` |
| Qwen official `qwen2.5-coder-14b-instruct-q6_k.gguf` | 12,124,683,712 | 23.80 GiB after rounding up | `302a079369ad8b66c8e8ec1bfa62d109c64d8015e9bfd52d9c6cf4c6c9f36b5f` |
| Unsloth `DeepSeek-R1-Distill-Qwen-14B-Q4_K_M.gguf` | 8,988,109,984 | 20.88 GiB after rounding up | `67a7933cf2ad596a393c8e13b30bc4da2d50b283e250b78554aed18817eca31c` |
| Unsloth `DeepSeek-R1-Distill-Qwen-14B-Q6_K.gguf` | 12,124,683,424 | 23.80 GiB after rounding up | `278c3d9ff5710f9e54db3b09dff5aa7c3f969526241284e36a1eb73119b30d2d` |

The Hugging Face metadata confirms both monolithic files at each pinned revision. Download one file at a time and verify its whole SHA. The Q4 and Q6 series use their respective pinned converter repositories. The Q4 needs about 8.37 GiB for weights alone, so first measure a CPU profile. A mixed CUDA placement requires its own recovery review and headroom check before loading it. Reclaim only an inactive file with a finished report and exact reacquisition evidence. [Qwen pinned files](https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct-GGUF/tree/d0a692ef765eefbf2fabb130b3cb2e8917e3d225) · [DeepSeek pinned files](https://huggingface.co/unsloth/DeepSeek-R1-Distill-Qwen-14B-GGUF/tree/7b05b58b41f623e66fc74cd27b35475267b2f3e3)

## Run order and evidence

| Step | Procedure | Decide from |
|---|---|---|
| 1. Fit and render | Start with the existing verified CPU runtime, a single 4K slot, f16 cache and mmap. Measure the actual model buffers, working set, available RAM, literal greeting, Hindi path and startup. Render the lead rule, a file tool and a real tool-return message before offering tools. Confirm the supported reasoning fields and effective output budget. | Valid original request, native token counts, placement, complete wire response and owned process closure. A render or transfer earns no quality score. |
| 2. Same tasks across families | Replay six linked files, an unavailable source, Python TTL/LRU with the separate NaN check, TypeScript validation, SQL islands and the two-file money fix. Use the exact frozen fixtures and compare Q4 to the earlier 7B code results. For DeepSeek, pair default and evidenced capped reasoning under the same total output budget. | Exact grounded paths and facts, raw format, isolated behavior, any missing finals, prefill, reasoning and visible output times. Count duplicate reads and invented reads separately. |
| 3. Context and native tools | Hold 4K capacity while changing occupied input and including the exact update and omission cases. Pair f16 and q8_0 only after support is observed. Move to 8K and 16K in fresh conditions, followed by 32K and higher once real prompt and tool reserves fit. | Beginning, middle and end retention, actual serialized history, repeat reuse and freshness. Verify the 14B build's context and template before using a higher advertised window. |
| 4. Normal editor and precision | In a dedicated VS Code workspace, verify source bytes, request a patch, save the exact reviewed edit, test it independently, and ask about a changed file and older chat marker. At Q6 replay the same core file/coding cases with the matched runtime settings. | Saved behavior and citations have priority over throughput. Retain the Q4/Q6 difference and the useful observed best settings, together with the larger precision's memory cost. |

The primary decision is whether either 14B model improves the exact instruction and code outcomes already measured on Qwen4, Bonsai or compact candidates. Record every blocked or untried condition in the model report and the ledger. A successful short reply advances observed identity coverage. Complete editorial and isolated test evidence before changing the selection.
