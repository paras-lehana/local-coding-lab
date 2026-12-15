# Qwen4 CPU cache precision at 16K, 64K and 128K

At 128K, **Q8 keys with Q4 values** reduced the planned CPU cache and
recurrent state from **1,763.09 MiB to 1,443.09 MiB**. The sparse index
still uses Q8 keys and plans **340.00 MiB** in both cases. Q4 throughout
plans **963.09 MiB**, with Q4 also applied to the index. The dry planner
accepted all 13 fresh probes, including the 16K Q8 control. The previous Q8 runs supply
the two remaining cells in the table.
[Exact native memory plans and graph scores](2026-12-15-qwen4-cpu-cache-precision-matrix.json)

| K / V cache | 16K | 64K | 128K |
|---|---:|---:|---:|
| F16 / F16 | 463.09 MiB | 1,663.09 MiB | 3,263.09 MiB |
| Q8 / F16 | 350.59 MiB | 1,213.09 MiB | 2,363.09 MiB |
| Q8 / Q8 | 275.59 MiB | 913.09 MiB | 1,763.09 MiB |
| Q8 / Q4 | 235.59 MiB | 753.09 MiB | 1,443.09 MiB |
| Q4 / Q4 | 175.59 MiB | 513.09 MiB | 963.09 MiB |

The figures include attention K/V, the sparse-index keys and **63.09 MiB**
of recurrent state for one sequence. Compute workspace, model weights and
saved checkpoints have their own allocations. The same compact CPU DLL
planned each row with batch and microbatch 256 and Flash Attention on.
At 128K it reported **161.82 MiB** of compute workspace for F16/F16
and **165.82 MiB** for the four quantized-cache profiles. Weight and KV
buffers were zero-byte placeholders in these dry probes.
[Q8 workspace and slot controls](2026-12-15-qwen4-compact-cpu-scheduler-preflight.md)

## Native CPU kernel controls

Across three authored inputs with eight queries each, both indexed-key
quants preserved all **24 planted top-one matches** against the F16
reference. Q8 retained **190/192** of the F16 top-eight selections and
Q4 retained **181/192**. A separate generated input set measured
**189/192** for Q8 and **181/192** for Q4. This tests the native indexer
on controlled inputs. Repository-file recall still needs its own grade.
[Compiled graph harness](../experiments/cpu-memory/ggml-cache-precision-smoke.cpp)

The authored Flash Attention control used the same inputs for each
precision and compared each output vector with F16/F16. The ranges span
three seeds.

| K / V cache | Relative L2 difference from F16/F16 |
|---|---:|
| Q8 / F16 | 0.16–0.19% |
| Q8 / Q8 | 0.36–0.43% |
| Q8 / Q4 | 6.31–6.76% |
| Q4 / Q4 | 6.62–7.58% |

Retain **Q8/Q8** as the weighted baseline. Test **Q8/Q4** first for a
smaller cache because it saves **320 MiB at 128K** while preserving the
Q8 sparse index. Compare it with Q8/F16 as the higher-precision value
arm. Keep the weights, prompt, checkpoint settings, and rubric fixed.
Grade changed-rule recall, citations, code, elapsed time, host memory
and any output clipping before selecting an editor profile.
[Held-out checkpoint and source placement controls](2026-12-15-qwen4-checkpoint-source-placement-replay.md)
