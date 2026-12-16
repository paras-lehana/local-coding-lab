# Bonsai plain and one-proposal decoding finish the same cache task

Both runs stopped after **788 generated tokens** and delivered
byte-identical Python. The plain answer passed all **34/34 frozen
checks** in its own isolated replay. Every verdict matched the earlier
one-proposal grade. Drafting reduced total time by **12m 50s** on this
fixture, while plain decoding delivered the first visible token sooner.

| Measurement | Plain | One MTP proposal |
|---|---:|---:|
| Visible first token | 115.23 s | 123.58 s |
| Whole request | 39m 15.48s | 26m 25.94s |
| Native decode | 0.35 tok/s | 0.54 tok/s |
| Generated tokens | 788 | 788 |
| Frozen behavior grade | 34/34 | 34/34 |

Both runs used the same 164-token prompt, PTQ1_0 target, 4K CPU slot,
2.75 GiB working-set ceiling, 1,536-token reply budget and 3,600-second
request limit. The visible answer used a fenced Python block in both
conditions, which failed the raw-source format requirement. Separate
earlier constructor tests on the identical Python found that it accepts
Boolean capacity and retains NaN-expiry values. The plain run's
constructor findings reuse that exact-source evidence.
[Plain native and grading receipt](2026-12-17-bonsai-plain-extended-frozen-ttl-lru-native.json) ·
[One-proposal result](2026-12-17-bonsai-extended-frozen-ttl-lru.md) ·
[Constructor evidence](2026-12-17-bonsai-extended-frozen-ttl-lru-constructors.json) ·
[Matrix adoption](2026-12-17-bonsai-plain-extended-frozen-ttl-lru-adoption.json)

## Ownership and grading handoff

The plain native Job closed empty with unchanged monitored Windows
event history. The first grading preflight mistook three waiting Python
observers for inference engines because their working paths contained
`strata`. It ran no guest code. The inventory now recognizes Python
engine entrypoints and keeps the native executable, Ollama inventory,
and port checks. After verifying the observed answer matched the
previously reviewed bytes, the retry passed the same frozen checks
without changing the candidate or sandbox limits. The 24 focused
controller tests include the passive-observer regression.

The Strata build and GPU probe and the owned Qwen4 editor observers
were restarted after confirming their prior processes had only
console helpers and had launched no native stage. Strata is sampling
admission before its new build. The 3.5 GiB Bonsai residency control
remains behind the editor disposition.
[Residency benchmark and subsequent order](2026-12-17-bonsai-plain-residency-and-page-faults.md)
