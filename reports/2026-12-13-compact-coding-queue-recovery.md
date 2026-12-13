# Compact coding queue recovery

The new observer carries forward the frozen Qwen3.5-0.8B Q6_K and Q8_0
comparison. It stages **24 baseline coding requests**, 12 for each quant
at the original 2,048-token reply allowance. It also preserves the **nine
4,096-token controls** for Q4_K_M, Q6_K and Q8_0. The original closed
observers and both plans remain traceable by hash.
[Initial capacity closure](2026-12-13-qwen4-file-replay-worker-and-compact-closure.md)

The observer verified the identities of the running Q4, occupied-context,
LFM3 and priority observers. It will wait for their accepted terminal
receipts, then require consecutive qualifying capacity samples and a free
native endpoint. Compact startup still requires **6 GiB available RAM**,
**12 GiB available commit**, and **12.53125 GiB free on E:**. Existing
startup, runtime and shutdown checks remain part of each native worker.
The 4,096-token runs require the original per-case proof of matching
2,048-token native inputs across all three quants. The live recovery
observer had sent zero generation requests when verified.
[Frozen coding and reply-cap controls](2026-12-13-compact-coding-input-and-output-cap-calibration.md)

## RAM sample

| Windows counter | Measured |
|---|---:|
| Available physical memory | 2.01 GiB |
| Standby pages included in available memory | 1.55 GiB |
| Free and zeroed pages | 463.92 MiB |
| Modified pages | 31.10 MiB |
| Free storage on E: | 12.67 GiB |
| Private commit across the five lab observers | 173.83 MiB |
| Recovery observer working set | 40.61 MiB |

The standby and free-page counters add up to the Windows available-memory
reading. Clearing standby therefore offers no additional admission
headroom in this sample. No llama.cpp or Strata server was present in the
process snapshot. The lab observers continue to watch for real headroom.
[Counter readings and live process receipt](2026-12-13-compact-coding-queue-recovery.json)

Four offline controls verified the frozen manifests, the two-sample gate,
the same-PID and reused-PID cases, and the larger-cap dependency.
