# Qwen3.5 Q4, Q6 and Q8 on four exact source attachments

**Q6_K gave the best answer of the three Qwen3.5-0.8B quants on this
fixture, with 2/6 review items.** Q8_0 scored 1/6 and Q4_K_M scored
0/6. A larger weight file gave no quality improvement on this
read-only task.

| Weight quant | Actual input | Output | First visible | Whole request | Review |
|---|---:|---:|---:|---:|---:|
| Q4_K_M | 513 | 327 | 3.23 s | 15.92 s | 0/6 |
| Q6_K | 513 | 293 | 4.00 s | 16.44 s | 2/6 |
| Q8_0 | 513 | 266 | 3.73 s | 17.66 s | 1/6 |

All three requests completed normally under the same output limit.
The request packet changed only the alias. The three deployments
used the same runtime, one 4K CPU slot, Q8 K/V, disabled thinking,
and a 1.25 GiB working-set ceiling. Native prompt bytes and token IDs
matched. Every request contained the same four exact file bodies.
The Windows event inventories matched across both new closures.

Q6 named the active and superseded rules and correctly identified
unknown-key loss. Q8 got the two rule names but claimed the code
lacked an existing-key check. Q4 repeated the active path in place
of the superseded rule and invented a list deadlock. All three missed
the falsy-value guard, failed to explain the shallow copy's ownership
problem correctly, and gave incomplete tests and source inventories.
Each full response stayed below the word limit.

The earlier media fixture gave Q6 and Q8 the same final text and
reached 12/12 fields after Q6 constrained the severity field. That
result concerns a different task. The four-file review gives a
separate result for coding and instruction grounding. The stronger
compact result on the matched direct replay was LFM3 Q6 at **5/6**,
with a much longer completion time.
[Media control](2026-12-16-qwen35-q6-4k-typed-severity.md)
· [LFM3 precision and working set](2026-12-16-lfm3-continue-precision-and-residency.md)

[Q4 native results](2026-12-16-qwen35-q4-continue-read-only-native.json)
· [Q4 quality review](2026-12-16-qwen35-q4-continue-read-only-audit.json)
· [Q6 native comparison](2026-12-16-qwen35-q6-continue-read-only.md)
· [Q8 native results](2026-12-16-qwen35-q8-continue-read-only-native.json)
· [Q8 quality review](2026-12-16-qwen35-q8-continue-read-only-audit.json)
· [All configurations](2026-12-16-experiment-tables-qwen35-q4-continue-read-only-v1/index.md)
