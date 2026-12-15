# Qwen4 opt-in compact CPU scheduler

The opt-in CPU scheduler reached Qwen4's **16K, 64K and 128K** dry
contexts at **both 32/32 and 256/256**, with a **1.20 MiB** scheduler
arena in all six cases. The stock scheduler
requested **556.14 MiB** for the same graph capacity. That removes
**554.94 MiB** of requested arena allocation. The source formula also
gives a **26.37 MiB** reduction across four backend ID arrays. These
figures describe particular allocations. Full weighted peak memory and
output quality still require inference.
[Source pins and validation evidence](2026-12-15-qwen4-compact-cpu-scheduler-preflight.json)
· [Measured stock allocation](2026-12-15-qwen4-dry-batch-scheduler-allocation.md)

The patch requires `GGML_LAB_COMPACT_CPU_SCHED=1`, one CPU backend, one
copy in flight and an absent graph-optimization hook. That path has zero
cross-backend input copies or optimizer-generated temporary tensors.
The patch bounds the four ID arrays by the rounded hash-table capacity
and checks the graph size and split
geometry before using the compact arena. The existing reservation
formula applies to the other execution modes. The installed runtime was
verified by hash during preparation.
[Experimental patch](../experiments/cpu-memory/llama-b13016-cpu-compact-sched.patch)
· [Pinned stock allocation code](https://github.com/ggml-org/llama.cpp/blob/fac2b1567e5ad734819fb2d30287d7e64721255d/ggml/src/ggml-backend.cpp#L2410-L2424)

The relinked DLL matches the exact unmodified build's imports and
**699 exported names and ordinals**. The installed release has a
different import list. The matched stock build, candidate with the flag
disabled, and candidate with the flag enabled each passed **eight
compiled arithmetic and graph-reset checks**. Single-copy scheduling
selected the compact arena when enabled. Parallel-copy scheduling passed
using its stock path. All compile, link and execution Jobs closed.
[Arithmetic control](../experiments/cpu-memory/ggml-single-cpu-scheduler-smoke.cpp)

| Configured slot | Attention KV / index / recurrent | Compute at 32/32 | Compute at 256/256 |
|---|---:|---:|---:|
| 16K | 170.00 / 42.50 / 63.09 MiB | 14.47 MiB | 82.18 MiB |
| 64K | 680.00 / 170.00 / 63.09 MiB | 47.11 MiB | 99.64 MiB |
| 128K | 1,360.00 / 340.00 / 63.09 MiB | 90.30 MiB | 165.82 MiB |

The 16K 32/32 workspace matches the weighted archive's **14.47 MiB**.
The attention and sparse-index reservations scale with the configured
slot. Recurrent state stays at **63.09 MiB** for one sequence. The table
contains the CPU Q8 K/V planner's estimates. The six dry Jobs used
zero-byte weight and KV buffers and peaked between **142.70 MiB** and
**154.50 MiB** of diagnostic Job commit. The first 64K admission
window deferred, and the fresh window completed both larger pairs.

Keep the 32/32 and 256/256 weighted checkpoint comparison at the same
context, CPU Q8 K and V, and source bytes. Grade the changed rule and its
citation with each answer. Keep the experimental DLL isolated and compare
it with the matching stock build before using it as a default. The stock
Qwen4 dry observer deferred at **2.11 GiB** available against **2.406
GiB**. The weighted Qwen3 reasoning trial keeps priority.
[Original dry admission and comparison](2026-12-15-qwen4-dry-batch-scheduler-allocation.md)
