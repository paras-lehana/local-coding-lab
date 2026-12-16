# Strata Inkling CUDA expert-pool allocation

The patched Windows SM86 runner borrowed **2,184,546,816 bytes**
(2.03 GiB) of already assembled trunk data. It reached the resident
expert-pool allocation and exited after **10.08 seconds** with CUDA error
2 at `cudaMalloc(&d_sec4, ...)`. It returned zero tokens. The watcher
observed the native exit and verified the Job closed with unchanged
Windows hardware event history.

| Counter | Before launch | Sampled minimum |
|---|---:|---:|
| Available system RAM | 8.22 GiB | 4.48 GiB |
| Available system commit | 11.88 GiB | 7.02 GiB |
| Free dedicated VRAM | 6,270 MiB | 4,863 MiB |

The runtime's error printed a separate CUDA availability reading of
7,805 MiB. The process committed a peak of 5.957 GiB, about 44 MiB below
the 6 GiB Job limit. These counters identify an allocation failure.
The available evidence leaves its underlying limit unresolved. The
earlier signed binary had stopped on the host-RAM watcher before the
expert-pool call. The two runs establish how far each startup progressed
under its observed machine state.

## Next controlled comparison

In the pinned single-GPU GGUF path, the engine sends experts that exceed
the GPU cap to tier 2. The code can allocate that host arena above its
soft RAM cap, including when `ssd_experts` is set. Lowering the GPU cap
alone can move the capacity problem to system memory. The native
`.strata` reader has a separate route that can assign experts to SSD.
[Pinned GGUF allocation branch](https://github.com/Niko1221/Strata/blob/4f07a6b1821ddb9f367ed113d68341d7761b1ceb/engine/src/inkling2/cuda/ink_runner.cuh#L2164-L2301) ·
[Pinned native reader](https://github.com/Niko1221/Strata/blob/4f07a6b1821ddb9f367ed113d68341d7761b1ceb/engine/src/inkling2/cuda/ink_runner.cuh#L1085-L1150)

The next same-GGUF probe should report the exact requested GPU expert
bytes and projected host-spill bytes before the allocation. Preserve the
owned process and hardware guards. A different VRAM cap is useful once
the projected host arena fits within the observed headroom. The native
SQ-10 pack provides a separate test of SSD routing after its disk budget
clears. SQ-10 uses different weights and needs its own coding score.

[Machine-readable result](2026-12-17-strata-inkling-borrow-expert-allocation-stop.json) ·
[Earlier host-memory stop](2026-12-17-strata-inkling-cuda-host-memory-stop.md) ·
[Borrowing patch and A/B design](../experiments/strata/inkling-gguf-section1-borrow.md) ·
[Native pack preflight](2026-12-12-inkling-strata-and-bonsai-mtp-publisher-preflight.json)
