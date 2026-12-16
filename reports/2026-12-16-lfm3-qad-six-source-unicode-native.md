# LFM3 QAD recovered all nine facts with literal Unicode

Literal Unicode in three supplied file results raised LFM3 QAD's score
from **2/9 to 9/9 facts**. The reply preserved the exact Hindi status and
cache path, applied the overrides and kept the absent key null. Both
answers scored **1/8 grounded citations**. Each condition ran once.

| Tool-result serialization | Input tokens | Output tokens | First visible text | Total time | Peak resident | Facts | Grounded citations |
|---|---:|---:|---:|---:|---:|---:|---:|
| Escaped | 2,440 | 537 | 56.60 s | 76.41 s | 1.149 GiB | 2/9 | 1/8 |
| Literal Unicode | 2,400 | 542 | 56.28 s | 74.76 s | 1.138 GiB | 9/9 | 1/8 |

The literal answer named all six files out of the required order, which
failed the strict schema check. A field-by-field inspection found that
each of the seven incorrect citation paths differed from the expected path
by one leading dot. All eight exact citation scores remain based on the
original reply. The answer came from already supplied tool results. The
model made zero new file reads and zero new tool requests. Qwen3.5 Q4's
separate escaped/literal pair remained at 3/9 facts under this change.

The same frozen decoded file values, 4K CPU slot, F16 K/V, one slot,
JSON schema, tool choice none, seed 73 and 1,024-token output cap applied
to both QAD arms. The native runtime activated and exhausted the 256-token
reasoning budget, then produced a complete visible final. Both requests
had zero cached prompt tokens. The successful retry followed five
consecutive qualifying memory samples. RAM and commit stayed above the
run's stop thresholds, and a new weighted-queue sample arrived after the
owned Windows Job closed. The earlier deferred window remains recorded.

Next use an unchanged literal-history request with citation strings
restricted to the six actual paths and the same nullable absence field.
Leave the inventory schema unchanged so a bad list still fails the
original rubric. Repeat without the local override result to test
absence behavior separately. Keep original answers alongside every score.

[Native evidence](2026-12-16-lfm3-qad-six-source-unicode-native.json)
? [Escaped control](2026-12-16-lfm3-qad-six-source-typed-final-native.md)
? [Earlier admission](2026-12-16-lfm3-qad-six-source-unicode-admission.json)
? [Qwen3.5 pair](2026-12-16-qwen35-q4-six-source-unicode-native.md)
? [Tables](2026-12-16-experiment-tables-lfm3-qad-six-source-unicode-v1/index.md)
? [Adoption](2026-12-16-lfm3-qad-six-source-unicode-adoption.json)
