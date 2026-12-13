# Python dependency ordering and weighted scheduling

Qwen4 35B Q4 passed **64/64** dependency checks and **61/61** weighted
scheduling checks. Both replies were fenced, despite the source-only
instructions. The original requests took 216.6 and 335.6 seconds on the
four-expert GPU profile. This comparison covers **17 dependency runs and
16 scheduling runs**. Each row links an exact original request, terminal
reply and isolated outcome to the frozen prompt for its task.
[Machine-readable check evidence](2026-12-13-archived-python-dependency-and-scheduling.json)
· [Canonical configuration table](2026-12-13-experiment-tables-python-graphs-v1/index.md)

## Dependency ordering

The fixture contains 48 cyclic graphs and 16 acyclic graphs. A deployment
can score above 75% by handling cycles reliably while failing many normal
build graphs. Gemma 4B QAT passed all 48 cycle checks and only 6 of 16
acyclic checks. Qwen3 1.7B Q6 with the requested 512-token reasoning cap
passed all cycles and 5 of 16 acyclic cases, up from 7/64 overall with
thinking off. These counts identify where to inspect beyond the total.

Qwen3 4B Instruct 2507 scored **63/64** in 2.7 seconds. Its only failure
was the edge case with a repeated prerequisite and a task implied by that
prerequisite. The selected code increments the dependency count twice
when the same edge is listed twice, while the set of successors keeps the
edge once. That produces a false cycle error. Qwen4 passed that case.

## Weighted scheduling

The small cases check the maximum profit first, then check whether the
original job list changed. A failure comparing the before and after job
lists therefore confirms a matching profit result and a mutation. Qwen3
4B Instruct, Qwen2.5-Coder 14B and Gemma 4B QAT matched the profit oracle
in **all 60 small cases** and reordered the original list in **42**. All
three implementations called `jobs.sort()` directly, and all earned
**19/61** under the complete contract. Their low totals are
useful evidence for review because they identify a fix different from
replacing the optimization recurrence.

Qwen3.5 4B Q6 returned **52/61** on GPU33 and **39/61** on CPU4K. The
GPU answer matched 51 of 60 small profits and the CPU answer matched 38.
Neither produced a failed input-list comparison. They emitted different
code while using different serving profiles. These are deployment results.
Passing the 5,000-job contiguous batch gives one large-input observation.
The case does not independently prove the requested time complexity.
[Frozen check suite](../benchmarks/checks/coding-v1/suite.py) · [Receipt reader](../scripts/review_python_graph_checks.py)

## Original deployment results

### Dependency ordering

| Deployment | Total | Acyclic | Cyclic | Repeated prerequisite |
|---|---:|---:|---:|---|
| [Qwen4 35B Q4 experts4 high](2026-12-06-qwen4-35b-q4-experts4-dag3072-isolated-grade.json) | 64/64 | 16/16 | 48/48 | Pass |
| [Qwen3 4B Instruct 2507 Q6](2026-12-03-qwen3-4b-instruct2507-q6-gpu16k-full12.json) | 63/64 | 15/16 | 48/48 | Fail |
| [Gemma 3 4B QAT Q4_0 GPU35](2026-12-05-gemma3-4b-qat-gpu35-cpukv-dag.json) | 54/64 | 6/16 | 48/48 | Fail |
| [Qwen3 1.7B Q6 GPU16K cap 512](2026-12-03-qwen3-17b-q6-gpu16k-nativeon-cap512-full12.json) | 53/64 | 5/16 | 48/48 | Fail |
| [Qwen3.5 2B Q6 GPU25](2026-12-04-qwen35-2b-q6-full12.json) | 53/64 | 5/16 | 48/48 | Fail |
| [Dhir 2B Q4 no repack](2026-12-12-dhir-q4-no-repack-full12-isolated-and-passive-exit.json) | 49/64 | 1/16 | 48/48 | Fail |
| [LFM2.5 1.2B Q6 CPU](2026-12-04-lfm25-12b-q6-remaining-ten-coding.json) | 49/64 | 1/16 | 48/48 | Fail |
| [Qwen2.5-Coder 7B Q4 GPU5](2026-12-04-qwen25-coder7-q4-gpu5-cpukv16k-full12.json) | 49/64 | 1/16 | 48/48 | Fail |
| [Dhir 2B Q4 stock repack](2026-12-12-dhir-q4-stock-full12-isolated.json) | 37/64 | 0/16 | 37/48 | Fail |
| [Qwen3 8B Q4 GPU37](2026-12-05-qwen3-8b-q4-gpu37-fixed12-partial.json) | 12/64 | 1/16 | 11/48 | Fail |
| [Qwen3 1.7B Q6 GPU16K off](2026-12-03-qwen3-17b-q6-gpu16k-full12.json) | 7/64 | 1/16 | 6/48 | Fail |
| [Phi-4-mini Q6 CPU follow-up](2026-12-05-phi4-mini-instruct-q6-matched-three-coding.json) | 1/64 | 1/16 | 0/48 | Fail |
| [Phi-4-mini Q6 CPU initial](2026-12-04-phi4-mini-instruct-q6-cpu4k-dag.json) | 1/64 | 1/16 | 0/48 | Fail |
| [Qwen3.5 4B Q6 CPU4K](2026-12-03-qwen35-4b-q6-cpu4-full12.json) | 1/64 | 1/16 | 0/48 | Fail |
| [Qwen3.5 4B Q6 GPU33](2026-12-03-qwen35-4b-q6-gpu33-cpu4-full12.json) | 1/64 | 1/16 | 0/48 | Fail |
| [Qwen2.5-Coder 14B Q4 CPU](2026-12-10-three-model-isolated-coding-grades.json) | 0/64 | 0/16 | 0/48 | Fail |
| [Qwen3.5 0.8B Q8 CPU](2026-12-04-qwen35-0p8b-q8-cpu0-full12.json) | 0/64 | 0/16 | 0/48 | Fail |

