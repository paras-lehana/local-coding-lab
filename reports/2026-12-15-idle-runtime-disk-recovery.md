# Reclaim disk space from five identical runtime libraries

E: rose from **12.81 GiB to 14.09 GiB free** after five duplicate
DLLs started sharing NTFS storage with their verified copies. Windows
released **1,307.22 MiB** of distinct allocation. All original filenames
remain available, and all model weights stayed installed.
[File and volume receipts](2026-12-15-idle-runtime-disk-recovery.json)

| Runtime with duplicate | Library | Released allocation |
|---|---|---:|
| llama.cpp b11838 no-prefetch GPU | ggml-cuda.dll | 382.14 MiB |
| llama.cpp b11838 no-prefetch GPU | cublasLt64_12.dll | 402.84 MiB |
| llama.cpp b11838 no-prefetch GPU | cublas64_12.dll | 91.14 MiB |
| Strata 0.1.50 CUDA 13 | cublasLt64_13.dll | 384.27 MiB |
| Strata 0.1.50 CUDA 13 | cublas64_13.dll | 46.83 MiB |

Full-file SHA-256, length, write time, attributes, security descriptors
and stream layout matched before each change. The operation kept the
original file under a temporary link until it verified the replacement.
A second process checked every final pair's file identity and link count.
These inactive, versioned GPU runtimes retain the same library bytes
at their established paths. This verification exercised the files on
disk. A write through a shared name would affect the other links, so
a future runtime upgrade should go into its own version directory.

## What this means for the next model

The existing 12.50 GiB reserve leaves **1.59 GiB** of current transfer
headroom. Reusing the existing Qwen4 lookup still leaves the UD-Q4,
UD-Q5 and UD-Q6 trunk transfers **20.45 GiB**, **23.57 GiB** and
**25.59 GiB** short, respectively. The hypothetical Bolt 74B and
Sarvam-M retirements would leave **1.62 GiB** for Q6 staging beyond
the reserve, before scratch. Their expanded checklists and the
lookup-reuse native check are still open. Both donor files remain present.
[Previous artifact sizes, restore pins and storage assumptions](2026-12-14-qwen4-ple-reuse-current-disk-margin.json)

The Qwen3 Q8 observer remained live under its same process identity.
Its post-change sample measured **2.15 GiB** physical RAM against its
**4.45 GiB** review floor. This operation recovers disk space. The
weighted reasoning pair still needs a larger RAM window.
[Current reasoning controls](2026-12-15-qwen3-q8-event-reasoning-controls.md)
