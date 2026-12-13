# Where the six-file benchmark loses facts and citations

Twelve archived profiles used the frozen six-file fixture. Seven produced a
JSON object that allowed typed field review. The other five have their
delivery outcomes recorded separately. Compared the terminal request with
its own tool returns before granting citation credit. The profiles used
different model builds, opening hints and time budgets.
[Per-field outcomes and original evidence hashes](2026-12-13-six-file-archived-fact-and-citation-errors.json)

| Archived profile | Verified files in final request | Typed facts / 9 | Grounded citations / 8 | What the answer missed |
|---|---:|---:|---:|---|
| Qwen4 Q4, high/512 | 6 | 9 | 8 | Exact values, citations and inventory. Opening named all paths. |
| Bonsai 2.5 PTQ1 | 6 | 8 | 7 | Wrong cache path despite citing the host file. |
| Qwen3.5-9B Q4, off | 6 | 9 | 7 | Correct cache-deletion decision with the wrong source. |
| Bolt E4B Q4, off | 6 | 7 | 6 | Wrong cache path and Hindi status, failed inventory and null-citation contracts. Started from the root only. |
| Bolt E4B Q4, on | 6 | ? | ? | Reached its output limit before the final answer. |
| Dhir 2B Q4 | 5 | ? | ? | Completed with invalid JSON. Earlier manual review credited three facts. |
| Dhir 2B Q8 | 6 | ? | ? | Reached its context and output boundary without a final answer. |
| Dhir 5B Q4 | 1 | 1 | 0 | Read only the root and incorrectly said cache deletion was allowed. |
| Qwen3-14B IQ3, off | 6 | 6 | 5 | Used the default timeout. Copied the cache path and Hindi status incorrectly. |
| Qwen3-0.6B Q4, final-only | 6 | ? | ? | Displayed tool markup. |
| Qwen3-0.6B Q4, empty catalog | 6 | ? | ? | Delivered a fenced reply with invalid raw JSON. |
| Qwen3-0.6B Q4, closing cue | 6 | 3 | 0 | Five answers matched runtime defaults. The archived source texts were supplied directly. |

| Field | Correct value among seven JSON objects | Grounded citation or explicit null among seven |
|---|---:|---:|
| Service | 6 | 5 |
| Endpoint | 5 | 5 |
| Retries | 5 | 5 |
| Enabled | 5 | 5 |
| Timeout | 4 | 4 |
| Cache directory | 2 | 2 |
| Hindi status | 3 | 3 |
| Cache-deletion permission | 6 | 4 |
| Missing API key | 7 | 3 explicit null citations |

Three models that cited the expected cache-path file still returned the
wrong value. Two did the same on the Hindi field. A correct path and an
exact value therefore need independent checks. All seven JSON replies
correctly returned a null API key. Four omitted the corresponding null
citation or supplied a different value there.
[Field-level evidence](2026-12-13-six-file-archived-fact-and-citation-errors.json)

For the existing Qwen4 replay, report cache-path and Hindi literal accuracy
individually, then check that the answer gives the right supporting file
for the permission decision. Keep root-only discovery and known-path
starts in separate comparisons. On a changed-rule run, include the current
source and check the new literal alongside its unchanged neighbours. Replay
the same controls before attributing an improvement to precision or effort.
No new model generation or editor session occurred in this archive review.
[Current test plan](../docs/tasks/2026-12-11-december-article-review/2026-12-11-december-article-review-v0.13.1.md)
