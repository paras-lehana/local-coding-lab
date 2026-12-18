# SQLite correctness and query work across 61 replies

**Qwen3.6 IQ3_S and Q4_K_M sent directly usable SQL on both tasks.**
Both Flint settings and Qwen4 35B also produced fully correct queries
after removing Markdown. For a client that sends the reply straight to
SQLite, the difference matters. These are single answers at specific
settings. They do not establish a general advantage for any quant.

[Seven coding tasks](2026-12-18-seven-coding-tasks.md) · [Exact evidence](2026-12-18-sqlite-scale.json) ·
[All configurations](2026-12-18-experiment-tables-sql-scale-v1/index.md) · [Mappings](2026-12-18-sqlite-scale-adoption.json) ·
[Fixture](../benchmarks/checks/sql_scale.py) · [Verifier](../scripts/verify_sql_scale.py)

| Assignment | Replies | Ran on all four scale cases | Passed all original row checks | Passed all three groups |
|---|---:|---:|---:|---:|
| Report every customer's paid orders, net cents and latest paid order | 23 | 10 | 6 | 6 |
| Merge nested and touching bookings by resource | 38 | 27 | 7 | 6 |

The table counts one primary answer per deployment and assignment.
Gemma 26B returned correct booking rows on all twenty original and
all nine new databases. It exposed the last two columns as
`MIN(start)` and `MAX(end)`. A client looking up `start` and `end`
would miss both. The new checks catch that contract failure.

## Work required by correct queries

The numbers count SQLite virtual machine work in progress intervals
of 100 on the same guest build. Lower is better for this diagnostic.
Index creation and data loading are outside the measurement. The plain
database retains primary keys and SQLite's automatic planner choices.
We add secondary indexes on the two line-item keys and customer order
lookup for reporting, or on resource and endpoints for bookings.
Only answers that passed all 29 cases appear here.

| Task | Setting | 8 groups plain | 8 indexed | 32 groups plain | 32 indexed |
|---|---|---:|---:|---:|---:|
| Customers | Flint November Q3_K_XL | 2,700 | 2,500 | 10,600 | 9,800 |
| Customers | Qwen3.6 Q4_K_M | 3,200 | 3,100 | 12,600 | 12,200 |
| Customers | Qwen3.6 IQ3_S | 4,300 | 4,000 | 16,800 | 15,600 |
| Customers | Flint October IQ3_XXS | 3,200 | 2,400 | 23,200 | 9,600 |
| Customers | Gemma 4 26B QAT | 3,400 | 1,900 | 34,500 | 7,700 |
| Customers | Qwen4 35B Q4 high | 7,900 | 7,300 | 97,700 | 86,800 |
| Bookings | Qwen4 35B Q4 high | 6,200 | 6,200 | 24,500 | 24,600 |
| Bookings | Qwen3.6 IQ3_S | 6,700 | 6,200 | 26,700 | 24,600 |
| Bookings | Flint November Q3_K_XL | 6,800 | 6,200 | 27,000 | 24,900 |
| Bookings | GPT-OSS 20B medium | 7,000 | 6,500 | 27,900 | 25,900 |
| Bookings | Flint October IQ3_XXS | 7,300 | 6,800 | 29,100 | 27,000 |
| Bookings | Qwen3.6 Q4_K_M | 8,900 | 8,400 | 35,600 | 33,500 |

For 32 customers **November Flint** used the fewest measured steps
without secondary indexes. **Gemma 26B** led with those indexes.
Qwen4's booking query was competitive, but its customer query grew
from 7,900 to 97,700 steps when the number of customers quadrupled.
An [independent review](2026-12-18-qwen4-sql-review.md) tested three ways to reduce the
repeated work. Qwen4 retains the unmodified grade and cost.
These samples do not measure wall time or predict a production query plan.

## Three attempts in one answer

Gemma 4 12B returned three SQL blocks and explanations to a one-query
request. The frozen extractor chooses block one. The historical manual
review saved the final block, which matched the exact end of the
response. We verified and replayed every block without edits.

| Block | Original /20 | Edge rows and names /5 | Scale /4 | Diagnostic |
|---|---:|---:|---:|---|
| First | 0 | 0 | 0 | SQLite 3.42.0 reported a syntax error near ORDER in the aggregate expression. |
| Second | 0 | 1 | 0 | Executed, but returned order ID 8 instead of 9 on the tie and 1,370 cents instead of 435 on repeated rows. |
| Last | 0 | 1 | 0 | Recovered ID 9. Still overcounted cents and returned NULL for a customer owed zero. |

