# Gemma 3 12B QAT-derived Q4_0 on Windows

**17 December · protected Hindi filename.** 3 exact, 0 other completed, 0 ungraded. All three CPU memory profiles returned the exact filename, in 8.99 to 34.52 s.
[Matched user message and per-attempt evidence](../../../reports/2026-12-17-exact-hindi-path-across-models.md)

**16 December. Match the next read-only editor request.** The original stream
interrupted with three correct items. It reversed the falsy-value rule. The
new comparison uses the same four file bodies and 1,024 output tokens.
[Wire evidence and replay](../../../reports/2026-12-16-continue-matched-read-only.md)

Gemma 3 12B is the campaign's **37th response-observed identity**. The Windows CPU tests returned exact `READY` and copied `logs/आज.txt` at all three residency settings. The 8.5 GiB ceiling improved Hindi decode from **0.25 to 2.12 tok/s**, with the same native arguments and requests. [First native text result](../../../reports/2026-12-07-gemma3-12b-qat-cpu-2k-short.json) · [Storage and trial plan](../../model-research/2026-12-07/gemma3-12b-qat-plan.md)

## Exact scope

The verified Unsloth artifact is `gemma-3-12b-it-qat-int4-Q4_0.gguf` at revision `51e127482ba2d204ff4eaad5ec1a95f852d8f5d4`. Its size is **8,074,966,720 bytes** and SHA256 is `3bf32871addd1776d80c99c830aac03b2127803868bec94f50b2dd2900d8e78f`. The header contains **48 blocks**, **626 tensors**, **eight K/V heads**, a **1,024-token sliding window** and a model context limit of **131,072** tokens. The test uses the pinned `b11838-noprefetch-cpu-v1` runtime, one 2K slot, two threads, 16/16 batches, mmap and CPU f16 KV. No projector was loaded. [Pinned artifact](https://huggingface.co/unsloth/gemma-3-12b-it-qat-int4-GGUF/tree/51e127482ba2d204ff4eaad5ec1a95f852d8f5d4) · [Google model card](https://gemma.ai/models/gemma-3/)

| CPU 5.5 GiB residency cap | Result |
|---|---|
| Load to readiness | **7.359 s**. Full Windows Job closure verified. |
| Greeting | Exact `READY` in **9.359 s**, first visible text at **5.828 s**. |
| Hindi path | Exact `logs/आज.txt` in **34.516 s**. The native decode average was **0.254 tok/s**. |
| Native and host memory | **7,694.64 MiB** mapped model. CPU KV arenas are **128 + 400 MiB**. Sampled working set reached **5.50 GiB** with **0.70 GiB** private commit. Minimum host available RAM was **5.59 GiB**. |
| Embedded template | `none`, `high`, `xhigh` and the request with `read_file` yield byte-identical prompts. The template drops the tested tool schema and exposes no verified thinking effort. |

## Working-set comparison

| Working-set ceiling | Sampled peak | Minimum host RAM available | Exact greeting | Exact Hindi path | Hindi decode |
|---|---:|---:|---:|---:|---:|
| 5.5 GiB | 5.50 GiB | 5.59 GiB | 9.359 s | 34.516 s | 0.254 tok/s |
| 7.25 GiB | 7.25 GiB | 6.01 GiB | 7.156 s | 25.937 s | 0.293 tok/s |
| 8.5 GiB | 8.11 GiB | 6.44 GiB | 3.516 s | 8.985 s | 2.121 tok/s |

All three runs mapped **7,694.64 MiB** of weights and allocated **528 MiB** CPU f16 KV. The 5.5 and 7.25 GiB arms reached their ceilings. At 8.5 GiB, the whole-process fault counter reached 2.14 million at its sampled maximum, versus 19.43 million at 5.5 GiB. The counter includes soft and hard faults. The runs used separate startup windows and observed RAM levels. This comparison supports the 8.5 GiB ceiling for the next frozen code test. [Matched runtime, prompt and allocation measurements](../../../reports/2026-12-07-gemma3-12b-qat-cpu-2k-working-set.json)

## First frozen code result

The unchanged TTL/LRU prompt used **165 input tokens**. Gemma returned 408 tokens in **213.344 s**. Its Python fence fails the requested raw-source format. The unchanged inner code parses and passes **4/34** isolated checks. It uses one dictionary for both expiry and recency, and a successful `get` overwrites the expiry with the current clock. The next read can thus expire a valid entry. Invalid TTL types can raise `TypeError` during comparison. The 4K slot reserved **656 MiB** of CPU f16 KV and peaked at **8.23 GiB** process residency. Its native Job closed with the Windows event history unchanged. [Original response evidence and isolated grade](../../../reports/2026-12-07-gemma3-12b-qat-cpu-4k-ttl-lru.json)

## Actual context and cache precision

Each arm used the same **1,030-token** source replay at a **4K** capacity, CPU Flash Attention and an 8.5 GiB ceiling. The separate omission request used 55 tokens.

| Control | CPU f16 | CPU q8_0 |
|---|---|---|
| Native KV | **656 MiB**, peak process working set **8.24 GiB** | **348.5 MiB**, peak process working set **7.95 GiB** |
| Cold | Reached the cutoff around completion of prefill, without a final | Reached the cutoff during prefill, without a final |
| Exact repeat | **1,029** cached tokens, first visible text in **0.859 s**. Complete fence arrived in **85.734 s**, just beyond the nominal 85 s. | **1,024** initial cached tokens in the native log. No complete final within the repeat budget. |
| Middle edit | Full prefill replay, cutoff before a final | Full prefill replay, cutoff before a final |
| Omitted history | Exact `UNKNOWN` | Exact `UNKNOWN` |

The unchanged f16 repeat's inner object scores **7/7 facts and 6/6 source mappings**. The raw JSON requirement fails because of its fence. q8_0 saves **307.5 MiB** of native allocation and leaves its full-answer quality open. A longer cold budget and a separate full-SWA middle edit test would isolate completion and cache retention. [f16 report](../../../reports/2026-12-07-gemma3-12b-qat-cpu-4k-context1k-f16.json) · [q8_0 report](../../../reports/2026-12-07-gemma3-12b-qat-cpu-4k-context1k-q8-0.json)

## Read-only file adapter

The first prompt used **457 tokens** and asked Gemma to start at `AGENTS.md` by returning a JSON array of read requests. A separate read-only adapter would have returned the original bytes for approved paths. The first nonstreaming turn reached its **220.031 s** deadline after the native log reached **289 generated tokens** at **2.16 tok/s**. No complete request or final reply reached the adapter, so zero source files were delivered and there is no fact or citation score. The exact Windows Job closed with no change in the monitored events. [Original deadline and prompt size](../../../reports/2026-12-07-gemma3-12b-qat-cpu-4k-manual-files.json)

The staged retry held back the final questionnaire and sent a **51-token** instruction to request the entry point. Gemma returned its first file request in **19.765 s** and requested four files in order. All four returns are verified inside fully prefilled prompts. Three then have a complete following response. After receiving the runtime policy at 938 input tokens, the fourth following turn reaches its adjusted **197.344 s** deadline. All four requests arrive inside JSON fences. Each growing turn reprocesses its entire prefix and there is no final fact or citation score. [Staged source evidence](../../../reports/2026-12-07-gemma3-12b-qat-cpu-4k-manual-files-staged.json)

The full sliding-window variant keeps the same prompts, deadline and 8.5 GiB process ceiling. It requests **all six** paths in order. Each verified file body reaches a fully prefilled prompt, and five have a complete following response. The last return and original questionnaire use **1,739 input tokens**, with **1,181 reused** in the native trace. The final turn reaches **220.046 s** after the native counter reaches 183 output tokens. Both full-answer grades remain open. [Full-SWA read evidence](../../../reports/2026-12-07-gemma3-12b-qat-cpu-4k-manual-files-staged-full-swa.json)

| Same staged workflow | Default SWA | Full SWA |
|---|---:|---:|
| CPU q8_0 KV reservation | 348.5 MiB | 816 MiB |
| Peak sampled process residency | 7.95 GiB | 8.40 GiB |
| Third turn reused from 511 tokens | 0 | 344 |
| Fourth turn reused from 729 tokens | 0 | 539 |
| Exact source returns fully prefilled | 4/6 | 6/6 |

The full-window setting traded 467.5 MiB of fixed allocation for substantially less repeated prefill on this fixture. The staged workflow runs overlapped the pinned Qwen2.5-Coder download, so use the native cache counts for the cleanest comparison. A later cold final-only replay sends the exact archived **1,739-token** prompt, including all six returned bodies. It completes prefill and reaches **280 sampled generated tokens** before its **505 s** nonstreaming deadline. No response body or finished grade is available. The sampled peak working set is **8.40 GiB** and native KV remains **816 MiB**. The independent Windows Job closes. [Archived final-only replay](../../../reports/2026-12-07-gemma3-12b-qat-cpu-4k-archived-final.json)

The four-batch-thread replay receives the exact original prompt in a fresh CPU Job after the short post-watchdog check. It retains two decode threads, a 512-token output allowance and the same KV and residency settings. First visible text takes **262.610 s**. A complete **408-token** reply arrives in **502.313 s** at **1.70 tok/s** native decode. Its unchanged fenced object has **8/9 facts and 7/8 grounded citations**. It incorrectly allows cache deletion and cites the wrong rule for that field. Its inventory lists all six paths in the order read and fails the required sorted order. The source answer also fails the strict raw JSON check. This was a final-only replay of the archived returns. The earlier staged evidence verifies actual file discovery. [Final stream and original grade](../../../reports/2026-12-07-gemma3-12b-qat-cpu-4k-archived-final-batchthreads4-stream.json)

The cold replay's last prefill batch drops from **359.13 s** to **260.71 s**, while sampled working set stays at **8.40 GiB**. The four-thread run captures streaming and uses a later Windows session. Repeat timing with the same transport and host conditions before attributing the full difference to batch threads.

## Screenshot diagnostics

The native log shows **16 completed batches of 16 image tokens**. The
same question with the image omitted decoded zero tokens, and the reply
contained five diagnostic entries inside a JSON fence. It failed the
required empty response. The two arms used different working-set ceilings.
[Exact image and omission evidence](../../../reports/2026-12-13-archived-native-screenshot-delivery.json)

The exact BF16 projector and the benchmark's original PNG reached the CPU runtime. The 4K profile saw **330 input tokens** with the image, including **256 image tokens**. First visible text arrived at **138.469 s** and the complete reply at **291.266 s**. The answer fails raw JSON and the unchanged inner object gives **10/12 exact diagnostic fields**. It gets both diagnostic codes wrong, adds two entries, and correctly returns null for the redacted commit. On the same image rubric, Qwen4 returns strict JSON and **12/12** in **215.468 s** under its previously reported profile. [Gemma pair](../../../reports/2026-12-07-gemma3-12b-qat-cpu-vision-pair.json) · [Qwen4 control](../../../reports/2026-12-06-qwen4-35b-q4-vision-diagnostics.json)

The omission arm receives **72 input tokens** and invents five diagnostics in **196.485 s**. Its 10 GiB resident ceiling allowed a sampled peak of **9.03 GiB**. The image-present arm uses the same native arguments and a separately reviewed 9.5 GiB ceiling after the 14 GiB RAM admission requirement was unavailable. It reaches **9.50 GiB** and leaves at least **3.51 GiB** available during sampling. Both owned Jobs close cleanly and the monitored event history is unchanged. The different ceilings are recorded for the runtime comparison.

## Normal VS Code Continue

The owned VS Code 1.149.0 window and Continue 2.0.0 send the ordinary Chat greeting with **494 input tokens**, versus **16** through the direct endpoint. The editor reply is exactly `READY` with first visible text at **93.891 s** and the complete response at **94.421 s**. The separate chat-title request adds another captured exchange.

Continue sends `src/config_loader.py`, `.claude/CLAUDE.md`, `.github/instructions/v2/python.md` and `docs/config-contract.md` byte-for-byte. The analysis turn uses **1,027 input tokens** and shows its first text at **210.484 s**. The preserved partial identifies the current and superseded instruction paths and describes the unknown override key and nested ownership bugs. It reverses the false-value bug and gives an incorrect override rule. The recorder stops after **389.594 s** during generation. The native log reaches **319 generated tokens**, no terminal SSE record arrives, and the full source score stays open. The synthetic workspace has no saved changes. No edit was requested in this arm. [Wire, attachment and isolation proof](../../../reports/2026-12-07-gemma3-12b-qat-cpu-normal-continue.json)

## Remaining checks

| Area | Status |
|---|---|
| Identity and provenance | **Done for QAT-derived Q4_0.** Exact text and BF16 projector SHA, CPU runtime closure, header/template and Gemma license are recorded. |
| Short-request qualification | **Partial.** Exact English and Hindi literals at three CPU residency ceilings. Load, visibility, working-set effects and Job closure are recorded. Exact warm short repeat remains open. |
| Instructions and actual files | **Partial.** Staged discovery prefills all six with full SWA. The four-batch-thread archived final reaches 8/9 facts and 7/8 citations inside its fence. Raw format, cache-deletion policy and sorted inventory fail. The stock template omits `read_file`. |
| Executable coding | **Partial.** Original frozen TTL/LRU passes 4/34. Additional Python, TypeScript, SQL and two-file cases remain open. |
| Context and memory | **Partial.** Three matched residency ceilings and the actual f16/q8_0 1K pair are measured. The f16 repeat has 7/7 facts and 6/6 citations inside its fence. Both handle omission. Longer cold and full-SWA edit comparisons remain open. |
| Precision and useful tuning | **Partial.** Full SWA adds 467.5 MiB of CPU q8_0 allocation and reduces repeated prefill in the staged workflow. Alternative weight precision and higher context remain open. |
| Advertised strengths | **Partial.** Exact Hindi path. Inner screenshot gives 10/12 with two extras. Omission invents five entries. Image generation is unsupported by this image-understanding checkpoint. |
| Live VS Code | **Partial.** Exact greeting and four verified attachment bodies. The source answer ends during generation. A saved code change and freshness test remain open. |
| Decision and reproducibility | **Use as a CPU vision and supplied-source control.** Gemma's empty-image and no-delete errors need review. Qwen4 produces 12/12 strict screenshot fields and passes all 34 frozen TTL/LRU checks. The pinned Gemma weight and projector can be rotated after verifying current references, exact hashes and the published reports. Reacquire for the separately queued precision, larger cache and editor checks. |

Both Gemma 12B assets were retired after the recorded trial results and nine deployment checks. The exact text and projector files reclaimed **8.32 GiB**. Their revision, full hashes and pending conditions stay available for reacquisition. [Exact retirement receipt](../../../reports/2026-12-07-gemma3-12b-storage-rotation-for-deepseek.json)
