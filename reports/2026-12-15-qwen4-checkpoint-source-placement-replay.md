# Qwen4 checkpoint placement after an instruction edit

In the pinned llama.cpp replay, the existing **32/32 batch and microbatch**
left only a **13-token checkpoint** eligible after a late file edit. A
**256/256** profile left **256 fresh input tokens** in each of the three
frozen late layouts. The two settings use the same four-checkpoint limit,
minimum spacing of 1,024, prompt and source contents. This is a replay of
checkpoint selection against authored cold state. Live prefill, RAM, and
answer quality remain to be measured.
[All 63 input and setting combinations with native selection receipts](2026-12-15-qwen4-checkpoint-source-placement-replay.json)

| Late-edit input | Exact common prefix | Fresh tokens at 32/32 | Fresh tokens at 256/256 |
|---:|---:|---:|---:|
| 12,267 | 12,043 | 12,254 | 256 |
| 49,123 | 48,899 | 49,110 | 256 |
| 98,332 | 98,108 | 98,319 | 256 |

The server can save near the end of a prompt, with an offset bounded by
the logical batch and the microbatch plus four. With 32/32, both end
checkpoints are past the edited file. Raising only the logical batch to
256 leaves both past it. At logical batch 224, microbatch 219 misses
the edit by one token, while microbatch 220 leaves exactly 224 tokens
to reprocess. At 512/512 the replay leaves 512. An earlier edit still
falls back to the initial 13-token checkpoint in these single-user-message
layouts. The checkpoint-off control has no state to rewind to.
[Pinned server scheduling source](https://github.com/ggml-org/llama.cpp/blob/fac2b1567e5ad734819fb2d30287d7e64721255d/tools/server/server-context.cpp#L4490-L4566)
· [Upstream rationale for the two near-end checkpoints](https://github.com/ggml-org/llama.cpp/pull/20288)

The scheduling replay reproduced all six checkpoint creation positions
and the four remaining positions in the archived 6,236-token run. The
compiled `server_prompt::get_reuse` function then reproduced the archive's
6,232-token repeat restore and 3,009-token changed-file restore. Its text
position adapter follows the native no-media branches. The new cases feed
that function authored checkpoint positions for single-slot, text-only
prompts with recurrent state. The compile needed **56.11 MiB** peak Job
commit and the selector **1.88 MiB**. All Jobs closed and zero generation
requests were sent.
[Native selection source](https://github.com/ggml-org/llama.cpp/blob/fac2b1567e5ad734819fb2d30287d7e64721255d/tools/server/server-slot-sched.cpp#L13-L57)
· [Archived native checkpoint run](2026-12-10-qwen4-multiturn-6236-cp4-spacing1024-closed.json)

Keep the pending **12,267-token original-middle 32/32 checkpoint-off vs
checkpoint-on pair**. Then add separate cold and edited runs with the late
layout at **32/32 and 256/256**, keeping four checkpoints and all other
settings fixed. At 256/256, match late and middle source placement to
separate batch effects from source order. Carry forward the unchanged-repeat
and omitted-source controls, measure actual restored tokens and peak host
and GPU memory, and grade the updated rule, citation and missing-source
reply. Require the existing **20% edited-prefill improvement** and full
correctness before advancing the layout into a live editor trial. Leave
the 64K and 128K weighted runs behind the established 32K control.
[Frozen 12K sources and acceptance rule](2026-12-13-qwen4-12267-source-order-prefix.md)
· [Verified 49K and 98K sources](2026-12-15-qwen4-long-context-source-order.md)
