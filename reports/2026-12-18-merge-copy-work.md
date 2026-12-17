# Seven correct merges, two very different ways to copy

**For the nested configuration task, I would keep Inkling-2-Mini
Compact32's 32-token answer.** Both Inkling variants construct the
merged tree directly. The other solutions repeatedly copy descendants
that can later be replaced. At depth 96 the shorter-budget Inkling
program made 292 Python calls in the generated file. Bonsai made
14,262 and Bolt made 14,358. The same order held on wide inputs,
with a much smaller difference.

These counts measure work in the **generated program**. They do
not translate directly to time, energy, memory, or the speed of the
language model. This result changes the recommendation for one
supplied-source exercise. Qwen4 still leads the [separate editor
shortlist](2026-12-18-rtx3080-decision.md).

## Compare the actual answers

The seven earlier requests had identical system and user messages,
four matching file bodies, a 2,048-token output cap and a 1,200-second
deadline. Every terminal answer was raw Python and passed the six
original behavior groups. All seven also passed all 12 additional cases.
We ran each distinct source once in a fresh isolated guest. Three
Bonsai packings returned identical bytes. The model answered once per
listed configuration, with different runtimes and settings.

| Original model and configuration | First visible s | Final s | Depth 96 calls | Width 96 calls | Discard 96 calls |
|---|---:|---:|---:|---:|---:|
| [Inkling Compact32 cap32 retry](2026-12-17-inkling32-four-attachment-cap32-retry-native.json) | 100.672 | 311.703 | 292 | 868 | 7 |
| [Inkling Compact32 cap128](2026-12-17-inkling32-four-attachment-implementation-native.json) | 142.313 | 315.094 | 293 | 869 | 8 |
| [Nemotron Bolt E4B Q4 thinking off](2026-12-17-bolt-e4b-four-attachment-implementation-native.json) | 10.735 | 379.703 | 14,358 | 1,542 | 392 |
| [Nemotron Bolt E4B Q4 cap128](2026-12-17-bolt-e4b-four-attachment-thinking128-native.json) | 180.422 | 513.765 | 14,358 | 1,542 | 392 |
| [Bonsai 2.5 PTQ1_0](2026-12-17-bonsai-four-attachment-implementation-native.json) | 368.906 | 789.984 | 14,262 | 1,446 | 392 |
| [Bonsai 2.5 Q2_0](2026-12-17-bonsai-stockq2-four-source-native.json) | 209.266 | 944.422 | 14,262 | 1,446 | 392 |
| [Bonsai 2.5 PQ2_0 batch 64](2026-12-17-bonsai-pq2-batch64-four-source-native.json) | 396.906 | 1,149.828 | 14,262 | 1,446 | 392 |

The earlier cutoff and interrupted cases remain in the ledger. We
selected completed solutions that already passed the original task.
This comparison cannot estimate the probability of getting such a
solution on a fresh attempt.

## Why the counts change

| Shared dictionary depth | Inkling cap32 | Inkling cap128 | Bonsai, all three | Bolt, both |
|---|---:|---:|---:|---:|
| 8 | 28 | 29 | 138 | 146 |
| 16 | 52 | 53 | 462 | 478 |
| 32 | 100 | 101 | 1,686 | 1,718 |
| 48 | 148 | 149 | 3,678 | 3,726 |
| 64 | 196 | 197 | 6,438 | 6,502 |
| 96 | 292 | 293 | 14,262 | 14,358 |

* **Overlapping dictionaries.** A child chain has a list at every
  level. The final list changes from `[false]` to `[0]`. Doubling the
  depth from 48 to 96 roughly doubled Inkling's calls and almost
  quadrupled the other programs' calls. Reading the returned code
  confirmed why. Inkling walks shared branches once and copies the
  surviving values. The other programs copy the default subtree
  before recursively merging the child and copying it again.
* **Wide rows.** Each sibling keeps one list, changes a second and
  adds a nested list. There is little depth to recopy. At width 96
  the largest count was under twice the smallest.
* **Discarded branch.** A null override replaces a list of objects.
  Inkling skipped that list at widths 8, 32 and 96. The others copied
  it before replacing it. Their counts rose from 40 to 136 to 392.

For code review, ask whether either branch is about to be replaced
before making a deep copy. Keep the mutable-isolation tests. Returning
the input object directly could reduce the counts and introduce a bug.

## How to check the result

The [new fixture](../benchmarks/checks/merge_copy_work.py) extends the
[prior Bolt depth probe](2026-12-17-bolt-e4b-four-attachment-nested-copy-diagnostic.json).
It reproduced all six earlier Bolt counts at depths 16, 48 and 96.
This is a post-review diagnostic. The original [merge contract](../benchmarks/fixtures/router-v1/docs/config-contract.md)
and six checks have not changed.

Each case constructs the expected JSON explicitly. It checks exact
types through serialization, both inputs, both invocations, and
whether any mutable object is shared across results or with either
input. CPython 3.12's profiler counts first-invocation calls whose
filename is the candidate's. It excludes the grader, native code and
library internals. Counts depend on how the code is factored.

The private replay matched every request, response and source hash
to its published evidence before running. The pinned WASI guest ran
without host mounts, inherited environment or network, with an
eight-second guest timeout, bounded fuel and 128 MiB linear memory.
All five guests exited cleanly and the incident history was unchanged.
No inference ran.

Run `python -m scripts.verify_merge_copy_work` from the repository root.
It checks the public report links, source and receipt identities, call
counts and every exported row. Private reply bytes remain outside Git.
The public check does not execute a submitted solution.

[Results and receipts](2026-12-18-merge-copy-work.json) ·
[Ledger proof](2026-12-18-merge-copy-work-adoption.json) ·
[2,419 configurations](2026-12-18-experiment-tables-merge-copy-work-v1/index.md)