The last two versions joined both detail tables before aggregation.
Two equal items and three refunds then produced six joined rows.
For this database the correct calculation is 500 gross less 65
refunded. The multiplied rows yielded 1,500 less 130. Aggregate each
detail table independently by order, then join. This failure is
observable even with a syntactically valid final answer.

## All reporting replies

| Model and setting | Original /20 | Edge rows /5 | Edge names /5 | Scale joint /4 | What happened at scale | Bare SQL | Seconds | Request |
|---|---:|---:|---:|---:|---|---|---:|---|
| [Flint October IQ3_XXS](../docs/tasks/2026-10-23-flint/2026-10-23-recursive-flint-v0.8.0.md) | 20 | 5 | 5 | 4 | Correct | No | 100.6 | `7f08f923bc` |
| [Qwen3.6 IQ3_S](../docs/tasks/2026-10-24-qwen-coverage/2026-10-24-qwen36-v0.9.0.md) | 20 | 5 | 5 | 4 | Correct | Yes | 134.2 | `03217b4bae` |
| [Qwen3.6 Q4_K_M](../docs/tasks/2026-10-24-qwen-coverage/2026-10-24-qwen36-v0.9.0.md) | 20 | 5 | 5 | 4 | Correct | Yes | 557.8 | `f7bba69bf0` |
| [Gemma 4 26B QAT](../docs/tasks/2026-10-24-gemma26-coverage/2026-10-24-gemma26-v0.9.0.md) | 20 | 5 | 5 | 4 | Correct | No | 715.7 | `c147d8ac01` |
| [Flint November Q3_K_XL](../docs/tasks/2026-10-23-flint/2026-10-23-recursive-flint-v0.8.0.md) | 20 | 5 | 5 | 4 | Correct | No | 366.5 | `10606539e6` |
| [Gemma 4 12B QAT](../docs/tasks/2026-11-10-gemma12/2026-11-10-gemma12-v0.12.0.md) | 0 | 0 | 0 | 0 | Syntax error | No | 166.6 | `2d1c0910f1` |
| [Qwen3 1.7B Q6 off](../docs/tasks/2026-12-03-qwen3-dense/qwen3-17b-q6.md) | 0 | 0 | 0 | 0 | Unknown `o.quantity` | Yes | 0.6 | `a58eaf378b` |
| [Qwen3 1.7B Q6 on](../docs/tasks/2026-12-03-qwen3-dense/qwen3-17b-q6.md) | 0 | 0 | 0 | 0 | Unknown `o.quantity` | Yes | 3.1 | `55a59dba7f` |
| [Qwen3 4B Instruct Q6](../docs/tasks/2026-12-03-qwen3-dense/qwen3-4b-instruct2507-q6.md) | 0 | 0 | 0 | 0 | Unknown `po.order_id` | Yes | 2.7 | `b4991eefdb` |
| [Qwen3.5 4B Q6 initial](../docs/tasks/2026-12-03-qwen4/2026-12-03-qwen35-4b-v0.13.2.md) | 0 | 0 | 5 | 0 | Wrong rows | Yes | 39.2 | `0169850102` |
| [Qwen3.5 4B Q6 GPU33](../docs/tasks/2026-12-03-qwen4/2026-12-03-qwen35-4b-v0.13.2.md) | 0 | 0 | 0 | 0 | Unknown `o.id` | Yes | 6.5 | `9d69ff3c27` |
| [LFM2.5 1.2B Q6](../docs/tasks/2026-12-04-lfm25-12b/2026-12-04-lfm25-12b-v0.13.11.md) | 0 | 0 | 0 | 0 | Unknown `o.order_id` | No | 33.7 | `e550604302` |
| [Phi-4 Mini Q6](../docs/tasks/2026-12-04-phi4-mini/2026-12-04-phi4-mini-q6-v0.13.11.md) | 0 | 1 | 5 | 0 | Wrong rows | No | 62.4 | `e631f916a8` |
| [Qwen2.5-Coder 7B](../docs/tasks/2026-12-04-qwen25-coder7/2026-12-04-qwen25-coder7-v0.13.7.md) | 0 | 0 | 0 | 0 | Unknown `created_at` | No | 65.8 | `078d616d5f` |
| [Qwen3.5 0.8B Q8](../docs/tasks/2026-12-04-qwen35-0p8b/2026-12-04-qwen35-0p8b-v0.13.9.md) | 0 | 0 | 0 | 0 | Unknown `quantity` | Yes | 10.5 | `a6277e0637` |
| [Qwen3.5 2B Q6](../docs/tasks/2026-12-04-qwen35-2b/2026-12-04-qwen35-2b-v0.13.8.md) | 0 | 0 | 0 | 0 | Unknown `o.quantity` | Yes | 4.6 | `253950dd4d` |
| [Phi-4 Mini Q4](../docs/tasks/2026-12-04-phi4-mini/2026-12-04-phi4-mini-q6-v0.13.11.md) | 0 | 0 | 0 | 0 | Unknown `po.id` | No | 62.2 | `c8f0642564` |
| [Phi-4 Mini Q8](../docs/tasks/2026-12-04-phi4-mini/2026-12-04-phi4-mini-q6-v0.13.11.md) | 0 | 0 | 0 | 0 | Circular CTE | No | 90.1 | `1b91653e53` |
| [Qwen3 8B off](../docs/tasks/2026-12-05-qwen3-8b/2026-12-05-qwen3-8b-q4-v0.13.9.md) | 0 | 1 | 5 | 0 | Wrong rows | Yes | 2.9 | `73a90f7717` |
| [Qwen3 8B on](../docs/tasks/2026-12-05-qwen3-8b/2026-12-05-qwen3-8b-q4-v0.13.9.md) | 0 | 2 | 5 | 0 | Wrong rows | Yes | 52.4 | `d646025b6f` |
| [Qwen4 35B Q4 high](../docs/tasks/2026-12-05-qwen4-35b-plan/qwen4-35b-q4.md) | 20 | 5 | 5 | 4 | Correct | No | 200.1 | `25dd81644a` |
| [Dhir 2B no repack](../docs/tasks/2026-12-02-dhir/2026-12-02-dhir-v0.13.0.md) | 0 | 0 | 0 | 0 | Unknown `quantity` | Yes | 18.3 | `2287e9158c` |
| [Dhir 2B repack](../docs/tasks/2026-12-02-dhir/2026-12-02-dhir-v0.13.0.md) | 0 | 0 | 0 | 0 | Unknown `refunds` | Yes | 18.8 | `233189e52a` |

