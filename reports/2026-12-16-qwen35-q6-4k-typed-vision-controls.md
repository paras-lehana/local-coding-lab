# Qwen3.5 Q6 screenshot schema and omission controls

A response schema made Qwen3.5-0.8B Q6_K return a raw JSON object in both arms.
It still supplied a fictitious build commit and invented three diagnostics
without an image. Adding one explicit instruction about missing images
and redacted values produced an exact omission response and correctly
returned null for the redacted build commit in the screenshot. The
screenshot reply remained at **10/12 diagnostic fields** because it
returned both severities in uppercase.

| Request condition | Screenshot present | Screenshot omitted |
|---|---|---|
| Original, untyped | Fenced array, 10/12 inner fields, no build field, 19.08 s | Invented diagnostics and hit the 1,024-token cap in 42.21 s |
| Schema only | Raw object, 10/12 fields, incorrect build commit, 19.74 s | Natural stop, three invented diagnostics, 9.84 s |
| Schema and one explicit cue | Raw object, 10/12 fields, correct null build commit, 19.98 s | Exact empty array and null, natural stop in 1.32 s |

The CPU runs used the same Q6 weights, F16 projector, single 4,096-token
slot, Q8 K/V, 1,024 output cap and 1.5 GiB process and Job caps.
Both screenshot arms decoded **882 image tokens in 56 batches**.
The schema alone left prompt counts at 958 with the image and 74
without it. The cue added 40 tokens in both conditions. It specified
the empty-object values for missing input and null for a redacted
commit. It supplied no diagnostic text, locations or codes.

All four controlled requests completed naturally. Peak working set
was 1.033 GiB with schema only and 1.032 GiB with the cue. Peak
Job commit was 873.56 MiB and 873.73 MiB respectively. Both Jobs
closed empty, and the monitored Windows event histories matched
their preflight snapshots. The exact omission result is one
fixture-level success. Q8 reproduced both native final strings in the
[matched follow-up](2026-12-16-qwen35-q8-4k-typed-abstention.md). A severity
enum would be a separate output constraint, and another screenshot
is needed to check generalization.

[Original Q6 and Q8 evidence](2026-12-16-qwen35-q6-q8-4k-screenshot.md)
· [Schema-only native run](2026-12-16-qwen35-q6-4k-typed-screenshot-native.json)
· [Schema and cue native run](2026-12-16-qwen35-q6-4k-typed-abstention-native.json)
· [Request, media and grade audit](2026-12-16-qwen35-q6-4k-typed-vision-controls-audit.json)
· [Ledger adoption](2026-12-16-qwen35-q6-4k-typed-vision-controls-adoption.json)
· [All configurations](2026-12-16-experiment-tables-qwen35-q6-4k-typed-vision-controls-v1/index.md)
