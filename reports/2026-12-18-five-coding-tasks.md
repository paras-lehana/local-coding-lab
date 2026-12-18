# Five coding tasks on six historical settings

[Seven-task extension](2026-12-18-seven-coding-tasks.md) · Same six settings with reporting and booking queries added.

**For a coding assistant with clear output instructions, choose the
October Flint answer set as the under-20-minute reference.** Four of
its five responses were directly usable in the requested format.
For long jobs where the format must be exact, the November Flint
set is the strongest of these six. It met the full contract on all
five tasks, with two deadline overruns against a 1,200-second target.

For reviewing examples in chat, Gemma 4 12B produced four correct
functions or file pairs in five tries and the shortest total wait.
Its invoice implementation failed. Gemma 4 26B got every behavior
right but put every answer in Markdown. I would continue to use
Qwen4 as the [file-grounding candidate](2026-12-18-rtx3080-decision.md).
Qwen4 lacks a complete match in this six-setting comparison.

[Exact evidence for each answer](2026-12-18-five-coding-tasks.json) ·
[Calculation](../scripts/compare_five_tasks.py) ·
[All configurations](2026-12-18-experiment-tables-builds-v1/index.md)

## One vote per task

Each cell gives the strongest observed outcome. **Raw** means the
reply met all behavioral checks and supplied the requested source
or two-file JSON without a Markdown fence. **Fenced** passed behavior
after extracting the code. **Failed** missed a functional requirement.

| Setting | Stock | Invoice | Intervals | Build | Schedule |
|---|---|---|---|---|---|
| Flint UD-IQ3_XXS | Raw | Raw | Fenced | Raw | Raw |
| Flint UD-Q3_K_XL | Raw | Raw | Raw | Raw | Raw |
| Gemma 4 26B QAT | Fenced | Fenced | Fenced | Fenced | Fenced |
| Gemma 4 12B QAT | Fenced | Failed | Fenced | Fenced | Fenced |
| Qwen3.6 UD-Q4_K_M | Fenced | Raw | Failed | Fenced | Fenced |
| Qwen3.6 UD-IQ3_S | Fenced | Failed | Failed | Fenced | Fenced |

## Ranking depends on how the answer is used

| Historical setting | Behavior /5 | Raw and correct /5 | Raw, correct and ≤1,200 s per task /5 | Longest reply | Total for five | Completion tokens |
|---|---:|---:|---:|---:|---:|---:|
| Flint October | 5 | 4 | 4 | 503.0 s | 20.4 min | 26,603 |
| Flint November | 5 | 5 | 3 | 1,537.7 s | 71.4 min | 20,784 |
| Gemma 26B | 5 | 0 | 0 | 783.3 s | 42.2 min | 19,585 |
| Gemma 12B | 4 | 0 | 0 | 86.5 s | 5.0 min | 1,905 |
| Qwen3.6 Q4 | 4 | 1 | 1 | 623.2 s | 36.1 min | 33,886 |
| Qwen3.6 IQ3 | 3 | 0 | 0 | 150.3 s | 11.7 min | 22,356 |

We applied 1,200 seconds to each observed task as a separate
diagnostic. Both Gemma settings and November Flint originally had
21,600 seconds per task. Their original cohorts remain unchanged.
Times are the sum of five separate requests, excluding later
grading. The table does not measure a single combined chat.

## What was required

* [Stock and invoices](2026-12-18-archived-invoices-and-stock.md)
  require the original checks plus all independent and carried stock
  operations or all five helper, rounding and input checks.
* [Intervals](2026-12-18-interval-output-and-mutation.md) require
  the original 105, twenty scale cases and all 768 representation
  cases, including preservation of both inputs.
* [Builds and schedules](2026-12-18-builds-and-schedules.md) require
  the original checks plus correct results in both independent
  graph runs and all four depth tests, or five correct profits with
  unchanged input.

Each task contributes one vote regardless of its number of tests.
These five were available on the same six historical settings with
the additional tests above. They cover only part of the original
twelve tasks. The measurements cannot establish a universal model
ranking or a causal effect of a specific quantization. The original
prompts supplied the task details. Finding instructions and editing
the right file still require separate live tests.

Run `python -m scripts.compare_five_tasks` to recalculate the table
from the three published records and their ledger mappings. It checks
all thirty request identities and prevents mixing configurations.
