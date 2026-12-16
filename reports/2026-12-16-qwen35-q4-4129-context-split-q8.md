# An earlier message boundary restores edited context

Splitting the supplied history immediately before the region rule let llama.cpp
restore **1,951 tokens** after that rule changed. Qwen3.5 0.8B Q4 returned the
updated value in **22.81 s**, down from **34.00 s** with the joined history.
All source-backed answers correctly recalled **7/7 facts** and gave **0/6 exact
citations**. Both layouts produced byte-identical visible answers for each
corresponding turn.

| Turn | Joined cached tokens | Split cached tokens | Joined first text / total | Split first text / total |
|---|---:|---:|---:|---:|
| Cold | 0 | 0 | 27.69 / 32.94 s | 29.21 / 34.59 s |
| Exact repeat | 4,121 | 4,125 | 0.14 / 5.27 s | 0.14 / 5.97 s |
| Changed middle rule | 0 | 1,951 | 27.93 / 34.00 s | 17.39 / 22.81 s |
| Source omitted, exact `UNKNOWN` | 0 | 0 | 0.37 / 0.40 s | 0.37 / 0.40 s |

The same source bytes were present in both layouts. The additional user
message brought the rendered prompt from 4,125 to 4,129 tokens. The first
changed token was at index 1,969. llama.cpp restored the 1,951-token checkpoint
and invalidated the later ones. Each arm used one 16,384-token CPU slot,
q8_0 K/V, four allowed checkpoints, and 1,024-token minimum spacing. All four
streams terminated normally and matched the independently rendered token IDs.

The server allocated 102 MiB for K/V and 19.27 MiB for recurrent state. Peak
resident memory was 0.784 GiB with the split and 0.765 GiB with the joined
history. During the split run, Windows retained at least 4.33 GiB available
physical memory and 4.95 GiB available commit. The weighted queue resumed
with its six profiles in order after the owned process closed. The Windows
event inventory was unchanged during the scope.

This one-seed comparison isolates caching behavior with supplied files.
Longer split inputs at 8,212 and 12,260 tokens were calibrated offline.
Run those natively to see whether the benefit persists and use actual editor
file reads to measure grounding separately.

[Native receipt](2026-12-16-qwen35-q4-4129-context-split-q8-native.json)
· [Joined comparison](2026-12-16-qwen35-q4-4125-context-cp4.md)
· [Experiment tables](2026-12-16-experiment-tables-qwen35-q4-4129-context-split-q8-v1/index.md)
· [Ledger adoption](2026-12-16-qwen35-q4-4129-context-split-q8-adoption.json)
