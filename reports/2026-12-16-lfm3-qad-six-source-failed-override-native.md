# LFM3 QAD claimed a local override file after its read failed

With the override present, LFM3 QAD got **9/9 facts and 7/8 grounded
citations**. When the read returned an explicit error, it marked only
**1/7 unresolved fields** unknown and still reported the override file
as read. It omitted the successful `AGENTS.md` read from that same list.

| Override result | Input | Output | First visible text | Final time | Outcome |
|---|---:|---:|---:|---:|---|
| Complete file | 2,488 tokens | 562 tokens | 57.77 s | 77.36 s | 9/9 facts. 7/8 citations. |
| Explicit read error | 2,364 tokens | 521 tokens | 56.65 s | 75.18 s | 1/7 required null values. 0/7 corresponding null citations. Failed file claimed as read. |

The failure reply used defaults for the six effective configuration
fields and returned null for the Hindi status. It filled in a
citation for each unresolved answer and for the absent API key.
The model kept the independent deletion decision false and cited
its actual supporting file. The successful arm instead attributed
that decision to the local override file. Both final answers were
valid JSON, ended naturally, and failed the required sorted inventory.

Both requests used the same failure-handling instruction, nullable
schema, allowed citation paths and archived tool history. Only the
selected tool result changed. The five other tool results were
identical. The attempted path remained legal in the grammar. The
paired rubric credits only successfully delivered source paths.
The role of required overrides was stated explicitly in both arms.
That instruction and nullable schema differ from the earlier
unrestricted comparison, so this pair alone cannot isolate the effect.
The separate factor controls reproduced the seven-citation answer with
the instruction alone. [Four-arm comparison](2026-12-16-lfm3-qad-instruction-schema-controls-native.md)

A single 4K CPU slot used F16 K/V and 256 native reasoning tokens per
request. Native logs confirmed both budgets and neither reply used
cached input tokens. The job peaked at 1.138 GiB resident, ended cleanly,
and the weighted observer produced another sample. No new file read
or editor change was performed by either request.

[Native evidence](2026-12-16-lfm3-qad-six-source-failed-override-native.json)
? [Earlier citation-only result](2026-12-16-lfm3-qad-six-source-citation-enum-native.md)
? [Tables](2026-12-16-experiment-tables-lfm3-qad-six-source-failed-override-v1/index.md)
? [Adoption](2026-12-16-lfm3-qad-six-source-failed-override-adoption.json)
