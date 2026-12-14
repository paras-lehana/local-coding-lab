# Native HotRod lookup on the 128K-slot prompt

All remaining lookup controls later closed, including the 128K no-cache arm. [Complete six-arm result](2026-12-14-hotrod-qwen4-64k-128k-native-ple-complete.md)

Both **32,768** and **131,072** lookup-cache rows gave the same native counts at 512-token chunks on the exact **98,332-token** input. HotRod issued **5,054** direct reads for the cold request, **zero** on repeat and **88** after the frozen rule edit. The 128-token chunk arm added two cold submissions. Across all three arms, the native reader returned **1,812,455,424** values that exactly matched independent ggml IQ4_NL decoding.
[Native receipts and inputs](2026-12-14-hotrod-qwen4-128k-native-ple.json) · [Pre-registered trace](2026-12-14-hotrod-qwen4-occupied-ple-trace.md)

| Chunk / row cache | Cold reads | Repeat reads | Edited reads | Cold / repeat / edit gather time | Peak Job commit |
|---|---:|---:|---:|---:|---:|
| 512 / 131,072 | 5,054 | 0 | 88 | 672.59 / 115.56 / 128.32 ms | 148.94 MiB |
| 512 / 32,768 | 5,054 | 0 | 88 | 713.76 / 108.92 / 139.47 ms | 148.89 MiB |
| 128 / 32,768 | 5,056 | 0 | 88 | 730.57 / 147.95 / 164.13 ms | 148.89 MiB |

Each owned Windows process streamed one chunk at a time and closed cleanly. It used the pinned HotRod direct reader at depth 64, then checked every value against the separately decoded row. A repeat still gathers and validates the full vector. This scope measures the lookup path only. The gather timings come from one trial each, under normal desktop load, and do not establish end-to-end speed, actual SSD traffic, or model memory at 128K. [Bounded native witness at the tested revision](https://github.com/paras-lehana/local-coding-lab/blob/fc79c58ecce814252e6f9ec387b41f34ae7932f8/experiments/strata/hotrod_qwen4_ple_stream.cpp)

The larger cache remains the first full-model baseline because it eliminated repeat reads on the earlier, more varied six-file prompts where 32,768 rows did not. This trial supports adding 32,768 as a matched follow-up for repeated history. It also favors including 512-token chunks in that follow-up. The two native 64K arms and the 128K no-row-cache arm still had active admission work when this report was sealed. [Varied prompt comparison](2026-12-14-hotrod-qwen4-ple-io-witness.md#six-file-instruction-prompts)