## All booking replies

| Model and setting | Original /20 | Edge rows /5 | Edge names /5 | Scale joint /4 | What happened at scale | Bare SQL | Seconds | Request |
|---|---:|---:|---:|---:|---|---|---:|---|
| [Flint October IQ3_XXS](../docs/tasks/2026-10-23-flint/2026-10-23-recursive-flint-v0.8.0.md) | 20 | 5 | 5 | 4 | Correct | No | 131.0 | `19ef8a6b34` |
| [Qwen3.6 IQ3_S](../docs/tasks/2026-10-24-qwen-coverage/2026-10-24-qwen36-v0.9.0.md) | 20 | 5 | 5 | 4 | Correct | Yes | 125.2 | `7119d8c4da` |
| [Qwen3.6 Q4_K_M](../docs/tasks/2026-10-24-qwen-coverage/2026-10-24-qwen36-v0.9.0.md) | 20 | 5 | 5 | 4 | Correct | Yes | 577.6 | `a297a8566a` |
| [Gemma 4 26B QAT](../docs/tasks/2026-10-24-gemma26-coverage/2026-10-24-gemma26-v0.9.0.md) | 20 | 5 | 0 | 0 | Column names differ | No | 941.0 | `64f059edb0` |
| [Flint November Q3_K_XL](../docs/tasks/2026-10-23-flint/2026-10-23-recursive-flint-v0.8.0.md) | 20 | 5 | 5 | 4 | Correct | No | 453.3 | `0c939b8515` |
| [Gemma 4 12B QAT](../docs/tasks/2026-11-10-gemma12/2026-11-10-gemma12-v0.12.0.md) | 0 | 0 | 5 | 0 | Wrong rows | No | 25.0 | `1f27685173` |
| [Qwen3 1.7B Q6 off](../docs/tasks/2026-12-03-qwen3-dense/qwen3-17b-q6.md) | 0 | 0 | 5 | 0 | Wrong rows | Yes | 0.3 | `87ff7bdebb` |
| [Qwen3 1.7B Q6 on](../docs/tasks/2026-12-03-qwen3-dense/qwen3-17b-q6.md) | 0 | 0 | 5 | 0 | Wrong rows | Yes | 2.4 | `e97dbf065b` |
| [Qwen3 4B Instruct Q6](../docs/tasks/2026-12-03-qwen3-dense/qwen3-4b-instruct2507-q6.md) | 0 | 0 | 5 | 0 | Wrong rows | Yes | 2.4 | `7967ca102d` |
| [Qwen3.5 4B Q6 initial](../docs/tasks/2026-12-03-qwen4/2026-12-03-qwen35-4b-v0.13.2.md) | 0 | 0 | 0 | 0 | Invalid grouping | Yes | 43.6 | `8d37e4046b` |
| [Qwen3.5 4B Q6 GPU33](../docs/tasks/2026-12-03-qwen4/2026-12-03-qwen35-4b-v0.13.2.md) | 0 | 0 | 5 | 0 | Wrong rows | Yes | 2.4 | `1fc4030914` |
| [LFM2.5 1.2B Q6](../docs/tasks/2026-12-04-lfm25-12b/2026-12-04-lfm25-12b-v0.13.11.md) | 0 | 0 | 5 | 0 | Wrong rows | No | 21.2 | `8c72d6be38` |
| [Phi-4 Mini Q6](../docs/tasks/2026-12-04-phi4-mini/2026-12-04-phi4-mini-q6-v0.13.11.md) | 0 | 0 | 0 | 0 | Missing LEAST | No | 22.7 | `d047f9324c` |
| [Qwen2.5-Coder 7B](../docs/tasks/2026-12-04-qwen25-coder7/2026-12-04-qwen25-coder7-v0.13.7.md) | 0 | 0 | 5 | 0 | Wrong rows | No | 35.8 | `79e0a39b71` |
| [Qwen3.5 0.8B Q8](../docs/tasks/2026-12-04-qwen35-0p8b/2026-12-04-qwen35-0p8b-v0.13.9.md) | 0 | 0 | 5 | 0 | Wrong rows | Yes | 5.4 | `6817c43d19` |
| [Qwen3.5 2B Q6](../docs/tasks/2026-12-04-qwen35-2b/2026-12-04-qwen35-2b-v0.13.8.md) | 0 | 0 | 5 | 0 | Wrong rows | Yes | 2.4 | `8477ba635e` |
| [Gemma 3 4B QAT](../docs/tasks/2026-12-05-gemma3-4b/2026-12-05-gemma3-4b-qat-v0.13.12.md) | 0 | 0 | 0 | 0 | Invalid grouping | No | 0.9 | `e3a770e8a3` |
| [Qwen3 8B off](../docs/tasks/2026-12-05-qwen3-8b/2026-12-05-qwen3-8b-q4-v0.13.9.md) | 0 | 0 | 5 | 0 | Wrong rows | Yes | 1.1 | `0298f76a51` |
| [Qwen4 35B Q4 high](../docs/tasks/2026-12-05-qwen4-35b-plan/qwen4-35b-q4.md) | 20 | 5 | 5 | 4 | Correct | No | 280.7 | `34197705fc` |
| [Qwen3 14B IQ3](../docs/model-research/2026-12-10/qwen3-14b-iq3-xxs.md) | 0 | 0 | 5 | 0 | Wrong rows | No | 347.7 | `7221406a7c` |
| [R1 Distill Qwen 14B](../docs/tasks/2026-12-07-deepseek14b/deepseek-r1-distill-qwen-14b.md) | 0 | 0 | 5 | 0 | Wrong rows | No | 338.5 | `57d41cb956` |
| [Qwen2.5-Coder 14B](../docs/tasks/2026-12-07-qwen25-coder14/qwen25-coder-14b-q4.md) | 0 | 0 | 0 | 0 | Missing GREATEST | No | 101.7 | `eaedefe5e8` |
| [R1 Distill Qwen 32B](../docs/model-research/2026-12-11/deepseek-r1-distill-32b-iq2.md) | 0 | 0 | 0 | 0 | Syntax error | No | 560.6 | `a66bd53b61` |
| [Magistral Small 1.2](../docs/model-research/2026-12-10/magistral-small12-iq2.md) | 0 | 0 | 0 | 0 | Syntax error | No | 524.2 | `f682bd2847` |
| [Devstral Small 2507](../docs/model-research/2026-12-10/devstral-small-2507-iq2.md) | 0 | 0 | 0 | 0 | Syntax error | Yes | 350.4 | `625bcf3833` |
| [Granite 4 H-Small](../docs/model-research/2026-12-11/granite4-h-small-iq2.md) | 0 | 0 | 0 | 0 | Prose or fence in query | No | 198.9 | `995d792f35` |
| [Inkling 2 Mini IQ2](../docs/model-research/2026-12-02/inkling.md) | 0 | 0 | 5 | 0 | Wrong rows | Yes | 282.9 | `1efc14fe74` |
| [K2 Horizon high](../docs/tasks/2026-10-24-k2-mova/2026-10-24-k2-mova-v0.9.0.md) | 0 | 0 | 0 | 0 | Invalid window placement | No | 134.3 | `d918109b23` |
| [K2 Horizon low](../docs/tasks/2026-10-24-k2-mova/2026-10-24-k2-mova-v0.9.0.md) | 0 | 3 | 5 | 0 | Wrong rows | No | 86.4 | `9ef35c2af7` |
| [Qwen3 32B IQ2](../docs/model-research/2026-12-11/qwen3-32b-iq2.md) | 0 | 0 | 5 | 0 | Wrong rows | No | 445.1 | `e121b4ebd1` |
| [Bolt 74B](../docs/model-research/2026-12-11/nemotron-bolt-74b.md) | 0 | 0 | 0 | 0 | Invalid window placement | Yes | 502.7 | `46ed5a6f8e` |
| [Dhir 2B no repack](../docs/tasks/2026-12-02-dhir/2026-12-02-dhir-v0.13.0.md) | 0 | 0 | 5 | 0 | Wrong rows | Yes | 2.7 | `cfd808b82b` |
| [Dhir 2B repack](../docs/tasks/2026-12-02-dhir/2026-12-02-dhir-v0.13.0.md) | 0 | 0 | 5 | 0 | Wrong rows | Yes | 2.6 | `f4612df79a` |
| [Flint 1.1 WS3.5](../docs/model-research/2026-12-10/flint11-reap50-and-intact.md) | 0 | 0 | 5 | 0 | Wrong rows | Yes | 77.7 | `107ffce030` |
| [Flint 1.1 WS2.5](../docs/model-research/2026-12-10/flint11-reap50-and-intact.md) | 0 | 0 | 5 | 0 | Wrong rows | Yes | 149.1 | `181b3a7eb2` |
| [GPT-OSS 20B low](../docs/model-research/2026-12-10/gpt-oss-20b-mxfp4.md) | 0 | 3 | 5 | 0 | Wrong rows | No | 405.9 | `1795e15a2b` |
| [GPT-OSS 20B medium](../docs/model-research/2026-12-10/gpt-oss-20b-mxfp4.md) | 20 | 5 | 5 | 4 | Correct | Yes | 1004.2 | `0061b6dc48` |
| [Mistral Small 3.2](../docs/model-research/2026-12-10/mistral-small32-iq2.md) | 0 | 0 | 0 | 0 | Syntax error | Yes | 257.1 | `567b3d8da5` |

