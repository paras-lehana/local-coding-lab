# Qwen3.5 and LFM3 on four exact Continue attachments

Qwen3.5-0.8B Q6_K finished the frozen read-only file question in
**16.44 s** with **2/6 review items**. LFM3 QAD Q4_0 with a
128-token reasoning budget took **55.74 s** and scored **4/6**.
Qwen stayed under the 250-word limit. LFM3's 378 whitespace-delimited
words exceeded it. Qwen4's earlier real Continue run remains the
quality reference at 6/6 on this question with a different history.

| Deployment | Input tokens | Output tokens | First visible text | Whole request | Completed quality |
|---|---:|---:|---:|---:|---|
| Qwen3.5 0.8B Q6, thinking off | 513 | 293 | 4.00 s | 16.44 s | 2/6 |
| LFM3 1.7B QAD Q4_0, default | 507 | 1,024 | No visible text | 75.12 s | Output cap |
| LFM3 1.7B QAD Q4_0, reasoning budget 128 | 507 | 747 | 17.19 s | 55.74 s | 4/6 |
| LFM3 1.7B QAD Q4_0, reasoning budget 256 | 507 | 847 | 24.33 s | 62.08 s | 3/6 |

Qwen identified both Python rule paths and explained the dropped
unknown keys. It missed the condition that prevents `False` or
`0` from overriding a default. It saw an in-place operation but
missed the shallow copy that allows the original nested dictionary
to be mutated. Suggested type and non-null assertions would miss
both failures. It gave no inventory of the four attached files.

The frozen API request matched the LFM3 default request apart from
the model alias. The models use different tokenizers and deployment
settings. All four source hashes matched and the actual prompt
contained the four bodies without substitution. Qwen's run used one
4K CPU slot, Q8 K/V, disabled thinking and the same 1,024-token
response allowance. The verified natural reply contained no hidden
reasoning or tool calls. The owned Job closed empty, and the Windows
event snapshots matched.

The visual fixture rewarded an explicit severity enum on this
same small Qwen. The read-only file task exposes weaker bug tracing
and incomplete source inventory. Use the two measurements for
their respective workloads. This direct replay does not establish
live model selection, Copilot transport or a verified editor save.

[Native Qwen evidence](2026-12-16-qwen35-q6-continue-read-only-native.json)
· [Exact quality review](2026-12-16-qwen35-q6-continue-read-only-audit.json)
· [Matched LFM3 controls](2026-12-16-lfm3-qad-continue-read-only-reasoning.md)
· [Original editor comparison](2026-12-16-continue-matched-read-only.md)
· [Ledger adoption](2026-12-16-qwen35-q6-continue-read-only-adoption.json)
· [All configurations](2026-12-16-experiment-tables-qwen35-q6-continue-read-only-v1/index.md)
