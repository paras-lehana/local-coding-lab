# Next-model handoff after the Inkling budget controls

The 32-token reasoning control produced the first visible answer in
this matched Compact32 six-file series. It processed 1,796 input tokens,
generated 375 tokens and stopped naturally. Its 751 visible characters
began after 294.66 seconds. Total wall time was 491.53 seconds. The
128-token reasoning and 768-token output control is running. The grade
waits for the two-arm Job to close.
[First visible answer receipt](2026-12-17-inkling32-first-visible-text-observation.json) ·
[384-token matched pair](2026-12-17-inkling32-cpu3k-six-supplied-instructions.md)

| Priority | Next native request | Why this test matters | Entry requirements |
|---|---|---|---|
| 1 | Qwen4 Q4 CPU changed-rule reread and second saved edit | Tests whether the best linked-rule model carries a change into the next real editor action. | 10 GiB available RAM, 12 GiB commit, 12.5 GiB free disk |
| 2 | Bonsai 2.5 27B PTQ1_0 CPU plain decoding on the extended TTL/LRU request | The MTP arm finished in 26m 26s with 34/34 frozen behaviors. Matching the 1,536-token and 3,600-second limits enables a full plain-versus-MTP comparison. | 5.45 GiB available RAM, 9.5 GiB commit, 12.5 GiB free disk |

The checker verified identical Bonsai request bodies and the original
resource guards. The observer waits for closed Inkling ownership,
verifies event history and grades before admitting the next native
request. Bonsai changes drafting only for this comparison. Frozen
functional checks and raw source formatting remain separate metrics.
The initial observer exited before dispatch because its Python lacked
the editor dependency. The replacement uses the existing Python 3.12
environment with the installed editor packages and was verified waiting
with no additional model process.

Registration SHA-256
`221f2e04d460110e7705d13f4daea1b6aadf531164fb92f50ba589ea0d05008c`.

[Bonsai one-proposal result](2026-12-17-bonsai-extended-frozen-ttl-lru.md) ·
[Qwen4 evidence and open editor checks](../docs/tasks/2026-12-11-december-article-review/2026-12-16-decision-and-ranking.md)
