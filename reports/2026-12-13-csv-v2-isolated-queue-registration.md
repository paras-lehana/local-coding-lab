# Isolated CSV grading queue

The live observer follows the compact recovery, Qwen4 CPU replay, Q4
coding, occupied-context, LFM3, and priority owners. It checks each
process identity and its terminal receipt before admitting the CSV batch.
It then waits for two real samples with at least **4.5 GiB available
RAM** and checks that the native endpoint and Ubuntu guest are idle.
The last verified sample had **1.54 GiB available**. No Ubuntu grading
process has started.
[Staged sources and frozen diagnostic](2026-12-13-csv-v2-diagnostic-registration.md)

The batch will grade the **12 unchanged complete answers** against
the 32 supplemental checks. Every candidate uses a fresh isolated
process and its exact reviewed source hash. It stores each completed
receipt before advancing. Two consecutive readings below **3 GiB**
send a cancellation request to the owned Linux supervisor. The
supervisor stops the active grading process group, retains finished
receipts, and lets the Ubuntu guest exit normally.

Six offline controls verified the six predecessor identities, the
two-sample entry and stop floors, Ubuntu guest detection, the terminal
receipt requirement, the full 12-source order, and cancellation after a
completed source. Model generation and actual isolated grading remain
pending.
[Queue and process evidence](2026-12-13-csv-v2-isolated-queue-registration.json)
