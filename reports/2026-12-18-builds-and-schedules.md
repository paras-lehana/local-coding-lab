# Which models can order a build and schedule overlapping jobs?

**Seven of 23 dependency answers handled every graph in two fresh
processes.** Six came from the two Flint settings, two Qwen3.6
settings and two Gemma 4 settings below. The seventh was Qwen4 35B
Q4 high. Each also passed the four depth and Unicode cases.
The two Flint answers were the only ones among those seven that
supplied raw Python as requested.

**What to test first in a repository.** Repeat a dependency in a
manifest and omit a task with no requirements that already appears
as a prerequisite. Either change should preserve the build order.
Run the same code twice in fresh processes. This found problems
hidden by the original totals, including in a 63/64 answer.

[Matched five-task comparison](2026-12-18-five-coding-tasks.md) ·
[Recorded outputs and timings](2026-12-18-builds-and-schedules.json) ·
[Configuration mapping](2026-12-18-builds-and-schedules-adoption.json) ·
[Full comparison](2026-12-18-experiment-tables-builds-v1/index.md) ·
[Verifier](../scripts/verify_builds_schedules.py)

## Replaying the same six settings

All six answered the [two frozen prompts](../benchmarks/checks/coding-v1/suite.py).
Each passed the original 64 dependency and 61 scheduling checks, then
passed 384 graph variations twice, four depth tests and five scheduling
tests. Times are measured seconds from the earlier inference requests.
The replays did not generate new code.

| Historical setting | Build first content / total | Jobs first content / total | Build / jobs completion tokens | Raw Python on both |
|---|---:|---:|---:|---|
| [Flint UD-IQ3_XXS](2026-10-23-flint-coding.json) | 150.4 / 159.9 | 119.8 / 124.8 | 3,442 / 2,737 | Yes |
| [Qwen3.6 UD-IQ3_S](2026-10-24-qwen-iq3s-cached-coding.json) | 123.2 / 133.5 | 133.9 / 150.3 | 4,408 / 4,633 | No |
| [Qwen3.6 UD-Q4_K_M](2026-10-24-qwen-q4-native-coding.json) | 352.7 / 370.6 | 340.2 / 349.9 | 5,601 / 5,514 | No |
| [Gemma 4 26B A4B QAT](2026-10-26-gemma-resident6-coding.json) | 329.4 / 390.8 | 194.0 / 255.1 | 2,970 / 1,975 | No |
| [Flint UD-Q3_K_XL](2026-11-10-flint-native72-completion.json) | 606.8 / 655.0 | 301.7 / 336.5 | 3,371 / 1,605 | Yes |
| [Gemma 4 12B QAT](2026-11-10-gemma12-complete-off72.json) | 2.2 / 61.0 | 2.0 / 74.6 | 397 / 479 | No |

The first three had a 1,200-second limit and the last three had
21,600 seconds. The token allowance was 16,384 except on Gemma 26B,
which used 32,768. The Qwen3.6 IQ3 run also differed in reasoning
and cache controls. For each answer we matched the original prompt,
termination, recorded grade, timing and the available source hashes.
Gemma 12B's earlier report lacks a reply hash, so we also checked
the separate reviewed copy. The [interval report](2026-12-18-interval-output-and-mutation.md)
explains those evidence limits.

## Build order by representation

The [new fixture](../benchmarks/checks/dependency_variants.py)
enumerates the 64 possible directed graphs without self-loops on
three named tasks. Trying all six permutations gives an independent
lexical oracle. For each layout, 25 graphs have valid orders and
39 contain a cycle. The original suite retains self-cycle tests.

The first six scores below show valid orders out of 25 in the first
process. **Cycles** counts correct cycle rejections out of 234.
**Both** counts cases correct with intact inputs in both processes,
out of 384. The order of the table follows the faults a reviewer can
isolate. Each of the six settings above had a perfect row.

| Saved answer | Plain | Repeated | Implied | Combined | Reversed keys | Hindi names | Cycles | Both |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Each of the six settings above | 25 | 25 | 25 | 25 | 25 | 25 | 234 | 384 |
| Qwen4 35B Q4 high, four expert layers | 25 | 25 | 25 | 25 | 25 | 25 | 234 | 384 |
| Qwen3 4B Instruct 2507 Q6 | 25 | 1 | 25 | 1 | 25 | 25 | 234 | 336 |
| Qwen3.5 2B Q6 GPU25 | 25 | 25 | 1 | 1 | 25 | 25 | 234 | 336 |
| Qwen3 1.7B Q6 cap 512 | 25 | 25 | 1 | 1 | 15 | 25 | 234 | 326 |
| Gemma 3 4B QAT GPU35 | 23 | 1 | 22 | 1 | 12 | 23 | 234 | 316 |
| Dhir 2B Q4 no repack | 15 | 15 | 0 | 0 | 17 | 15 | 234 | 296 |
| LFM2.5 1.2B Q6 CPU | 17 | 17 | 0 | 0 | 15 | 20 | 234 | 296 |
| Qwen2.5-Coder 7B Q4 GPU5 | 0 | 0 | 0 | 0 | 1 | 0 | 234 | 235 |
| Qwen3 8B Q4 GPU37 | 0 | 0 | 0 | 0 | 0 | 0 | 180 | 180 |
| Qwen3 1.7B Q6 thinking off | 0 | 0 | 0 | 0 | 0 | 0 | 162 | 162 |
| Dhir 2B Q4 stock repack | 0 | 0 | 0 | 0 | 0 | 3 | 54 | 54 |
| Qwen3.5 0.8B Q8 CPU | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Qwen3.5 4B Q6 CPU4K and GPU33, each | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Qwen2.5-Coder 14B Q4 CPU | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Phi-4-mini Q6 CPU initial and follow-up, each | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

