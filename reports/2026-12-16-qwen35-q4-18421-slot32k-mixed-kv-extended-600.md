# Q8 keys and Q4 values on 18,421 occupied input tokens

The Qwen3.5 0.8B Q4_K_M CPU run completed all four turns in its 32K
slot. Every source-backed turn recovered all seven facts. The cold
and repeat replies scored **0/6 exact citations**. The edited turn
returned the changed value and scored **6/6 exact citations**.

| Turn | Actual input | Reused | First visible | Whole request | Exact citations |
|---|---:|---:|---:|---:|---:|
| Cold | 18,421 | 0 | 396.77 s | 409.13 s | 0/6 |
| Exact repeat | 18,421 | 18,417 | 0.267 s | 13.15 s | 0/6 |
| Middle edit | 18,421 | 9,097 | 300.22 s | 311.97 s | 6/6 |
| Source omitted | 57 | 0 | 0.415 s | 0.449 s | Exact `UNKNOWN` |

The raw cold and repeat answers identify the correct files for all six
facts. Each citation begins with `File: `, which comes from the inline
source labels and causes every exact comparison to fail. The edit's paths
are already bare strings. In both Q8/Q8 and Q4/Q4, the model instead gave
the regional file for all six fields, misattributing three. The separate
path audit keeps all original scores and distinguishes label copying from
selecting the wrong file. [Verbatim synthetic paths and verification](2026-12-16-qwen35-18421-citation-prefix-audit.json)

The mixed format used **156 MiB** of CPU KV and **19.27 MiB** of recurrent
state. Q4/Q4 used 108 MiB and Q8/Q8 used 204 MiB in the same slot. The
mixed run peaked at 0.843 GiB resident. The lowest sampled available
physical RAM and commit were 3.344 and 4.208 GiB. Input tokens, terminal
streams, blank omitted history and owned Windows Job closure all passed
verification. Windows reported the same monitored event inventory before
and after. These results describe the synthetic fixture and observed
sessions under varying host load.

Use the reverse precision arm on the frozen inputs to complete the
cache comparison. A separate later prompt can say to return the bare
path without the inline `File:` label. Evaluate that change against the
current cold and edited outputs before adopting it for real source tasks.

[Native evidence](2026-12-16-qwen35-q4-18421-slot32k-mixed-kv-extended-600-native.json)
· [Ledger adoption](2026-12-16-qwen35-q4-18421-slot32k-mixed-kv-extended-600-adoption.json)
· [All configurations](2026-12-16-experiment-tables-qwen35-q4-18421-slot32k-mixed-kv-extended-600-v1/index.md)
· [Q4/Q4 comparison](2026-12-16-qwen35-q4-18421-slot32k-q4-kv-extended-600.md)
