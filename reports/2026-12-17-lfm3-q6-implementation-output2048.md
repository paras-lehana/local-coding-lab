# Stock LFM3 Q6 at 1,024 and 2,048 output tokens

The 2,048-token run reproduced all 3,980 visible characters from the short
run and then added more unfinished code and design notes. The server
stopped at the new output limit. It still returned no closed Python block
or complete implementation, so this comparison carries no behavior grade.

| Output cap | First visible | Wall time | Lowest available RAM | Final output |
|---:|---:|---:|---:|---|
| 1,024 | 15.64 s | 84.80 s | 6.109 GiB | 3,980 characters, unfinished |
| 2,048 | 14.91 s | 168.03 s | 6.384 GiB | 8,932 characters, unfinished |

The exact payload differs only in `max_tokens`. Both received the same
499 rendered tokens and four attachments, a 128-token reasoning allowance,
and one 4K CPU f16 K/V slot at 1.50 GiB resident. The full short-run prefix
arrived at 84.91 s in the longer run. Both Windows Jobs closed and the
recorded event inventories stayed identical.

Use the same four source files and coding question on Bonsai PTQ1_0 next.
The available CPU profile uses one draft proposal and thinking off, so the
cross-model comparison must show the different templates and reasoning
settings. The separate failed-read and editor-save cases stay open.

[2,048-token native measurement](2026-12-17-lfm3-q6-implementation-output2048.json) ·
[1,024-token baseline](2026-12-17-lfm3-q6-implementation-with-headroom.md) ·
[Adoption](2026-12-17-lfm3-q6-implementation-output2048-adoption.json)
