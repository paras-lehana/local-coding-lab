# Worker-pool settlement in a bounded QuickJS guest

All four archived implementations reached the three supplemental
checks. The fixture code and selected candidate bytes were verified
against their earlier receipts. These results use virtual timers. The
prior Linux/Node grades and the Node unhandled-rejection check are
separate measurements.

| Archived implementation | Reject while peer is pending | Wait for replacement | Preserve null and stop work | Passes |
|---|---|---|---|---:|
| Recursive Flint UD-IQ3_XXS | Pass | Pass | Pass | 3/3 |
| Qwen4 35B Q4 CPU q8 KV, reasoning cap 512 | Fail | Fail | Pass | 1/3 |
| Qwen2.5-Coder-14B Q4 | Fail | Fail | Fail | 0/3 |
| Qwen3-8B Q4 GPU37 | Fail | Fail | Fail | 0/3 |

Qwen4 did not reject while another worker remained pending and did not
return the two results in order after the replacement was released.
Coder 14B settled too early in the replacement test and lost the null
rejection. Qwen3 8B failed to start the expected workers in the two
scheduling tests. None of those findings revises an original frozen
pass count or supplies a grade for a missing model reply.

The four authored controls matched all **12** saved Node verdicts,
including the exact negative messages. A separate V8 rehearsal checked
the virtual clock before candidate execution. QuickJS 0.32.0 ran
inside WebAssembly with a 32 MiB guest limit. The clock and callbacks
stayed in the guest, and the guest could not see the host process,
module loader, filesystem functions, or fetch. The host used about
**58.1 MiB** peak sampled working set and completed the four answer
checks in **0.312 s** at the first qualifying window. Wall time is
for the diagnostic and includes the host wrapper. The virtual timer
durations are test inputs, with the original Node/Linux scheduler run
still pending.

[Exact settings, artifact pins, and receipts](2026-12-13-quickjs-worker-pool-settlement-diagnostic.json)
· [Original evidence and prepared Linux check](2026-12-13-worker-pool-settlement-cross-model-review.json)
