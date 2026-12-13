# Qwen4 12K cache comparison · restored serial handoff

The original benchmark observer ended before starting a model. Its
dependency on the earlier Linux worker-pool grader rejected the
terminal status. The replacement observer was verified live after
registration. It waits for the exact current Continue trial, whose
process identity, plan and waiting receipt are pinned. The Continue
trial itself follows the compact context and output-budget cases.

The comparison still runs two fresh CPU-only Qwen4 Q4 profiles.
Both use a **16,384-token slot**, q8_0 K and V, and a **4 GiB**
working-set ceiling. One uses four checkpoint slots with 1,024-token
minimum spacing. The control disables checkpoints. Both receive the
same **12,267-token** cold, repeat and middle-edit inputs and the
**67-token** history-omission check. The **10 GiB RAM**, **12 GiB
commit**, and **3 GiB available-RAM running stop** carry forward.
The experiment preserves the 20-minute scoring window and the
40-minute diagnostic request deadline.

Twelve authored handoff controls passed. They cover a live owner,
PID reuse, wrong command, changed pins, a verified prelaunch deferral
and a verified editor/backend closure. They also refuse uncertain
or inconsistent exits. The observer rechecks native admission and
the retained Windows hardware history before inference. No request
had reached this comparison's native endpoint when its new observer
was verified.

[Registration and controls](2026-12-13-qwen4-12267-after-editor-registration.json)
· [Original frozen questions and control timings](2026-12-13-qwen4-12267-checkpoint-spacing-preflight.json)
