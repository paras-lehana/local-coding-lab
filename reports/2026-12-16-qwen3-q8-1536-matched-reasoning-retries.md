# Qwen3 0.6B Q8 reasoning retries at 1,536 output tokens

Two retries of the frozen event-reconciliation coding task reached
their output caps on Windows. They used the same **337 input
tokens**, CPU-only b11838 runtime, 2K slot, Q8 K/V cache, 1 GiB
working-set limit and 150-second deadline. The request payloads
differed only in the reasoning budget.

| Reasoning budget | Output tokens | Reasoning events | First visible text | Visible characters | Wall time |
|---|---:|---:|---:|---:|---:|
| Unrestricted | 1,536 | 1,534 | None | 0 | 93.75 s |
| 384 tokens | 1,536 | 383 | 21.06 s | 5,449 | 92.64 s |

The unrestricted retry reproduced all **1,164 reasoning fragments**
from the prior RAM-stopped stream and continued to the cap without
visible text. The 384-token cap forced the end of reasoning once.
The visible reply began with a Python fence and ended without
closing it. Both replies were output-limited. Neither entered
isolated behavior grading.
[Exact streams and receipts](2026-12-16-qwen3-q8-1536-matched-reasoning-retries.json) ? [Previous RAM stop](2026-12-15-qwen3-q8-unrestricted-1536-ram-stop.md)

The lab admitted the two lower-memory runs serially while the
weighted observer was idle. The native Jobs both exited cleanly,
the checked Windows event records were unchanged, and the same
weighted observer resumed after each run. The original RAM stop
limits were retained.

| Reasoning budget | RAM at launch | Minimum free RAM | Minimum available commit | Peak process working set |
|---|---:|---:|---:|---:|
| Unrestricted | 4.910 GiB | 4.073 GiB | 5.507 GiB | 0.781 GiB |
| 384 tokens | 5.269 GiB | 4.108 GiB | 5.553 GiB | 0.780 GiB |

A reasoning cap can bring forward visible text for this checkpoint.
The 384-token cap did not deliver a complete implementation in
the remaining budget. Keep the resource-stopped cases and both retries
in the ledger. Use the queued Qwen3.5 precision tests for the next
compact comparison.
[Canonical attempt adoption](2026-12-16-qwen3-q8-matched-retries-canonical-adoption.json)