### Weighted scheduling

| Deployment | Total | Small profits confirmed | Input mutations after correct profit | Incorrect small profits | 5,000-job case |
|---|---:|---:|---:|---:|---|
| [Qwen4 35B Q4 experts4 high](2026-12-06-qwen4-35b-q4-experts4-schedule3072-isolated-grade.json) | 61/61 | 60/60 | 0 | 0 | Pass |
| [Qwen3.5 4B Q6 GPU33](2026-12-03-qwen35-4b-q6-gpu33-cpu4-full12.json) | 52/61 | 51/60 | 0 | 9 | Pass |
| [Qwen3.5 4B Q6 CPU4K](2026-12-03-qwen35-4b-q6-cpu4-full12.json) | 39/61 | 38/60 | 0 | 22 | Pass |
| [Gemma 3 4B QAT Q4_0 GPU35](2026-12-05-gemma3-4b-qat-gpu35-cpukv-schedule.json) | 19/61 | 60/60 | 42 | 0 | Pass |
| [Qwen2.5-Coder 14B Q4 CPU](2026-12-10-three-model-isolated-coding-grades.json) | 19/61 | 60/60 | 42 | 0 | Pass |
| [Qwen3 4B Instruct 2507 Q6](2026-12-03-qwen3-4b-instruct2507-q6-gpu16k-full12.json) | 19/61 | 60/60 | 42 | 0 | Pass |
| [Dhir 2B Q4 no repack](2026-12-12-dhir-q4-no-repack-full12-isolated-and-passive-exit.json) | 18/61 | 30/60 | 13 | 30 | Pass |
| [Qwen3.5 2B Q6 GPU25](2026-12-04-qwen35-2b-q6-full12.json) | 18/61 | 47/60 | 29 | 13 | Fail |
| [Qwen3 1.7B Q6 GPU16K off](2026-12-03-qwen3-17b-q6-gpu16k-full12.json) | 17/61 | 27/60 | 10 | 33 | Fail |
| [Qwen3 8B Q4 GPU37](2026-12-05-qwen3-8b-q4-gpu37-tail8.json) | 17/61 | 44/60 | 28 | 16 | Pass |
| [Qwen3 1.7B Q6 GPU16K cap 512](2026-12-03-qwen3-17b-q6-gpu16k-nativeon-cap512-full12.json) | 15/61 | 20/60 | 5 | 40 | Fail |
| [Dhir 2B Q4 stock repack](2026-12-12-dhir-q4-stock-full12-isolated.json) | 12/61 | 12/60 | 0 | 0 | Fail |
| [LFM2.5 1.2B Q6 CPU](2026-12-04-lfm25-12b-q6-remaining-ten-coding.json) | 12/61 | 53/60 | 42 | 0 | Pass |
| [Phi-4-mini Q6 CPU](2026-12-04-phi4-mini-instruct-q6-remaining-nine-coding.json) | 12/61 | 53/60 | 42 | 0 | Pass |
| [Qwen2.5-Coder 7B Q4 GPU5](2026-12-04-qwen25-coder7-q4-gpu5-cpukv16k-full12.json) | 12/61 | 53/60 | 42 | 0 | Pass |
| [Qwen3.5 0.8B Q8 CPU](2026-12-04-qwen35-0p8b-q8-cpu0-full12.json) | 7/61 | 7/60 | 0 | 53 | Fail |
