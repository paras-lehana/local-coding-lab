# Which JavaScript and TypeScript answers survive a code review?

**October Flint and November Flint each returned a working deep
merge and a strictly typed pagination function. None of the six
worker pools passed the full failure sequence.** A service can
return an error while it continues doing work that the caller
believes has stopped. Check the actual calls before using generated
code to schedule writes or chargeable operations.

[Ten-task comparison](2026-12-18-ten-coding-tasks.md) ·
[Sealed results and inputs](2026-12-18-javascript-typescript-replay.json) ·
[Ledger mapping](2026-12-18-javascript-typescript-replay-adoption.json) ·
[Table](2026-12-18-experiment-tables-typed-v1/index.md)

## Eighteen original answers

One answer per task, selected in full or from its single code fence.
The merge score includes eight prior assertions and six additional
ones. TypeScript runtime includes 25 prior cases and 12 additional
ones. The times are the original full request durations, in seconds,
in merge, worker pool and pagination order. No new model was loaded.

| Serving condition | Merge /14 | TS 5.9.3 strict | TS runtime /37 | Answers without fences | Original seconds |
|---|---:|---|---:|---|---|
| [Flint October IQ3_XXS](2026-10-23-flint-coding.json) | 14 | Pass | 37 | Pagination | 384, 688, 373 |
| [Qwen3.6 35B IQ3_S](2026-10-24-qwen-iq3s-cached-coding.json) | 4 | TS2322 | 37 | Merge, pagination | 128, 121, 137 |
| [Qwen3.6 35B Q4](2026-10-24-qwen-q4-native-coding.json) with [resumed JS](2026-10-24-qwen-q4-native-js-resume.json) | 14 | Pass | 37 | None | 605, 719, 579 |
| [Gemma 4 26B A4B QAT](2026-10-26-gemma-resident6-coding.json) | 14 | TS1005, 1134, 7006, 2454 | Could not load | None | 706, 636, 719 |
| [Flint November Q3_K_XL](2026-11-10-flint-native72-completion.json) | 14 | Pass | 37 | Merge, pagination | 2,026, 1,775, 1,032 |
| [Gemma 4 12B QAT](2026-11-10-gemma12-complete-off72.json) | 5 | TS2304 | 35 | None | 120, 61, 87 |

**Qwen3.6 Q4 has two different working sets.** Its first pool request
ended with a worker error and no visible content. There was no first
merge reply. The model, profile, controller, collector, suite,
request controls and prefetch mode matched on resumption. Windows
changed the working-set maximum from 14,883,332,096 bytes (13.86 GiB)
to 12,609,183,744 (11.74 GiB). Only the two JS answers came from
that second run. We preserve the interruption and the separate
limits on the existing historical coverage row. There is no inference
about the speed or quality effect of this change.

## What happens after a worker fails?

| Condition | Original checks | Timed checks /10 | Settlement /3 | Throw sequence and successful refill /4 | Unhandled rejection in any replay |
|---|---:|---:|---:|---:|---|
| Flint October | 11/11 | 10 | 3 | 3 | No |
| Qwen3.6 IQ3 | 10/11 | 9 | 3 | 1 | Yes |
| Qwen3.6 Q4 resumed | 11/11 | 10 | 3 | 3 | No |
| Gemma 26B | 11/11 | 10 | 3 | 3 | No |
| Flint November | 0/1 | 6 | 0 | 0 | No |
| Gemma 12B | 0/1 | 6 | 0 | 0 | Yes |

The original 0/1 records were incomplete verdicts. With a 250 ms
deadline per assertion both functions passed the empty input and
five invalid limits. Their other four checks timed out. We observed
unhandled rejections in separate processes. All six preserved the
input in all four new traces.

* **Flint October.** Worker zero threw synchronously. Worker one
  started anyway because an asynchronous wrapper delayed the stop
  flag. This stricter test treats the catch of a synchronous throw as
  the point at which further scheduling should stop.
