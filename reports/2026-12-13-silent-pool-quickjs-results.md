# Worker-pool settlement after a silent original grader exit

Two complete archived replies had no original eleven-check verdict.
The isolated runner exited with zero output. We tested the unchanged
sources on the three supplemental QuickJS cases alongside the archived
thinking-off reply from Qwen3 1.7B.

| Archived profile | Original Node verdict | Reject while peer is pending | Wait for replacement | Preserve null and stop work | Supplemental /3 |
|---|---:|---|---|---|---:|
| Qwen3.5 9B Q4 | Unset | Fail | Fail | Pass | 1 |
| Qwen3 1.7B Q6, thinking off | 4/11 | Fail | Fail | Pass | 1 |
| Qwen3 1.7B Q6, reasoning cap 512 | Unset | Fail | Fail | Fail | 0 |

The 9B reply preserved a synchronous null rejection, but failed to
deliver the asynchronous rejection while a peer remained pending and
failed to start a replacement. The 1.7B thinking-off reply started its
replacement and settled before it finished. The capped reply failed
to start two workers together, failed to start a replacement, and
failed to preserve the null rejection. The matched 1.7B pair changed
the serialized model alias and reasoning-budget fields. The observed
failure differences apply to these two exact replies.

Four maintainer-authored references reproduced the earlier virtual-time
outcomes before the three candidates ran. The candidate subprocess
used **56.4 MiB** sampled peak working set and ended in **0.313 s**.
All callbacks and virtual timers remained in the bounded guest. The
Node-level unhandled-rejection observation remains unset. All original
verdicts are preserved, and the trial used zero new model requests.

[Exact inputs and verdicts](2026-12-13-silent-pool-quickjs-results.json)
· [Original source reviews](2026-12-13-worker-pool-silent-exit-source-review.json)
· [Shared diagnostic controls](2026-12-13-quickjs-worker-pool-settlement-diagnostic.md)
