# Strata 0.2.33 opens the installed Compact32 Inkling

The signed Windows **0.1.83** Inkling engine opened the exact
7.324 GB GGUF with CUDA masked and a **4 GiB process commit cap**.
The native identification reported **24 physical layers and
48 visits**. The metadata call peaked at **3.928 GiB private commit**
and its owned Job closed cleanly. The archive, component manifest
and all eleven listed package files passed verification.
[Package and native receipts](2026-12-17-strata-233-inkling-compact32-metadata.json)

| Owned process commit cap | Peak process commit | Result |
|---|---:|---|
| 384 MiB | 298.51 MiB | Exit `0xC0000409`, empty output |
| 768 MiB | 739.84 MiB | Same exit, empty output |
| 2,048 MiB | 1,954.04 MiB | Same exit, empty output |
| 4,096 MiB | 4,022.57 MiB | Exit 0, GGUF identification |

The no-model `--help` control passed at 384 MiB. Windows logged
the lower-cap failures in `ucrtbase.dll`. The rising measured
peaks and the successful larger-cap call support a host allocation
explanation. The 4 GiB cap is the smallest successful one tested.
[Microsoft fail-fast semantics](https://learn.microsoft.com/en-us/shows/inside/c0000409)

Strata's `--info` path opens the model and builds a CPU-side
adapter before printing its identification. In the pinned source,
the GGUF loader materializes trunk sections in a byte arena.
There were no model requests, GPU model allocations or new
tracked system stopping events in these checks. The next
inference test needs its own host/GPU admission based on measured
startup use and should keep drafting and snapshots off initially.
[Pinned info path](https://github.com/Niko1221/Strata/blob/4f07a6b1821ddb9f367ed113d68341d7761b1ceb/engine/src/inkling2/ink_main.cpp#L61) ·
[Pinned host adapter](https://github.com/Niko1221/Strata/blob/4f07a6b1821ddb9f367ed113d68341d7761b1ceb/engine/src/inkling2/ink_gguf_loader.h#L985) ·
[Earlier storage preflight](2026-12-17-strata-233-installed-gguf-preflight.md)
