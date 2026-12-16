# LFM3 QAD cache precision across three matched seeds

**Keep F16 K/V for this 2K precision profile.** Q8_0 saved about
13.59 MiB of attention cache. At seed 74, it preserved both scores. The
two follow-ups found a lower carried-stock score at seed 73 and an
output-limit stop at seed 75. The source weights, runtime, thinking
ceiling, input IDs, output allowance and sampling matched between
the two formats for each seed.
[Seed 74 evidence](2026-12-16-lfm3-qad-inventory-q8-kv-native.md) · [Two-seed native evidence](2026-12-16-lfm3-qad-q8-cache-seeds-73-75-native.json)

| Seed | F16 frozen / carried | Q8_0 frozen / carried |
|---|---:|---:|
| 73 | 9/10, 13/18 | 8/10, 9/18 |
| 74 | 9/10, 13/18 | 9/10, 13/18 |
| 75 | 8/10, 9/18 | Whole reply reached the 1,024-token cap |

The Q8 seed-75 answer contained one closed Python block. In a separate
isolated replay, the unchanged block passed **9/18** carried-stock
checks. Its capped whole reply still has no quality score. Native
Jobs closed cleanly, the tracked event inventory matched and the
weighted owner resumed. Use longer occupied history and real rereads
when deciding whether the memory savings of quantized K/V justify the
change on larger models.
[Separate capped-code grade](2026-12-16-lfm3-qad-q8-cache-seed75-capped-block.json) · [Configuration adoption](2026-12-16-lfm3-qad-q8-cache-seeds-73-75-adoption.json)
