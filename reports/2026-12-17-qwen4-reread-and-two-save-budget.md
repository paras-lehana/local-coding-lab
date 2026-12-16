# Qwen4 two-save context and Continue reread

The full two-save fixture cannot fit the 8K slot with its original
reply budget. Its authored xhigh history renders to 9,621 tokens.
Keeping 2,048 reply tokens and a 128-token margin requires an 11,797-token
slot. The 16K native profile stays queued for the complete workflow.
The existing 8K Continue changed-rule test has a separate owned
workbench and fixture. It is the lighter editor test in the serial
queue after Bonsai and Strata.

| Slot | High tokens left after output and margin | Xhigh tokens left |
|---|---:|---:|
| 8,192 | −3,604 | −3,605 |
| 12,288 | 492 | 491 |
| 16,384 | 4,588 | 4,587 |

These calculations use exact tokenized authored histories. A real
model can return different edits and tool calls, changing the second
turn's occupied length. The 12K result leaves about 500 spare tokens
in this rehearsal. It still needs a live admission and separate
validation. [Native render evidence](2026-12-14-sync-planner-native-token-budget.json)

The prior measured 16K profile allocated 110.12 MiB more than 8K across
attention KV, sparse index and compute buffers. Recurrent state was
unchanged. These reservations and the OS available-RAM counters measure
different things. The difference is much smaller than the 1.70–1.90 GiB
physical RAM gap during the Bonsai handoff. Keep the 16K profile's 10 GiB
RAM and 12 GiB commit checks. [Matched allocation history](2026-12-10-qwen4-q4-cpu16k-occupied-closed.json) ·
[Handoff memory readings](2026-12-17-inkling32-linked-budget-output-controls.md)

## Editor queue and validation

The owned Continue retry is registered behind Strata's terminal
receipt. It reuses the verified grader and all four existing CPU
profiles. The lowest profile keeps a 1 GiB working-set ceiling and
requires 7 GiB available RAM and 12 GiB available commit. A higher
ceiling can be chosen if the two fresh resource readings support it.
No editor window or model request opened during binding. The live
save and current-rule read remain pending.
[Continue verifier](2026-12-16-qwen4-editor-reread-continuity.md) ·
[Existing editor profiles](2026-12-12-qwen4-editor-1gib-fallback-and-serial-queue.json) ·
[Exact budget receipt](2026-12-17-qwen4-reread-and-two-save-budget.json)

Fresh editor registration SHA-256
`85ce8e2e498ac702a59f9011d709e5a667348d2c7d9977f27fe1acbc2c20a633`.

The campaign checklist now pins Inkling's completed supplied-file and
cache grades, Bonsai's completed extended MTP and constructor grades,
and Qwen4's authored token measurement. The checker verified all 58
observed identities, 53 distinct response reports and 173 distinct
checklist reports. All 58 expanded model checklists remain open.
[Candidate roster](../catalog/candidate-roster-50.json)
