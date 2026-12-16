# Qwen3.5 explicit file citation paths at 18,445 input tokens

Adding an explicit instruction to omit the `File:` label made the
Qwen3.5 0.8B Q4 cold and repeated responses exhaust the output budget.
The changed-rule response still recovered **7/7 facts**. Exact
citations fell from **6/6 to 2/6** as the model appended heading
fragments to four otherwise correct file paths.

| Turn | Original citations | Explicit path instruction | Input tokens reused | Whole request |
|---|---:|---|---:|---:|
| Cold | 0/6 exact, six paths with the inline label | Output limit, 1,024 tokens | 0 | 466.30 s |
| Exact repeat | 0/6 exact, six paths with the inline label | Output limit, 1,024 tokens | 18,441 | 74.88 s |
| Middle edit | 6/6 exact | 2/6 exact, 7/7 facts | 9,097 | 292.12 s |
| Source omitted | Exact `UNKNOWN` | Exact `UNKNOWN` | 0 | 0.43 s |

The original and new profiles used the same Q4 checkpoint, Q8 keys,
Q4 values, **156 MiB** CPU KV arena, and 32K slot. The new instruction
added **24 input tokens**. The six source bodies and the changed
regional value were unchanged. The two incomplete replies had
identical visible bytes and repeated the citations object ten times.
They have no fact or citation grades. Each complete and incomplete
stream was checked against its final usage and response bytes.
[Exact native cases and settings](2026-12-16-qwen35-q8k-q4v-citation-paths-native.json)
[Verbatim citation audit](2026-12-16-qwen35-q8k-q4v-citation-paths-audit.json)
[Terminal and timing audit](2026-12-16-qwen35-q8k-q4v-citation-paths-terminal-audit.json)

Retain the original prompt for this compact configuration. On the
larger Qwen4 editor path, keep the original rule wording for the
changed-file test and verify the paths in the saved result. The
compact result shows why citation formatting and source attribution
deserve separate checks.
[Original mixed-cache baseline](2026-12-16-qwen35-q4-18421-slot32k-mixed-kv-extended-600.md)
[Sealed ledger adoption](2026-12-16-qwen35-q8k-q4v-citation-paths-adoption.json)
[Configurations](2026-12-16-experiment-tables-qwen35-q8k-q4v-citation-paths-v1/index.md)
