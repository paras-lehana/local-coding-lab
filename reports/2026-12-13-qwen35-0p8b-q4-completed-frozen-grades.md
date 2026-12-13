# Qwen3.5 0.8B Q4 frozen coding results

13 December 2026 ? original Windows CPU profile ? archived isolated grades

Ten of twelve requests reached a normal visible stop. Nine replies had a
verdict and none passed the full task. Seven reached the full behavior
checks. Interval subtraction and the invoice pair failed during initial
loading. Inventory was screened before execution, and TypeScript and the
worker pool hit the total-output limit. The suite score remains unset
because three prompts lack verdicts. [Exact hashes and grades](2026-12-13-qwen35-0p8b-q4-completed-frozen-grades.json)

| Frozen task | Checks passed / run | Observed problem |
|---|---:|---|
| `intervals` | 0/1 | Invalid list-comprehension syntax. |
| `ttl_lru` | 0/34 | Constructor omits the required clock argument. |
| `dag` | 1/64 | Updates prerequisite degrees in the wrong direction and errors on valid graphs. |
| `csv_stream` | 4/120 | Treats chunks as quote markers, missing ordinary records and split cases. |
| `schedule` | 7/61 | Accumulates a local total but returns the unchanged zero. |
| `inventory_fix` | ? | The original evaluator screens `type(qty).__name__`. Static review finds no reads or writes of the supplied stock and confirms validation accepts floats and Booleans. [Separate source review](2026-12-13-qwen35-0p8b-q4-inventory-source-review.json) |
| `multi_file` | 0/1 | Malformed JSON prevents loading the two files. |
| `sql_report` | 0/20 | Queries an absent `name` column. |
| `sql_islands` | 0/20 | Selects distinct intervals and never merges overlaps. |
| `ts_validation` | ? | Reached the original 2,048-token limit. |
| `js_pool` | ? | Reached the original 2,048-token limit. |
| `js_merge` | 1/8 | Returns an unpopulated result object on ordinary merges. |

The grader rechecked all twelve original request and response hashes, the
frozen messages and the three distinct launch boundaries plus the earlier
RAM-stop capture. All owning jobs were empty with unchanged monitored Windows
events. Python, SQLite, and JavaScript used the pinned fixtures in the
existing WSL sandbox. The original interval grade was carried forward by
hash. The other nine eligible finals entered the graders with their
original answer text. No changes were made to candidate code or fixture
definitions. The CPU profile uses 16,384 context tokens, CPU q8_0 K/V,
2,048 output tokens and thinking off. [Native qualification and capture](2026-12-13-qwen35-0p8b-q4-live-qualification.md) ? [Remaining coding delivery](2026-12-13-qwen35-0p8b-q4-coding-tail.json)

The failures include delivery, formatting, signature and algorithm
errors. Higher output limits can test whether the two clipped replies
finish. A completed answer on this compact configuration still needs
fixture verification before use in a coding workflow.
