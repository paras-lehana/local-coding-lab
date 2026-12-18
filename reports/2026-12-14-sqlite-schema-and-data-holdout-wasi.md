# Archived SQLite queries on data and column-name edge cases

[Index comparison](2026-12-18-sqlite-scale.md) · The earlier edge-case results reproduced. Paired index checks and 12 more replies are now available.

**Qwen4 35B Q4** passed **5/5 reporting and 5/5 interval cases** for
both ordered rows and exact result-column names. **GPT-OSS 20B
MXFP4 medium** also passed **5/5 intervals** and delivered bare SQL
in the original reply. The Qwen4 replies used Markdown fences.
[Fixture, query hashes and exact receipts](2026-12-14-sqlite-schema-and-data-holdout-wasi.json)
? [Original 20-case grades](2026-12-13-archived-sqlite-reporting-and-islands.md)

| Task | Exact queries | Executed at least one case | Matched all names | Matched all rows and names |
|---|---:|---:|---:|---:|
| Customer reporting | 17 | 5 | 5 | 1 |
| Booking interval union | 31 | 20 | 20 | 2 |

The reporting fixtures isolate repeated equal-value items and refunds,
paid orders with no items, negative net cents, status filtering,
timestamp and ID tie-breaking, and a cent total beyond binary
floating-point integer precision. The interval fixtures cover a
long running maximum, touching and disjoint ranges, invalid rows,
multiple resources and endpoints at both signed 64-bit boundaries.

GPT-OSS low and a K2 reply reached **3/5** jointly on the interval
task. Both used the prior row's end and missed a preceding interval
that was still open across nested bookings. K2 additionally used
an end-plus-one comparison. The Qwen3 8B thinking-on reporting answer
passed two cases and returned NULL instead of zero net cents for
customers with no paid orders. Its item and refund totals already
came from separate aggregations.

An authored reporting control returned every correct row with one
wrong column name, so its value score was **5/5** and its combined
score was **0/5**. The direct-join control failed repeated equal
items and refunds. The per-resource minimum and maximum control
failed disjoint ranges. Both authored positive queries passed
**5/5**. These controls distinguish schema, accounting and interval
semantics.

The replay bound 49 prior deployments to 48 exact queries. It ran
240 candidate calls in SQLite 3.42.0 inside bounded, mount-free WASI
guests. Every call had a fresh synthetic database with a read-only
authorizer. No query reached the VM instruction limit. Results
preserve the original frozen summaries and use zero new model
requests. Both Flint 1.1 deployments supplied the same interval
query and share one diagnostic result.

## Reporting

| Archived profile | Frozen rows | Executed | Exact rows | Exact names | Both | Original request |
|---|---:|---:|---:|---:|---:|---|
| `lab-qwen4-35b-ggml-q4km-4k-experts4` | 20/20 | 5/5 | 5/5 | 5/5 | 5/5 | [25dd8164](2026-12-06-qwen4-35b-q4-experts4-sql_report3072-isolated-grade.json) |
| `qwen3-8b-q4km-gpu37-gpukv12k-ws4p5-hard7g-on-actions-lab` | 0/20 | 5/5 | 2/5 | 5/5 | 2/5 | [d646025b](2026-12-05-qwen3-8b-q4-native-on-ws4p5-sql-report.json) |
| `phi4-mini-instruct-q6-cpu4k-hard2g-lab` | 0/20 | 5/5 | 1/5 | 5/5 | 1/5 | [e631f916](2026-12-04-phi4-mini-instruct-q6-remaining-nine-coding.json) |
| `qwen3-8b-q4km-gpu37-gpukv4k-hard7g-off-lab` | 0/20 | 5/5 | 1/5 | 5/5 | 1/5 | [73a90f77](2026-12-05-qwen3-8b-q4-gpu37-tail8.json) |
| `dhir-lab` | 0/20 | 0/5 | 0/5 | 0/5 | 0/5 | [2287e915](2026-12-12-dhir-q4-no-repack-full12-isolated-and-passive-exit.json) |
| `dhir-lab` | 0/20 | 0/5 | 0/5 | 0/5 | 0/5 | [233189e5](2026-12-12-dhir-q4-stock-full12-isolated.json) |
| `lfm25-12b-q6-hard1g-lab` | 0/20 | 0/5 | 0/5 | 0/5 | 0/5 | [e5506043](2026-12-04-lfm25-12b-q6-remaining-ten-coding.json) |
| `phi4-mini-instruct-q4-cpu4k-hard2g-lab` | 0/20 | 0/5 | 0/5 | 0/5 | 0/5 | [c8f06425](2026-12-05-phi4-mini-instruct-q4-selected-coding.json) |
| `phi4-mini-instruct-q8-cpu4k-hard2g-lab` | 0/20 | 0/5 | 0/5 | 0/5 | 0/5 | [1b91653e](2026-12-05-phi4-mini-instruct-q8-selected-coding.json) |
| `qwen25-coder7b-q4-partialgpu-cpu16k-lab` | 0/20 | 0/5 | 0/5 | 0/5 | 0/5 | [078d616d](2026-12-04-qwen25-coder7-q4-gpu5-cpukv16k-full12.json) |
| `qwen3-1.7b-q6-gpu16k-lab` | 0/20 | 0/5 | 0/5 | 0/5 | 0/5 | [a58eaf37](2026-12-03-qwen3-17b-q6-gpu16k-full12.json) |
| `qwen3-1.7b-q6-gpu16k-thinking-lab` | 0/20 | 0/5 | 0/5 | 0/5 | 0/5 | [55a59dba](2026-12-03-qwen3-17b-q6-gpu16k-nativeon-cap512-full12.json) |
| `qwen3-4b-instruct2507-q6-gpu16k-q8-lab` | 0/20 | 0/5 | 0/5 | 0/5 | 0/5 | [b4991eef](2026-12-03-qwen3-4b-instruct2507-q6-gpu16k-full12.json) |
| `qwen35-0p8b-q8-cpu0-cpukv16k-lab` | 0/20 | 0/5 | 0/5 | 0/5 | 0/5 | [a6277e06](2026-12-04-qwen35-0p8b-q8-cpu0-full12.json) |
| `qwen35-2b-q6-gpu25-cpukv16k-lab` | 0/20 | 0/5 | 0/5 | 0/5 | 0/5 | [253950dd](2026-12-04-qwen35-2b-q6-full12.json) |
| `qwen35-4b-q6-gpu33-cpukv4k-lab` | 0/20 | 0/5 | 0/5 | 0/5 | 0/5 | [9d69ff3c](2026-12-03-qwen35-4b-q6-gpu33-cpu4-full12.json) |
| `qwen35-4b-q6-lab` | 0/20 | 5/5 | 0/5 | 5/5 | 0/5 | [01698501](2026-12-03-qwen35-4b-q6-cpu4-full12.json) |

