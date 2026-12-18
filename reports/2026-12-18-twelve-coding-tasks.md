# Twelve coding assignments on six historical settings

**For this PC, keep Qwen4 high/512 first for instruction-heavy
editor work. For independent coding tasks, use October Flint
IQ3_XXS as the reference to beat.** Among the six older settings,
it tied November Flint at nine strict successes, required much
less waiting and gave five correct raw answers within the target.
With long waits allowed, November Flint produced seven correct
raw answers. Neither delivered a working CSV parser or a worker
pool that stopped reliably on failure.

[All 72 requests](2026-12-18-twelve-coding-tasks.json) ·
[Calculation](../scripts/compare_twelve_tasks.py) ·
[Editor ranking and eleven article summaries](2026-12-18-rtx3080-decision.md) ·
[Full matrix](2026-12-18-experiment-tables-twelve-v1/index.md)

## Rank by the job

The denominator is twelve requests in every row. **Visible** counts
answers with code. **Original** counts successes on the earlier
tests. **Workload** also requires the additional behavior checks.
**Strict** additionally requires rejecting all seven invalid cache
inputs. **Raw** counts strict successes that followed the requested
output format. **Within 20 min** keeps that requirement and applies
1,200 seconds per request. Totals include time spent on empty
answers. They exclude the interrupted attempt in the resumed series.

| Same-run setting | Visible | Original | Workload | Strict | Raw | Within 20 min | Total min | Output tokens |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Flint October UD-IQ3_XXS | 11 | **11** | **10** | **9** | 5 | **5** | 64.7 | 85,001 |
| Flint November UD-Q3_K_XL | 11 | 10 | **10** | **9** | **7** | 4 | 236.3 | 70,189 |
| Gemma 4 26B A4B QAT | 12 | 10 | 8 | 7 | 0 | 0 | 151.3 | 71,716 |
| Qwen3.6 35B UD-IQ3_S | 12 | 6 | 6 | 5 | 2 | 2 | **26.9** | 53,552 |
| Gemma 4 12B QAT | 12 | 5 | 4 | 4 | 0 | 0 | 33.6 | 12,220 |

| Separate resumed series | Visible | Original | Workload | Strict | Raw | Within 20 min | Total min | Output tokens |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.6 35B UD-Q4_K_M | 11 | 9 | 8 | 8 | 3 | 3 | 119.5 | 111,180 |

The Q4 JavaScript answers used an 11.74 GiB working-set maximum
after a 13.86 GiB run. The frozen cohort used a 1,200-second
deadline on October Flint and Qwen3.6. The Gemma settings and
November Flint had 21,600 seconds. These are diagnostic counts
from one reply per assignment, with a recorded selection for
the multi-block Gemma CSV answer. The official grades are intact.
The comparison does not isolate model size, quantization, context
or KV placement.

## Which failures matter for a coding agent?

| Assignment | Strongest evidence here | Review before use |
|---|---|---|
| [Inventory and invoices](2026-12-18-archived-invoices-and-stock.md) | Both Flint settings passed the rollback and shared-helper checks. | Verify delegation and balances on failures. |
| [Intervals](2026-12-18-interval-output-and-mutation.md) | November Flint supplied raw, correct code. | Check mutation and adjacency as well as covered points. |
| [Dependencies and scheduling](2026-12-18-builds-and-schedules.md) | All six scheduling answers passed the tested profit and input checks. | Vary graph representation and check cycles in a fresh process. |
| [SQL reporting and bookings](2026-12-18-sqlite-scale.md) | Both Qwen3.6 settings delivered bare, correct SQL twice. | Check column names, duplicate detail rows and scaled query work. |
| [Deep merge and TypeScript](2026-12-18-javascript-typescript-replay.md) | Both Flint variants and the resumed Qwen3.6 Q4 series passed both tasks. | Require strict compilation, aliases, clone independence and unsafe-key removal. |
| [Worker pool](2026-12-18-javascript-typescript-replay.md) | No full pass. Three prior 11/11 answers dispatched extra work after a synchronous throw. | Count actual starts and duplicate operations on retry. |
| [Cache](2026-12-18-cache-and-streaming.md) | Four passed the normal workload, none passed the entire input contract. | Validate NaN and actual expiry before reviewing speed. |
| [CSV](2026-12-18-cache-and-streaming.md) | Gemma 12B came closest on correctness. | It buffered the input and dropped a final quoted empty field. |

## What the ranking leaves open

The [ten-task record](2026-12-18-ten-coding-tasks.md) supplies 60
answers. The extension verifies the remaining 12 requests, with
nine answers and three length stops. Missing code gets no test
score. It still consumes one assignment, elapsed time and tokens.
A longer output allowance is an experiment for those three
requests. Its success cannot be assumed.

This set does not include a matched Qwen4, Flash-Next or Flint
1.1 series. Verify new candidates on the same inputs and supplement
them with actual tool reads, current instructions, valid citations
and an on-disk patch. The hardware review still precedes a new
native inference run. No production setting changed.
