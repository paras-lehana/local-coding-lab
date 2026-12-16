# Bonsai 2.5 short-stream speculation controls

**One proposal is the better setting to carry into the next coding
comparison.** Its 104.32 s total essentially tied the three-proposal
arm at 104.20 s. It delivered the first visible token **6.09 s earlier**
than three proposals and left more available Windows commit. Plain
decoding delivered the first text fastest.
[Exact four-arm telemetry](2026-12-16-bonsai-four-short-streams.json) · [Current configuration matrix](2026-12-16-experiment-tables-bonsai-speculation-streams-v1/index.md)

| CPU profile | First visible | Total 32 tokens | Decode tok/s | Accepted / proposed | Minimum available commit |
|---|---:|---:|---:|---:|---:|
| Plain | 26.90 s | 116.53 s | 0.346 | No draft head | 8.941 GiB |
| Head loaded, proposals blocked | 33.99 s | 113.00 s | 0.392 | 0/0 | 8.884 GiB |
| One proposal | 33.20 s | 104.32 s | 0.436 | 15/15 | 8.858 GiB |
| Three proposals | 39.29 s | 104.20 s | 0.478 | 22/24 | 8.315 GiB |

All streams used the same 35 native input IDs and produced identical
visible bytes at the deliberate output cap. The four owned Jobs closed
and the tracked Windows events stayed unchanged in each arm. The
three-proposal run came within **0.315 GiB** of the 8 GiB available-commit
stop. The timings came from one request per setting with separately
measured host availability.

The next comparable coding run should use the same head and PTQ1_0
artifact with plain, one-proposal and three-proposal settings. Measure
complete code, exact path recovery and changed-rule tests alongside the
draft counts. The larger answer workload can change the benefit of
drafting and its resource footprint.
