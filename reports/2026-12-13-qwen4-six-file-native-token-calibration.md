# Qwen4 six-file replay token calibration

The staged Qwen4-35B-A3B Q4_K_M requests are ready for an exact
cold-versus-warm comparison. The default tool setting and
`tool_choice: none` both render **1,765 identical tokens** and retain
all six source returns. The separate catalog and effort changes affect
how much of the warm-up prompt the server can reuse.

| Replay control | Input tokens | Tokens shared with warm-up | Headroom after reserving 1,024 output tokens |
|---|---:|---:|---:|
| Default high, tools automatic | 1,765 | 1,151 | 1,307 |
| Final-only, catalog retained | 1,765 | 1,151 | 1,307 |
| Final-only, catalog removed | 1,614 | 11 | 1,458 |
| Final-only, closing cue appended | 1,792 | 1,151 | 1,280 |
| Explicit high | 1,765 | 1,151 | 1,307 |
| Low | 1,765 | 9 | 1,307 |
| Extra high | 1,766 | 9 | 1,306 |
| Thinking off | 1,766 | 9 | 1,306 |

The warm-up contains three exact source returns and matches the preceding
archived request's 1,151-token input. That historical request generated
136 tokens. The next historical turn reported 1,286 cached tokens. In
the archive that equals the preceding input plus its generated tokens
minus one. The staged warm-up allows just one output token. Use 1,151 as the
shared input prefix for the new comparison and record actual reuse from
each native response. [Staged requests](2026-12-13-qwen4-six-file-native-handoff-preflight.json)
? [Historical usage](2026-12-13-six-file-answer-timeline-and-final-only-controls.json)

The pinned b13016 CPU tokenizer reproduced all 1,040 token IDs from a
separate live archive. The archived and local metadata-only shard matched
byte-for-byte. Its separate tokenizer copy omitted just the three split
metadata fields and had zero weight tensors. The highest observed token
child working set was **122.0 MiB**. All eight staged requests re-rendered
to their expected token-calibrated prompts. No model was loaded, no
response was generated, and there is no new cache-hit or latency result.
[Exact counts, request hashes and controls](2026-12-13-qwen4-six-file-native-token-calibration.json)

Separate same-effort warm-up packets restored **1,151** shared tokens
for low and off and **1,152** for extra high. Off kept 1,151 of its
1,152 primer tokens. These packets retain the same tool history and
output allowances across effort settings.

Run cold auto, cold final-only, warm auto and warm final-only with the
existing high/512 profile and one owned slot. Capture native input and
cache counts, first visible final text, and the exact fact and citation
grades. Use the same effort in the primer and scored request for warm
effort controls. A deliberate in-chat effort change is a separate case.
[Final-answer grader checks](2026-12-13-six-file-final-output-parser-controls.json)
