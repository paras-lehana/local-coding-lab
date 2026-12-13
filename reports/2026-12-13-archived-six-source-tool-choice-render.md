# Six-source final-only template controls

This offline check used the original first request carrying six exact file
returns for five deployments. Each model's captured template ran through the
pinned llama.cpp b13016 common library. Four variants kept all six verified
returns. A fifth render reproduced the preceding request for the prefix
comparison. The earlier Bonsai and Qwen3.5-9B profiles used different native
builds, so their original archives still need an exact-runtime calibration.
[Archived request timeline](2026-12-13-six-file-answer-timeline-and-final-only-controls.json)
? [Render and request hashes](2026-12-13-archived-six-source-tool-choice-render.json)

| Profile | Original / cached tokens from native archive | Rendered input bytes | Shared bytes with previous request, before ? after removing catalog |
|---|---:|---:|---:|
| Qwen4 Q4, high with 512-token cap | 1,765 / 1,286 | 6,614 | 4,672 ? 51 |
| Bonsai 2.5 PTQ1_0 | 1,811 / 863 | 6,935 | 2,976 ? 228 |
| Qwen3.5-9B Q4, thinking off | 1,820 / 1,604 | 7,064 | 6,333 ? 19 |
| Bolt E4B Q4, thinking off | 1,699 / 1,466 | 5,957 | 5,304 ? 143 |
| Bolt E4B Q4, thinking on | 2,276 / 2,015 | 8,032 | 7,298 ? 153 |

Changing only `tool_choice` to `none` gave the same rendered bytes in all
five profiles. The model still sees the catalog and the tool history. This
gives an isolated test of server tool handling at the handoff. A completed
smaller-model control already showed tool-like text in the final output with
this setting, so score what the user sees as well as structured tool events.
[Native Qwen3 control](2026-12-13-six-file-final-delivery-native-qwen3-q4.json)

An empty catalog saved **601?1,137 rendered bytes** but changed the prefix
near its beginning. This can add prefill on a warm turn. The closing cue kept
the previous-render prefix intact in Qwen4, Bonsai, and Bolt thinking off.
It shortened the matched byte prefix in Qwen3.5-9B and Bolt thinking on. In
the latter it also removed **1,861 bytes** of complete archived reasoning
bodies while retaining all six tool returns. These are byte comparisons.
The archived token counts are measured and the new arms still need native
tokenization and cache timings. [Exact per-arm measurements](2026-12-13-archived-six-source-tool-choice-render.json)

An additional Qwen4 render held the final-only packet and all six files
fixed while varying effort. Explicit `high` matched the original default
and kept **4,672 bytes** in common with the preceding high-effort request.
`low`, `xhigh`, and off each kept only **46 common bytes**, even though
their input lengths differed by at most seven bytes from high. Compare
efforts in independently warmed sessions, then test a mid-chat switch as
its own latency case. Keep the 512-token reasoning and 1,024-token output
limits in the first quality comparison.
[Four exact effort renders](2026-12-13-archived-six-source-tool-choice-render.json)

Start the replay with Qwen4's original versus final-only request, with its
512-token reasoning cap and 1,024-token output limit. Use the same warm-up
request for each warmed arm and verify the actual input and reused token
counts. Compare the closing cue and the empty-catalog arm separately if the
final-only arm stalls or produces tool syntax. Grade final delivery, facts
and linked citations, then check a changed instruction in the editor. No
model generation was started in this pass. Available RAM was **2.15 GiB**
at admission and remained below the native queue's **6 GiB** gate.
[Exact follow-up order](../docs/tasks/2026-12-11-december-article-review/2026-12-11-december-article-review-v0.13.1.md#13-december-six-source-handoff-controls)
