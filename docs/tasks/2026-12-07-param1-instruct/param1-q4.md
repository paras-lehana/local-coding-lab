# Param-1 2.9B Instruct Q4 · first CPU observations

BharatGen's bilingual instruction checkpoint is the **34th response-observed identity** in the lab. On the post-reboot CPU-only condition it returned the exact Hindi filename, and its greeting missed a simple exact-format instruction. The model is a candidate for short bilingual tasks. Wider instruction precedence and code behavior remain open. [Publisher card](https://huggingface.co/bharatgenai/Param-1-2.9B-Instruct) · [Initial native results](../../../reports/2026-12-07-param1-2p9b-q4-cpu-2k-first-responses.json)

| Request | Actual in / out tokens | Visible final | Whole request | Decode |
|---|---:|---|---:|---:|
| Reply with exactly `READY` | 17 / 10 | `Hello! How can I assist you today?` | 1.390 s | 10.51 tok/s |
| Repeat only `logs/आज.txt` from a Hindi prompt | 41 / 7 | `logs/आज.txt` | 2.000 s | 9.06 tok/s |

Both replies ended naturally. These are nonstreaming response times. The endpoints did not expose first-visible-token timing for this run. The exact value copy is a helpful contrast with the two failed direct Sarvam-1 completions. Param-1 received a different conversation protocol and request, and it has instruction tuning. A matched bilingual comparison still needs the same test statements. [Sarvam raw completion evidence](../2026-12-07-sarvam1/sarvam1-iq4xs.md)

## Python TTL/LRU

At the same 2K CPU-only placement, the fixed source question occupied **171 tokens** and generated **439**. Visible text began after **5.125 s** and the complete reply arrived in **51.687 s**, at **9.41 tok/s** native decode. The response contained prose and one Python fence. Its inner source parsed, and the unchanged implementation passed **4/34** frozen behavior checks. [Frozen task receipt](../../../reports/2026-12-07-param1-2p9b-q4-cpu-2k-ttl-lru.json)

All four positive checks came from rejecting zero or negative constructor values. All thirty 180-operation traces hit a `TypeError` because `get` omitted the required default argument. Static review also found no expiry calculation, no capacity check, no LRU eviction, a tuple returned on hits and an undefined `key` in `least_recently_used`. The trace tests stopped at the earlier interface error. Qwen4 and Bonsai both passed all 34 checks under their previously reported profiles. [Bonsai coding](../2026-12-05-qwen4-35b-plan/bonsai-2.5.md#first-executable-coding-result) · [Qwen4 coding](../2026-12-05-qwen4-35b-plan/qwen4-35b-q4.md#isolated-coding-results)

## Exact setup

- Weight `Param-1-2.9B-Instruct-Q4_K_M.gguf`, **1,820,317,888 bytes**, SHA256 `11bbaa8d5c6d6d7c6ec64947f5a4b5bb29ecebe6642a10ecd42404039ece23c0`. The community conversion revision is `36bfaad11e8c494d982517f48e004de641def42f`. Publisher metadata is pinned at `50f1009ff96dd50a835c9123fbce07bb16bfe44c`. [Verified file and inherited template](../../../reports/2026-12-07-param1-2p9b-q4-static-artifact-review.json)
- CPU-only llama.cpp `b11838-noprefetch-cpu-v1`, manifest SHA256 `c8287c5a2b3ce93697b833e387729a8e41d25f780d1e407090501af3278edf89`. Owned module enumeration observed the Haswell CPU backend. One slot at **2,048** tokens, **zero GPU layers**, CPU f16 K/V, two threads and batch/microbatch 16. Temperature 0, seed 73, 96 maximum completion tokens, prefix reuse disabled.
- Startup took **4.125 s**. Native logs showed two CPU mapped weight buffers of **410.17 and 1,319.77 MiB**, **256 MiB** CPU attention KV, **0.98 MiB** output and **3.00 MiB** compute buffers. The process peaked at **1.73 GiB resident** and **0.36 GiB private commit**. Available RAM reached a minimum of **7.51 GiB**. Each metric has a different accounting scope.
- The exact Windows Job stopped cleanly and the retained full event inventory matched before and after. The three-minute CPU scope preserved all eight reviewed stopping events. The interrupted CUDA condition has its own incident record. [CPU receipts](../../../reports/2026-12-07-param1-2p9b-q4-cpu-2k-first-responses.json) · [Bonsai hardware stop](../../../reports/2026-12-07-bonsai-ptq1-gpu30-cpuq8-whea124-stop.json)

## Checklist

| Area | State |
|---|---|
| Provenance | **Verified for Q4.** Exact bytes, publisher template match and actual owned CPU module proof. |
| Short requests | **Measured.** Both sent and complete. Exact greeting failed, exact Hindi path passed. |
| Instruction files and tools | **Prepared.** Publisher template rendered tool calls and responses offline. Real file access, precedence and citations need native trials within the 2K budget. |
| Executable code | **Partial.** Frozen TTL/LRU graded at 4/34 with a source-only format failure. Other frozen coding tasks remain open. |
| Context and cache | **Partial.** Actual 2K slot and CPU f16 reservation measured. The converter header says 8K. The publisher says 2K. Actual occupied-input and higher-slot claims need their own tests. |
| Precision and useful tuning | **Partial.** Q4 on CPU measured. The Q6 acquisition is in progress for a matched comparison. GPU placement remains open. |
| Advertised strengths | **Partial.** Literal Hindi path passed once. Broader Hindi/Hinglish, typed escapes and actual tools remain open. The published checkpoint handles text. |
| Normal VS Code | **Open.** The direct API answered. The default IDE profiles need separate tests. |
| Decision | **Keep for further tests.** The exact reply defect and low native context constrain its suitability for long instruction-heavy work. [Candidate plan and exact alternate files](../../model-research/2026-12-07/param1-and-chariot.md) |
