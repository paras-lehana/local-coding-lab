# HotRod reads the installed Qwen4 lookup table on Windows

The production HotRod lookup reader returned **57,344 reference-matching
values per gather** across six trials. The input was the exact frozen
28-token diagnostic, with sixteen lookup rows per token. The reader
derived its hashes from Qwen4's metadata and found the table in
shard two at byte **302,031,424**. Its **160,003,584 IQ4_NL rows**
contain 128 values and occupy 72 bytes each.
[Sealed measurements and component hashes](2026-12-14-hotrod-qwen4-ple-io-witness.json)

| Lookup mode | First gather | Exact repeat | New direct reads on repeat |
|---|---:|---:|---:|
| Direct, 64 requests in flight, 131,072-row cache | 40.680 ms | 0.0559 ms | 0 |
| Direct, 64 requests in flight, no row cache | 40.069 ms | 40.797 ms | 408 |
| Mapping without locking | 1.427 ms | 0.131 ms | Not recorded by this path |

The first cached direct gather submitted **408** requests for the
**448** requested rows. The repeat kept the cumulative request count
at 408. Its logged 50% cache-hit rate is cumulative across both
gathers, equivalent to all 448 repeat rows being cache hits.

The witness reads the same on-disk rows through a separate buffered
handle and decodes them with pinned ggml before measuring the HotRod
gathers. The mapped arm therefore had potentially warm OS pages.
The direct arm uses the unbuffered Windows reader. Request counts
come from HotRod and do not establish device-level SSD cache hits.
The timer covers lookup and decode of the quantized rows. Model
prefill, token generation and full-engine RAM and VRAM still require
the native test. This row cache stores lookup weights. Attention KV
and conversation snapshots are separate allocations.
[Pinned table reader](https://github.com/sangharshadhyeta/Strata-HotRod/blob/e7de63f2f414c92acfd33ae74932b7ee993a1b0d/src/kernels/ngram.cpp)
· [Pinned Windows direct I/O](https://github.com/sangharshadhyeta/Strata-HotRod/blob/e7de63f2f414c92acfd33ae74932b7ee993a1b0d/src/platform/direct_file.cpp)

The complete compile and run took **7.094 s** with **198.09 MiB** peak
Job commit, starting at **3.87 GiB** available RAM. The earlier
compile resolved the wrong include directory for `ggml.h`; it
closed before a witness executable ran. The corrected executable
imports no CUDA or cuBLAS DLL. LFM3 retained the native admission slot.

Compile the [witness](../experiments/strata/hotrod_qwen4_ple_check.cpp)
with C++20 and `/MD` using the pinned HotRod headers and ggml's
`ggml/include` directory. Link the production `ngram.cpp.obj`,
`ple_reader.cpp.obj`, `direct_file.cpp.obj`, `strata_core.lib`,
`ggml-base.lib` and `advapi32.lib`. Supply shard one and the same
comma-separated token file used by the [native plan](2026-12-14-hotrod-native-command-qualification.md).
Retain direct mode for the first model run. Compare an unlocked
mapping after that run, with a fresh process, measured file I/O and
the same input.

## Direct-cache and queue-depth sweep

The follow-up adds `--tune` to the witness. It crosses **16, 64 and 256**
in-flight reads with **0, 128, 512 and 131,072** cached rows. Each fresh
table serves the original prompt, its exact repeat, then a one-token
edit at index 16. The edit changes 40 of 448 lookup row indices. All
**36 gathers** matched the corresponding ggml reference.
[Full timing and counters for all twelve settings](2026-12-14-hotrod-qwen4-ple-depth-cache-sweep.json)

| Row capacity | New requests first | New requests on exact repeat | New requests after edit |
|---:|---:|---:|---:|
| 0 | 408 | 408 | 408 |
| 128 | 408 | 280 | 296 |
| 512 | 408 | 32 | 64 |
| 131,072 | 408 | 0 | 40 |

Those request counts were identical at all three depths. At the planned
depth of 64, the 131,072-row arm took **41.917 ms**, **0.101 ms** and
**4.413 ms** across the three stages. The first gather with that cache
size ranged from **40.776 to 41.917 ms** across all depths. One observation
per setting and the short request leave the depth ordering unresolved.
Keep depth 64 for the first native run, then compare depths on full
instruction prefill. Include a cache between 512 and 131,072 if the
longer workload shows memory pressure. This Job passed in **7.859 s**
with **198.42 MiB** peak commit, and generated no model tokens.

## Six-file instruction prompts

The same production reader gathered the exact pinned Qwen4 tokens for
two presentations of six files. The inline form had **1,044 tokens**.
The numbered tool-return form had **1,676**. It ran the original
28-token control again, and all **67,190,784** values across 30
gathers matched independent ggml decoding.
[Pinned input vectors](2026-12-12-six-file-token-cost-and-repeat-control.json)
· [Exact lookup measurements](2026-12-14-hotrod-qwen4-instruction-ple-cache.json)

| Row capacity | Inline repeat | Inline edit | Numbered repeat | Numbered edit |
|---:|---:|---:|---:|---:|
| 0 | 13,006 | 13,006 | 16,703 | 16,703 |
| 8,192 | 4,960 | 4,984 | 8,560 | 8,587 |
| 32,768 | 47 | 87 | 187 | 226 |
| 131,072 | 0 | 40 | 0 | 40 |

The counts are new direct read submissions, with all four capacities at
depth 64. Each exact repeat used the same tokens, and one changed token
altered 40 row positions in each prompt. At 131,072 rows the repeats
took **2.94 ms** and **4.54 ms**, and the edits took **7.08 ms** and
**7.53 ms**. The first passes still took **1.37 s** and **1.72 s**.

Keep **131,072** for the first native HotRod comparison. Its row
payload, keys and replacement counters use about **9.52 MiB** on the
host, compared with **2.38 MiB** at 32,768, before reader queues and
output buffers. The eight-way cache can evict individual sets even
when total occupancy is below capacity. Full model prefill and actual
SSD device reads require separate measurements. The witnesses ran
CPU-only while LFM3 retained its admission slot.
[Pinned row-cache implementation](https://github.com/sangharshadhyeta/Strata-HotRod/blob/e7de63f2f414c92acfd33ae74932b7ee993a1b0d/src/ngram/ple_reader.cpp#L35-L74)

The [witness](../experiments/strata/hotrod_qwen4_ple_check.cpp) accepts
a verified comma-separated token file plus `--prefill` for the
128–2,048-token diagnostic. It compares direct table gathers before
and after a middle-token edit, with no language-model decode.
