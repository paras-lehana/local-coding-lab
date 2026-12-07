# Gemma 3 12B QAT-derived Q4_0 on Windows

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

The first prompt used **457 tokens** and asked Gemma to start at `AGENTS.md` by returning a JSON array of read requests. A separate read-only adapter would have returned the original bytes for approved paths. The first nonstreaming turn reached its **220.031 s** deadline after the native log reached **289 generated tokens** at **2.16 tok/s**. No complete request or final reply reached the adapter, so zero source files were delivered and there is no fact or citation score. The exact Windows Job closed with no change in the monitored events. The next useful retry starts with a short single-file request and streams the intermediate response so a completed read request can be recognized before final prose. [Original deadline and prompt size](../../../reports/2026-12-07-gemma3-12b-qat-cpu-4k-manual-files.json)

## Screenshot diagnostics

The exact BF16 projector and the benchmark's original PNG reached the CPU runtime. The 4K profile saw **330 input tokens** with the image, including **256 image tokens**. First visible text arrived at **138.469 s** and the complete reply at **291.266 s**. The answer fails raw JSON and the unchanged inner object gives **10/12 exact diagnostic fields**. It gets both diagnostic codes wrong, adds two entries, and correctly returns null for the redacted commit. On the same image rubric, Qwen4 returns strict JSON and **12/12** in **215.468 s** under its previously reported profile. [Gemma pair](../../../reports/2026-12-07-gemma3-12b-qat-cpu-vision-pair.json) · [Qwen4 control](../../../reports/2026-12-06-qwen4-35b-q4-vision-diagnostics.json)

The omission arm receives **72 input tokens** and invents five diagnostics in **196.485 s**. Its 10 GiB resident ceiling allowed a sampled peak of **9.03 GiB**. The image-present arm uses the same native arguments and a separately reviewed 9.5 GiB ceiling after the 14 GiB RAM admission requirement was unavailable. It reaches **9.50 GiB** and leaves at least **3.51 GiB** available during sampling. Both owned Jobs close cleanly and the monitored event history is unchanged. The different ceilings are recorded for the runtime comparison.

## Remaining checks

| Area | Status |
|---|---|
| Provenance and short smoke | **Verified.** Exact local text SHA, complete English and Hindi literals, CPU-only native closure and unchanged Windows stopping events. |
| Files and code | **Partial.** Frozen TTL/LRU passes 4/34. The first manual file turn hits its deadline with zero sources delivered. Linked rules, a shorter streamed read probe and additional code remain open. The stock template omits `read_file`. |
| Context and tuning | **Partial.** Three matched working sets and the actual f16/q8_0 1K pair are measured. Both omit the missing data correctly. The f16 repeat's inner JSON passes, and both edits and cold prompts hit their cutoffs. Longer cold and full-SWA edit comparisons remain open. |
| Image and editor | **Partial.** Frozen screenshot and omission responses collected. Inner screenshot gives 10/12 and adds entries. Omission invents five entries. Normal VS Code attachment delivery is in progress. A saved code change remains open. |
| Decision | **In evaluation.** The exact English and Hindi replies qualify text serving. Evidence for instruction-heavy coding and practical latency is still open. |
