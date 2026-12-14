# HotRod's Qwen4 lookup cache on the frozen 64K and 128K packets

The 49,123- and 98,332-token prompts each used **5,056 distinct lookup rows**. The longer packet touches **1,573,312 row positions**, but its repeated history keeps the lookup working set small. Editing the frozen rule changed **88 row positions** and introduced **88 keys** in both packets. This is a useful test of whether an old rule survives an edit. It remains a narrow test of lookup diversity across source files.

The replay used exact token-vector hashes, the installed model's GGUF metadata, and the pinned HotRod hash and read geometry. It reproduced three previous native direct-read counts of **408, 13,006 and 16,703** for the shorter control prompts. The larger replay itself read metadata and tokens. No language-model requests or full-table reads ran. [Sealed trace and hashes](2026-12-14-hotrod-qwen4-occupied-ple-trace.json) · [Pinned occupied packets](2026-12-14-qwen4-occupied-64k-128k-packet-recheck.md) · [Trace code](../experiments/strata/ple_cache_trace.py)

The subsequent native reader reproduced the projected counts and aligned bytes across all 16 phases. The immutable trace JSON's scope description calls the large prompts a six-file history. The frozen packets carry three fact-bearing files. The earlier short six-file comparison is separate. [Measured lookup results and verified paths](2026-12-14-hotrod-qwen4-64k-128k-native-ple-complete.md)

## Estimated aligned submissions, row cache disabled

| Configured slot | Actual input | 128-token chunks | 512 | 2,048 | 16,384 |
|---|---:|---:|---:|---:|---:|
| 64K | 49,123 | 140,311 | 39,037 | 13,693 | 6,300 |
| 128K | 98,332 | 275,311 | 72,846 | 22,158 | 7,373 |

Each estimate coalesces requests with the same **4 KiB starting page within an issue** and includes straddling rows. The uncached 128K-slot case projects **1,084.73 MiB** at chunks of 128 or **87.41 MiB** at 2,048. Submitted bytes may overlap across issues. These counts provide workload estimates for the engine, with physical SSD traffic, timing and prefill workspace left to the live trial.

## Row-cache capacity and prefix reuse

| Lookup row cache | Cache metadata and payload | Distinct cold/edit rows that cannot coexist, 64K / 128K |
|---|---:|---:|
| 8,192 rows | 0.59 MiB | 135 / 141 |
| 32,768 rows | 2.38 MiB | 0 / 0 |
| 131,072 rows | 9.52 MiB | 0 / 0 |

With a conflict-free cache and serialized issues, both packets project to **5,054 cold submissions**, **zero extra submissions on exact repeat**, and **88 after the edit** with 512-token chunks. The 128K edit still has **49,256 fresh tokens** even if HotRod restores every matching prefix token. Those tokens still need model prefill. The lookup row cache and attention KV have different jobs and memory costs.

Keep the registered **131,072-row** first native arm. The earlier, more varied six-file native witness logged **47 and 187** repeat submissions at **32,768** and **zero** at **131,072**. Compare the smaller cache after the baseline, using both prompt families at the same chunk size. Then compare chunks of **128 and 512** with the chosen cache, monitoring actual prefill time, CPU commit, disk activity, and dedicated and shared VRAM before moving to larger chunks. [Earlier native row-cache control](2026-12-14-hotrod-qwen4-ple-io-witness.md#six-file-instruction-prompts)
