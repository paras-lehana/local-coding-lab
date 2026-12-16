# Four CPU cache settings on the same 18,421-token history

Qwen3.5 0.8B Q4_K_M completed the last cache setting using Q4 keys and Q8
values. The cold and repeated answers repeated the `service` citation key.
The frozen grader rejected both JSON objects and left their fact and
citation grades unset. The edited answer passed the strict schema, used the
updated value and scored **7/7 facts and 3/6 exact citations**. The
source-omitted control returned exact `UNKNOWN`.

| CPU keys / values | KV allocated | Cold exact citations | Repeat exact citations | Edited facts | Edited exact citations |
|---|---:|---:|---:|---:|---:|
| Q8 / Q8 | 204 MiB | 3/6 | 3/6 | 7/7 | 3/6 |
| Q4 / Q4 | 108 MiB | 3/6 | 3/6 | 7/7 | 3/6 |
| Q8 / Q4 | 156 MiB | 0/6 | 0/6 | 7/7 | 6/6 |
| Q4 / Q8 | 156 MiB | Ungraded | Ungraded | 7/7 | 3/6 |

Q4/Q4 preserved the Q8/Q8 measured scores with **96 MiB less KV** on this
fixture. Both chose the regional file for three entries that belonged to the
other two files. Q8/Q4 selected the correct files on cold and repeat but
included the inline `File:` label each time. It returned all six exact bare
paths after the edit. The Q4/Q8 duplicate keys remain visible in the path
audit. The audit keeps the raw answer and the original grades.
[Matched payloads, command comparison and citation audit](2026-12-16-qwen35-18421-four-cache-citation-audit.json)

| Q4-key/Q8-value turn | Actual input | Reused | First visible | Whole request |
|---|---:|---:|---:|---:|
| Cold | 18,421 | 0 | 306.09 s | 317.68 s |
| Exact repeat | 18,421 | 18,417 | 0.223 s | 10.94 s |
| Middle edit | 18,421 | 9,097 | 208.99 s | 219.25 s |
| Source omitted | 57 | 0 | 0.397 s | 0.434 s |

The four settings sent identical payloads per turn, with matching runtime
arguments outside the cache types. Q8/Q8 finished under a 360-second
request limit. The other settings use the recorded 600-second diagnostic.
Host load varied. Reused token counts matched across the four settings.
The owned Q4/Q8 Job closed and the complete monitored Windows inventory
was unchanged. LFM3 Q6 then entered admission for the separate six-source
continuation with 2,048 output tokens.

[Fourth setting native evidence](2026-12-16-qwen35-q4-18421-slot32k-reverse-kv-extended-600-native.json)
· [Ledger adoption](2026-12-16-qwen35-q4-18421-slot32k-reverse-kv-extended-600-adoption.json)
· [All configurations](2026-12-16-experiment-tables-qwen35-q4-18421-slot32k-reverse-kv-extended-600-v1/index.md)
· [Q8/Q4 report](2026-12-16-qwen35-q4-18421-slot32k-mixed-kv-extended-600.md)
