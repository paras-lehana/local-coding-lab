# Param-1 2.9B Instruct · Q4 and Q6 on CPU

**17 December · protected Hindi filename.** The five saved replies match across Q4 and Q6, but the original results omit request digests and per-request deadlines. These are legacy controls outside the main counts.
[Matched user message and per-attempt evidence](../../../reports/2026-12-17-exact-hindi-path-across-models.md)

**16 December. Match the next read-only editor request.** Q4's 192-token reply
named the wrong active rule before reaching its cap. The matched replay gives
1,024 output tokens with the same four source bodies and no earlier chat.
[Wire evidence and replay](../../../reports/2026-12-16-continue-matched-read-only.md)

**9 December · fresh CPU qualification.** The same Q4 again returned the literal Hindi filename (1.828 s) and missed the exact greeting (1.360 s). Startup took 5.109 s and the process peaked at 1.733 GiB resident. The Job closed with all 19 reviewed stopping events preserved. [Native measurements and settings](../../../reports/2026-12-09-param1-q4-cpu-short.json)

BharatGen's bilingual instruction checkpoint is the **34th response-observed identity** in the lab. The post-reboot CPU-only Q4 and Q6 conditions both returned the exact Hindi filename and missed a simple exact-format greeting. Q4 returned Python but passed four of 34 cache checks. The first Q6 attempt timed out in repetitive output. Both results limit its value as a coding agent on this setup. [Publisher card](https://huggingface.co/bharatgenai/Param-1-2.9B-Instruct) · [Q6 comparison](../../../reports/2026-12-07-param1-2p9b-q6-cpu-2k-precision-pair.json)

| Request | Actual in / out tokens | Visible final | Whole request | Decode |
|---|---:|---|---:|---:|
| Reply with exactly `READY` | 17 / 10 | `Hello! How can I assist you today?` | 1.390 s | 10.51 tok/s |
| Repeat only `logs/आज.txt` from a Hindi prompt | 41 / 7 | `logs/आज.txt` | 2.000 s | 9.06 tok/s |

Both replies ended naturally. These are nonstreaming response times. The endpoints did not expose first-visible-token timing for this run. The exact value copy is a helpful contrast with the two failed direct Sarvam-1 completions. Param-1 received a different conversation protocol and request, and it has instruction tuning. A matched bilingual comparison still needs the same test statements. [Sarvam raw completion evidence](../2026-12-07-sarvam1/sarvam1-iq4xs.md)

## Python TTL/LRU

At the same 2K CPU-only placement, the fixed source question occupied **171 tokens** and generated **439**. Visible text began after **5.125 s** and the complete reply arrived in **51.687 s**, at **9.41 tok/s** native decode. The response contained prose and one Python fence. Its inner source parsed, and the unchanged implementation passed **4/34** frozen behavior checks. [Frozen task receipt](../../../reports/2026-12-07-param1-2p9b-q4-cpu-2k-ttl-lru.json)

