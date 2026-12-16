# LFM3 1.7B Q6 with the verified inventory budget

Q6 reached **1,024 output tokens** in **77.72 s**. Visible text first
arrived after **11.55 s** and reasoning used a separate field. The
native runtime forced the end of reasoning with the same **128-token**
budget as Q4. The request used the same 170 input IDs, seed, runtime,
2K context and F16 K/V. Peak resident memory was **1.464 GiB** under
a 1.50 GiB limit. The Job closed with matching Windows event
inventories and the weighted observer recorded fresh telemetry.
[Native limits and exact request](2026-12-16-lfm3-q6-inventory-verified-effort-native.json)

The closed fenced function scored **9/10 frozen and 13/18 carried**
in a separate postflight run. Its code validates and aggregates
before applying writes. It misses the unknown-SKU check when quantity
is zero. The original response streamed further analysis and ended
at the cap. It has no whole-reply score.
[Archived draft evidence](2026-12-16-lfm3-inventory-budgeted-draft-audit.json)
· [QAD comparison](2026-12-16-lfm3-qad-inventory-verified-effort-native.md)
· [Adoption](2026-12-16-lfm3-q6-inventory-verified-effort-adoption.json)
