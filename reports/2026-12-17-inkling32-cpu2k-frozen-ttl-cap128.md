# Compact32 Inkling completes the frozen CPU cache task

The 2K Compact32 CPU run finished in **364.17 s** and its unchanged
Python implementation passed **34/34** frozen TTL/LRU checks. The
earlier portable IQ2_XXS run on the same rendered prompt passed 4/34.
The portable answer used ordered-dictionary methods on a plain `dict`.
The Compact32 answer kept a separate order list and passed the original
expiry and eviction cases. Its Markdown fence still failed the raw
Python requirement.
[Native receipt and 34-check grade](2026-12-17-inkling32-cpu2k-frozen-ttl-cap128-native.json) ·
[Portable answer review](2026-12-11-inkling-mini-iq2-cpu4k-frozen-code-reviewed.json)

| Measurement | Compact32, 2K and cap128 | Portable IQ2_XXS, 4K and no explicit cap |
|---|---:|---:|
| Rendered input tokens | 198 | 198 |
| First visible answer | 96.30 s | 652.11 s |
| Whole request | 364.17 s | 1,017.47 s |
| Generated tokens | 714 | 1,222 |
| Native decode | 2.11 tok/s | 1.24 tok/s |
| Frozen behavior | 34/34 | 4/34 |

The exact render hash matched. Weight packing, context capacity, total
output allowance and enforced reasoning budget differed. The smaller
profile is a practical result for this fixture. A same-cap portable
control is needed to attribute any accuracy difference to the packing.
The separate matched Compact32 SQL results still scored 0/20 at both
tested reasoning budgets.
[SQL comparison](2026-12-17-inkling32-compact-4k-frozen-sql-cap512.md)

The owned Job closed with the monitored Windows event history unchanged.
The engine allocated **264 MiB of CPU K/V** and **3.66 MiB of recurrent
state**. Peak sampled working set was **1.500 GiB**. The system reached
minimums of **6.043 GiB available RAM** and **10.015 GiB available commit**.
Native logs confirmed activation and exhaustion of the 128-token budget.
The source review also identified missing constructor guards for a
Boolean capacity and a NaN lifetime. This source review did not execute
supplemental constructor tests.
[Experiment ledger seal](2026-12-17-inkling32-cpu2k-frozen-ttl-cap128-adoption.json)
