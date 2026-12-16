# Qwen3.5 Q6 screenshot severity enum

Adding a lowercase severity enum raised the Qwen3.5-0.8B Q6_K
screenshot score from **10/12 to 12/12**. It returned the two
diagnostics in screen order, with the exact code, path, line,
column and message for each. It preserved the correct null value
for the redacted build commit. The omitted-image control again
returned the exact empty diagnostics array and null.

| Q6 response format | Screenshot grade | Omitted image | Wall time, image / omitted |
|---|---|---|---|
| Typed schema plus explicit fallback | 10/12 fields, correct null commit | Exact | 19.98 s / 1.32 s |
| Same schema with lowercase severity enum | 12/12 fields, exact full object | Exact | 20.50 s / 1.37 s |

The allowed severity values were `error`, `warning`, `info` and
`hint`. The request differed only in the severity field definition.
Both arms retained the same prompt, Q6 weights, 4K CPU slot, Q8 K/V,
F16 projector and output allowance. The native decoder processed
882 image tokens in 56 batches. The reply used 168 output tokens
with the image and 18 without. The complete streams matched the
original responses. The owned Job closed empty with unchanged
monitored Windows events.

This fixture required lowercase values already. That instruction
alone had left both values uppercase. The schema allowed the
decoder to conform to the expected values while leaving all other
fields independently gradable. Check a different screenshot before
treating this as a wider accuracy improvement. The experiment
leaves the Qwen4 instruction and coding rank unchanged.

[Earlier Q6 schema and fallback](2026-12-16-qwen35-q6-4k-typed-vision-controls.md)
· [Exact native trace](2026-12-16-qwen35-q6-4k-typed-severity-native.json)
· [Wire and grade audit](2026-12-16-qwen35-q6-4k-typed-severity-audit.json)
· [Ledger adoption](2026-12-16-qwen35-q6-4k-typed-severity-adoption.json)
· [All configurations](2026-12-16-experiment-tables-qwen35-q6-4k-typed-severity-v1/index.md)
