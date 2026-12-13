# Worker-pool promises and runtime interruptions

Qwen3 8B Q4's archived worker pool passed **2/10** independent virtual-time
checks. The two newly observed failures are empty input and NaN
concurrency. Each left its exact assertion pending with no virtual timer,
no runnable promise job and no runtime interruption. The original Node
grade remains unset. [Exact guest and source receipts](2026-12-14-worker-pool-quiescence-and-interrupt.json)

| Original deployment | Case | Observed outcome |
|---|---|---|
| Qwen3 8B Q4, GPU37 | Empty input | Returned a promise that remained pending after the guest drained |
| Qwen3 8B Q4, GPU37 | NaN concurrency | Remained pending instead of rejecting with the required range error |
| Qwen3.5 0.8B Q8, CPU | Infinity concurrency | The guest interrupted the call before teardown raised a separate cleanup assertion. The case remains unscored. |

The two delayed positive controls settled after one virtual timer.
The intentionally pending control produced the same quiescent state
as the two 8B cases. An authored infinite loop demonstrated that the
frozen assertion can catch a guest interruption and emit an ordinary
failed assertion. The observer retains QuickJS's interrupt signal,
so resource exits cannot be turned into correctness grades.

The second Infinity run captured the original assertion's caught error
before guest cleanup. The compact reply reported the same interrupted
internal error as the authored loop. The authored validation control
raised the expected range error and exited cleanly. The compact reply
still has **3 passes from 9 scored checks**, plus the unscored Infinity
case. The process-level Node unhandled-rejection check remains open
for both responses. No new model inference was used.
[Original bounded assertions](2026-12-13-compact-and-8b-independent-pool-assertions.md) · [Matrix adoption](2026-12-14-worker-pool-quiescence-matrix-adoption.json)
