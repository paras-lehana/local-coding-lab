# Bonsai 2.5 Prism CPU scheduler preflight · 15 December 2026

Bonsai's previous 4,096-token target and 1,024-token external-draft dry
probes requested two fixed CPU scheduler arenas. The exact Prism source
reproduces both requests. The opt-in patch reduces the shared scheduling
overhead if the runtime uses one CPU backend, one copy and no backend
graph optimizer. It leaves the model weights and attention cache settings
as supplied by the harness. [Archived requests and source calculations](2026-12-15-bonsai-prism-scheduler-source-match.json)

| Dry graph | Stock request in native log | Compact arena from source | Predicted reduction |
|---|---:|---:|---:|
| Target at 4,096 tokens | 550,227,616 B | 1,230,496 B | 548,997,120 B |
| External draft at 1,024 tokens | 103,500,240 B | 281,040 B | 103,219,200 B |
| Total | 653,727,856 B | 1,511,536 B | 652,216,320 B (622.00 MiB) |

The variant skips preallocation for split-copy tensor descriptors and
sizes four backend-ID arrays to the scheduler's existing rounded hash
capacity. It checks the graph's node and leaf bound before scheduling and
requires one split with zero cross-backend inputs. Use
`GGML_LAB_COMPACT_CPU_SCHED=1` only in the isolated candidate. The 622 MiB
figure covers the two scheduler arenas. Process peak RAM, Windows commit,
generation quality and speed each require a fresh measurement.
[Pinned scheduler source](https://github.com/PrismML-Eng/llama.cpp/blob/ba8becbe83fc7026ead9775f9f9696b576f64417/ggml/src/ggml-backend.cpp#L2308-L2324)
· [CPU backend interface](https://github.com/PrismML-Eng/llama.cpp/blob/ba8becbe83fc7026ead9775f9f9696b576f64417/ggml/src/ggml-cpu/ggml-cpu.cpp#L193-L209)

## Completed checks

- Verified 1,600 files from the publisher archive against the exact
  Git tree at `ba8becbe83fc7026ead9775f9f9696b576f64417`. Selected and
  verified 26,270,140 source bytes under `ggml/`.
- Applied the [Prism patch](../experiments/cpu-memory/prism-b12303-cpu-compact-sched.patch)
  to the pinned source with `git apply --unidiff-zero`. The reconstructed
  file matched the candidate SHA-256 byte for byte.
- Prepared separate stock and candidate sources and verified the exact
  Windows compiler, linker, SDK and serial Ninja build commands. The
  build scope contains no GGUF files. The installed Prism release retains
  its original binaries.
- The 15-minute stock observer collected 300 samples. One sample met the
  full admission test and the native Job requires two in a row. A longer
  observer is sampling under the same limits. The separate compiler window
  expired before CMake started. At its final observation, Windows had
  2.71 GiB of available RAM and 6.25 GiB of available commit, below the
  build's 8 GiB commit floor. Qwen3 Q8 retains weighted priority.

## Remaining run order

1. Keep the current Qwen3 Q8 weighted attempt and the stock Bonsai dry
   comparison ahead of this compiler job. Rebuild only `ggml-base` for
   the stock and candidate arms under identical MSVC settings.
2. Compare DLL imports and exports and verify the functions expected by
   the pinned Prism CPU runtime. Run the same small arithmetic graphs
   with stock, candidate off, and candidate on before loading either model
   object into the experimental runtime.
3. Repeat the dry target, draft and paired probes under equal limits.
   Capture both arena logs, process private commit and memory high-water
   marks. Use the existing stock caps for the first comparison.
4. In the next eligible weighted window, compare plain base, external
   draft loaded with zero attempts, and one- and three-token arms. Score
   the same code and document tasks, response latency and generated tokens.

[Machine-readable source and run status](2026-12-15-bonsai-prism-compact-scheduler-preflight.json)
