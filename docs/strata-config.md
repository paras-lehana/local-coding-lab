# Strata on a 10 GiB RTX 3080 with 64 GiB system memory

**Start with a plan and real available memory.** The owner's screenshots describe somebody else's 12 GB 3060. Keeping applications open can leave this PC with less than 8 GiB available RAM even though Windows sees 63.91 GiB. Strata's low-memory paths may help. The conventional resident configuration is out of reach at that snapshot. Keep the known Qwen4 Q4_K_M reference.

[Upstream model guide](https://github.com/Niko1221/Strata/blob/main/docs/MODELS.md) · [Performance and memory modes](https://github.com/Niko1221/Strata/blob/main/docs/DETAILS.md) · [Lab's Flash history](tasks/2026-10-26-flash-next/2026-10-26-flash-next-v0.10.0.md) · [Tuning queue](tasks/2026-12-28-local-models/2026-12-28-muse-and-strata-v0.13.16.md)

## Reading the two charts

Transcribed from Anup Das's supplied article and screenshots. All GB, quality and speed entries below belong to that source. The two RAM columns refer to different quantities. Do not add them. The last column adds the illustration's approximate 10 GB allowance for the OS and other apps to the expert column. Substitute measured background use and runtime allocations when admitting a real launch.

| Flash-Next pack | Download GB | Resident experts GB | Combined hot data GB | 3060 decode t/s | LiveCodeBench | Illustrated RAM with apps GB |
|---|---:|---:|---:|---:|---:|---:|
| Coder, pruned | 58 | 23 | — | — | — | 33 |
| Q2_0 | 66 | 34 | 38 | 43 | 81.14 | 44 |
| IQ2_XS | 68 | 35.5 | 39 | 46 | 83.43 | 45.5 |
| IQ3_XXS | 76 | 43 | 47 | 26 | 86.29 | 53 |
| IQ3_S | 84 | 50 | 55 | 20 | 86.86 | 60 |
| Full 16-bit reference | 354 | — | — | — | 87.43 | — |

- The second chart rounds the full / IQ3_XXS / Q2_0 AIME25 figures to 100 / 100 / 96.7 and GPQA Diamond to 91.9 / 91.4 / 89.4. The respective coding drops are 1.14 and 6.29 points from the same 87.43 reference. This makes IQ3_XXS the interesting quality arm. The extra 8 GB for IQ3_S bought only 0.57 published points. These are external scores, independent of the throughput anecdote. The four illustrative levels omit group scales, packing and mixed-precision tensors.
- A roughly 28.8 GB lookup can be mapped and read by row. Always count it on disk. Keep disk, mapped address space, private commit, working set, GPU allocations, cache capacity and used context separate. A 66 GB file plus the article's 6 GB companion plus our 12.5 GiB disk reserve needs at least **85.42 decimal GB** before any materialized packs, temporary files or retained baseline. Count the actual release's companion files instead of assuming 6 GB forever.
- The 12 GB example gives an 18% resident fraction and 72% hit rate. Measure both. Expert routing varies by prompt. Flash-Next and Qwen4 use different loaders. Dense Muse has no routed experts.
- The reported 4K / 32K / 128K prefill waits of 5 / 34 / 137 s used thinking off. A prior turn may be reusable only if the rendered prefix and backend match. Measure cached tokens directly. The 32 GB Magnitude fallback in the image is a different engine.

## What the Windows selector sees on this machine

In [0.2.33 setup](https://github.com/Niko1221/Strata/blob/4f07a6b1821ddb9f367ed113d68341d7761b1ceb/terminal/setup.py#L1472-L1475), the Windows memory query uses total physical memory. The [automatic low-RAM decision](https://github.com/Niko1221/Strata/blob/4f07a6b1821ddb9f367ed113d68341d7761b1ceb/terminal/setup.py#L7534-L7544) compares that value to the size of the expert arena plus 10 GiB. Our 63.91 GiB would pass this particular test for **every** standard tier. At the first Muse availability check we had only 9.89 GiB free. The setup calculation alone cannot protect a busy desktop. Other release checks can still reject a launch.

The following are calculations from [the two pinned files per tier](https://github.com/Niko1221/Strata/blob/4f07a6b1821ddb9f367ed113d68341d7761b1ceb/terminal/setup.py#L430-L450) and [the catalog](https://github.com/Niko1221/Strata/blob/4f07a6b1821ddb9f367ed113d68341d7761b1ceb/terminal/setup.py#L494-L501). The final column is our illustrative minimum for keeping the whole expert arena in free RAM while preserving a 5 GiB floor. Add runtime buffers, host KV and other headroom. GPU-resident or file-backed configurations need separate measurements.

| Tier | Both shards on disk, GiB | Automatic threshold for total RAM, GiB | Full host expert arena plus 5 GiB, GiB |
|---|---:|---:|---:|
| Q2_0 | 61.86 | 41.66 | 36.66 |
| IQ2_XS | 63.35 | 43.06 | 38.06 |
| IQ3_XXS | 70.63 | 49.95 | 44.95 |
| IQ3_S | 77.88 | 56.85 | 51.85 |

At 41.31 GiB free on E after the Muse transfer, a fresh pair of even the smallest shards would exceed the available space. The four table shards share one hash. Check for a complete matching file before estimating a new download. Do not count the same table twice if the loader actually reuses it. Verify separately whether the preparation step duplicates files.

### Host KV estimates for Flash-Next

The [setup estimate](https://github.com/Niko1221/Strata/blob/4f07a6b1821ddb9f367ed113d68341d7761b1ceb/terminal/setup.py#L7605-L7615) uses 13 layers including the draft and [1,056, 816 or 576 bytes per layer per token](https://github.com/Niko1221/Strata/blob/4f07a6b1821ddb9f367ed113d68341d7761b1ceb/terminal/setup.py#L328). With this formula, the estimates for a streamed cache are as follows.

| Token capacity | INT8 MiB | K8V4 MiB | Q4_0 MiB |
|---:|---:|---:|---:|
| 32,768 | 429 | 331.5 | 234 |
| 65,536 | 858 | 663 | 468 |
| 131,072 | 1,716 | 1,326 | 936 |
| 262,144 | 3,432 | 2,652 | 1,872 |

At 128K, switching from INT8 to Q4 saves an estimated 780 MiB. That cannot cover a shortfall of tens of GiB for experts. Prefer INT8 first. Recheck effective mode because the [low-memory estimator](https://github.com/Niko1221/Strata/blob/4f07a6b1821ddb9f367ed113d68341d7761b1ceb/terminal/setup.py#L7551-L7558) assumes KV in VRAM, with longer windows taking space from the expert cache. Log allocation at load and resident pages at increasing occupied lengths. Test a changed linked instruction at each length. A larger allocation cannot restore a file the editor skipped or retain a conversation through an unload.

## Reproducible configuration order

1. Pin release, engine, driver, exact file hashes and architecture. Our previous Windows reference is [release 0.2.33 and Control 0.1.83](../reports/2026-12-17-strata-233-qwen4-release-pins.md). Record the installed help alongside every run. In a disposable E-drive configuration use plan mode before any launch. The CLI examples follow the current upstream guide. They are planning commands, unexecuted here.

```powershell
strata launch --help
strata launch --plan --family qwen --model q2_0
strata launch --plan --family qwen --model iq2_xs
strata launch --plan --family qwen --model iq3_xxs
strata launch --plan --family qwen --model iq3_s
```

2. Capture chosen pack, mapped versus resident experts, expected allocations, disk floor, actual RAM/commit/VRAM, GPU reserve, worker count, context, cache locations, speculative method and approximation switches. The guide distinguishes source-only `--low-ram` from the packaged CLI. Avoid overriding automatic settings until the plan and engine agree. Stop on UI freezing or new hardware events. Never disable Windows protections.
3. Use one loopback slot. Disable approximations for quality controls, including `STRATA_ROUTE_TAIL_SKIP=0` **where that version supports it**. Check effective routing and draft in logs. For the old native Flash pack, `--spec 2` was required even without a draft. The old 3,072 MiB reserve reached readiness where 1,200 MiB crossed the guard. These are historical observations only. Do not repeat the [dynamic-64K restart](../reports/2026-11-09-flash-q2-gpu-restart.md) or the [static-32K resident-three failure](../reports/2026-11-10-flash-fecs-stop.md). Never infer stability from a successful load.
4. Test a short greeting and the exact file cases before a long slot. Keep the model's effort, reasoning threshold, total output and context separate. [Control 0.1.83 on Qwen4](../reports/2026-12-18-strata-083-effort.md) rejects ultra, maps max to xhigh and medium to high. Start high/512 then xhigh/512, xhigh/2,048, then default threshold with 8,192 reply tokens. Check for a visible final. These are Qwen4 controls. Revalidate separately for Flash. The installed three-shard [Qwen4 cannot be passed as only shard one](../reports/2026-12-17-strata-233-installed-gguf-preflight.md).
5. Budget **actual rendered input + reserved output + template/tool changes**. The article's 34,835 + 32,000 exceeds 65,536 by 1,299. With 8,192 output, it totals 43,027. A session-scoped Claude Code experiment can set `$env:CLAUDE_CODE_MAX_OUTPUT_TOKENS = '8192'` in a disposable PowerShell process. This does not configure Continue or Copilot. The [lab's reduced Flash request](../reports/2026-12-18-flash-strata-editor.md) used 53,640 tokens. Adding 8,192 leaves 3,704 at 64K. The 73,837-token peak already exceeds that slot. Review duplicate skill bodies while preserving different revisions.
6. Compare the **same weights and actual requests** with llama.cpp plain placement, CPU experts, then `--moe-cache-mib` at 0/512/1,024/2,048 within measured VRAM. The isolated b13735 help exposes `--n-cpu-moe` and the cache option, default 0. This CPU build cannot establish GPU gains. Measure prefill, first answer, wall time, file reads, GPU headroom, page faults and code correctness. Keep drafts off initially. Separate exact cache hits from routed-expert substitution, pruned packs, MTP and HotRod stand-ins.
7. Compare cold and same-prefix follow-ups with middle-of-history edits. Prior Flash 128K/int8 with 32K resident cells allocated 1.55 GiB host KV. This measures allocation only. Larger context can also make expert caching less effective. At each size record actual occupancy, changed-rule accuracy, answer space, completed tests and shutdown.

**Decision** — try the IQ3_XXS quality arm only when measured memory and disk allow it. Use Q2_0 as a capacity control under a changed, reviewed configuration. Never assign the 3060 results to the 3080. The existing [lab method](methodology.md) and working release's stop rules still apply.
