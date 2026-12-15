# Qwen3 0.6B Q4 and Q8 on the same CPU runtime

On the frozen event-reconciliation task, **Q4_K_M reached its 1,024-token
limit with an open Python fence and an unfinished function**. **Q8_0
finished naturally in 425 tokens**. Its exact reply and extracted
source matched the earlier Q8 reply byte for byte. The unchanged
source passed **1/12** behavior groups in the existing isolated WASI
run. That grade applies to the reproduced code without a second guest
execution.
[Transport, memory, source hashes and grade binding](2026-12-15-qwen3-event-q4-q8-matched-b13016.json)

| Weight format | Finish | Output tokens | First visible | Whole request | Decode | Behavior |
|---|---|---:|---:|---:|---:|---|
| Q4_K_M | length | 1024 | 1.89 s | 50.26 s | 21.15 tok/s | Unscored |
| Q8_0 | stop | 425 | 2.48 s | 22.14 s | 21.57 tok/s | 1/12 (identical source) |

Both new requests used the same **341 input tokens**, b13016 CPU runtime,
2K slot, q8_0 K/V in RAM, four threads, 16/16 batches, 0.75 GiB working-set
cap, reasoning off and temperature zero. The model weight path and
endpoint alias were the only argument changes. Both native Jobs closed
empty with identical before-and-after Windows event captures. Peak
sampled working sets were **0.568 GiB** and
**0.750 GiB**, respectively.

The Q4 prefix repeatedly emitted the same revision checks and stopped
in an unfinished string. It remains unscored. The Q8 answer rejects
legitimate falsy fields and fails the required account output. Its code
fence fails the bare-source requirement. This comparison measures a
delivery difference on one fixed case. Both variants need stronger
coding evidence before using them for edits without review.
[Original Q8 isolated result](2026-12-15-qwen3-q8-event-result.md)
