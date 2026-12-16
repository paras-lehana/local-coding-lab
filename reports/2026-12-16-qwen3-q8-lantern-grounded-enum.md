# Qwen3 Q8 citation choices in the Lantern recovery test

Restricting citations to paths from successful supplied reads produced
**byte-identical visible answers** in both cases. Qwen3 0.6B cited
`AGENTS.md` twice. That file was a valid schema choice. The policy lived
in a different file in each case. Neither reply passed the full rubric.

| Case | Input tokens | Permitted paths | Returned citation | Correct delays | Total time |
|---|---:|---:|---|---:|---:|
| Primary file present | 455 | 4 | `AGENTS.md` | 4/5 | 5.58 s |
| Primary missing, replacement available | 530 | 5 | `AGENTS.md` | 0/5 | 5.49 s |

The two new requests reused the source-and-arithmetic cue, exact files,
native input tokens, a 2K CPU slot, a 160-token reply cap, seed 73 and
temperature zero. The only payload change added an enum to the existing
citation field. The second enum included the replacement policy and
excluded the primary path because its read returned an explicit error.
The original cue-only replies scored 4/5 delays for the primary and 0/5
for recovery. The same scores held with the enum.

This trial exercised two supplied histories. An omitted policy remained
outside this matched pair because that case requires a bare literal.
A live editor still needs to discover the correct rule, handle the failed
read, and save a change that passes the separate behavior checks. The
owned CPU Job closed and the Windows event inventory matched.

[Matched source-and-arithmetic cue](2026-12-16-qwen3-q8-lantern-read-and-calculate-native.md)
[Exact requests and grades](2026-12-16-qwen3-q8-lantern-grounded-enum-native.json)
[Configuration and attempts](2026-12-16-experiment-tables-qwen3-lantern-grounded-enum-v1/index.md)