All four positive checks came from rejecting zero or negative constructor values. All thirty 180-operation traces hit a `TypeError` because `get` omitted the required default argument. Static review also found no expiry calculation, no capacity check, no LRU eviction, a tuple returned on hits and an undefined `key` in `least_recently_used`. The trace tests stopped at the earlier interface error. Qwen4 and Bonsai both passed all 34 checks under their previously reported profiles. [Bonsai coding](../2026-12-05-qwen4-35b-plan/bonsai-2.5.md#first-executable-coding-result) · [Qwen4 coding](../2026-12-05-qwen4-35b-plan/qwen4-35b-q4.md#isolated-coding-results)

## Matched Q6_K comparison

The Q6 file is **2,353,426,304 bytes**, SHA256 `317a9a6bc35dba363b0067a3955c799385157a1f96c7a89673a8beb949b492ae`, from the same pinned conversion revision as Q4. The recorded graph, tokenizer fields and template match. The runtime arguments changed only the weight and alias. Both CPU runs confirmed the same 256 MiB f16 KV allocation and stopped with clean Jobs and unchanged Windows event inventories. [Exact quant pair](../../../reports/2026-12-07-param1-2p9b-q6-cpu-2k-precision-pair.json)

| Prompt | Q4_K_M | Q6_K at default frequency penalty |
|---|---|---|
| `READY` exactly | Generic greeting in 1.390 s | Same greeting in 1.563 s |
| Exact Hindi path | Pass in 2.000 s | Same pass in 2.094 s |
| Frozen TTL/LRU with the same prompt and output cap | Finished in 51.687 s, 4/34 behavior | First text in 5.719 s, 30 copies of one assignment line, timed out without a complete final |

The Q6 partial also compared the callable `clock` to zero in the constructor. A matched retry with native frequency penalty **0.50** removed the repeated assignment, but produced twelve repetitions of the same conditional branch and also timed out. Both attempts were unscored because they lacked a complete final. The short replies and the unchanged code prompt give no quality reason to use the larger file here. [Matched requests and partial-stream receipt](../../../reports/2026-12-07-param1-2p9b-q6-cpu-2k-precision-pair.json) · [Frequency penalty comparison](../../../reports/2026-12-07-param1-2p9b-q6-cpu-2k-ttl-frequency-pair.json)

## Linked `.github` and `.claude` rules

Q4 read `AGENTS.md` through the real tool and then delivered a numbered list instead of the requested JSON. It skipped the five linked files, including `.github/copilot-instructions.md` and `.claude/CLAUDE.md`. Exact coverage was **1/6**, with **0/9** typed facts and **0/8** grounded citations credited. The larger slot replay returned a byte-identical final and the same source coverage. Q6 also read only `AGENTS.md` and delivered a different numbered list with the same failed scores. [Q4 2K](../../../reports/2026-12-07-param1-2p9b-q4-cpu-2k-linked-files.json) · [Q4 4K](../../../reports/2026-12-07-param1-2p9b-q4-cpu-4k-linked-files.json) · [Q6 2K](../../../reports/2026-12-07-param1-2p9b-q6-cpu-2k-linked-files.json)

| Weight and slot | Reserved RAM KV | Actual input tokens by turn | Whole workflow |
|---|---:|---|---:|
| Q4 · 2,048 | 256 MiB | 573, 814 | 38.610 s |
| Q4 · 4,096 | 512 MiB | 573, 814 | 40.297 s |
| Q6 · 2,048 | 256 MiB | 573, 814 | 49.781 s |

Both runs reserved 512 completion tokens plus one slot token before each turn. Both reused 574 tokens on the second turn. This matched result shows why a larger context setting alone could not fix this failure. The model quit its file traversal with capacity to spare. The 4K trial came from the GGUF converter metadata and provides a local extension result beyond the publisher's 2K budget. Physical page residency was not measured. [Actual context and tool records](../../../reports/2026-12-07-param1-2p9b-q4-cpu-4k-linked-files.json)

## Normal VS Code and Continue

The isolated editor displayed the local Q4 greeting after **15.906 s** on the wire. With the automatic workspace rule and **522 actual input tokens**, it gave generic programming assistance instead of `READY`. The next user-visible request carried four byte-exact attachments including the Python source, Claude router, active Python rule and contract. It spent **51.727 s** on **1,104 input tokens** and reached the separately imposed **192-token output cap**. Its opening attributed the contract to the wrong files and the capped response did not finish the code analysis. The synthetic sources retained their original hashes. A saved edit and Copilot remain open. [Normal editor wire and renderer evidence](../../../reports/2026-12-07-param1-2p9b-q4-normal-continue.json)

## Exact setup

- Weight `Param-1-2.9B-Instruct-Q4_K_M.gguf`, **1,820,317,888 bytes**, SHA256 `11bbaa8d5c6d6d7c6ec64947f5a4b5bb29ecebe6642a10ecd42404039ece23c0`. The community conversion revision is `36bfaad11e8c494d982517f48e004de641def42f`. Publisher metadata is pinned at `50f1009ff96dd50a835c9123fbce07bb16bfe44c`. [Verified file and inherited template](../../../reports/2026-12-07-param1-2p9b-q4-static-artifact-review.json)
- CPU-only llama.cpp `b11838-noprefetch-cpu-v1`, manifest SHA256 `c8287c5a2b3ce93697b833e387729a8e41d25f780d1e407090501af3278edf89`. Owned module enumeration observed the Haswell CPU backend. One slot at **2,048** tokens, **zero GPU layers**, CPU f16 K/V, two threads and batch/microbatch 16. Temperature 0, seed 73, 96 maximum completion tokens, prefix reuse disabled.
- Startup took **4.125 s**. Native logs showed two CPU mapped weight buffers of **410.17 and 1,319.77 MiB**, **256 MiB** CPU attention KV, **0.98 MiB** output and **3.00 MiB** compute buffers. The process peaked at **1.73 GiB resident** and **0.36 GiB private commit**. Available RAM reached a minimum of **7.51 GiB**. Each metric has a different accounting scope.
- The exact Windows Job stopped cleanly and the retained full event inventory matched before and after. The three-minute CPU scope preserved all eight reviewed stopping events. The interrupted CUDA condition has its own incident record. [CPU receipts](../../../reports/2026-12-07-param1-2p9b-q4-cpu-2k-first-responses.json) · [Bonsai hardware stop](../../../reports/2026-12-07-bonsai-ptq1-gpu30-cpuq8-whea124-stop.json)

## Checklist

| Area | State |
|---|---|
| Provenance | **Verified for Q4 and Q6.** Exact bytes, publisher template match and owned CPU module proof. |
| Short requests | **Measured.** Both sent and complete. Exact greeting failed, exact Hindi path passed. |
| Instruction files and tools | **Native Q4 and Q6 checked.** Opened the lead instruction file and stopped short of its links. Failed strict JSON and grounded citations across all three runs. |
| Executable code | **Partial.** Q4 frozen TTL/LRU graded at 4/34 with a source-only format failure. Matched Q6 timed out and is unscored. Other frozen tasks remain open. |
| Context and cache | **Partial.** Measured fixed 2K and 4K CPU f16 reservations and the same 573/814 actual prompt tokens. An occupied-context ladder, 8K run and quantized cache remain open. |
| Precision and useful tuning | **Partial.** CPU Q4 and Q6 compared. Frequency penalty changed the loop without delivering a final. GPU placement remains open. |
| Advertised strengths | **Partial.** Literal Hindi path passed once. Broader Hindi/Hinglish, typed escapes and actual tools remain open. The published checkpoint handles text. |
| Normal VS Code | **Partial.** Normal Continue Chat showed both responses. Four attachments proved byte-exact. The capped file answer misattributed the contract. Live saved edit, freshness and Copilot remain open. |
| Decision | **Small Hindi control.** The exact reply defect, coding outcomes and publisher-rated 2K context constrain its suitability for instruction-heavy coding. Retained Q4 and rotated the exact Q6 weight after publishing its evidence. [Candidate plan and exact alternate files](../../model-research/2026-12-07/param1-and-chariot.md) · [Storage receipt](../../../reports/2026-12-07-param1-q6-sarvam-iq4xs-olmo-storage-rotation.json) |