* **Qwen3.6 Q4 and Gemma 26B.** Worker zero was still running when
  worker one threw synchronously. Both reported the original error.
  After the test released worker zero, each started workers two
  and three. That could duplicate external work on a retry.
* **Qwen3.6 IQ3.** In the successful test the caller received the
  right values for four inputs, but workers started at indexes
  `0,1,1,2,2,3,3`. Each completion restarted scheduling from
  its own index. One failure test also left a rejection unhandled.
* **November Flint.** A Set has a `size` property. Reading its
  `length` prevented any worker from starting.
* **Gemma 12B.** The executor shadowed a rejection function and
  lost the success callback. The returned promise remained pending
  even with successful workers.

The original [settlement checks](../benchmarks/checks/js-pool-settlement-v1.cjs)
exercise failure with an unresolved peer, replacement completion,
and null rejection reasons. The [additional traces](../benchmarks/checks/js-pool-throw-order.cjs)
hold a peer until the caller sees a result or 250 ms expire. They
record actual indexes, peak concurrency, input preservation and
outcomes before and after release. Successful scheduling uses
duplicate values with distinct indexes. The diagnostic expects the
observed left-to-right dispatch order and immediate containment of
synchronous exceptions. Other valid scheduling orders would need
a separate contract. An absence of observed errors in these finite
runs cannot guarantee safety for every schedule.

## Seven separate reviewer changes

| Original | Reviewer intervention | Measured result |
|---|---|---|
| Flint November pool | Read Set size | 10/10 timed and 3/3 settlement. Still dispatched a second task after an immediate throw, 3/4 on traces. |
| Qwen3.6 IQ3 pagination | Require defined values before returning success | Compiled and retained 37/37. |
| Gemma 26B pagination | Repair the invalid arrow function declaration | Runtime recovered to 37/37 but two possibly unassigned variables still failed strict compilation. |
| Gemma 26B pagination | Also narrow both variables on success | Compiled and passed 37/37. |
| Gemma 12B pagination | Remove a stray character in the false type | Compiled but still scored 35/37. |
| Gemma 12B pagination | Also distinguish missing values from null | Compiled and passed 37/37. |
| Qwen3.6 IQ3 merge | Start with an empty visited-key set and clone left-only entries | Recovered from 4/14 to 14/14. |

These checks explain the failures. The model gets no credit for
reviewer changes. In particular, a compiler-only repair can leave
a wrong API response in production.

## Reproduction and evidence limits

The public verifier reads the saved receipts. It executes no model
output. Run from the repository root.

```powershell
python -m scripts.verify_typed_replay
python -m scripts.compare_ten_tasks
python -m unittest discover -s tests -p test_typed_replay.py
```

The private runner checked all prompts against the frozen suite.
Fifteen responses already had published raw hashes. The three
Gemma 12B messages exactly matched their reviewed visible versions.
Only the three Qwen3.6 Q4 entries had earlier native request
hashes. All input hashes are recorded now. The isolated [fixture](../benchmarks/checks/typed-replay.cjs)
runs only within the lab's separate OS sandbox. A Node VM by itself
is insufficient protection. All 125 compiler and library files were checked against the [pinned distribution manifest](../experiments/coding/typescript-5.9.3-files.json).
The compiler saw 64 files per program including the answer, strict
ES2022, CommonJS, skipLibCheck and emit on error. The in-memory
compiler host had no project imports. A syntax failure left Gemma
26B's two runtime scores unmeasured.

There were 30 isolated runs of model code, ten authored controls
and nine runs of seven reviewer variants. Three additional Windows
preflight Jobs tested denied file and network access, the ordinary
11-check positive example and the unhandled-rejection detector.
The ordinary example itself waited for a peer after failure, so
it scored 2/3 on settlement. A separate immediate-rejection control
passed 3/3 and all four new traces. The original silent and failed
results remain in place.

Every Job closed with zero active child processes and removed its
temporary AppContainer profile. The 49 diagnostic runs peaked at
165 MiB sampled working set and kept at least 7.25 GiB available
on the host. These numbers describe grading only. No inference,
weight retirement or editor changes occurred during these checks.
