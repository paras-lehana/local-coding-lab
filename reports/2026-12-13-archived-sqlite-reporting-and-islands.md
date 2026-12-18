# Archived SQLite behavior across reporting and interval queries

[Expanded replay](2026-12-18-sqlite-scale.md) · All 49 results were reproduced and 12 older replies added to the scale comparison.

Can each deployment return a usable query against the specified SQLite
schema? Require correct ordered rows across all 20 frozen databases.
Track response formatting separately. The archive includes 49 exact
native requests, intermediate source selections and previously isolated
checker receipts. No response was generated or executed again.

**Qwen4-35B-A3B Q4, high effort with four GPU expert layers, passed
both tasks at 20/20.** Both replies used a Markdown fence. **GPT-OSS
20B MXFP4, medium effort, passed the interval task at 20/20** and
returned an unfenced query. It has no matching reporting grade in this
archive. Keep Qwen4 as the two-task behavior baseline and GPT-OSS
medium as the interval-only direct-delivery baseline.

The reporting task had **11 unknown-column failures**, one circular
CTE and four queries that ran with wrong rows. The interval task had
**19 replies that ran with wrong rows**, six syntax errors, three
window or aggregation placement errors and two unavailable-function
failures. SQLite accepted 21 of 32 interval answers through execution,
including the two correct answers. Both tasks grade values and ordering
against the fixture oracle.

One Flint 1.1 query was byte-identical at two resident settings. The
second setting shares the first setting's isolated result with both
native completions preserved. DeepSeek 14B needed an exact SQL substring
selection after prose. Other fenced replies use the original first
source block. In the table, the raw reply indicator checks for an
unfenced response beginning with SELECT or WITH. A successful behavior
grade confirms that SQLite accepted the selected query.

The configurations differ in sampling, effort, context, weight format
and processing budget. Interpret these as outcomes on the same two
user prompts, with the differences retained in the settings and links.
A partial or missing answer receives its original delivery disposition
and has no numerical row here.

## Customer reporting and join aggregation

17 deployments. 17 distinct selected queries.

| Deployment alias | Frozen score | Full reply begins with SQL and is unfenced | Fixture result | Original settings and evidence |
|---|---:|---|---|---|
| lab-qwen4-35b-ggml-q4km-4k-experts4 | 20/20 | No | Correct ordered rows | [25dd8164](2026-12-06-qwen4-35b-q4-experts4-sql_report3072-isolated-grade.json) |
| dhir-lab | 0/20 | Yes | Unknown column | [2287e915](2026-12-12-dhir-q4-no-repack-full12-isolated-and-passive-exit.json) |
| dhir-lab | 0/20 | Yes | Unknown column | [233189e5](2026-12-12-dhir-q4-stock-full12-isolated.json) |
| lfm25-12b-q6-hard1g-lab | 0/20 | No | Unknown column | [e5506043](2026-12-04-lfm25-12b-q6-remaining-ten-coding.json) |
| phi4-mini-instruct-q4-cpu4k-hard2g-lab | 0/20 | No | Unknown column | [c8f06425](2026-12-05-phi4-mini-instruct-q4-selected-coding.json) |
| phi4-mini-instruct-q6-cpu4k-hard2g-lab | 0/20 | No | Executed, wrong ordered rows | [e631f916](2026-12-04-phi4-mini-instruct-q6-remaining-nine-coding.json) |
| phi4-mini-instruct-q8-cpu4k-hard2g-lab | 0/20 | No | Circular CTE | [1b91653e](2026-12-05-phi4-mini-instruct-q8-selected-coding.json) |
| qwen25-coder7b-q4-partialgpu-cpu16k-lab | 0/20 | No | Unknown column | [078d616d](2026-12-04-qwen25-coder7-q4-gpu5-cpukv16k-full12.json) |
| qwen3-1.7b-q6-gpu16k-lab | 0/20 | Yes | Unknown column | [a58eaf37](2026-12-03-qwen3-17b-q6-gpu16k-full12.json) |
| qwen3-1.7b-q6-gpu16k-thinking-lab | 0/20 | Yes | Unknown column | [55a59dba](2026-12-03-qwen3-17b-q6-gpu16k-nativeon-cap512-full12.json) |
| qwen3-4b-instruct2507-q6-gpu16k-q8-lab | 0/20 | Yes | Unknown column | [b4991eef](2026-12-03-qwen3-4b-instruct2507-q6-gpu16k-full12.json) |
| qwen3-8b-q4km-gpu37-gpukv12k-ws4p5-hard7g-on-actions-lab | 0/20 | Yes | Executed, wrong ordered rows | [d646025b](2026-12-05-qwen3-8b-q4-native-on-ws4p5-sql-report.json) |
| qwen3-8b-q4km-gpu37-gpukv4k-hard7g-off-lab | 0/20 | Yes | Executed, wrong ordered rows | [73a90f77](2026-12-05-qwen3-8b-q4-gpu37-tail8.json) |
| qwen35-0p8b-q8-cpu0-cpukv16k-lab | 0/20 | Yes | Unknown column | [a6277e06](2026-12-04-qwen35-0p8b-q8-cpu0-full12.json) |
| qwen35-2b-q6-gpu25-cpukv16k-lab | 0/20 | Yes | Unknown column | [253950dd](2026-12-04-qwen35-2b-q6-full12.json) |
| qwen35-4b-q6-gpu33-cpukv4k-lab | 0/20 | Yes | Unknown column | [9d69ff3c](2026-12-03-qwen35-4b-q6-gpu33-cpu4-full12.json) |
| qwen35-4b-q6-lab | 0/20 | Yes | Executed, wrong ordered rows | [01698501](2026-12-03-qwen35-4b-q6-cpu4-full12.json) |

