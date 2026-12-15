# Qwen4 dry batch comparison reaches the scheduler allocation

The pinned Qwen4 Q4 CPU runtime requested **556.14 MiB** for its graph
scheduler at 16K context, batch 32 and microbatch 32. The diagnostic
process was capped at 224 MiB. The model loader produced two zero-byte
weight buffers and reached context reservation. The process had
**164.19 MiB** of private commit when the first allocation was denied.
It aborted inside the diagnostic Job, which closed cleanly. The previous
weighted 32/32 run completed at its original limits.
[Exact Jobs and source arithmetic](2026-12-15-qwen4-dry-batch-scheduler-allocation.json)
· [Weighted 16K archive](2026-12-10-qwen4-q4-cpu16k-occupied-closed.json)

The first request was exactly **583,154,848 bytes**. The pinned source
reconstructs it as 28,864 possible graph splits × 30 inputs × two
336-byte tensor descriptors, plus **1,256,608 bytes** of graph overhead.
The following denied request was 71 bytes larger on the aligned
allocation path. The scheduler reserves this space before splitting the
graph. The weighted 16K archive reported **14.47 MiB** for its CPU
compute buffer and **170.00 MiB** for the attention KV buffer.
[Pinned scheduler allocation](https://github.com/ggml-org/llama.cpp/blob/fac2b1567e5ad734819fb2d30287d7e64721255d/ggml/src/ggml-backend.cpp#L2408-L2424)
· [Pinned graph-size budget](https://github.com/ggml-org/llama.cpp/blob/fac2b1567e5ad734819fb2d30287d7e64721255d/src/llama-context.cpp#L2937-L2960)

The larger of the two failed requests projects **720.39 MiB** of
private commit at that point. I reserved **768 MiB per process and
800 MiB for the dry Job** for the next try. Its entry requirement
keeps the 1.50 GiB running floor and 128 MiB margin, requiring
**2.406 GiB** available RAM. The observation reached only **1.65 GiB**
and ended before launch. Both 256/256 tracing windows also ended before
launch. Their RAM samples peaked at **1.85 GiB** against **1.875 GiB**
required, and **1.78 GiB** against **1.828 GiB** required.

The compiled CPU-only probe passed three bounded GGUF header checks.
A fresh observer was running at publication with a 15-minute admission
window per arm. It yields to the weighted Qwen3 reservation. The baseline
32/32 workspace runs first against the archive, followed by 256/256
with the same 16K slot, weights, Q8 K and V, one slot and CPU backend.
The later weighted comparison measures checkpoint reuse, prefill time,
memory and rule-following. This diagnostic sent zero generation requests.
[Matched checkpoint trial](2026-12-15-qwen4-checkpoint-source-placement-replay.md)
