# Qwen4 Continue changed-rule evidence across turns

The changed-rule grader now checks the **latest read requested by the
backend**, even when Continue drops earlier messages from a continuation.
The final request must contain exact source returns for every rule read
requested together in that last backend response. If the capture shows
both old and current contents for one of those call IDs, the grader
withholds credit even when the final request shows only the current text.
[Verifier and recorded controls](2026-12-16-qwen4-editor-reread-continuity.json)

| Authored continuation after the archived Qwen4 opening | Result |
|---|---|
| Exact current-rule read and exact answer | Pass |
| Later read returned old contents | No reread credit |
| Two conflicting contents for the same current read | No reread credit |
| Later read disappeared and the older exact return survived | No reread credit |
| Conflicting old contents disappeared before the last request | No reread credit |

The last two cases exposed the gap in the previous check. Both passed
its final-request-only rule evidence test despite the earlier wire
record. The current checks also cover parallel reads with one omitted
result and with both results present. The grader still records exact
answer text independently of the read proof.

The rehearsal reused the original captured Continue opening and the exact
changed source. Its authored follow-ups went through the same SSE reader
and capture hook as the real editor test. All 17 focused tests passed. A
fresh binding checked the patched verifier against all four existing
working-set profiles and their original entry and stop floors. The
smallest editor profile still requires 7 GiB available RAM and 12 GiB
available commit. The rehearsal started zero model or editor requests.
Qwen4's original saved-edit grade remains 6/6, and its actual changed-rule
editor check remains open.
[Original saved edit](2026-12-11-qwen4-continue-exact-saved-merge-behavior.json)
