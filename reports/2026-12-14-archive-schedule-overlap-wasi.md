# Weighted scheduling with unsorted and overlapping jobs

[Six settings compared](2026-12-18-builds-and-schedules.md)
reproduced October Flint and added five older solutions on the same
five overlap checks.

Qwen4 Q4 and original Flint returned the correct profit and preserved the
caller's job list on all five supplemental cases. Both backward scans passed the four cases that returned a profit, and both mutated every input. Their 512-job overlap cases reached the 12,000-line ceiling without a returned profit.

| Original deployment | Frozen check | Numerical verdicts | Correct profits | Input preserved | 512-overlap Python line events |
|---|---:|---:|---:|---:|---|
| Qwen4 35B Q4 high, four expert layers | 61/61 | 5/5 | 5/5 | 5/5 | 4,104 |
| Original Flint UD-IQ3_XXS | 61/61 | 5/5 | 5/5 | 5/5 | 2,565 |
| Qwen2.5-Coder 14B Q4, 8.5 GiB CPU | 19/61 | 4/5 | 4/4 | 0/5 | 12,001 at trace stop |
| Gemma 3 4B QAT Q4_0, GPU35 | 19/61 | 4/5 | 4/4 | 0/5 | 12,001 at trace stop |

The frozen 5,000-job test uses already sorted contiguous intervals. An
implementation that scans backward finds the immediately preceding job.
This supplement adds reversed adjacent jobs, two fully overlapping
arrays at 64 and 512 jobs, and two unsorted small cases with touching
endpoints, duplicates and profits beyond a signed 64-bit sum. A simple
exhaustive oracle covers the small cases. Only one job can be selected
in each full-overlap case. [Frozen suite](../benchmarks/checks/coding-v1/suite.py)
· [Supplement](../benchmarks/checks/coding-v1/schedule_overlap.py)

In the 512-job case Qwen4 used **4,104** Python line events. It used
**520** at 64. Flint used **2,565** and **325**. Both use a binary
predecessor lookup in their original replies. Python tracing excludes
native library work, so these counts describe the observed Python work.
A completed maximum profit and preserved input are separate checks.
Where a backward search examines every earlier interval in the
all-overlap fixture, there are 130,816 predecessor comparisons at 512
jobs. The trace ceiling bounds replay time. It gives no profit verdict
to a case that never returns.

The exact original reply digests, guest limits, elapsed time and case
results are in the machine-readable report. Two authored controls
verified immutable binary-search scheduling, detected input mutation
and stopped the backward scan at the trace limit. The CPython 3.12 WASI guest used no mounts,
environment or network inheritance. Maximum sampled host working set
was **296.1 MiB**, and the lowest sampled available RAM was
**3.13 GiB**. This run generated zero new model requests.
The historical frozen scores and format verdicts are preserved.
[Exact results](2026-12-14-archive-schedule-overlap-wasi.json)
· [Earlier frozen comparison](2026-12-13-archived-python-dependency-and-scheduling.md)
