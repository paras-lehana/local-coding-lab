# Tandem v0.7.2 configured and partially built on Windows

The pinned **SM86 CMake configure completed in 29.73 seconds** with CUDA
devices masked. The owned Job exited cleanly. A separate Ninja dry run
validated the generated **344-action** server build graph. CMake cache,
Ninja rules and compile commands are hash-pinned for resumption.

| Build pass | Elapsed | Stop measurement | Preserved outcome |
|---|---:|---|---|
| First serial build | 58.13 s | Available physical RAM fell to **3.3465 GiB** against a **3.35 GiB** floor | 33 completed output entries in Ninja's log, including CUDA objects through `argmax.cu.obj` |
| Incremental retry | 13.45 s | Available commit fell to **11.988 GiB** against a **12 GiB** floor | The completed-output log stayed byte-identical |
| Incremental build after the compact file trials | 2,400.02 s | Reached its 40-minute deadline. Observed minima were 6.04 GiB available RAM, 15.95 GiB available commit and 19.74 GiB disk free | 96 new actions completed, bringing the retained log to 129 output entries through `mmq-instance-q6_k.cu.obj` |

All three owned Jobs exited and left empty process trees. CUDA stayed masked.
The retry reached a higher host RAM window and peaked at 671.96 MiB of
owned process-tree commit. The next incremental pass needs both physical
RAM and commit headroom. Preserve the generated graph and prior output files.
The build still owes the linked server, dependency verification and a
same-GGUF inference comparison. These build checkpoints dispatched zero
model requests.

## What remains after the timed pass

The original 33 entries are the exact prefix of the new Ninja log.
The incremental graph scheduled 312 actions and finished 96 in this
pass. That leaves 216 actions on the last schedule. A new dry run
can change that count. An action can have multiple outputs, so the
original 344 actions and the 129 outputs have different denominators.
The build reached its time limit with no linked server. No throughput,
first-token or correctness result is available for this build.

All 7,208 resource samples were free of concurrent model engines and
queues. The owned compiler process tree peaked at 1,186.26 MiB of
commit. The same 79 monitored records, including all 25 previously
reviewed stopping records, were present on both sides of the Job.
Continue incrementally after the next eligible editor work. Recheck
the source controls, three graph hashes and Ninja log before starting.
Keep one compiler worker and a separate runtime qualification.

[Timed pass and exact output log hashes](2026-12-17-tandem-v072-sm86-incremental.json) ·
[Matched cache controls](2026-12-17-upstream-tandem-cache-switches.md)

[Exact graph and build receipts](2026-12-17-tandem-v072-configured-build-checkpoint.json) ·
[First configure stop](2026-12-17-tandem-v072-configure-ram-stop.md)