The Phi requests returned identical source, leaving 22 distinct
programs across 23 responses. We kept both request identities. The
Hindi arm renames the tasks while preserving lexical rank. It tests
literal Unicode strings only. Reversing key order keeps the same
edges. Implied roots are removed only if referenced. There are 24
nonempty legal graphs, and every one has at least one such root.

## Why these differences matter

* **Equal totals, opposite fixes.** Qwen3 4B and Qwen3.5 2B each
  passed 336/384 twice. The 4B answer counts duplicate edges more
  than once and stores successors only once. The 2B answer failed
  every nonempty legal case with implied prerequisites. A single
  total obscures which implementation would break in a project.
* **A useful but incomplete thinking comparison.** Qwen3 1.7B
  moved from 0/150 to 92/150 valid orders on the two saved answers
  with thinking off and a 512-token cap. The capped version still
  missed implied nodes and lost ten plain cases with reversed keys.
  This is a paired observation on one prompt.
* **Two passes can disagree.** The same guest input produced
  different verdicts on 24 Dhir no-repack cases, 30 Dhir stock
  cases and nine LFM cases. These programs use sets to initialize
  a work queue. Set iteration is a plausible source of variation.
  We did not control hash seeds, so causation remains open. The
  stock Dhir answer changed failure categories and passing counts.
  Its 30 differences included only three pass-to-fail changes.
* **Cycles alone can inflate a score.** Qwen2.5-Coder 7B rejected
  all 234 cyclic examples while producing just one correct legal
  order in 150. The original task had 48 cycles among 64 checks.
  A wrong exception, a returned order on a cycle and a false cycle
  are distinct failures.

The first replay matched every frozen case label in the earlier
[17-answer study](2026-12-13-archived-python-dependency-and-scheduling.md).
The Dhir no-repack frozen score changed from 49 to 50 on the second
run. The original 49 remains the historical grade. The [deep graph
cases](2026-12-14-dependency-scale-archive.md) include a 1,250-task
chain, a disconnected cycle after a long chain, Unicode ordering
and newly released tasks with duplicate prerequisites.

## Weighted scheduling

We ran the [same five cases](../benchmarks/checks/coding-v1/schedule_overlap.py)
as the [earlier four-deployment study](2026-12-14-archive-schedule-overlap-wasi.md).
These cover duplicates, profits beyond a signed 64-bit sum, touching
endpoints and fully overlapping schedules. All six functions returned
the correct integer and preserved every input. The October Flint
trial reproduced all five earlier results, including line counts.

| Setting | 64 overlapping jobs | 512 overlapping jobs |
|---|---:|---:|
| Flint October | 325 | 2,565 |
| Qwen3.6 IQ3 | 583 | 4,615 |
| Qwen3.6 Q4 | 326 | 2,566 |
| Gemma 26B | 519 | 4,103 |
| Flint November | 457 | 3,593 |
| Gemma 12B | 520 | 4,104 |

These are executed Python line events. Native library calls and
source formatting affect counts. They cannot rank inference speed
or establish asymptotic complexity on their own.

## Audit and reproduction

Run `python -m scripts.verify_builds_schedules` to validate the public
evidence, including the complete table comparison. Run the
[tests](../tests/test_builds_schedules.py) for oracle agreement and
negative controls. The 58 serial guests comprise 23 paired dependency
replays, six scheduling runs and six additional depth runs. Each
pair used byte-identical input and a fresh restricted CPython 3.12
WASI process. No environment, host directory or network was provided.
Guest memory was limited to 128 MiB and fuel to 3.9 billion. Host
working set peaked below 297 MiB with at least 8.14 GiB RAM free.

The public graph results use O for a correct order, C for an expected
cycle error, F for a false cycle, A for accepting a cycle, W for a
wrong order and E for another exception. Lowercase marks input
changes. Each character corresponds to the graph mask in ascending
order. Fresh sessions measure replay stability of that saved code.
These trials did not generate new responses or test source discovery.
