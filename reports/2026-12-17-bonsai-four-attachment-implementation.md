# Bonsai PTQ1_0 on the four-file merge implementation

Bonsai returned the complete `src/config_loader.py` as raw Python, with the
requested function signature. Its unchanged reply passed **6/6 behavior
groups**. The authored control also passed 6/6 and the original buggy
implementation passed 0/6. The pinned Windows WASI guest carried out all
three checks without host directories, inherited environment or network.

| Observed result | Measurement |
|---|---:|
| Rendered prompt, with all four exact file bodies | 501 tokens |
| First visible text | 368.91 s |
| Whole request | 789.98 s |
| Total output | 214 tokens |
| Accepted draft proposals | 104/109 |
| Lowest sampled available RAM | 3.155 GiB |
| Lowest sampled available Windows commit | 9.112 GiB |

The CPU profile used one 4K F16 K/V slot with thinking off, one MTP
proposal, and a 3.5 GiB resident ceiling. Prefill took **368.84 s** and
generation **421.08 s**. The terminal stream, frozen source bytes and closed
owned Job verified. The event history remained unchanged. The source
rejects invalid roots, preserves falsy overrides, retains unknown keys and
isolates nested mutable values across calls.

Under the same four source messages and 2,048-output limit, LFM3 stock Q6
ran much faster but ended without complete code. Its template, reasoning
budget and CPU residency differ. Bonsai clears the 20-minute gate for this
request. The prefilling delay and this single fixture leave live read
recovery, changed-rule saves and the larger coding suite as separate checks.

[Native evidence and grade](2026-12-17-bonsai-four-attachment-implementation-native.json) ·
[Matched LFM3 results](2026-12-17-lfm3-q6-implementation-output2048.md) ·
[Ledger adoption](2026-12-17-bonsai-four-attachment-implementation-adoption.json)
