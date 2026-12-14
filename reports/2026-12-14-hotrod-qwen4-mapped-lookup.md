# Qwen4's varied instruction history with HotRod mapped lookup

On the same **49,510-token** varied history, unlocked mapping completed
all three phases with a **384 MiB** Windows working-set limit. The
same-build direct comparison took **129.45 s** across the three
phases. Prefetched mapping took **11.84 s**, a **90.9%** reduction on
these observed file-cache conditions. It merits a full-model comparison.
Keep the normal Windows prefetch setting for that comparison.

| Reader | First pass | Exact repeat | Middle edit | Owned Job wall | Peak working set |
|---|---:|---:|---:|---:|---:|
| Direct, 131,072 rows at depth 64 | 43.605 s | 42.990 s | 42.857 s | 129.594 s | 62.39 MiB |
| Mapped, prefetch enabled | 7.901 s | 1.982 s | 1.960 s | 12.203 s | 384 MiB |
| Mapped, demand faults | 1.738 s | 1.621 s | 1.644 s | 5.344 s | 384 MiB |

Each phase matches **810,752 float values** from **6,334** sampled
row positions, including all **88** positions affected by the edit.
The mapped peaks reported one 4 KiB page above the configured working-set
limit. Job commit peaked at **156.16 MiB** for mapping and **148.32 MiB**
for direct. All three jobs exited cleanly and left empty Windows Jobs.
The direct rerun reproduced **436,454**, **424,694** and **425,090**
reader submissions on first pass, repeat and edit.

Windows kept its ordinary file cache. The demand-fault mode ran after
the prefetch mode and could benefit from resident file pages. A fresh
process ran the direct arm last. The
first-pass label describes the first gather in a new process. Windows
page-fault counters include faults that a resident page can satisfy.
Direct-mode submission counts and mapped-mode page faults use
different units. Full-model prefill, occupied KV, token generation
and saved edits have separate pending checks.

The order check started with demand faults in a fresh Job. At its
**32-second** short deadline it had logged no complete phase. The Job
closed empty. A later prefetched process completed all three phases
in **9.43 s**, and the demand process that followed completed in
**5.27 s**. The follow-up preserved the exact inputs, binary and
working-set limit. Windows retained its cache between runs.
[Exact order-control receipts](2026-12-14-hotrod-qwen4-mapped-order-check.json)

The lookup table and **109 of 120 routed expert projections** share
shard two in this exact GGUF split. Those expert tensor spans total
**15.33 GiB** including padding. HotRod warns that a mapped view of a
shared shard can serialize unbuffered expert reads on Windows. In the
first full-model pair, hold the existing mapped expert route constant
and change only `--ple-io` between `direct` and `mmap`. Record lookup,
expert-read time, actual host and device memory, and exact saved-edit
grades before changing the recommended setup.
[Pinned runtime source](https://github.com/sangharshadhyeta/Strata-HotRod/blob/e7de63f2f414c92acfd33ae74932b7ee993a1b0d/src/program/generate.cpp#L10215-L10226)

The separate expert-read witness reproduced a **2.16–2.34×** penalty
at queue depth 48 when a view of the same shard was held open. A view
of the sibling shard stayed close to the bare condition. Depth one
showed no penalty in the observed runs. [Same-shard Windows controls](2026-12-14-hotrod-windows-expert-shard-overlap.md)

The [reader witness](../experiments/strata/hotrod_qwen4_ple_stream.cpp)
uses the production reader with the same pinned IQ4_NL table, chunks
of 512 tokens and the recorded cold and edited vectors. With a verified
shard and those vectors, use `512 0 --sample-reference --mmap` for
the prefetched mapping or `512 0 --sample-reference --mmap-no-prefetch`
for demand faults. The direct comparison uses
`512 131072 --sample-reference`. Use one fresh Windows Job per arm,
keep memory sampling on, and preserve the container or process closure.

[Sealed modes, memory samples and argument checks](2026-12-14-hotrod-qwen4-mapped-lookup.json) ·
[Prior direct row-cache experiments](2026-12-14-hotrod-varied-64k-native-ple-witness.md)
