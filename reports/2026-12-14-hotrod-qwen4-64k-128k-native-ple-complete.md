# HotRod native lookup controls at 64K and 128K

All six registered CPU lookup arms completed. Across 16 phases, the exact native reader matched all submitted-read counts and rounded aligned-byte totals from the earlier trace, and **2,617,462,784** returned values matched the separate ggml decoder. All six owned Windows Jobs exited and emptied cleanly. [Full native receipts and source paths](2026-12-14-hotrod-qwen4-64k-128k-native-ple-complete.json)

| Slot and actual input | Chunk | Cache rows | Direct reads cold / repeat / edit | Cold gather time |
|---|---:|---:|---|---:|
| 64K · 49,123 tokens | 512 | 131,072 | 5,054 / 0 / 88 | 591.84 ms |
| 64K · 49,123 tokens | 512 | 32,768 | 5,054 / 0 / 88 | 586.47 ms |
| 128K · 98,332 tokens | 512 | 131,072 | 5,054 / 0 / 88 | 672.59 ms |
| 128K · 98,332 tokens | 512 | 32,768 | 5,054 / 0 / 88 | 713.76 ms |
| 128K · 98,332 tokens | 128 | 32,768 | 5,056 / 0 / 88 | 730.57 ms |
| 128K · 98,332 tokens | 512 | 0 | 72,846 / — / — | 7,836.73 ms |

Disabling the cache at 98,332 input tokens and a fixed 512-token chunk produced **14.4 times the cold direct-read submissions**. Aligned submissions rose from about **21 MB to 301 MB**. The observed cold gather took roughly **11 times as long** as the 32,768-row arm. These are individual lookup measurements on the normal desktop. Timings cover the reader and dequantization. Physical SSD traffic remains unmeasured. Peak Job commit was **148.31–148.94 MiB**. Full-model prefill and attention KV still need their own measurements.

The large prompt variants each carry **three** fact-bearing paths in repeated archive text. The earlier trace JSON called these a six-file history. Direct inspection of every frozen packet establishes `docs/policy/start.md`, `docs/policy/region.md`, and `docs/policy/end.md`, and zero supplied paths in the omission control. The separate short, more varied six-file witness remains valid and showed extra reads at 32,768 rows. Keep 131,072 for the first full-model run. Use both prompt families before choosing a smaller default. [Varied six-file measurements](2026-12-14-hotrod-qwen4-ple-io-witness.md#six-file-instruction-prompts)

The new 64K variant preserves those three fact files and changes only the background. At near-equal prompt length it has almost 77 times as many distinct lookup rows. [Varied long input](2026-12-14-qwen4-varied-64k-packet.md)
