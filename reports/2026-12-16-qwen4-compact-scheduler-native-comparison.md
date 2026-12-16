# Qwen4 35B Q4_K_M · stock and compact CPU scheduler

All six greeting requests returned exact `READY`. The compact scheduler
was active in its own arm. Its off-mode reply was 0.02 seconds faster than
the candidate's default scheduler; its high-mode reply took 0.63 seconds
longer. These short controls leave the incumbent runtime and coding
ranking in place.

| Runtime | Thinking off | High effort | Lowest sampled available RAM |
|---|---:|---:|---:|
| Installed CPU build | 11.43 s | 43.80 s | 7.26 GiB |
| Candidate with default scheduler | 11.02 s | 41.90 s | 7.37 GiB |
| Candidate with compact scheduler | 11.00 s | 42.52 s | 7.68 GiB |

The three arms used the identical Q4_K_M weights and greeting payloads,
one 2K slot and the same 1 GiB resident cap. The runs were sequential,
so mapped-page residency and host load could contribute to the small
timing differences. High effort generated 24 completion tokens including
reasoning, compared with two tokens with thinking off.

The original weighted observer supplied its own `observe` argument
to the Qwen4 runner. Replaying only the CLI parser reproduced the
preparation exit. The direct run used the runner's own arguments and
preserved the 7 GiB RAM and 12 GiB commit entry floors. The changed-rule
and saved-edit task still needs its separate 16K profile.

[Six native replies and closure receipts](2026-12-16-qwen4-compact-scheduler-native-comparison.json)
· [Exact dispatch recovery](2026-12-16-qwen4-weighted-cli-recovery.json)
