# Compact Inkling Mini on the frozen SQLite interval merge

On this Windows CPU profile the 7.32 GB Compact32 pack returned a
complete answer in **125.02 seconds**. The 8.49 GB portable IQ2_XXS
pack had taken **282.94 seconds**. Both passed **0/20** behavior checks.

| Inkling pack | Cold input | First visible | Wall | Decode | Output | SQLite checks |
|---|---:|---:|---:|---:|---:|---:|
| Portable IQ2_XXS | 137 tokens | 122.02 s | 282.94 s | 1.34 t/s | 350 tokens | 0/20 |
| Compact32 mixed | 137 tokens | 80.31 s | 125.02 s | 2.28 t/s | 238 tokens | 0/20 |

Both conditions used the same rendered tokens, stock b13016 CPU
runtime, 4K single slot, 1.5 GiB process working-set limit, F16 K/V,
32-token batch and microbatch, native minimal effort, 128 reasoning
tokens, 2,048 total output tokens and a 780-second request limit.
The Compact32 runtime logged reasoning-budget activation and
exhaustion. The answer closed with `stop` and contained raw SQL.
It grouped intervals using the start value minus a row number, which
splits nested and touching spans. The portable query failed differently.
The selected bytes were executed in pinned, mount-free SQLite 3.42.0
under WASI. The evaluator reproduced the portable pack's 0/20, passed
20/20 on the positive control and returned 0/20 on the negative control.

The attention K/V arenas totaled **328 MiB** in system RAM, with
another **3.66 MiB** of recurrent state. Across 95 process samples,
the engine peaked at 1.500 GiB working set and 1.022 GiB private memory.
The host reached minima of 6.464 GiB available physical RAM,
10.872 GiB available commit and 6,409 MiB dedicated VRAM free.
The process used CPU inference. Its Windows Job exited and the
tracked events were unchanged.

The exact response changed length as well as decoding rate. This
pair measures the two packs on one task. The next matched Compact32
case changes just the reasoning cap from 128 to 512. The queued 2K
arm has its own smaller output allowance if the 4K profile cannot
start. Qwen4's changed-rule test remains first at its qualified host
memory threshold.

[Compact32 verified result](2026-12-17-inkling32-compact-frozen-sql-native.json) ·
[Portable verified result](2026-12-11-inkling-mini-sql-cap128-780s-reviewed.json) ·
[Ledger seal](2026-12-17-inkling32-compact-frozen-sql-adoption.json)
