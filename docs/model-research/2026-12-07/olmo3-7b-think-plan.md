# Olmo 3 7B Think on the RTX 3080 host

**M48, now response-observed.** Ai2's Think checkpoint adds a separately trained dense reasoning model. Ai2 shares the checkpoint and training recipe, reports differences across coding benchmarks, and configures a 65,536-token window with YaRN, 32 layers and 32 KV heads. Twenty-four layers use sliding attention with a 4,096-token window. That geometry makes it a useful comparison for how a small model handles long rules under a large KV requirement. Report the publisher's broader coding results separately from our local precision and memory trials. [Ai2 model card](https://huggingface.co/allenai/Olmo-3-7B-Think) · [Pinned upstream geometry](https://huggingface.co/allenai/Olmo-3-7B-Think/raw/d97e442d7cc678210054dbcc9b440894d62c89a4/config.json) · [First local trial](../../tasks/2026-12-07-olmo3-7b/olmo3-7b-think.md)

## Why this condition next

Qwen4 has the strongest existing six-file score. Bonsai 2.5 is the compact challenger. Their CUDA lanes retain their recorded recovery conditions. On the bounded CPU path Param-1 repeatedly skipped linked rules. Olmo tests a larger, reasoning-tuned checkpoint on the same literal/coding tasks with lower storage requirements than the other open instruction candidates. NVIDIA's Dory support remains in an open runtime PR and needs a separate build and graph review. Recheck that branch independently before spending disk space on Dory weights. [Current comparison](../../model-comparison.md) · [Dory runtime PR](https://github.com/ggml-org/llama.cpp/pull/30306)

## Artifact and memory choice

The quantizer revision is `d5a1bf052bdb80f09cd79eee4d2037c3f8ced190`. Use IQ4_XS first if the measured space qualifies. It preserves a four-bit variant within the storage available after rotating the report-backed Param-1 Q6 and Sarvam IQ4_XS copies. Prefer the prelisted Q4_K_M if the fresh inventory has the extra capacity. Keep both choices at their exact rules and scores. [Pinned quant files](https://huggingface.co/bartowski/allenai_Olmo-3-7B-Think-GGUF/tree/d5a1bf052bdb80f09cd79eee4d2037c3f8ced190)

| Quant | Bytes | HF LFS SHA256 | Minimum E free with 12.50 GiB reserve |
|---|---:|---|---:|
| IQ4_XS | 4,001,192,896 | `8837762404945879ef3e7379d1f7a8bfc5c6935b581e8f8e31dbd9ac587dcaef` | 16.23 GiB |
| Q4_K_M | 4,471,600,832 | `4a4a31e4dd68e6ad4fdd876605265fadabd72d6b1aeefbe04a01531dbc176126` | 16.67 GiB |
| Q6_K | 5,991,892,352 | `3a0bf0dde48c2e30f7aa92f3c7d52c3949ec0185f689f9acb8886e77d43fbd43` | 18.08 GiB |

At f16, the unwindowed K/V calculation is **512 KiB per token across all layers**, about 1 GiB for 2K or 2 GiB for 4K before backend alignment, layer-specific sliding-window allocation and other buffers. Read actual full-attention and sliding-window allocations separately from mapped weights and private commit. Increase capacity only after a measured load. Use the pinned CPU-only variant with a separate exact argument/admission review against the retained full Windows event interval. The previous Param-1 allocation and timing estimates do not transfer. [Windows CPU condition and incident record](../../tasks/2026-12-07-param1-instruct/param1-q4.md)

### Storage rotation review

The combined old artifacts are **3,737,675,488 bytes**. Stage exact-file retirement after ensuring no inference engine or active deployment profile uses either candidate. Preserve their result files and quant pins before removing weights. At the last measured E free space of approximately 12.89 GiB, that yields roughly 16.37 GiB. IQ4_XS fits if the live check confirms the estimate. The Q4_K_M file requires another 0.30 GiB. [Exact retirement utility](../../../scripts/retire-model-files.ps1)

The two exact-filename removals completed after the dry run and checks of seven active deployment projections. Free space reached **16.34 GiB** before acquisition. The pinned IQ4_XS transfer began with the reserve intact. [Executed rotation receipt](../../../reports/2026-12-07-param1-q6-sarvam-iq4xs-olmo-storage-rotation.json)

| Exact old weight | Completed coverage used for this decision | Remaining work that can be resumed with the pinned source |
|---|---|---|
| `Param-1-2.9B-Instruct-Q6_K.gguf`, 2,353,426,304 bytes at revision `36bfaad11e8c494d982517f48e004de641def42f` | Exact Hindi copy, failed `READY`, two repetitive coding timeouts and 1/6 linked-file reads. The Q4 reference also has a retained editor test. | Longer occupied context, other code and new seeds. Keep the Q4 main reference on disk. [Weight provenance](https://huggingface.co/arunmcops/Param-1-2.9B-Instruct-GGUF/tree/36bfaad11e8c494d982517f48e004de641def42f) · [Per-condition report](../../tasks/2026-12-07-param1-instruct/param1-q4.md) |
| `sarvam-1-IQ4_XS.gguf`, 1,384,249,184 bytes at revision `3bcf10bf1d019a55a8824cb648eb1b990a05ed41` | Three short budgets, four cache placement and precision combinations on 7,642 tokens, and two isolated base-completion code checks. | Broader Indic script checks, physical page residency and a higher-precision comparison. [Weight provenance](https://huggingface.co/bartowski/sarvam-1-GGUF/tree/3bcf10bf1d019a55a8824cb648eb1b990a05ed41) · [Sarvam-1 report](../../tasks/2026-12-07-sarvam1/sarvam1-iq4xs.md) |

## Execution checklist

| Order | Condition | Evidence required |
|---|---|---|
| 1 | Acquire one exact quant under E and read its GGUF header. Compare ordered layer metadata, RoPE, sliding-window pattern and embedded template with the upstream source. | Complete file bytes and SHA256, converter/architecture mapping, offline template differences and fresh disk observation. |
| 2 | First owned CPU response at 2K, f16 RAM cache, two threads, one slot, mmap, no speculative decoding and no context shift. Use the same exact greeting and one short control. Check render and stream separately for reasoning delimiters and visible final. | No CUDA module, relevant RAM/commit minima, distinct weight/KV sizes, startup, authoritatively closed Job and unchanged Windows records. No model-count credit before actual output. |
| 3 | Freeze the same TTL/LRU task and one independent error-handling or multi-file bug. Compare temperature 0, seed 73 with the publisher's temperature 0.6 and top-p 0.95 as a separate arm. Use a realistic output budget that preserves resume evidence. | Strict source contract, unchanged behavior checks and separate reasoning/final time. Record cap/timeout/loop distinctly. Use a second seed only when a complete default response is available. |
| 4 | Check tool-template support. If the pinned template lacks the tool path, try a separately identified template integration. Use separately labelled inline instruction precedence as a fallback diagnostic. | Exact realized file reads and citations, or a clear unsupported/refused disposition. The inline fallback gets no actual-file credit. |
| 5 | Replay 2K and 4K at fixed occupied prompt. Then increase actual input near the first sliding-window boundary in a larger slot. Use cold, exact repeat, middle change and omission plus long beginning/middle/end facts. Compare f16 and q8_0 only after the exact CPU runtime accepts the cache format. | Logical used and reused tokens, allocated global/SWA KV, residency/private commit, changes and omissions, first-visible and whole turnaround. |
| 6 | Use a dedicated normal VS Code window and synthetic project for a greeting, exact attached inputs, model-produced patch and changed-file question. Apply the accepted change only to the owned fixture, then grade in isolation. | Actual editor request and source bytes, exact saved diff and isolated checks. Copilot has its own condition. Record unsupported input types and exact Hindi literal handling separately. |
| 7 | Update per-model setup/pros/cons, configuration rows, current summary and official model-identity inventory. | Exact receipts, tested versus omitted checklist, and verified re-download path before an exact-file rotation. |

The first goal is a usable final and better rule following than the small bilingual control. Bigger output budgets, alternate quantization and GPU placement follow from the observed failure mode and their own resource gates. Tool support and output-budget controls will follow the exact runtime and template capabilities. [Fixture and grading methodology](../../methodology.md)

**Current position.** Steps 1 and 2 delivered the verified artifact and the matched residency pair. The initial unchanged template omitted the standard tool schema. Explicit native reasoning format and budget gave the same capped greeting. Closing an empty thought delivered `READY` in 8.063 s. The 1,024-token Python arms were clipped under both templates. Step 3 is replaying the exact prompt with a larger cap, then step 5 has a prepared 2K occupied-context scope. [Observed reasoning control](../../../reports/2026-12-07-olmo3-7b-think-iq4xs-native-reasoning.json) · [Model results](../../tasks/2026-12-07-olmo3-7b/olmo3-7b-think.md) · [Next Dory build candidate](dory-4b-source-plan.md)
