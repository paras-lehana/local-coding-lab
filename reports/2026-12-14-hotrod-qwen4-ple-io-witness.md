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
