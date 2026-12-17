# Bonsai's 32-token cap makes xhigh usable on the four-file merge

Bonsai PTQ1_0 at xhigh effort with a **32-token reasoning cap** returned
complete raw Python in **811.36 seconds** and passed **6/6 isolated behavior
groups**. The 256-token xhigh run had the identical rendered prompt and
reached the 1,200-second deadline without completing. The short cap moved
the first code from 925.78 seconds to 465.61 seconds.

| Setting | Input tokens | First visible code | Final result |
|---|---:|---:|---|
| Thinking off | 501 | 368.91 s | 789.98 s, 6/6 |
| Medium, cap 32 | 499 | 426.67 s | 907.27 s, 6/6 |
| Xhigh, cap 32 | 537 | 465.61 s | 811.36 s, 6/6 |
| Medium, cap 256 | 499 | 794.53 s | Deadline, ungraded |
| Xhigh, cap 256 | 537 | 925.78 s | Deadline, ungraded |

The weights, four source bodies, 4K CPU slot, 3.5 GiB resident ceiling,
one MTP proposal, 2,048 total output tokens and 1,200-second deadline
were held fixed. The effort strings rendered different prompts. The 32-token
cap was the only change within the xhigh pair. The xhigh/32 run produced
219 completion tokens, versus 279 for medium/32. Its code started later and
finished 95.91 seconds sooner. Thinking off remained 21.38 seconds faster
with the same behavior score. Host minima were 3.20 GiB available physical
RAM and 9.00 GiB available commit. The owned Job closed with matching event
snapshots, and the exact reviewed code was executed only in WASI.

This resolves the four combinations of medium and xhigh effort at the 32
and 256 reasoning caps on this task. The demonstrated xhigh preset is the
bounded one. A success on supplied sources still leaves live retrieval and
changed-rule save as separate tests.

[Exact stream and behavior grade](2026-12-17-bonsai-four-file-xhigh-cap32-native.json) ·
[Medium cap comparison](2026-12-17-bonsai-four-file-medium-cap32.md) ·
[Ledger adoption](2026-12-17-bonsai-four-file-xhigh-cap32-adoption.json)
