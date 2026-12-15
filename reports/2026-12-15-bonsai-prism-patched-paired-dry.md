# Bonsai 2.5 · matched paired dry model test

Both Prism builds initialized the **4,096-token target** and **1,024-token
external MTP draft** together on the CPU at microbatch 128. Peak Windows
Job commit was **825.63 MiB on shipped stock** and **172.77 MiB with the
patch**, a reduction of **652.87 MiB (79.07%)**. Both model-weight and KV
storage allocations were disabled. These results cover initialization and
graph reservation for the installed files.
[Exact test record](2026-12-15-bonsai-prism-patched-paired-dry.json)

| Arm | Outcome | Peak Job commit |
|---|---|---:|
| Shipped stock scheduler, first attempt | Host guard stopped before graph reservation | 45.10 MiB before stop |
| Patched scheduler, compact enabled | Target and draft contexts initialized, exact paired success marker | 172.77 MiB |
| Shipped stock scheduler, retry | Host guard stopped before graph reservation | 79.90 MiB before stop |
| Shipped stock scheduler, buffered retry | Target and draft contexts initialized, exact paired success marker | 825.63 MiB |

Only the two successful rows enter the comparison. All four Jobs
closed. The patched run observed the same
**1,230,496 B target** and **281,040 B draft** arenas measured by the
standalone constructor test. Neither successful run made a generation
request. Peak memory with active weights remains to be measured.
[Built scheduler and constructor control](2026-12-15-bonsai-prism-compact-scheduler-built.md)

The dry run retained the 2.50 GiB physical RAM entry floor, 8 GiB
available commit floor and 896 MiB Job ceiling. The successful stock
retry required 8.875 GiB of available commit at launch to reserve the
entire 896 MiB Job while retaining the 8 GiB stop floor. The first two idle
Bonsai watchers and the superseded Qwen3 follow-up timer were retired
after verifying they had no native work. The smaller Qwen3 test was
transferred to the completed dry comparison. The next Bonsai quality
comparison still needs the plain model and the external draft at zero,
one and three draft attempts under a single matched coding workload.
[Qwen closure and handoff](2026-12-15-qwen3-q8-reasoning-384-ram-stop.md)

## CPU server for the weighted comparison

The previously installed CUDA package's `llama-common.dll` imports
`cudart64_12.dll` even when requested inference uses the CPU. I installed
the official Windows x64 CPU artifact at the same Prism revision and
verified the publisher's archive hash. Its nine-file server closure
includes the shipped OpenMP library and has no CUDA PE imports.

Both the stock and patched closures passed the same weight-free server
help probe. It confirmed the CLI options for the draft model, proposal
count, draft depth, speculative mode and CPU KV placement. The verified
closures are ready for a gated plain-model trial. The help probe opened
no listener and loaded no weights. I rehashed the installed 5,993,834,848
byte base and 806,300,448 byte draft using uncached reads. Both hashes
match their recorded artifacts.
[Prism release and CPU archive](https://github.com/PrismML-Eng/llama.cpp/releases/tag/prism-b12303-ba8becb)
