# Gemma 3 12B QAT · next multilingual and visual control

**M49 follows Dory's current loop, source and coding experiments.** It is the smallest remaining source-pinned candidate by the current roster's text file size. The substantially larger dense model is a useful comparison against Olmo 7B and Gemma 3 4B for exact file rules, Hindi and executable code. Google describes 128K combined context, multilingual coverage and image input with generated text output. The local plan starts with short text and verifies vision separately. [Google model card](https://gemma.ai/models/gemma-3/) · [Candidate roster](../../../catalog/candidate-roster-50.json)

## Exact weights and acquisition choice

| Variant | Source and pinned bytes | Access observed on 7 December |
|---|---|---|
| Official Google Q4_0 QAT | `gemma-3-12b-it-q4_0.gguf` at `7929e34ac7c459bbfd1f38d7358e6839f204578b`, **8,074,473,920 bytes**, SHA256 `dd53172ff3a7b1b16c8fb3d944b87f42a6228ff2de3825b8813ae90d988434cd`. [Google weights](https://huggingface.co/google/gemma-3-12b-it-qat-q4_0-gguf) | HF metadata reports a manual gate. Anonymous weight HEAD returns 401. Reuse already available authorized access if present. |
| Unsloth QAT-derived Q4_0 | `gemma-3-12b-it-qat-int4-Q4_0.gguf` at `51e127482ba2d204ff4eaad5ec1a95f852d8f5d4`, **8,074,966,720 bytes**, SHA256 `3bf32871addd1776d80c99c830aac03b2127803868bec94f50b2dd2900d8e78f`. [Unsloth pinned weight](https://huggingface.co/unsloth/gemma-3-12b-it-qat-int4-GGUF/tree/51e127482ba2d204ff4eaad5ec1a95f852d8f5d4) | Public weight HEAD returns 200. Use this separately recorded conversion when the official artifact is inaccessible. |
| Unsloth BF16 projector | `mmproj-BF16.gguf` at the same pin, **854,201,056 bytes**, SHA256 `fcf0cee04a3878ba07db496507458647bc482fcc5adbe1681745d8a428b59709`. [Pinned projector](https://huggingface.co/unsloth/gemma-3-12b-it-qat-int4-GGUF/blob/51e127482ba2d204ff4eaad5ec1a95f852d8f5d4/mmproj-BF16.gguf) | Separate download after the text profile qualifies. Verify exact projector compatibility before awarding a visual score. |

The text-only transfer needs approximately **20.02 GiB** free with the existing reserve. Text plus the BF16 projector needs about **20.82 GiB**. The current **12.53 GiB** excludes inactive weights that still occupy E. Recheck one exact rotation at a time. Reporting the current Dory evidence and adding the two inactive Qwen3 4B Q6 weights to an exact identity and deployment-reference review would recover about 9.58 GiB if all three files qualify. Preserve their reports, source pins and runtimes. The published Qwen3 Instruct and Thinking measurements provide a concrete reason to rotate them for a distinct candidate when needed. [Instruct coding record](../../tasks/2026-12-03-qwen3-dense/qwen3-4b-instruct2507-q6.md) · [Thinking coding record](../../tasks/2026-12-04-qwen3-thinking2507/2026-12-04-qwen3-thinking2507-v0.13.6.md)

## Trial sequence

| Step | Fixed question and model-specific change | Acceptance evidence |
|---|---|---|
| Short text | Qualify the exact `gemma3` header on the proven CPU-only runtime with mmap, a 2K slot and f16. Keep seed, sampler and two short exact prompts fixed. | Exact runtime/template, first visible output, native memory, full event history and clean closure. Size the working-set cap from measured free RAM and page behavior. |
| Sources and code | Replay the six-file linked instructions and frozen TTL/LRU plus an independent normal-editor source question. Inspect the native template before any model-driven action. | Actual tool returns or verified attached text, exact policies and paths, unchanged code evaluated in isolation, explicit absence handling. |
| Long rules | With a fixed slot, compare actual occupied prompts and an edited middle value. Repeat at the next capacity under a new scope. Pair f16 and q8_0 only when the build accepts both types. | Native global/local KV bytes, reused tokens and physical process counters. Require correct typed facts, raw citations and correct omission output. |
| Multilingual and visual | Compare exact Hindi and typed outputs, then the frozen screenshot with and without the pinned projector and image input. Check document-text or amount transcription against the original fixture. | Actual delivered content and deterministic rubric. An image explanation is a visual-input result. |
| Decide | Compare Gemma 3 4B and 12B QAT with the same questions and report remaining gaps. Prefer the larger model only when real code or source fidelity improves enough to justify its memory. | Standalone checklist, matrix rows, provenance, actual model count and retirement decision. |

Google's official and Unsloth's files have different digests and slightly different sizes. Their quality must be measured under their respective artifact identities. Neither downloaded weights nor a rendered tool schema earns a task score.
