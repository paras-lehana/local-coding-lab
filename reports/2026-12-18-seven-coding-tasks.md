# Seven comparable coding tasks on six settings

[Ten-task follow-up](2026-12-18-ten-coding-tasks.md) adds JavaScript
and TypeScript. It keeps the resumed Qwen3.6 Q4 answers separate.

**Choose October Flint for a 20-minute-per-prompt reference, and
November Flint when strict output format matters more than waiting.**
The two Flint settings each supplied functionally correct solutions
on all seven assignments. Neither returned bare SQL. Qwen3.6 Q4 and
IQ3 did, and each SQL query satisfied every extra check.

[Per-task evidence](2026-12-18-seven-coding-tasks.json) ·
[Previous five tasks](2026-12-18-five-coding-tasks.md) ·
[New SQL comparison](2026-12-18-sqlite-scale.md) ·
[Calculation](../scripts/compare_seven_tasks.py) ·
[Full matrix](2026-12-18-experiment-tables-sql-scale-v1/index.md)

| Configuration | Original /7 | With extra checks /7 | Raw and correct /7 | Raw and correct within 20 min each /7 | Total minutes | Completion tokens |
|---|---:|---:|---:|---:|---:|---:|
| Flint October UD-IQ3_XXS | 7 | 7 | 4 | **4** | 24.2 | 31,771 |
| Flint November UD-Q3_K_XL | 7 | 7 | **5** | 3 | 85.1 | 24,746 |
| Qwen3.6 35B UD-Q4_K_M | 6 | 6 | 3 | 3 | 55.0 | 51,358 |
| Gemma 4 26B A4B QAT | 7 | 6 | 0 | 0 | 69.8 | 32,350 |
| Qwen3.6 35B UD-IQ3_S | 5 | 5 | 2 | 2 | 16.0 | 31,032 |
| Gemma 4 12B QAT | 4 | 4 | 0 | 0 | 8.2 | 3,110 |

Minutes sum seven independent prompts. The 20-minute diagnostic
applies per prompt. Original deadlines were 1,200 seconds for
October Flint and Qwen3.6, and 21,600 for the other three
settings. Earlier official grades and deadline groups remain
unchanged. Results are specific to the recorded configuration and
one response per task.

## What broke

* **Flint.** The October reply added a Markdown fence on intervals.
  Both settings fenced both SQL answers. November also took over
  20 minutes on two of the original five tasks.
* **Qwen3.6.** Q4 dropped valid interval output and modified caller
  data. IQ3 mishandled adjacent intervals and missed invoice checks.
  The SQL results do not support a blanket rule against low-bit
  weights.
* **Gemma 26B.** It initially scored seven of seven. A new check
  caught a booking query that returned the right values under
  unexpected column names. Every reply was fenced.
* **Gemma 12B.** It was fastest in this group and failed the
  invoice and both SQL tasks. The last of three reporting queries
  still multiplied refunds and item rows.

## Scoring and missing evidence

We give one vote to each of stock, invoice, interval subtraction,
dependency ordering, weighted scheduling, customer reporting and
booking union. A behavioral pass requires the original and added
checks. SQL adds exact edge rows and names plus paired index cases.
The raw column also requires the requested source, JSON or SQL
without surrounding Markdown. A reader willing to extract code
can instead use the behavioral column.

The 42 answers were already on disk. This comparison made zero
inference calls and does not measure repository discovery, real
saved files or latency with long instructions. Qwen4 passed both
SQL tasks and every tested build variant. It has no complete
seven-answer match on these six settings. It remains the
[instruction-heavy candidate](2026-12-18-rtx3080-decision.md).
Run `python -m scripts.compare_seven_tasks` to recompute this table.
