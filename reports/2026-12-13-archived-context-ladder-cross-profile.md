# Supplied-context archive across four model families

The frozen grader reproduced 68 completed results across 18 profile and
input-size combinations. Seventeen passed all four cases. Each successful
rung returned seven exact facts and six exact source mappings on its cold,
repeated and middle-edit turns. It also answered exactly `UNKNOWN` when the
request omitted the sources. The Dhir q8_0 8K run hit its original deadline
on the first request. The next three cases in that arm never ran.
[Machine-readable evidence](2026-12-13-archived-context-ladder-cross-profile.json)

## Context delivered and tokens reused

All weights are Q4_K_M. The input size is the native count on the cold
request. The repeat and edit columns count tokens reported as reused.
Cold and edited durations are complete HTTP request times. The omission
request, which drops the source blocks, has 43 to 67 input tokens.

| Model and KV profile | Slot tokens | Cold input tokens | Cold duration | Repeat reused | Edited reused | Edited duration | Passed |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-8B, GPU q8_0 | 4,096 | 1,022 | 2.64 s | 1,021 | 14 | 2.67 s | 4/4 |
| Qwen3-8B, GPU q8_0, 5.5 GiB working-set cap | 12,288 | 4,118 | 6.11 s | 4,117 | 1,963 | 4.08 s | 4/4 |
| Qwen3-8B, GPU q8_0, 4.5 GiB working-set cap | 12,288 | 4,118 | 6.06 s | 4,117 | 1,963 | 4.13 s | 4/4 |
| Qwen3-8B, CPU q8_0, 4.5 GiB working-set cap | 12,288 | 4,118 | 22.77 s | 4,117 | 1,963 | 18.14 s | 4/4 |
| Qwen3-8B, GPU q8_0 | 12,288 | 8,201 | 10.94 s | 8,200 | 4,004 | 6.92 s | 4/4 |
| Qwen3-8B, GPU q4_0 | 32,768 | 29,666 | 46.41 s | 29,665 | 14,737 | 28.80 s | 4/4 |
| Qwen3-8B, CPU q8_0 | 32,768 | 29,666 | 469.89 s | 29,665 | 14,737 | 334.22 s | 4/4 |
| Qwen4-35B-A3B, CPU q8_0 | 8,192 | 4,066 | 714.91 s | 0 | 0 | 584.03 s | 4/4 |
| Qwen4-35B-A3B, CPU q8_0 | 8,192 | 6,144 | 786.70 s | 0 | 0 | 698.59 s | 4/4 |
| Qwen4-35B-A3B, CPU q8_0 | 16,384 | 12,267 | 1,160.89 s | 0 | 0 | 1,178.09 s | 4/4 |
| Bolt E4B, CPU f16, zero checkpoints | 8,192 | 5,687 | 313.92 s | 5,686 | 0 | 312.13 s | 4/4 |
| Bolt E4B, CPU f16, four checkpoints | 8,192 | 5,687 | 314.39 s | 5,686 | 2,728 | 260.97 s | 4/4 |
| Dhir-5B, CPU f16 | 16,384 | 1,056 | 25.31 s | 1,055 | 449 | 22.52 s | 4/4 |
| Dhir-5B, CPU q8_0 | 16,384 | 1,056 | 35.64 s | 1,055 | 449 | 29.16 s | 4/4 |
| Dhir-5B, CPU f16 | 16,384 | 4,089 | 76.78 s | 4,088 | 1,966 | 57.98 s | 4/4 |
| Dhir-5B, CPU q8_0 | 16,384 | 4,089 | 189.92 s | 4,088 | 1,966 | 140.55 s | 4/4 |
| Dhir-5B, CPU f16 | 16,384 | 8,199 | 181.28 s | 8,198 | 4,021 | 146.83 s | 4/4 |
| Dhir-5B, CPU q8_0 | 16,384 | calibrated 8,199 | 600 s deadline | — | — | — | unscored |

## Settings that changed the result

