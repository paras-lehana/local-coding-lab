# Tandem v0.7.2 configured and partially built on Windows

The pinned **SM86 CMake configure completed in 29.73 seconds** with CUDA
devices masked. The owned Job exited cleanly. A separate Ninja dry run
validated the generated **344-action** server build graph. CMake cache,
Ninja rules and compile commands are hash-pinned for resumption.

| Build pass | Elapsed | Stop measurement | Preserved outcome |
|---|---:|---|---|
| First serial build | 58.13 s | Available physical RAM fell to **3.3465 GiB** against a **3.35 GiB** floor | 33 completed output entries in Ninja's log, including CUDA objects through `argmax.cu.obj` |
| Incremental retry | 13.45 s | Available commit fell to **11.988 GiB** against a **12 GiB** floor | The completed-output log stayed byte-identical |

Both owned Jobs exited and left an empty process tree. CUDA stayed masked.
The retry reached a higher host RAM window and peaked at 671.96 MiB of
owned process-tree commit. The next incremental pass needs both physical
RAM and commit headroom. Preserve the generated graph and prior output files.
The build still owes the linked server, dependency verification and a
same-GGUF inference comparison. These build checkpoints dispatched zero
model requests.

[Exact graph and build receipts](2026-12-17-tandem-v072-configured-build-checkpoint.json) ·
[First configure stop](2026-12-17-tandem-v072-configure-ram-stop.md)
