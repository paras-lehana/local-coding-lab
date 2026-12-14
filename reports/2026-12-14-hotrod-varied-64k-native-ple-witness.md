# Native HotRod lookup with varied 64K history

Source variety changed the lookup workload far more than token count. At a fixed 512-token chunk size, the **49,123-token repeated background** issued **zero** extra reads on repeat even with **32,768** cache rows. The **49,510-token varied background** still issued **424,694** repeat reads with **131,072** rows. Raising the varied run to **262,144** rows reduced repeat submissions by **17.2%**, to **351,442**, and reduced observed repeat gather time from **42.47 s to 35.63 s**. [Native counter receipts](2026-12-14-hotrod-varied-64k-native-ple-witness.json) · [Exact paired prompt design](2026-12-14-qwen4-varied-64k-packet.md)

| Input and row-cache capacity | Read submissions cold / repeat / edit | Gather seconds cold / repeat / edit |
|---|---|---|
| Repeated background · 32,768 | 5,054 / 0 / 88 | 0.60 / 0.08 / 0.09 |
| Varied background · 131,072 | 436,454 / 424,694 / 425,090 | 44.58 / 42.47 / 43.02 |
| Varied background · 262,144 | 407,572 / 351,442 / 352,839 | 40.57 / 35.63 / 35.95 |
| Varied background · 0 | 610,875 / — / — | 62.17 / — / — |
| Varied background · 32,768, partial | 493,749 / pending / pending | 49.90 / pending / pending |

The uncached varied arm matched the trace at **610,875** read submissions and **2,542.2 MB** of aligned requests. Every varied phase checked a deterministic sample of **6,334 row positions**, including all **88** lookup positions affected by the edit, against independent ggml decoding. The repeated control checked every returned value. Each scored arm ran in one owned CPU Job with peak commit near **148.3 MiB**. Device-level reads, full-model prefill, KV allocation and answer quality still need separate measurements.

The **32,768-row varied arm** stopped before a complete phase on the initial attempt. Its first exact retry finished cold, then stopped at **2.997 GiB** of available RAM against the **3 GiB** running floor. The second retry stopped at **11.944 GiB** of available commit against the **12 GiB** floor. All three owned Jobs emptied. [Partial cold phase and both retry receipts](2026-12-14-hotrod-varied-64k-32768-first-retry-cold.json)

Keep **131,072 rows** for the first full-model baseline, then compare **262,144** on the varied packet and measure both source accuracy and actual wall time. The 9.52 MiB increase in cache payload and metadata is separate from attention KV and from the process's measured peak commit. [Native witness code](../experiments/strata/hotrod_qwen4_ple_stream.cpp)
