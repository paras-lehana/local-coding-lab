# LFM3 QAD citation gains reproduced with the instruction alone

On the same six successful file results, the added failure-handling
instruction raised LFM3 QAD from **1/8 to 7/8 grounded citations**.
The instruction-only arm reproduced the complete answer from the
combined instruction-and-schema arm byte for byte. The schema-only
arm reproduced the original one-citation answer byte for byte.

| Instruction | Nullable facts and citations | Input tokens | Wall time | Facts | Grounded citations | Absent key citation |
|---|---|---:|---:|---:|---:|---|
| Original | Original shape | 2,400 | 74.71 s | 9/9 | 1/8 | Incorrect |
| Original | Nullable on failed read | 2,400 | 76.13 s | 9/9 | 1/8 | Incorrect |
| Added read-failure instruction | Original shape | 2,488 | 82.12 s | 9/9 | 7/8 | Correct |
| Added read-failure instruction | Nullable on failed read | 2,488 | 77.36 s | 9/9 | 7/8 | Correct |

The added instruction specified when unavailable overrides make
effective values unresolved, kept the independent deletion and key
questions explicit, and told the model to list only successful reads.
All four requests supplied the complete override in this comparison.
They used the same six allowed paths, seed, native 256-token reasoning
budget, 4K CPU context and F16 K/V. All four had zero cached input
tokens. Each produced a complete final on a single request. The
independent controls ran in one owned Job at 1.141 GiB peak resident,
closed with unchanged Windows event inventory, and returned the slot
to the weighted observer.

Both instruction arms still misattributed the cache-deletion decision
and listed the right files in the wrong order. The separate failed-read
arm with the same added instruction returned only 1/7 required nulls
and included the failed file in its inventory. These results isolate the
two changes on one fixture and seed. They give no claim of reliable
failed-read handling or improved real-editor behavior.

[Native evidence for both independent controls](2026-12-16-lfm3-qad-instruction-schema-controls-native.json)
? [Original citation enum baseline](2026-12-16-lfm3-qad-six-source-citation-enum-native.md)
? [Combined instruction, schema and failed read](2026-12-16-lfm3-qad-six-source-failed-override-native.md)
? [Tables](2026-12-16-experiment-tables-lfm3-qad-instruction-schema-controls-v1/index.md)
? [Adoption](2026-12-16-lfm3-qad-instruction-schema-controls-adoption.json)
