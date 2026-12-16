# Qwen3.5 Q6 and Q8 with the same screenshot schema and omission cue

The higher Q8_0 weight precision returned **byte-identical final text**
to Q6_K on both the screenshot and the no-image control. Both passed
the omission condition and returned null for the redacted build commit
in the screenshot. Both copied 10/12 diagnostic fields and failed the
full screenshot rubric. They retained the uppercase severity printed
in the image where the requested contract expected lowercase.

| Weight quant | Screenshot present | Screenshot omitted | Peak resident RAM | Peak Job commit |
|---|---|---|---:|---:|
| Q6_K | 10/12 fields, correct null commit, 19.98 s | Exact empty array and null, 1.32 s | 1.032 GiB | 873.73 MiB |
| Q8_0 | 10/12 fields, correct null commit, 23.05 s | Exact empty array and null, 1.98 s | 1.191 GiB | 873.09 MiB |

The request and native command differed only in model alias and
weights. Both used the same CPU F16 projector, Q8 K/V, one 4,096-token
slot and the same 1,024-token output cap. The screenshot used 998
prompt tokens, including 882 decoded image tokens. The omitted-image
control used 114 prompt tokens with no image positions. Both precisions
produced 168 and 18 output tokens respectively. There was no prompt
cache reuse. Both Q8 answers had verified terminal streams, the Job
closed empty and the monitored Windows history was unchanged.

Use Q6 as the control for this diagnostic. The larger Q8 file
produced the same output and was slower in these two individual
requests. Keep the relative timing and memory observations specific
to these runs. The next language-output experiment can isolate a
lowercase severity enum and verify it on a second screenshot. A
valid response with the expected enum still needs exact code, path,
line, column and message checks.

[Q8 native requests](2026-12-16-qwen35-q8-4k-typed-abstention-native.json)
· [Matched input and output audit](2026-12-16-qwen35-q8-4k-typed-abstention-audit.json)
· [Q6 native and omission comparisons](2026-12-16-qwen35-q6-4k-typed-vision-controls.md)
· [Ledger adoption](2026-12-16-qwen35-q8-4k-typed-abstention-adoption.json)
· [All configurations](2026-12-16-experiment-tables-qwen35-q8-4k-typed-abstention-v1/index.md)
