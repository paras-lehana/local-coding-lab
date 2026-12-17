# Keep traced tuning separate from normal inference

**Decision for the RTX 3080.** Preserve the older upstream build as a
reference. Add a current upstream build before comparing Tandem against
stock. The two upstream snapshots differ in how they read experts from
storage and where the cache lookup can run. On this PC the visible
desktop can leave as little as 4–8 GiB of available RAM. Whether the
active experts stay resident is worth measuring directly.

## Source checks

| Source | What is implemented | Experimental consequence |
|---|---|---|
| [Earlier upstream 0a06981](https://github.com/ggml-org/llama.cpp/blob/0a069810e605f3d5486bfea489164dba46647614/src/llama-moe-cache.cpp) | The staged source supports an expert cache and a CPU share. Its cache implementation contains neither of the two new switches below. | Preserve this executable's hash and prior results. Passing either new environment variable to the old build cannot establish that the feature ran. |
| [Upstream 77aef25](https://github.com/ggml-org/llama.cpp/blob/77aef257b30c24962b5b4254c164f5b32b221389/src/llama-moe-cache.cpp#L1612-L1647) | On the eligible unpinned mapped path, the automatic direct-I/O decision compares mapped experts with 1.2 times an internal available-memory estimate. The Windows implementation uses overlapped reads. | Capture the server's logged mapped size, available estimate and active mode. Neither total installed RAM nor a Task Manager snapshot proves which path ran. |
| [Upstream lookup](https://github.com/ggml-org/llama.cpp/blob/77aef257b30c24962b5b4254c164f5b32b221389/src/llama-moe-cache.cpp#L1374-L1387) and [tuner](https://github.com/ggml-org/llama.cpp/blob/77aef257b30c24962b5b4254c164f5b32b221389/scripts/moe-cache-tune.py#L527-L533) | Collecting an expert trace disqualifies in-graph lookup. The tuning script enables tracing for its server launches. Eligible in-graph lookups cover microbatches up to eight tokens with additional hardware and memory conditions. | Use traces to shortlist settings. Retest the finalists in a new process without the trace environment variable. The traced path can change the measurement. |
| [Tandem v0.7.2](https://github.com/ewhacc/tandem.cpp/blob/8a4d3518991f087e087a18d7a988af05f3be41bc/src/llama-moe-cache.cpp#L3092-L3148) | The fixed value of `LLAMA_MOE_CPU` represents the upload fraction. Auto starts with the CPU path disabled and can probe after 48 microbatches. Tuning can persist between processes. | An isolated greeting may end before adaptation starts. Separate a fresh tuner, persisted state and fixed share. Record the actual path, observed miss counts and correctness. |

[File hashes, switch locations and revision IDs](2026-12-17-upstream-tandem-cache-switches.json) ·
[Current upstream cache documentation](https://github.com/ggml-org/llama.cpp/blob/77aef257b30c24962b5b4254c164f5b32b221389/docs/moe-cache.md) ·
[Earlier routing controls](2026-12-11-tandem-stock-sm86-configured-and-cache-control.json)

## Why available memory belongs in the comparison

In the [maintainer's November comparison](https://github.com/ewhacc/tandem.cpp/blob/main/docs/results.md#same-day-comparison-with-the-current-strata-and-maya-releases-2026-11-2223)
Flash-Next IQ3_S with MTP used the same files on an RTX 5070 Ti 16 GB.
Both engines used their own recommended settings, including different
draft lengths. These are external cold measurements with Tandem v0.5
or its development build and Strata v0.2.18.

| Host RAM | Tandem decode | Strata decode | First token at 15.7K, Tandem / Strata |
|---|---:|---:|---:|
| 64 GB | 74.3 tok/s | 87.5 tok/s | 9.5 / 4.2 s |
| 32 GB | 52.4 tok/s | 30.2–35.4 tok/s | 52–54 / 27–31 s |

The faster decoder at 32 GB still took longer to begin the long reply.
Our 3080 has 10 GB of VRAM. A busy Windows machine with 64 GB installed
also has a different file cache and paging history from either test.
Record naturally occurring host headroom before each local pair, the
working-set limit, cold or warm history, and time to a correct saved
edit. Repeat pairs within comparable headroom ranges. Leave other
applications running and avoid artificially exhausting memory.

## Ordered comparison

1. **Qualify each binary.** Build in separate directories and pin source,
   toolchain, CUDA dependencies, executable and help output. Retain the
   existing event history and only use independently admitted profiles.
   The current upstream files inspected here are a source sample. No
   new executable or native result enters the rankings from this review.
2. **Reproduce the baseline.** Fix the same Qwen4 GGUF and lookup file,
   model template, one 4K slot, K/V types, expert placement, both batch
   settings, thread counts and seed. Start with drafting and expert
   substitution off. Compare upstream cache off, then a common effective
   cache capacity, initially 512 MiB if both engines admit it. Log prompt
   processing and generation separately. Hold the test files constant.
3. **Compare storage paths where eligible.** For the new upstream binary
   with pageable mapped experts, test `LLAMA_MOE_CACHE_DIRECT_IO` unset,
   then 0 and 1 separately. Keep residency fixed. Record actual disk read
   bytes, server state, RAM, commit, VRAM, wall time and correctness.
   A page-fault count can include soft faults and cannot measure SSD traffic.
4. **Compare routing.** Once the cache is full, test CPU target shares
   0, 0.5 and 0.95. For the comparable fixed Tandem arms the requested
   upload fractions are 1, 0.5 and 0.05 respectively. Keep prompt-phase
   placement separate. The matching fractions are hypotheses until
   observed CPU and upload counts agree. If automatic tuning is used,
   start with an isolated empty tuner file or disable persistence with
   `LLAMA_MOE_TUNE_FILE=0`. Keep one separately labelled persisted run.
5. **Validate the result.** In qualifying pinned-memory profiles, compare
   ordinary untraced inference with the in-graph switch off and with its
   default. Record any fallback. Do not assume mapped weights or traced
   tuning qualify. Repeat the best two settings three times in fresh
   processes on actual code, including a same-history file update. Rank by
   correct saves and current-source use, then by total time including retries.

The [Windows build checkpoint](2026-12-17-tandem-v072-configured-build-checkpoint.md)
and [routing fixture](2026-12-17-tandem-v072-fetch-parameter-witness.md)
are separate evidence. Cache hit rates alone cannot establish a coding win.
