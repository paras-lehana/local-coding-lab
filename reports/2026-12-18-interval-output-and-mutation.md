# Why did the larger Qwen3.6 quant score lower on intervals?

**The Q4 answer dropped valid output and changed caller data.**
The IQ3 answer covered the correct cells in all 768 additional
examples but sometimes left adjacent segments unmerged. This is a
useful code review finding. It does not establish a general
precision ranking. Each setting produced one answer and the Qwen
configurations also differed in reasoning and cache controls.

For this task, the **November Recursive Flint UD-Q3_K_XL** answer
is the only one of these six to pass every check and obey the
source-only format. **Gemma 4 12B QAT** produced a correct function
in 86.5 seconds, fastest of the six, with an extra Markdown fence.
It also missed the [invoice task](2026-12-18-archived-invoices-and-stock.md).
I would keep these as coding controls while retaining Qwen4 for
[project instructions](2026-12-18-rtx3080-decision.md).

[Reproduced scores and outputs](2026-12-18-interval-output-and-mutation.json) ·
[Ledger mapping](2026-12-18-interval-output-and-mutation-adoption.json) ·
[Updated table](2026-12-18-experiment-tables-interval-review-v1/index.md) ·
[Verifier](../scripts/verify_interval_review.py)

## Six answers to the same question

The task asks for a sorted list of disjoint half-open integer
intervals, with touching results merged. It also forbids changing
the caller's lists. We regraded the preserved, unmodified answers to
the [original task](../benchmarks/checks/coding-v1/suite.py) in
isolated guests. All six original totals reproduced exactly.
Seconds and token counts come from the earlier inference requests.

| Setting and original record | First content / total seconds | Completion / cap | Unfenced | Original /105 | Scale /20 | Grid /768 |
|---|---:|---:|---|---:|---:|---:|
| [Flint UD-IQ3_XXS](2026-10-23-flint-coding.json) | 487.4 / 503.0 | 11,020 / 16,384 | No | 105 | 20 | 768 |
| [Qwen3.6 UD-IQ3_S](2026-10-24-qwen-iq3s-cached-coding.json) | 128.8 / 145.3 | 4,628 / 16,384 | No | 79 | 12 | 688 |
| [Qwen3.6 UD-Q4_K_M](2026-10-24-qwen-q4-native-coding.json) | 604.0 / 623.2 | 9,636 / 16,384 | No | 31 | 0 | 174 |
| [Gemma 4 26B A4B QAT](2026-10-26-gemma-resident6-coding.json) | 695.1 / 783.3 | 5,908 / 32,768 | No | 105 | 20 | 768 |
| [Flint UD-Q3_K_XL](2026-11-10-flint-native72-completion.json) | 510.9 / 552.5 | 3,149 / 16,384 | Yes | 105 | 20 | 768 |
| [Gemma 4 12B QAT](2026-11-10-gemma12-complete-off72.json) | 1.8 / 86.5 | 556 / 16,384 | No | 105 | 20 | 768 |

The last three rows originally had six-hour limits. They stay in
their extended cohorts even though these individual answers took
less than 20 minutes. For the same original and scale checks,
[the earlier Qwen4 35B Q4 answer](2026-12-14-interval-coordinate-scale-wasi.md)
scored 105/105 and 20/20. Its four-cell grid is untested here.

## Two failure patterns you can reproduce

* **Omitted tail.** Subtract `[[3,9]]` from `[[0,12]]`. The expected
  result is `[[0,3],[9,12]]`. Q4 returned only `[[0,3]]`. Its loop
  appends gaps before each cut, then never emits the last uncut
  interval. Its merge also writes to a list shared with the caller.
* **Unmerged pieces.** On the scale fixture's touching chain,
  IQ3 returned `[[2,3],[3,4]]` where `[[2,4]]` was required.
  Q4 returned the correct shape in this case but changed the input.
  Test the returned value and both inputs even when one check fails.

In the original suite, Q4 returned a wrong result in 51 cases and
a correct value with modified input in 23 more. The suite checks the
result first, so those 23 are a lower bound on mutation. IQ3 had 26
incorrectly shaped results or other output mismatches. All six
answers parsed and terminated normally.

## Hold coverage fixed and change the list representation

The [fixture](../benchmarks/checks/interval_cells.py) uses the four
unit cells from −2 through 2, excluding 2. All 16 possible sets of
base cells are crossed with all 16 possible cuts. Each pair appears
as merged intervals, as individual units, then as two copies of
each unit in descending order. The oracle uses a four-bit set
difference. A joint pass requires the exact canonical result and
both original inputs unchanged.

| Setting | Correct covered cells /768 | Exact output /768 | Both inputs intact /768 | Merged /256 | Units /256 | Reversed duplicates /256 |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3.6 IQ3 | 768 | 688 | 768 | 256 | 216 | 216 |
| Qwen3.6 Q4 | 348 | 348 | 418 | 116 | 29 | 29 |
| Each of the other four | 768 | 768 | 768 | 256 | 256 | 256 |

The same 256 differences recur three times. These repeated inputs measure
sensitivity to formatting within a single model answer. All six retained
the same per-case verdicts across the [four coordinate transforms](2026-12-14-interval-coordinate-scale-wasi.md).
Inspect merging and input ownership first when this pattern appears.

## Reproduction and evidence limits

Each preserved request matched the exact single user message and
each response had a normal stop. We bound the six sources to the
same profiles used in the [stock and invoice study](2026-12-18-archived-invoices-and-stock.md).
Five older reports already recorded the response hash. The Q4
report also pinned the request. For Gemma 12B the separately saved
reviewed answer matched exactly and its measured timing and score
agreed with the earlier record. Newly recorded hashes do not
retroactively establish original pins.

Six solutions plus one independent reference ran serially in
CPython 3.12 WASI guests with no host mounts or network. Guest
memory was limited to 128 MiB and fuel to 3.9 billion per run.
The maximum observed host working set was 296.3 MiB rounded up
to a tenth. Available RAM stayed above 9 GiB. This work loaded
no weights. The six new diagnostic records preserve all 3,058
earlier records. The other 2,413 configurations show untried for
the six new fields.

Run `python -m scripts.verify_interval_review` to validate the guest
output hashes, source reports, 126 selected values and the complete
previous and current CSV exports. The raw chats remain private.
For a new implementation, run the fixture inside an isolated grader
and record a separate request, result and timing.
