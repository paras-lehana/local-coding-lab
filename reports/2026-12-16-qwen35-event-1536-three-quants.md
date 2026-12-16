# Qwen3.5 0.8B code comparison at 1,536 output tokens

Q6_K was the only quant to finish the event-reconciliation task. Its exact
fenced Python passed **1/12** behavior groups in the isolated WASI runner.
The other two responses reached the output limit and retain no behavior grade.

| Weight quant | Output tokens | Whole request | Terminal | Isolated behavior |
|---|---:|---:|---|---:|
| Q4_K_M | 1,536 | 57.35 s | Length | Ungraded |
| Q6_K | 1,458 | 73.12 s | Natural stop | 1/12 |
| Q8_0 | 1,536 | 80.79 s | Length | Ungraded |

Q6 returned fenced source even though the benchmark asks for plain Python.
The code parses. The sort key `-x[1][0]` tries to negate the first event
dictionary for any nonempty group. That explains the eleven behavior
errors and the one pass on the empty list. Source inspection also found
rejection of negative cents, although the contract accepts signed cents.
The original candidate stayed unchanged during grading. The guest denied
directory listing, host-file creation and socket creation.

Every request re-rendered the same **352 input tokens** under one 2K CPU
slot with q8_0 KV, an output allowance of 1,536 tokens, and a 150-second
request deadline. The actual request payloads matched after removing only
the deployment alias. The first weighted Q6 attempt deferred before
generation. Its later bounded run followed verified closure of all four
weighted compact stages, and the weighted Qwen4 and LFM3 profiles retained
their priority. The Q6 safety envelope was separately qualified. Variations
in host load and admission prevent a causal decode-speed comparison.

The Q6 result advances coding coverage and identifies a concrete bug.
Qualifying these quants for this task still requires correct version,
conflict and signed-account handling. A longer budget has produced a
finished response once in these three arms. The next quality test should
change the coding condition deliberately and keep this frozen result.

[Q6 native result](2026-12-16-qwen35-q6-event-1536-after-closed-weighted.json)
· [Isolated grade](2026-12-16-qwen35-q6-event-1536-isolated-grade.json)
· [Q4/Q8 stream verification](2026-12-16-qwen35-weighted-event-1536-streams.json)
· [Ledger adoption](2026-12-16-qwen35-event-1536-three-quants-adoption.json)
· [All configurations](2026-12-16-experiment-tables-qwen35-event-1536-three-quants-v1/index.md)
