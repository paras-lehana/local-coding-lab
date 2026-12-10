# BharatGen Param2-17B-A2.4B-Thinking

Two follow-up Jobs are queued with the same Q2_K, seed, 4K native command and four prompts. The first adds the publisher's example system message. The second keeps that message and changes to the example temperature **0.7**, top-k **50** and top-p **0.9**. Each preserves the 512-token total output ceiling. [Publisher inference recipe](https://huggingface.co/bharatgenai/Param2-17B-A2.4B-Thinking#-model-inference)

Q2_K is the 45th distinct checkpoint with a local response. All four first-pass English and Hindi literal checks failed. The short screen measures this conversion and runtime with deterministic sampling. It leaves the publisher's native-precision quality, code and more realistic multilingual tasks open.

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

1. Compare the pinned upstream and GGUF prompts, including the system message, thought marker and EOS IDs, with the serialized local request. The publisher shows the same chat delimiters and a system-plus-user example. Test the unchanged greeting and Hindi prompts with an explicit system message, the publisher's sampled example and the same deterministic control. Score literal matches on the raw final and preserve any post-parse result separately. [Publisher inference examples](https://huggingface.co/bharatgenai/Param2-17B-A2.4B-Thinking#-model-inference) · [Publisher Jinja](https://huggingface.co/bharatgenai/Param2-17B-A2.4B-Thinking/blob/main/chat_template.jinja)
2. Repeat with the same converter's pinned Q3_K_M if the matched cases and storage fit. Use four-language preserved-identifier tasks and the six-file fact/citation benchmark to check whether improvements transfer. A higher-precision artifact by a different converter adds a conversion variable. [Exact Q3 and Q4 alternatives](indic-compact-and-document-alternatives.md)
3. Keep occupied context, TypeScript/SQLite, tool correctness, saved VS Code edit, held-out seeds and retirement review open. The current result establishes a local response and a failed qualification for routine exact instructions.

The publisher model is publicly listed and gates unauthenticated raw downloads. Direct requests for the pinned template, token configuration and generation configuration returned HTTP 401. The public card shows the example system prompt and sampling values. The visible publisher template and local rendered messages share the role and EOS delimiters. A byte-identical comparison to the pinned upstream files is still unverified. [Source listing](https://huggingface.co/bharatgenai/Param2-17B-A2.4B-Thinking/tree/a49618234cc317129db8c77778973d3b2bb0d6d1) · [Visible publisher template](https://huggingface.co/bharatgenai/Param2-17B-A2.4B-Thinking/blame/main/chat_template.jinja)