## Interval union

| Archived profile | Frozen rows | Executed | Exact rows | Exact names | Both | Original request |
|---|---:|---:|---:|---:|---:|---|
| GPT-OSS 20B MXFP4 medium | 20/20 | 5/5 | 5/5 | 5/5 | 5/5 | [0061b6dc](2026-12-12-gpt-oss20b-harmony-medium-sql-isolated-grade.json) |
| `lab-qwen4-35b-ggml-q4km-4k-experts4` | 20/20 | 5/5 | 5/5 | 5/5 | 5/5 | [34197705](2026-12-06-qwen4-35b-q4-experts4-sql_islands3072-isolated-grade.json) |
| GPT-OSS 20B MXFP4 low | 0/20 | 5/5 | 3/5 | 5/5 | 3/5 | [1795e15a](2026-12-12-gpt-oss20b-harmony-low-sql-isolated-grade.json) |
| `lab-k2-mova-iq2-cpu4k-files` | 0/20 | 5/5 | 3/5 | 5/5 | 3/5 | [9ef35c2a](2026-12-11-k2-low512-sql-isolated-grade.json) |
| `dhir-lab` | 0/20 | 5/5 | 0/5 | 5/5 | 0/5 | [cfd808b8](2026-12-12-dhir-q4-no-repack-full12-isolated-and-passive-exit.json) |
| `dhir-lab` | 0/20 | 5/5 | 0/5 | 5/5 | 0/5 | [f4612df7](2026-12-12-dhir-q4-stock-full12-isolated.json) |
| `gemma3-4b-it-qat-q4_0-gpu35-cpukv4k-hard7g-lab` | 0/20 | 0/5 | 0/5 | 0/5 | 0/5 | [e3a770e8](2026-12-05-gemma3-4b-qat-gpu35-cpukv-sql-islands.json) |
| `lab-bolt74-official-text-cpu4k` | 0/20 | 0/5 | 0/5 | 0/5 | 0/5 | [46ed5a6f](2026-12-12-bolt74-isolated-sql-and-post-exit-admission.json) |
| `lab-deepseek-r1-distill-14b-q4-k-m-cpu` | 0/20 | 5/5 | 0/5 | 5/5 | 0/5 | [57d41cb9](2026-12-10-three-model-isolated-coding-grades.json) |
| `lab-devstral-small2507-iq2-cpu4k` | 0/20 | 0/5 | 0/5 | 0/5 | 0/5 | [625bcf38](2026-12-11-devstral-iq2-sql-isolated-grade.json) |
| `lab-flint11-intact-iq2-cpu2k` | 0/20 | 5/5 | 0/5 | 5/5 | 0/5 | [107ffce0](2026-12-12-flint11-matched-coding-isolated-grades.json) |
| `lab-flint11-intact-iq2-cpu2k` | 0/20 | 5/5 | 0/5 | 5/5 | 0/5 | [181b3a7e](2026-12-12-flint11-matched-coding-isolated-grades.json) |
| `lab-granite4-h-small-iq2-cpu2k-first` | 0/20 | 0/5 | 0/5 | 0/5 | 0/5 | [995d792f](2026-12-11-granite-h-small-iq2-cpu4k-frozen-code-reviewed.json) |
| `lab-inkling-mini-iq2-cpu2k` | 0/20 | 5/5 | 0/5 | 5/5 | 0/5 | [1efc14fe](2026-12-11-inkling-mini-sql-cap128-780s-reviewed.json) |
| `lab-k2-mova-iq2-cpu4k-files` | 0/20 | 0/5 | 0/5 | 0/5 | 0/5 | [d918109b](2026-12-11-k2-high128-sql-isolated-grade.json) |
| `lab-magistral-small12-iq2-cpu2k` | 0/20 | 0/5 | 0/5 | 0/5 | 0/5 | [f682bd28](2026-12-11-deepseek-r1-magistral-frozen-sql-isolated-0-of-20.json) |
| `lab-mistral-small32-iq2-cpu2k` | 0/20 | 0/5 | 0/5 | 0/5 | 0/5 | [567b3d8d](2026-12-12-mistral-frozen-sql-isolated-0-of-20.json) |
| `lab-qwen25-coder-14b-q4-k-m-cpu` | 0/20 | 0/5 | 0/5 | 0/5 | 0/5 | [eaedefe5](2026-12-10-three-model-isolated-coding-grades.json) |
| `lab-qwen3-14b-iq3-xxs-cpu4k` | 0/20 | 5/5 | 0/5 | 5/5 | 0/5 | [7221406a](2026-12-10-qwen3-14b-iq3-frozen-prefix-isolated.json) |
| `lab-qwen3-32b-iq2-cpu2k-first` | 0/20 | 5/5 | 0/5 | 5/5 | 0/5 | [e121b4eb](2026-12-11-qwen32-iq2-original-sql-isolated-grade.json) |
| `lab-r1-distill-qwen32-iq2-cpu2k` | 0/20 | 0/5 | 0/5 | 0/5 | 0/5 | [a66bd53b](2026-12-11-deepseek-r1-magistral-frozen-sql-isolated-0-of-20.json) |
| `lfm25-12b-q6-hard1g-lab` | 0/20 | 5/5 | 0/5 | 5/5 | 0/5 | [8c72d6be](2026-12-04-lfm25-12b-q6-remaining-ten-coding.json) |
| `phi4-mini-instruct-q6-cpu4k-hard2g-lab` | 0/20 | 0/5 | 0/5 | 0/5 | 0/5 | [d047f932](2026-12-04-phi4-mini-instruct-q6-remaining-nine-coding.json) |
| `qwen25-coder7b-q4-partialgpu-cpu16k-lab` | 0/20 | 5/5 | 0/5 | 5/5 | 0/5 | [79e0a39b](2026-12-04-qwen25-coder7-q4-gpu5-cpukv16k-full12.json) |
| `qwen3-1.7b-q6-gpu16k-lab` | 0/20 | 5/5 | 0/5 | 5/5 | 0/5 | [87ff7bde](2026-12-03-qwen3-17b-q6-gpu16k-full12.json) |
| `qwen3-1.7b-q6-gpu16k-thinking-lab` | 0/20 | 5/5 | 0/5 | 5/5 | 0/5 | [e97dbf06](2026-12-03-qwen3-17b-q6-gpu16k-nativeon-cap512-full12.json) |
| `qwen3-4b-instruct2507-q6-gpu16k-q8-lab` | 0/20 | 5/5 | 0/5 | 5/5 | 0/5 | [7967ca10](2026-12-03-qwen3-4b-instruct2507-q6-gpu16k-full12.json) |
| `qwen3-8b-q4km-gpu37-gpukv4k-hard7g-off-lab` | 0/20 | 5/5 | 0/5 | 5/5 | 0/5 | [0298f76a](2026-12-05-qwen3-8b-q4-gpu37-tail8.json) |
| `qwen35-0p8b-q8-cpu0-cpukv16k-lab` | 0/20 | 5/5 | 0/5 | 5/5 | 0/5 | [6817c43d](2026-12-04-qwen35-0p8b-q8-cpu0-full12.json) |
| `qwen35-2b-q6-gpu25-cpukv16k-lab` | 0/20 | 5/5 | 0/5 | 5/5 | 0/5 | [8477ba63](2026-12-04-qwen35-2b-q6-full12.json) |
| `qwen35-4b-q6-gpu33-cpukv4k-lab` | 0/20 | 5/5 | 0/5 | 5/5 | 0/5 | [1fc40309](2026-12-03-qwen35-4b-q6-gpu33-cpu4-full12.json) |
| `qwen35-4b-q6-lab` | 0/20 | 0/5 | 0/5 | 0/5 | 0/5 | [8d37e404](2026-12-03-qwen35-4b-q6-cpu4-full12.json) |

[Matrix adoption](2026-12-14-sqlite-schema-holdout-matrix-adoption.json)
