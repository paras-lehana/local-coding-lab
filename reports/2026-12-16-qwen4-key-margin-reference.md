# Qwen4 cache-key precision when two retrieval candidates nearly tie

The scalar replay preserved the F16 winner in **63/64** crafted
comparisons with Q8 keys and **48/64** with Q4 keys. The new native
probe deferred at the existing **8 GiB** available-commit floor. In
35 samples its peak available commit was **6.185 GiB**, and
peak available RAM was **3.654 GiB**.
[Exact fixture, outputs and admission evidence](2026-12-16-qwen4-key-margin-reference.json)

| Planted relative score gap | F16 keys | Q8 keys | Q4 keys |
|---|---:|---:|---:|
| 0.05% | 8/8 | 7/8 | 4/8 |
| 0.10% | 8/8 | 8/8 | 6/8 |
| 0.20% | 8/8 | 8/8 | 1/8 |
| 0.40% | 8/8 | 8/8 | 6/8 |
| 0.80% | 8/8 | 8/8 | 7/8 |
| 1.60% | 8/8 | 8/8 | 8/8 |
| 3.20% | 8/8 | 8/8 | 8/8 |
| 6.40% | 8/8 | 8/8 | 8/8 |
| All comparisons | 64/64 | 63/64 | 48/64 |

The fixture uses eight seeds, 384 keys, 128 dimensions and one weighted
query head. Each query puts two related keys ahead of unrelated keys.
The second key includes an orthogonal perturbation and a specified
dot-product gap. The expected winner rotates through eight row
positions per gap. Across the full fixture it occupies the earlier row
32 times and the later row 32 times. Eight trials per gap give a
sensitivity check. The variation across nearby rows gives no reliable
estimate of a cutoff.

The reference rounds authored inputs to F32 and the stored scale to F16.
It applies the pinned GGML block quantization and scores dequantized keys
with a scalar dot product and ReLU. The scalar accumulation can differ
from the native vector implementation. The replay reproduced the
top-one and top-eight counts for all six earlier native seed/precision
controls. Two fresh scalar runs returned identical bytes. The new cases
exercise close score differences and give no direct measure of model
answers, file citations or long-chat recall.
[Fixture code](../experiments/cpu-memory/indexer_margin.py)
[Reference quantization](https://github.com/ggml-org/llama.cpp/blob/fac2b1567e5ad734819fb2d30287d7e64721255d/ggml/src/ggml-quants.c#L110)
[CPU indexer](https://github.com/ggml-org/llama.cpp/blob/fac2b1567e5ad734819fb2d30287d7e64721255d/ggml/src/ggml-cpu/ops.cpp#L12721)

For Qwen4's changed-rule trial, keep **Q8 keys and Q8 values** as the
baseline. Changing values to Q4 preserves the Q8 index and saves
**320 MiB** of planned cache and state at 128K. Test Q8/Q4 first for
a smaller cache, then Q4/Q4 on the same ordered source bodies.
Use two versions of a rule with distinct identifiers and require the
current rule and its citation after the edit. Record visible
completion, the referred version and exact memory. The Q4-value arm
still needs its own quality check because the indexer test varies
keys alone. No generation request or model score was added.
[Earlier memory sizing and native controls](2026-12-15-qwen4-cpu-cache-precision-matrix.md)
