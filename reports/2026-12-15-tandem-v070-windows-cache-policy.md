# Tandem v0.7.0 expert-cache controls on Windows

**15 December 2026.** In a compiled replay of Tandem's exact release policy,
standard `fetch` reused 312 of 640 expert requests on a trace with a small
hot set and cold scans. LRU reused zero on that trace. On the shifted working
set both reused 632 of 800. These counts measure routing decisions on a
controlled CPU fixture. GPU throughput, prompt latency and coding quality still
need the matched model run. [Run receipts](2026-12-15-tandem-v070-windows-cache-policy.json)

| Policy | Hot set and scans, hits / 640 | Shifted set, hits / 800 | Fractional CPU/GPU split, hits / 640 | Fractional split, CPU dispatches |
|---|---:|---:|---:|---:|
| Default | 312 | 632 | 156 | 317 |
| Explicit `fetch` | 312 | 632 | 156 | 317 |
| Explicit `lru` | 0 | 632 | 0 | 480 |
| Separate numeric frequency policy, `0.99` | 304 | 628 | 0 | 480 |
| Explicit `fetch` with floor rounding | 312 | 632 | 0 | 480 |

Hits count token-expert pairs. Upload and CPU dispatch counts count distinct
experts per call. The all-CPU control dispatched all 640 fractional-trace
requests on every setting. Each of the 20 cases accounted for all distinct
requested experts with original routing. Each owned Windows Job exited
cleanly. A separate build of the published fixture reproduced all five
stdout files byte for byte. The first compiler job peaked at **103.1 MiB**
of commit. The source comes
from the pinned v0.7.0 release commit and exercises its Windows branches.
[Pinned cache policy](https://github.com/ewhacc/tandem.cpp/blob/e3c76c5b21c74beb215fbae27c4e229fa22587e4/src/llama-moe-cache.cpp#L370-L438)

## Windows settings to carry into the comparison

The staged v0.7.2 source matches this policy. A later eight-arm reproduction
varied admission thresholds and decay on the same three traces. Faster decay
helped the uniform case while losing hits on the hot-set case.
[December 17 follow-up](2026-12-17-tandem-v072-fetch-parameter-witness.md)

- Compare default and explicit LRU at a fixed expert cache size, CPU share
  and prompt with drafting off. Leave numeric frequency and fractional
  rounding as individual follow-ups. Log actual cache hits, GPU uploads and
  CPU dispatches so a throughput change can be traced to the placement.
- The compiled Windows branch of the optional expert arena returned `false`
  at initialization and zero budget. The publisher's prefill claim concerns
  that arena. Arena trimming belongs in the Linux arm for this pinned build.
  The Windows arm can measure ordinary mapped experts, prefill batch sizing,
  slot lending and actual disk reads. This finding concerns host expert
  storage. Attention KV format and placement have separate settings.
  [Arena initialization](https://github.com/ewhacc/tandem.cpp/blob/e3c76c5b21c74beb215fbae27c4e229fa22587e4/src/llama-moe-cache.cpp#L1027-L1148)
  · [Budget source](https://github.com/ewhacc/tandem.cpp/blob/e3c76c5b21c74beb215fbae27c4e229fa22587e4/src/llama-moe-cache.cpp#L1870-L1876)
- The exact 39 MiB source archive and all 5,003 files were staged. The first
  full SM86 CMake configuration stopped at **11.88 GiB available commit**
  against a 12 GiB floor and closed its Job. Its retry watches for eight
  consecutive samples at or above 12.25 GiB available commit before entry.
  HotRod kept its 7 GiB RAM and 7,000 MiB VRAM reservation. At the captured
  checkpoint all 263 samples missed admission. The linked v0.6.0 package
  remains the runnable Windows baseline. [Prior v0.6.0 build](2026-12-12-tandem-windows-fork-linked-and-passive-ram.json)

## Reproduce the CPU fixture

Use an x64 Visual Studio Developer Command Prompt. Download the exact source
archive linked in the JSON, extract it, and copy the authored probe into an
empty working directory. Convert the paths below to your checkout. The
extractor checks both the original source and generated include by SHA-256.
A fresh shell provides a clean baseline for the `LLAMA_MOE_*` settings.
[Extractor](../experiments/tandem/extract-v070-probe.py) · [C++ probe](../experiments/tandem/cache-policy-probe.cpp)

```bat
py -3 path\to\extract-v070-probe.py path\to\src\llama-moe-cache.cpp release_fragments.inc
cl /nologo /std:c++17 /EHsc /Od /W3 /UNDEBUG /Fe:cache-policy-probe.exe cache-policy-probe.cpp
set CUDA_VISIBLE_DEVICES=-1
set LLAMA_MOE_VRAM_RULE=
cache-policy-probe.exe
set LLAMA_MOE_VRAM_RULE=lru
cache-policy-probe.exe
set LLAMA_MOE_VRAM_RULE=fetch
cache-policy-probe.exe
set LLAMA_MOE_FR_ROUND=floor
cache-policy-probe.exe
set LLAMA_MOE_FR_ROUND=
set LLAMA_MOE_VRAM_RULE=
set LLAMA_MOE_VRAM_FREQ=0.99
cache-policy-probe.exe
```