- **Qwen3-8B, 4,118 tokens.** The paired 4.5 GiB caps used the same runtime,
  weights, q8_0 precision, GPU layer count and requests. Switching
  `--no-kv-offload` to `--kv-offload` cut cold prefill from **12.77 s to
  4.40 s** and the whole edited turn from **18.14 s to 4.13 s**. Every
  corresponding visible answer was byte-identical. Both runs reported
  **918 MiB** of KV capacity in their respective locations.
  [CPU arm](2026-12-05-qwen3-8b-q4-ws4p5-cpukv-context4k-replay.json) ·
  [GPU arm](2026-12-05-qwen3-8b-q4-ws4p5-gpukv-context4k-replay.json)
- **Qwen3-8B, 29,666 tokens.** GPU q4_0 completed the cold request in
  **46.41 s** and the repeat in **3.34 s**. CPU q8_0 took **469.89 s**
  and **56.47 s**. Each answer was byte-identical between the two
  configurations. The native flags changed both KV placement and K/V
  precision. The reported capacities were **1,296 MiB** on GPU and
  **2,448 MiB** in RAM. This measures the two complete profiles once,
  with their original desktop workload.
  [CPU arm](2026-12-05-qwen3-8b-q4-ws4p5-cpukv-context29k-replay.json) ·
  [GPU arm](2026-12-05-qwen3-8b-q4-ws4p5-gpuq4kv-context29k-replay.json)
- **Qwen4-35B-A3B, 12,267 tokens.** The CPU run returned the correct
  changed rule and exact omission response. It reached first visible
  output after **1,099.41 s** on the cold request. The three substantive
  requests completed within 20 minutes each. The backend reported zero
  reused tokens on the repeated request. At the separate 6,236-token
  checkpoint test, the four-checkpoint profile with 1,024-token spacing
  restored **3,009** unchanged prefix tokens after a rule edit.
  [12,267-token run](2026-12-10-qwen4-q4-cpu16k-occupied-closed.json) ·
  [Checkpoint comparison](2026-12-13-checkpoint-common-prefix-recovery-review.json)
- **Dhir-5B.** At the same 16,384-token slot, CPU q8_0 allocated **595 MiB**
  versus **1,120 MiB** with f16. On this runtime, f16 finished all three
  rungs. q8_0 took **189.92 s** at 4,089 tokens and reached the original
  600 s deadline at the next rung. Keep f16 as the CPU context baseline
  for Dhir until a matched rerun or alternate runtime changes that evidence.
  [f16](2026-12-03-dhir5-q4-context16k-f16-no-repack.json) ·
  [q8_0](2026-12-03-dhir5-q4-context16k-q8-no-repack.json)

## What grew as context filled

The counters show occupied token positions increasing inside a configured
cache. In the Qwen4 CPU q8_0 logs, the attention and sparse-index buffers
were reserved before any request. They totaled **106.25 MiB** at an
8,192-token slot and **212.50 MiB** at 16,384. Recurrent state stayed at
**63.09 MiB**. These are named allocations. The process working set includes
weights, cache and other buffers. Which KV pages were physically resident
at each rung remains unmeasured in these archives.
[Qwen4 allocation and host samples](2026-12-10-qwen4-q4-cpu16k-occupied-closed.json)
· [Separate CPU page-residency experiment](2026-12-08-qwen3-06b-cpu-kv-residency-matrix.json)

The fixture supplies three synthetic source blocks to the model. The verifier
checked those exact bytes, the original and changed rule, terminal status and
request and response hashes. The per-model tokenizer, output budget and
conversation format determine the actual workload. File selection, actual
repository reads, contention, repeated timing and larger editor contexts
remain separate tests. The next comparison is the Qwen4 12K changed-rule
turn with the tested checkpoint policy, followed by an exact live IDE
request and the same rule or citation checks. The pinned 12K input and
argument preflight is ready for native admission.
[Pinned Qwen4 preflight](2026-12-13-qwen4-12267-checkpoint-spacing-preflight.json)