## Nested and touching booking intervals

32 deployments. 31 distinct selected queries.

| Deployment alias | Frozen score | Full reply begins with SQL and is unfenced | Fixture result | Original settings and evidence |
|---|---:|---|---|---|
| GPT-OSS 20B MXFP4, medium | 20/20 | Yes | Correct ordered rows | [0061b6dc](2026-12-12-gpt-oss20b-harmony-medium-sql-isolated-grade.json) |
| lab-qwen4-35b-ggml-q4km-4k-experts4 | 20/20 | No | Correct ordered rows | [34197705](2026-12-06-qwen4-35b-q4-experts4-sql_islands3072-isolated-grade.json) |
| dhir-lab | 0/20 | Yes | Executed, wrong ordered rows | [cfd808b8](2026-12-12-dhir-q4-no-repack-full12-isolated-and-passive-exit.json) |
| dhir-lab | 0/20 | Yes | Executed, wrong ordered rows | [f4612df7](2026-12-12-dhir-q4-stock-full12-isolated.json) |
| gemma3-4b-it-qat-q4_0-gpu35-cpukv4k-hard7g-lab | 0/20 | No | Syntax error | [e3a770e8](2026-12-05-gemma3-4b-qat-gpu35-cpukv-sql-islands.json) |
| lab-bolt74-official-text-cpu4k | 0/20 | Yes | Invalid window or aggregation placement | [46ed5a6f](2026-12-12-bolt74-isolated-sql-and-post-exit-admission.json) |
| lab-deepseek-r1-distill-14b-q4-k-m-cpu | 0/20 | No | Executed, wrong ordered rows | [57d41cb9](2026-12-10-three-model-isolated-coding-grades.json) |
| lab-devstral-small2507-iq2-cpu4k | 0/20 | Yes | Syntax error | [625bcf38](2026-12-11-devstral-iq2-sql-isolated-grade.json) |
| lab-flint11-intact-iq2-cpu2k | 0/20 | Yes | Executed, wrong ordered rows | [107ffce0](2026-12-12-flint11-matched-coding-isolated-grades.json) |
| lab-flint11-intact-iq2-cpu2k | 0/20 | Yes | Executed, wrong ordered rows (shared verdict) | [181b3a7e](2026-12-12-flint11-matched-coding-isolated-grades.json) |
| GPT-OSS 20B MXFP4, low | 0/20 | No | Executed, wrong ordered rows | [1795e15a](2026-12-12-gpt-oss20b-harmony-low-sql-isolated-grade.json) |
| lab-granite4-h-small-iq2-cpu2k-first | 0/20 | No | Syntax error | [995d792f](2026-12-11-granite-h-small-iq2-cpu4k-frozen-code-reviewed.json) |
| lab-inkling-mini-iq2-cpu2k | 0/20 | Yes | Executed, wrong ordered rows | [1efc14fe](2026-12-11-inkling-mini-sql-cap128-780s-reviewed.json) |
| lab-k2-mova-iq2-cpu4k-files | 0/20 | No | Executed, wrong ordered rows | [9ef35c2a](2026-12-11-k2-low512-sql-isolated-grade.json) |
| lab-k2-mova-iq2-cpu4k-files | 0/20 | No | Invalid window or aggregation placement | [d918109b](2026-12-11-k2-high128-sql-isolated-grade.json) |
| lab-magistral-small12-iq2-cpu2k | 0/20 | No | Syntax error | [f682bd28](2026-12-11-deepseek-r1-magistral-frozen-sql-isolated-0-of-20.json) |
| lab-mistral-small32-iq2-cpu2k | 0/20 | Yes | Syntax error | [567b3d8d](2026-12-12-mistral-frozen-sql-isolated-0-of-20.json) |
| lab-qwen25-coder-14b-q4-k-m-cpu | 0/20 | No | Function unavailable in SQLite | [eaedefe5](2026-12-10-three-model-isolated-coding-grades.json) |
| lab-qwen3-14b-iq3-xxs-cpu4k | 0/20 | No | Executed, wrong ordered rows | [7221406a](2026-12-10-qwen3-14b-iq3-frozen-prefix-isolated.json) |
| lab-qwen3-32b-iq2-cpu2k-first | 0/20 | No | Executed, wrong ordered rows | [e121b4eb](2026-12-11-qwen32-iq2-original-sql-isolated-grade.json) |
| lab-r1-distill-qwen32-iq2-cpu2k | 0/20 | No | Syntax error | [a66bd53b](2026-12-11-deepseek-r1-magistral-frozen-sql-isolated-0-of-20.json) |
| lfm25-12b-q6-hard1g-lab | 0/20 | No | Executed, wrong ordered rows | [8c72d6be](2026-12-04-lfm25-12b-q6-remaining-ten-coding.json) |
| phi4-mini-instruct-q6-cpu4k-hard2g-lab | 0/20 | No | Function unavailable in SQLite | [d047f932](2026-12-04-phi4-mini-instruct-q6-remaining-nine-coding.json) |
| qwen25-coder7b-q4-partialgpu-cpu16k-lab | 0/20 | No | Executed, wrong ordered rows | [79e0a39b](2026-12-04-qwen25-coder7-q4-gpu5-cpukv16k-full12.json) |
| qwen3-1.7b-q6-gpu16k-lab | 0/20 | Yes | Executed, wrong ordered rows | [87ff7bde](2026-12-03-qwen3-17b-q6-gpu16k-full12.json) |
| qwen3-1.7b-q6-gpu16k-thinking-lab | 0/20 | Yes | Executed, wrong ordered rows | [e97dbf06](2026-12-03-qwen3-17b-q6-gpu16k-nativeon-cap512-full12.json) |
| qwen3-4b-instruct2507-q6-gpu16k-q8-lab | 0/20 | Yes | Executed, wrong ordered rows | [7967ca10](2026-12-03-qwen3-4b-instruct2507-q6-gpu16k-full12.json) |
| qwen3-8b-q4km-gpu37-gpukv4k-hard7g-off-lab | 0/20 | Yes | Executed, wrong ordered rows | [0298f76a](2026-12-05-qwen3-8b-q4-gpu37-tail8.json) |
| qwen35-0p8b-q8-cpu0-cpukv16k-lab | 0/20 | Yes | Executed, wrong ordered rows | [6817c43d](2026-12-04-qwen35-0p8b-q8-cpu0-full12.json) |
| qwen35-2b-q6-gpu25-cpukv16k-lab | 0/20 | Yes | Executed, wrong ordered rows | [8477ba63](2026-12-04-qwen35-2b-q6-full12.json) |
| qwen35-4b-q6-gpu33-cpukv4k-lab | 0/20 | Yes | Executed, wrong ordered rows | [1fc40309](2026-12-03-qwen35-4b-q6-gpu33-cpu4-full12.json) |
| qwen35-4b-q6-lab | 0/20 | Yes | Invalid window or aggregation placement | [8d37e404](2026-12-03-qwen35-4b-q6-cpu4-full12.json) |

## Decision for the next matched editor trial

Use the existing Qwen4 and GPT-OSS controls when the exact queued
profiles can launch. In the reporting edit, apply the reference schema
and verify equal-value order items and refunds, status filtering and
customer rows with no paid orders. In the interval edit, include a
long interval around short ranges, a touching endpoint, invalid rows
and a separate resource. Grade the captured file and require the
current source rule and the expected output shape. Use the same
deadline and raw delivery contract when comparing changed effort or
context.

[Request, response and fixture receipt hashes](2026-12-13-archived-sqlite-reporting-and-islands.json)
· [Earlier matched SQLite comparison](2026-12-12-sql-islands-source-and-behavior-cross-model.json)
· [GPT-OSS effort, including the high-effort deadline](2026-12-12-gpt-oss20b-harmony-sql-effort-closeout.json)
