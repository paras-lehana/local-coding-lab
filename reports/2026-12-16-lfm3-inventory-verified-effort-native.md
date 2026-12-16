# LFM3 1.7B Q4 reasoning format and budget on the inventory task

The runtime enforced the requested **128-token reasoning budget**.
The budgeted case moved reasoning into the separate response field
and started final text after **8.51 seconds**. It still hit the
**1,024-token total cap** partway through the answer. The format-only
case reproduced the earlier visible reply byte for byte, including
the opening thinking tag and the cap. Neither case has a code grade.
[Native streams, effective fields and runtime lines](2026-12-16-lfm3-inventory-verified-effort-native.json)

| Case | Prompt | Separate reasoning | Visible text | First visible | Wall time | Finish |
|---|---:|---:|---:|---:|---:|---|
| DeepSeek format with thinking disabled in the template | 171 tokens | 0 characters | 4,593 characters | 1.59 s | 62.69 s | Length |
| DeepSeek format with thinking enabled and 128-token budget | 170 tokens | 554 characters | 4,000 characters | 8.51 s | 61.72 s | Length |

The runtime logged budget activation, exhaustion, a forced closing
sequence and successful completion of that sequence for the second
request. The visible reply then began with a Python fence. It ended
in the middle of an expression. Both requests used Q4_K_M weights,
CPU F16 K/V, one 2K slot, seed 74, and the same 95-second deadline.
The one-token input difference comes from the two rendered template
prefixes. The Job closed with matching Windows event inventories.
After restoration, the weighted observer wrote a fresh sample
without another resume action.

This brings LFM3 Q4 to **nine native inventory attempts without a
completed implementation**. The verified budget addresses channel
separation. Task completion is still open. The next precision arm
uses LFM3 Q6_K with the same budget, rendered token IDs and total
output cap. Its resident limit rises from 1.25 to 1.50 GiB to
accommodate the larger weight file. Treat throughput differences
under these residency limits as host observations.
[1,024-token baseline](2026-12-16-lfm3-q4-bounded-inventory-extended-native.md)
· [Experiment tables](2026-12-16-experiment-tables-lfm3-inventory-verified-effort-v1/index.md) · [Adoption](2026-12-16-lfm3-inventory-verified-effort-adoption.json)
