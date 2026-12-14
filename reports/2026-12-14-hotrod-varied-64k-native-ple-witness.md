# Native HotRod lookup with varied 64K history

Source variety changed the lookup workload far more than token count. At a fixed 512-token chunk size, the **49,123-token repeated background** issued **zero** additional reads on repeat with **32,768** cache rows. The **49,510-token varied background** issued **492,422** repeat reads at the same capacity. Raising the varied run to **131,072** and then **262,144** rows cut repeat submissions by **13.75%** and **28.63%** relative to 32,768. Observed repeat gather time went from **49.92 s** to **42.47 s** to **35.63 s**. [Native counter receipts](2026-12-14-hotrod-varied-64k-native-ple-witness.json) · [Exact paired prompt design](2026-12-14-qwen4-varied-64k-packet.md)

| Input and row-cache capacity | Read submissions cold / repeat / edit | Gather seconds cold / repeat / edit |
|---|---|---|
| Repeated background · 32,768 | 5,054 / 0 / 88 | 0.60 / 0.08 / 0.09 |
| Varied background · 131,072 | 436,454 / 424,694 / 425,090 | 44.58 / 42.47 / 43.02 |
| Varied background · 262,144 | 407,572 / 351,442 / 352,839 | 40.57 / 35.63 / 35.95 |
| Varied background · 0 | 610,875 / — / — | 62.17 / — / — |
| Varied background · 32,768 | 493,749 / 492,422 / 492,439 | 49.87 / 49.92 / 49.76 |

The uncached varied arm matched the trace at **610,875** read submissions and **2,542.2 MB** of aligned requests. Every varied phase checked a deterministic sample of **6,334 row positions**, including all **88** lookup positions affected by the edit, against independent ggml decoding. The repeated control checked every returned value. Each scored arm ran in one owned CPU Job with peak commit near **148.3 MiB**. Device-level reads, full-model prefill, KV allocation and answer quality still need separate measurements.

The **32,768-row varied arm** initially stopped before a complete phase. One retry finished cold before the RAM floor, and a second stopped at the commit floor. The final retry required two entry samples with at least **4.125 GiB** available RAM and **13.25 GiB** available commit. It reproduced **493,749** cold reads and completed the repeat and edit in the same owned Job. The Job exited empty in **151.39 s**. [Earlier stop receipts](2026-12-14-hotrod-varied-64k-32768-first-retry-cold.json) · [Complete three-phase run](2026-12-14-hotrod-varied-64k-32768-completed.json)

Keep **131,072 rows** for the first full-model baseline, then compare **262,144** on the varied packet and measure both source accuracy and actual wall time. The 9.52 MiB increase in cache payload and metadata is separate from attention KV and from the process's measured peak commit. [Native witness code](../experiments/strata/hotrod_qwen4_ple_stream.cpp)
