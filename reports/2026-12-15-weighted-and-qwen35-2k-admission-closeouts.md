# Weighted models and the Qwen3.5 0.8B 2K coding comparison

The 30-minute Qwen4 and LFM3 admission window collected **300 samples**.
Available commit peaked at **8.333 GiB** against the 12 GiB entry
requirement. The compact Qwen3.5 Q6-first window collected **84 samples**,
with peak available physical RAM of **3.854 GiB** against **4.50 GiB**
before review. Its peak available commit was **6.639 GiB** against
**6.75 GiB**. These windows closed before loading weights.
[Exact throttle, source, tokenizer and dispatcher evidence](2026-12-15-weighted-and-qwen35-2k-admission-closeouts.json)

| Case | Available RAM entry | Available commit entry | State |
|---|---:|---:|---|
| Qwen4 compact scheduler and stock weighted comparison | 7 GiB | 12 GiB | Deferred |
| LFM3 Q6 six-file run | 5 GiB | 12 GiB | Deferred |
| Qwen3.5 0.8B Q6 2K CPU event reconciliation | 4.50 GiB review, 4.25 GiB load | 6.75 GiB | Deferred before review |
| Matched Qwen3.5 0.8B Q4 and Q8 arms | Same as Q6 | Same as Q6 | Waiting behind Q6 |

All three installed Qwen3.5 files share **eight identical serialized
tokenizer records**, including vocabulary, merges, and the embedded
template. The full installed Q6 file also matched its earlier artifact
hash. The 2K case holds the CPU runtime, source prompt, sampler, context
slot, q8_0 K/V cache, and 1,024-token output allowance fixed across the
three weights. The previous 16K comparison keeps its original settings.
[Full-file validation and Windows memory accounting](2026-12-15-windows-commit-and-standby-check.md)

The offline token projection reproduced the actual rendered bytes and
token vectors of three archived native controls. The first projection
missed the embedded template's outer whitespace trim. Applying that
trim restored exact parity, including both source-heavy controls with
1,029 input tokens. On the frozen event task the calibrated projection
gives **352 input tokens**, leaving **544 tokens** after reserving 1,024
for output and 128 for additional margin in the 2,048-token slot.
A native attempt rechecks both the rendered bytes and token IDs before
transmitting the generation request.

One serial observer now handles the next qualifying window. It prefers
Qwen4 and LFM3, then the compact Q6, Q4, and Q8 arms. Nine admission
boundary checks passed. The recorded results cover file checks, input
calibration, and available memory. Model rankings and quality grades stay
with the measured inference cases.
