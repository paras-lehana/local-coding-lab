# Qwen3.5 0.8B Q4 with literal Unicode in supplied source history

Changing three tool results from escaped to literal Unicode saved **75
input tokens (2.7%)**. Both replies recovered **3/9 facts**. The literal
reply cited **1/8** sources correctly and changed the required null
absence citation into the string `null`. Each arm was one request.

| Tool-result serialization | Input tokens | Output tokens | First visible text | Wall time | Peak resident | Facts | Grounded citations |
|---|---:|---:|---:|---:|---:|---:|---:|
| Escaped | 2,750 | 625 | 22.99 s | 38.54 s | 0.687 GiB | 3/9 | 0/8 |
| Literal Unicode | 2,675 | 605 | 22.21 s | 34.78 s | 0.687 GiB | 3/9 | 1/8 |

Both replies stopped naturally and were valid JSON. Both omitted
`AGENTS.md` from the claimed inventory and returned default values
for the endpoint, cache directory and timeout. Both missed the disabled
local override and zero retries. The literal answer used the runtime
policy path for all eight non-null fields, matching only the service
citation. Both kept the same Hindi status, which differs from the
fixture's required literal. Both failed the strict answer contract.

The decoded path and content of every supplied file were equal to the
escaped control. Only the result strings for `.claude/CLAUDE.md`,
`docs/hosts/studio.md` and `docs/policies/local-overrides.md` changed.
Both used the same runtime, model, seed, schema, 4K CPU slot, F16 K/V
and 1,024-token output cap. Native logs confirm a 256-token reasoning
budget, forced completion of reasoning and separate final text in both
arms. No new tool call or read ran. The weighted queue produced fresh
samples after the owned Windows Job exited. LFM3 QAD's matched literal
arm is still awaiting admission.

[Native evidence](2026-12-16-qwen35-q4-six-source-unicode-native.json)
? [Escaped control](2026-12-16-qwen35-q4-six-source-typed-final-native.json)
? [QAD admission](2026-12-16-lfm3-qad-six-source-unicode-admission.json)
? [Tables](2026-12-16-experiment-tables-qwen35-q4-six-source-unicode-v1/index.md)
? [Adoption](2026-12-16-qwen35-q4-six-source-unicode-adoption.json)
