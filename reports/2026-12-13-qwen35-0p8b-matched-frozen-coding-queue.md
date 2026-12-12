# Qwen3.5-0.8B Q6 and Q8 coding comparison

On 13 December 2026 the observer registered **24 frozen coding requests**
across both installed weight files. It waits for the existing Q6 and Q8
greeting and context observers. At registration, **zero requests had run**
in this comparison. The lead queue subsequently reported **2.38 GiB**
available RAM and **17.78 GiB** available commit. E: had approximately
**12.61 GiB** free. Apps stayed open.

A later Windows counter sample showed **2.00 GiB** available, including
**1.96 GiB** on the standby lists. Windows already counts standby pages
as available, so flushing them would provide little additional headroom.
There was no owned inference process to unload.

| Control | Matched setting |
|---|---|
| Weights | Unsloth Q6_K, 639,029,504 bytes, and Q8_0, 811,843,840 bytes. Each recovered launcher configuration agrees with its verified transfer and earlier registered profile. |
| Backend | Same CPU-only runtime, one 16,384-token slot, CPU q8_0 K and V, thinking off, four inference and batch threads, and logical and physical batches of 16. Both profiles use a 2 GiB working-set ceiling. |
| Wire | The twelve archived prompts in their original order. Compared every request with the archived payload and allowed only its model alias to change. The original seed 73, cache disabled, 2,048 output tokens and 1,200 s per task remain in effect. |
| Admission | Two fresh samples at or above 6 GiB RAM and 12 GiB available commit, with a fresh check before launch. Preserve the 3 GiB running RAM floor, the existing commit and event checks, the 25 reviewed Windows stop records and the 12.5 GiB disk reserve plus 32 MiB of test headroom. |
| Isolation | One owned Windows Job at a time. Alternate Q6 and Q8 in three groups of at most four cases per arm. After a request deadline, resume unattempted cases in a fresh Job. A memory/event stop or collector infrastructure error retains its evidence and requires review. |
| Evidence | For each case record request, rendered template and token-ID digests, timing, usage, finish reason, reply digest and closure. Check render and token-ID equality between quants before using the result as a matched comparison. |

The archived Q8 has **zero passes among eight graded tasks** and **four
unscored tasks**. Its CUDA-capable binary ran with zero GPU layers. This
queue puts both weight files on the same dedicated CPU build. It will show
whether outcomes reproduce under that runtime, and whether changing Q6 to
Q8 changes correctness under the same prompt and time budget. Exact code
grading follows source review and isolated execution. The first tool turn
has a staged request, but actual file discovery and live editor work stay
open.

Offline registration verified the original twelve request hashes, all 24
alias-adjusted payloads, and both launch configurations. A synthetic
orchestration check simulated an interrupted first group, resumed just its
three unattempted cases, and matched all twelve template pairs at closeout.
The live observer acknowledged plan SHA-256
`052e498457e8a3396903a2f03b77283aa101f388b9cb59fd1063b3779447bace`.
Earlier context observers and the leading editor/inference/grade observer
were still alive at the checkpoint.

[Per-model record](../docs/tasks/2026-12-04-qwen35-0p8b/2026-12-04-qwen35-0p8b-v0.13.9.md) ·
[Archived code review](2026-12-13-qwen35-0p8b-q8-archived-coding-failures.json) ·
[Q6 and restored Q8 pins](2026-12-13-strata-mtp-cache-rotation-and-qwen35-q8.json)
