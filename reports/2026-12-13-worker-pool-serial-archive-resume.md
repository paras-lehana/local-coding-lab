# Resume two archived worker-pool diagnostics after CSV

Two original frozen worker-pool grades are still unresolved.
Qwen3.5-0.8B Q8's original grader exhausted its V8 heap. Qwen3-8B Q4
returned a complete answer and has no original assertion verdict.
Their earlier diagnostic windows closed before launch. The maximum
available RAM was **3.97 GiB** for the compact retry and **3.02 GiB**
for the Qwen3-8B retry, below the **4.5 GiB** entry floor.

A verified Windows observer now waits behind the existing CSV grading
observer. It checks the exact prior PID, process birth, plan and
terminal receipts. It also verifies the native predecessors' closure.
WSL admission requires two samples at or above **4.5 GiB** and an
idle Ubuntu guest and native endpoint. Two consecutive samples below
**3 GiB** request a stop during grading. The Linux supervisor stops only
its own active diagnostic process group and preserves finished receipts.

The queue binds each original answer and selected source by hash.
For each model, the existing Linux runner tests an authored control
before the selected candidate, then executes ten original assertions
in fresh isolated processes with a pinned Node binary. Resource stops
and absent assertion results keep their own dispositions. Its
per-assertion results are separate from the original frozen grades.

Seven offline controls passed, covering the live predecessor identity,
RAM thresholds, closure matching, cancellation and exact worker scope.
No guest, candidate or model was launched during registration.
[Queue and source evidence](2026-12-13-worker-pool-serial-archive-resume.json)
· [The existing CSV observer](2026-12-13-csv-v2-isolated-queue-registration.md)

## Updated checklist pointers

The original coding results and remaining gaps are now pinned for
**15 models**. This includes the coherent 12-task conditions, per-case
behavior, and live registration for the two worker-pool diagnostics.
The same **58** model identities have native replies and all expanded
checklists remain open.
[Checklist changes and exact references](2026-12-13-checklist-frozen-coding-and-worker-pool-resume.json)
