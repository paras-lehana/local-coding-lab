# Worker-pool assertions for Qwen3.5 0.8B Q8 and Qwen3 8B Q4

**Follow-up.** The two 8B promises remained pending after all guest
jobs and timers drained, giving the 8B reply two passes across ten
virtual-time checks. The compact Infinity trace confirmed a runtime
interruption before the cleanup assertion. It remains unscored.
[New traces and controls](2026-12-14-worker-pool-quiescence-and-interrupt.md)

The original Node grade for Qwen3.5 0.8B ended in a heap failure.
Qwen3 8B's original grader returned no verdict. Both complete
implementations were rerun one assertion at a time in bounded
QuickJS/WebAssembly guests. The frozen assertion inputs and expected
outputs were preserved, while scheduling used virtual timers.

| Original assertion | Qwen3.5 0.8B Q8 | Qwen3 8B Q4 |
|---|---|---|
| Empty input | Pass | Unsettled |
| Reject zero concurrency | Pass | Pass |
| Reject negative concurrency | Pass | Pass |
| Reject fractional concurrency | Fail | Fail |
| Reject NaN concurrency | Fail | Unsettled |
| Reject Infinity concurrency | Guest cleanup aborted | Fail |
| Order and bounded parallelism | Fail | Undefined callback reference |
| Synchronous results | Fail | Undefined callback reference |
| Preserve synchronous throw | Fail | Fail |
| Stop scheduling after observed failure | Fail | Fail |
| **Summary** | **3 passed, 6 failed, 1 unscored** | **2 passed, 6 failed, 2 unscored** |

The 0.8B implementation threw a set of closures on both ordinary
work cases. Its Infinity guest exited with an assertion in
`JS_FreeRuntime` before publishing a verdict. The original V8
heap-exhaustion record and the source review of its unbounded loop
remain separate evidence. The 8B implementation hit an undefined
`fn` reference in both ordinary work cases. Its empty-input and NaN
checks left a pending promise with no guest callback or timer.

All ten positive controls passed. The 30 isolated subprocesses
took **9.002 s** of combined host process time and reached a peak
sampled working set of **121.6 MiB**. The original Node grades
remain unset for these two replies, including the process-level
unhandled-rejection check. This run used the saved sources.

[Exact assertion and host results](2026-12-13-compact-and-8b-independent-pool-assertions.json)
· [Original 0.8B source and isolation review](2026-12-13-qwen35-0p8b-worker-pool-source-and-grader-admission.json)
· [Original 8B isolation evidence](2026-12-13-qwen3-8b-worker-pool-source-and-grade-queue.json)
