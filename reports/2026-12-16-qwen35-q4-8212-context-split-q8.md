# Qwen3.5 Q4 at 8,212 occupied tokens

The same 16K CPU slot reused **8,208 of 8,212 tokens** on an exact repeat and
**3,992 tokens** after the middle rule changed. Reserved K/V stayed at
**102 MiB** as occupied input nearly doubled. Peak server working set stayed
near **0.785 GiB** on both rungs. Cold time increased from **34.59 s** at
4,129 tokens to **86.75 s** at 8,212 tokens.

| 8,212-token turn | Cache reuse | First visible text | Total | Facts | Exact citations |
|---|---:|---:|---:|---:|---:|
| Cold | 0 | 79.51 s | 86.75 s | 7/7 | 2/6 |
| Repeat | 8,208 | 0.19 s | 7.77 s | 7/7 | 2/6 |
| Middle rule edit | 3,992 | 58.59 s | 65.26 s | 7/7 | 0/6 |
| Omit source, 57 input tokens | 0 | 0.47 s | 0.50 s | Exact `UNKNOWN` | |

Native logs recorded a checkpoint at the new user-message boundary. The
first changed token was at index 4,010. The edited turn rebuilt the suffix,
applied the new rule and produced the same visible answer as the 4,129-token
edit. Both cold and repeat correctly cited service and region and gave the
same answer byte for byte. No source-backed answer had all citations correct.

Both rungs split the user history, retained the original source text and used
q8_0 K/V, a 19.27 MiB recurrent allocation and four checkpoint slots with
1,024-token minimum spacing. Windows retained at least 3.81 GiB physical RAM
and 4.63 GiB commit during the 8,212-token run. The model used no CUDA layers.
All response streams and token IDs verified. The owned Job closed and the
weighted observer resumed.

These measurements track occupied context within a fixed allocation. The
12,260-token input is calibrated offline. Assess the allocation separately
when changing the configured slot size and grade real retrieval in the editor.

[Native evidence](2026-12-16-qwen35-q4-8212-context-split-q8-native.json)
· [4,129-token comparison](2026-12-16-qwen35-q4-4129-context-split-q8.md)
· [Experiment tables](2026-12-16-experiment-tables-qwen35-q4-8212-context-split-q8-v1/index.md)
· [Ledger adoption](2026-12-16-qwen35-q4-8212-context-split-q8-adoption.json)