## How to interpret the evidence

* The [frozen suite](../benchmarks/checks/coding-v1/suite.py) checks
  twenty independently seeded databases per task. The five
  [edge cases](2026-12-14-sqlite-schema-and-data-holdout-wasi.md)
  include duplicate values, tied timestamps, negative net
  amounts, precision beyond 2^53, invalid ranges and touching ends.
  The new scale test holds the rows constant across index settings
  for eight and 32 customers or resources. Each customer batch has
  paid and unpaid cases. Every booking group contains eight rows.
* Bare SQL means an unfenced reply beginning with SELECT or WITH.
  The scale grades use the selected source. A previous DeepSeek
  answer needed substring selection. Both Flint 1.1 deployments
  supplied identical SQL and share an execution result. The GPT-OSS
  medium request used the low alias. Its recorded effort was medium.
  See the [earlier mappings](2026-12-13-archived-sqlite-reporting-and-islands.json).
* For twelve earlier replies on the six common settings, ten original
  responses and two requests have hashes in the original reports.
  The other hashes were computed from the archived files in this
  review. We checked all twelve prompts, stop reasons, grade counts
  and timings. For Gemma 12B the historical manual booking selection
  matched the whole answer. For the other 49 deployments, the replay
  reproduced the earlier individual pass flags and edge-case outcomes.
* Sixty-one replies yielded 62 unique candidate queries after adding
  the two later Gemma blocks and deduplicating one Flint pair. Each
  ran in its own WASI process with 20 + 5 + 4 disposable databases,
  or 1,798 candidate cases. Five authored controls added another 145.
  The frozen and scaled groups use a two-million-step ceiling and
  the five edge cases use the earlier 20,000-step guard. Execution
  is read-only. No guest, edge case or scale run hit its resource limit.
  All guest receipts verified. No inference request ran.
* Original seconds in the tables refer to native generation in the
  earlier sessions. Compare quantization, effort and speeds only with
  the exact settings. The conditions vary. The public record retains
  hashes and derived evidence. Run `python -m scripts.verify_sql_scale`
  from the repository to verify the evidence and all exported cells.
