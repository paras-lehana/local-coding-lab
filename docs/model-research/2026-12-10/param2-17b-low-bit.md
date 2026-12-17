# BharatGen Param2-17B-A2.4B-Thinking

**17 December · protected Hindi filename.** 0 exact, 0 other completed, 2 ungraded. Both user-only requests reached the token cap. The separate system-message control has a different input.
[Matched user message and per-attempt evidence](../../../reports/2026-12-17-exact-hindi-path-across-models.md)

**14 December · verify all twelve archived literal responses.** Only
the publisher-sampled Hindi-on request produced an exact raw final.
It started that final at **20.20 s**, used a separate reasoning field
and stopped at **20.69 s**. The explicit-system greedy arm went **0/4**
and improved normal finishes to **3/4**. Keep the sampled Hindi result
as a candidate for held-out testing. [Exact stream comparison](../../../reports/2026-12-14-sarvam-m-param2-literal-stream-replay.md)

The two follow-up Jobs used the same Q2_K, seed, 4K native command and four prompts. The first added the publisher's example system message and kept greedy sampling. The second kept that message and changed to temperature **0.7**, top-k **50** and top-p **0.9**. Both retained the 512-token total output ceiling. [Publisher inference recipe](https://huggingface.co/bharatgenai/Param2-17B-A2.4B-Thinking#-model-inference)

Q2_K is the 45th distinct checkpoint with a local response. All four first-pass English and Hindi literal checks failed. The short screen measures this conversion and runtime with deterministic sampling. It leaves the publisher's native-precision quality, code and more realistic multilingual tasks open.

After the eight explicit-system and sampled requests closed, the exact inactive Q2_K weight passed its full local hash and immutable restore range and was rotated for Inkling Mini. The Q3_K_M, code and file-grounding comparisons remain pending. [Exact rotation and restore source](../../../reports/2026-12-10-inkling-exact-rotation-and-flint-admission.json)

## First test on the RTX 3080 PC

| Configuration | Observed |
|---|---|
| Weight | Exact Q2_K, 6,465,181,056 bytes, full SHA-256 verified |
| Architecture | `bailingmoe2`, 64 routed experts, six active routed experts and two shared experts. GGUF declares 32,768 context. |
| Execution | Windows llama.cpp b13016 no-prefetch, mmap, CPU only, four threads, one 4,096-token slot, f16 K/V, Flash Attention off |
| Memory | 168 MiB reserved CPU K/V, 3.50 GiB peak resident, 0.32 GiB peak private, 3.49 GiB minimum available RAM |
| Startup and closure | Ready in 4.52 s, owned Job closed with unchanged monitored events |

| Short request | Thinking | Wall | First visible | Outcome |
|---|---|---:|---:|---|
| Exact `READY` | Off | 43.78 s | 1.39 s | Restated the instruction in bold and used all 512 tokens. |
| Exact `READY` | On | 3.99 s | 1.24 s | Stopped after 20 tokens. Visible content contained thought markers and no exact greeting. |
| Exact Hindi path | Off | 38.45 s | 2.95 s | Repeated numbers and used all 512 tokens. |
| Exact Hindi path | On | 34.11 s | 3.86 s | Repeated whitespace after an exposed marker and used all 512 tokens. |

The native renders differ by six tokens for both tasks when `enable_thinking` changes. All four replies had an empty separate reasoning field. Visible markers alone cannot establish correct reasoning extraction. The initial 4.5 GiB profile had independently deferred before launch with 8.17 GiB available RAM. [Closed responses and measurements](../../../reports/2026-12-10-param2-q2-cpu4k-literal-first.json) · [First capacity refusal](../../../reports/2026-12-10-param2-q2-weight-verified-preload-capacity.json)

## Next controls

| Paired request | User only, greedy | Explicit system, greedy | Explicit system, publisher sampler |
|---|---|---|---|
| English off | 43.78 s, length, wrong | 34.50 s, length, wrong | 63.81 s, length, wrong |
| English on | 3.99 s, stopped, wrong | 15.23 s, stopped, wrong | 16.14 s, stopped, wrong |
| Hindi off | 38.45 s, length, wrong | 6.36 s, stopped, wrong | 40.42 s, length, wrong |
| Hindi on | 34.11 s, length, wrong | 21.58 s, stopped, wrong | **20.69 s, stopped, exact** |

With explicit system text, both thinking-on prompts produced separate reasoning in both sampling arms. The original user-only requests produced none. Native memory stayed at **168 MiB** of f16 K/V and **3.50 GiB** peak working set. The publisher sampler improved the raw score to **1/4** for seed 73 and tended to use more output in the other cases. A single literal gain is too small to rank the higher-sampling profile for coding. [Exact matched results](../../../reports/2026-12-10-param2-q2-explicit-system-sampler.json)

1. Confirm the one matching Hindi result across held-out inputs and seeds, with the same system-plus-user shape and separate raw and parsed grades. [Publisher inference examples](https://huggingface.co/bharatgenai/Param2-17B-A2.4B-Thinking#-model-inference)
2. Repeat with the same converter's pinned Q3_K_M if the matched cases and storage fit. Use four-language preserved-identifier tasks and the six-file fact/citation benchmark to check whether improvements transfer. A higher-precision artifact by a different converter adds a conversion variable. [Exact Q3 and Q4 alternatives](indic-compact-and-document-alternatives.md)
3. Keep occupied context, TypeScript/SQLite, tool correctness, saved VS Code edit, held-out seeds and retirement review open. The current result establishes a local response and a failed qualification for routine exact instructions.

The publisher model is publicly listed and gates unauthenticated raw downloads. Direct requests for the pinned template, token configuration and generation configuration returned HTTP 401. The public card shows the example system prompt and sampling values. The visible publisher template and local rendered messages share the role and EOS delimiters. A byte-identical comparison to the pinned upstream files is still unverified. [Source listing](https://huggingface.co/bharatgenai/Param2-17B-A2.4B-Thinking/tree/a49618234cc317129db8c77778973d3b2bb0d6d1) · [Visible publisher template](https://huggingface.co/bharatgenai/Param2-17B-A2.4B-Thinking/blame/main/chat_template.jinja)
