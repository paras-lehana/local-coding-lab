# Gemma 3 12B QAT · next multilingual and visual control

**M49 follows Dory's current loop, source and coding experiments.** It is the smallest remaining source-pinned candidate by the current roster's text file size. The substantially larger dense model is a useful comparison against Olmo 7B and Gemma 3 4B for exact file rules, Hindi and executable code. Google describes 128K combined context, multilingual coverage and image input with generated text output. The local plan starts with short text and verifies vision separately. [Google model card](https://gemma.ai/models/gemma-3/) · [Candidate roster](../../../catalog/candidate-roster-50.json)

## Exact weights and acquisition choice

| Variant | Source and pinned bytes | Access observed on 7 December |
|---|---|---|
| Official Google Q4_0 QAT | `gemma-3-12b-it-q4_0.gguf` at `7929e34ac7c459bbfd1f38d7358e6839f204578b`, **8,074,473,920 bytes**, SHA256 `dd53172ff3a7b1b16c8fb3d944b87f42a6228ff2de3825b8813ae90d988434cd`. [Google weights](https://huggingface.co/google/gemma-3-12b-it-qat-q4_0-gguf) | HF metadata reports a manual gate. Anonymous weight HEAD returns 401. Reuse already available authorized access if present. |
| Unsloth QAT-derived Q4_0 | `gemma-3-12b-it-qat-int4-Q4_0.gguf` at `51e127482ba2d204ff4eaad5ec1a95f852d8f5d4`, **8,074,966,720 bytes**, SHA256 `3bf32871addd1776d80c99c830aac03b2127803868bec94f50b2dd2900d8e78f`. [Unsloth pinned weight](https://huggingface.co/unsloth/gemma-3-12b-it-qat-int4-GGUF/tree/51e127482ba2d204ff4eaad5ec1a95f852d8f5d4) | Public weight HEAD returns 200. Use this separately recorded conversion when the official artifact is inaccessible. |
| Unsloth BF16 projector | `mmproj-BF16.gguf` at the same pin, **854,201,056 bytes**, SHA256 `fcf0cee04a3878ba07db496507458647bc482fcc5adbe1681745d8a428b59709`. [Pinned projector](https://huggingface.co/unsloth/gemma-3-12b-it-qat-int4-GGUF/blob/51e127482ba2d204ff4eaad5ec1a95f852d8f5d4/mmproj-BF16.gguf) | Separate download after the text profile qualifies. Verify exact projector compatibility before awarding a visual score. |

The text-only transfer needs approximately **20.02 GiB** free with the existing reserve. Text plus the BF16 projector needs about **20.82 GiB**. E had **12.53 GiB** available at the latest review. The following measured candidates provide a way to qualify the transfer while Dory awaits a new CPU admission window.

## Storage rotation while Dory remains installed

| Exact older variant | Recoverable bytes | Recorded outcome and rationale |
|---|---:|---|
| `Qwen3.5-4B-Q6_K.gguf` | 3,525,956,768 | Ten delivered full-GPU answers, one whole-task pass. The ordinary editor repeated invalid instruction paths. [Standalone model record](../../tasks/2026-12-03-qwen4/2026-12-03-qwen35-4b-v0.13.2.md) |
| `Qwen3-4B-Thinking-2507-Q6_K.gguf` | 3,306,261,632 | A reasoning ceiling delivered TTL/LRU and merge implementations that failed their whole contracts. The lower-memory repeat reached its deadline. [Standalone model record](../../tasks/2026-12-04-qwen3-thinking2507/2026-12-04-qwen3-thinking2507-v0.13.6.md) |
| `Dhir-2B-Q8_0.gguf` | 2,163,767,872 | The Q8 linked-file run filled its 4K slot after six real reads. Q4 remains available for the supported Hindi and file-workflow follow-ups. [Standalone model record](../../tasks/2026-12-02-dhir/2026-12-02-dhir-v0.13.0.md) |

These three files total **8,995,986,272 bytes**. The projected free space is **20.91 GiB** at the reviewed snapshot. Recheck exact resolved paths, full hashes, current deployment references and physical free space before applying. Keep Dory for the outstanding replay, Qwen3-4B-Instruct-2507 for the successful linked-file comparison, and the Qwen4 and Bonsai reference weights. The older models retain their published reports, pinned source revisions and open checklist items. Verify text first. Stage the projector only after a measured text qualification and sufficient disk space.

**Applied on 7 December.** A dry run and the final operation verified the same three full hashes. Nine current deployment projections contained none of the filenames. Measured available space increased from **12.49 to 20.86 GiB**. The pinned Gemma text transfer then started. It requires a full SHA match before header inspection and its separate 2K CPU test. [Exact-file retirement receipt](../../../reports/2026-12-07-gemma3-12b-exact-storage-rotation.json)

**Resume after Dory.** The first resume rejected the remaining HTTP ranges after charging space already allocated to the Windows download file. The corrected check measured all **8,074,966,720 bytes** allocated, with **0 bytes** of additional file allocation needed. It accepted the original 45-range journal with **13.30 GiB** available and kept the **12.5 GiB** reserve. The downloader still reads each unfinished range and checks the complete SHA at the end. [Windows allocated-size API](https://learn.microsoft.com/en-us/windows/win32/api/fileapi/nf-fileapi-getcompressedfilesizew)

**Projector runway.** After qualifying text, the BF16 projector needed about 55 MB more free disk. Reclaimed **66,408,448 bytes** by removing 144 duplicate generated previews whose exact counterparts remain in the published repository. The projector transfer now uses the original source pin and physical-E reserve. [Duplicate preview cleanup receipt](../../../reports/2026-12-07-gemma3-12b-projector-preview-space.json)

## Trial sequence

| Step | Fixed question and model-specific change | Acceptance evidence |
|---|---|---|
| Short text | Qualify the exact `gemma3` header on the proven CPU-only runtime with mmap, a 2K slot and f16. Keep seed, sampler and two short exact prompts fixed. | Exact runtime/template, first visible output, native memory, full event history and clean closure. Size the working-set cap from measured free RAM and page behavior. |
| Sources and code | Replay the six-file linked instructions and frozen TTL/LRU plus an independent normal-editor source question. Inspect the native template before any model-driven action. | Actual tool returns or verified attached text, exact policies and paths, unchanged code evaluated in isolation, explicit absence handling. |
| Long rules | With a fixed slot, compare actual occupied prompts and an edited middle value. Repeat at the next capacity under a new scope. Pair f16 and q8_0 only when the build accepts both types. | Native global/local KV bytes, reused tokens and physical process counters. Require correct typed facts, raw citations and correct omission output. |
| Multilingual and visual | Compare exact Hindi and typed outputs, then the frozen screenshot with and without the pinned projector and image input. Check document-text or amount transcription against the original fixture. | Actual delivered content and deterministic rubric. An image explanation is a visual-input result. |
| Decide | Compare Gemma 3 4B and 12B QAT with the same questions and report remaining gaps. Prefer the larger model only when real code or source fidelity improves enough to justify its memory. | Standalone checklist, matrix rows, provenance, actual model count and retirement decision. |

Google's official and Unsloth's files have different digests and slightly different sizes. Their quality must be measured under their respective artifact identities. Neither downloaded weights nor a rendered tool schema earns a task score.
