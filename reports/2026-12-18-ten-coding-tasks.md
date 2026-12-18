# Ten coding tasks on the RTX 3080 workstation

[Twelve assignments](2026-12-18-twelve-coding-tasks.md) adds the
cache and CSV tasks, including time spent on three length stops.

**For coding without an editor, I prefer the original October Flint
IQ3_XXS.** It tied November Flint on behavior, delivered one more
correct raw answer within 20 minutes per prompt, and needed 48
minutes for the ten requests. For a long unattended coding session
with automatic file ingestion, the November Q3_K_XL version provided
seven raw, correct answers, two more than October. Both require a
worker-pool review. For instruction-heavy editor work, [Qwen4 remains
first](2026-12-18-rtx3080-decision.md) on separate evidence.

[Per-task evidence](2026-12-18-ten-coding-tasks.json) ·
[Calculation](../scripts/compare_ten_tasks.py) ·
[First seven tasks](2026-12-18-seven-coding-tasks.md) ·
[New JS and TS results](2026-12-18-javascript-typescript-replay.md) ·
[Configuration table](2026-12-18-experiment-tables-typed-v1/index.md)

## Five settings with a single source run

| Setting | Original /10 | With extra checks /10 | Raw and correct /10 | Raw and correct within 20 min each /10 | Total minutes | Completion tokens |
|---|---:|---:|---:|---:|---:|---:|
| Flint October UD-IQ3_XXS | 10 | **9** | 5 | **5** | 48.3 | 63,776 |
| Flint November UD-Q3_K_XL | 9 | **9** | **7** | 4 | 165.7 | 47,737 |
| Gemma 4 26B A4B QAT | 9 | 7 | 0 | 0 | 104.2 | 48,081 |
| Qwen3.6 35B UD-IQ3_S | 5 | 5 | 2 | 2 | 22.4 | 44,419 |
| Gemma 4 12B QAT | 4 | 4 | 0 | 0 | **12.6** | 4,835 |

## One series resumed at a different memory limit

| Setting | Original /10 | With extra checks /10 | Raw and correct /10 | Raw and correct within 20 min each /10 | Total minutes | Completion tokens |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3.6 35B UD-Q4_K_M | 9 | **8** | 3 | 3 | 86.7 | 79,573 |

These two JavaScript answers ran after a smaller working-set maximum
was requested. We preserved the original interrupted worker request.
Time and tokens sum the ten visible answers, excluding the interruption.
The result cannot isolate the effect of quantization.

## What to watch for

* **Flint.** Both variants passed the merge and strict pagination
  questions. October Flint dispatched an extra worker after a
  synchronous exception. November Flint's pool never started work.
* **Qwen3.6.** Q4 lost interval data and restarted work after rejection.
  IQ3 duplicated calls, dropped configuration keys, failed TypeScript
  narrowing, and missed interval and invoice checks.
* **Gemma 26B.** Correct bookings used the wrong column names, the pool
  kept scheduling after failure, and invalid TypeScript prevented load.
* **Gemma 12B.** It was the quickest, but missed the invoice, both
  database tasks and all three JS and TS tasks. Both Gemma settings
  fenced every reply. Fenced code can still be useful for manual review.

## How to interpret the ranking

The ten tasks are inventory rollback, a multi-file invoice, intervals,
dependency order, weighted scheduling, two SQLite queries, deep merge,
a worker pool and TypeScript pagination. Every task gets one vote.
A behavioral success needs the earlier checks and the additional
tests. A raw success also follows the exact output format. The time
column totals ten independent model requests. Original allowances
were 1,200 seconds per task for October Flint and Qwen3.6, and
21,600 seconds for the others. The 20-minute filter is an additional
view for comparison. It does not change the recorded deadline.

There was one answer per setting per task. The diagnostic preserves
all original scores, including [October Flint's 11/12](../docs/tasks/2026-10-23-flint/2026-10-23-recursive-flint-v0.8.0.md).
The cache and streaming tasks are separate pending reconciliation.
Qwen4, Flash-Next, newer Flint releases and other candidates lack a
matched set here. No inference occurred during this replay.
