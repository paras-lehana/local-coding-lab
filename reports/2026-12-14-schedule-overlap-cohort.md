# Weighted-scheduling overlap across the archived cohort

**Later recovery.** Both single-case replays have their own results.
The table below preserves the original combined-guest dispositions.
[Recovery evidence and final case verdicts](2026-12-14-schedule-overlap-single-case-recovery.md)

The first replay found two complete passes on the five new cases.
This extension isolated **11 more original
replies** from the 16-deployment frozen archive. No additional reply passed all five cases.
The full report distinguishes a correct profit from preserving caller
input and leaves a capped or raised case without a numerical verdict.
[First four deployments](2026-12-14-archive-schedule-overlap-wasi.md)

| Archived deployment | Original frozen | Correct returned profits | Input preserved | Complete cases | Overlap at 512 jobs |
|---|---:|---:|---:|---:|---|
| Dhir 2B Q4 no repack | 18/61 | 2/5 | 0/5 | 0/5 | 3,074 events, returned |
| Dhir 2B Q4 stock repack | 12/61 | 0/0 | 0/5 | 0/5 | 519 events, raised-ValueError |
| Qwen2.5-Coder 7B Q4 GPU5 | 12/61 | 4/4 | 0/5 | 0/5 | 12,001 events, line-budget |
| Qwen3 1.7B Q6 GPU16K off | 17/61 | 0/5 | 0/5 | 0/5 | 3,074 events, returned |
| Qwen3 1.7B Q6 GPU16K cap 512 | 15/61 | 0/3 | 0/5 | 0/5 | 12,001 events, line-budget |
| Qwen3 4B Instruct 2507 Q6 | 19/61 | 4/4 | 0/5 | 0/5 | 12,001 events, line-budget |
| Qwen3.5 0.8B Q8 CPU | 7/61 | 0/5 | 3/5 | 0/5 | 2,567 events, returned |
| Qwen3.5 2B Q6 GPU25 | 18/61 | Unscored | Unscored | Unscored | guest-fuel |
| Qwen3.5 4B Q6 CPU4K | 39/61 | 4/5 | 5/5 | 4/5 | 4,610 events, returned |
| Qwen3.5 4B Q6 GPU33 | 52/61 | 3/5 | 5/5 | 3/5 | 3,592 events, returned |
| LFM2.5 1.2B Q6 CPU | 12/61 | 4/4 | 0/5 | 0/5 | 12,001 events, line-budget |
| Qwen3 8B Q4 GPU37 | 17/61 | 3/3 | 0/5 | 0/5 | 12,001 events, line-budget |
| Phi-4-mini Q6 CPU | 12/61 | Unscored | Unscored | Unscored | guest-fuel |

The selection was fixed using the existing archive before grading. Each
replay bound the exact original request, terminal answer, fenced selection
and frozen verdict. The unchanged five-case supplement ran in the same
CPython 3.12 WASI guest with no mounts or network. A separate 12,000-line
candidate limit leaves a missing profit unscored. A nonzero guest exit
also leaves the new case grades unset. Two guest-fuel exits remain ungraded. Their one-case replay observer waits for the existing RAM floor. The host sampled a maximum of
**296.4 MiB** process working set and **3.09 GiB** minimum
available RAM while these guests ran.

Unrun deployments: none.
The CPU Qwen3.5 4B answer initialized its DP from the first unsorted
job after building a separately sorted array. Its only new wrong profit
was 20 too high on the large-integer case. The GPU answer returned
1 on both full-overlap cases, where the optimum was 442 or 1,009.
When no successor exists it assigns the current job's profit without
checking the value of skipping that job. Its code also searches start
times in an end-time-sorted array. The original launch settings and
returned programs differ, so treat them as separate deployments.

All original frozen and source-format verdicts stay as recorded.
[Machine-readable replay](2026-12-14-schedule-overlap-cohort.json)
· [Frozen scheduling comparison](2026-12-13-archived-python-dependency-and-scheduling.md)
· [Reusable five-case fixture](../benchmarks/checks/coding-v1/schedule_overlap.py)
