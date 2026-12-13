# Where the archived CSV parsers failed

I matched **15 archived requests** to the same frozen streaming CSV user
message. Twelve replies finished and have pinned isolated results. All
twelve selected Python sources compiled, and only two replies supplied
unfenced source. None passed all 120 checks. Three other requests ended at
their output limits and have no behavior grade. Settings and runtimes
differ across deployments.
[Request, response and check receipts](2026-12-13-archived-csv-chunk-comparison.json)

| Deployment | Frozen checks | Inputs passing every partition | Passing single-chunk inputs broken by a split |
|---|---:|---:|---:|
| [Qwen4 35B Q4, high/512](2026-12-06-qwen4-35b-q4-experts4-csv_stream3072-reasoning512-isolated-grade.json) | 75/120 | 8/12 | 0 |
| [Qwen2.5-Coder 14B Q4](2026-12-10-three-model-isolated-coding-grades.json) | 44/120 | 2/12 | 4 |
| [Qwen2.5-Coder 7B Q4](2026-12-04-qwen25-coder7-q4-gpu5-cpukv16k-full12.json) | 17/120 | 3/12 | 0 |
| [Phi-4-mini Q6](2026-12-04-phi4-mini-instruct-q6-remaining-nine-coding.json) | 16/120 | 0/12 | 3 |
| [Qwen3.5 2B Q6](2026-12-04-qwen35-2b-q6-full12.json) | 6/120 | 1/12 | 0 |
| [Qwen3 1.7B Q6, off](2026-12-03-qwen3-17b-q6-gpu16k-full12.json) | 4/120 | 1/12 | 0 |
| [Qwen3 1.7B Q6, thinking cap 512](2026-12-03-qwen3-17b-q6-gpu16k-nativeon-cap512-full12.json) | 4/120 | 1/12 | 0 |
| [Qwen3 4B Instruct 2507 Q6](2026-12-03-qwen3-4b-instruct2507-q6-gpu16k-full12.json) | 4/120 | 1/12 | 0 |
| [Gemma 3 4B QAT Q4_0](2026-12-05-gemma3-4b-qat-gpu35-cpukv-csv-stream.json) | 4/120 | 1/12 | 0 |
| [LFM2.5 1.2B Q6](2026-12-04-lfm25-12b-q6-remaining-ten-coding.json) | 0/120 | 0/12 | 0 |
| [Dhir 2B Q4, publisher no-repack](2026-12-12-dhir-q4-no-repack-full12-isolated-and-passive-exit.json) | 0/120 | 0/12 | 0 |
| [Dhir 2B Q4, stock repack](2026-12-12-dhir-q4-stock-full12-isolated.json) | 0/120 | 0/12 | 0 |
| [Qwen4 35B Q4, high uncapped](2026-12-06-qwen4-35b-q4-experts4-csv_stream3072.json) | Output limit | ? | ? |
| [Qwen3.5 0.8B Q8](2026-12-04-qwen35-0p8b-q8-cpu0-full12.json) | Output limit | ? | ? |
| [Qwen3 1.7B Q6, thinking uncapped](2026-12-03-qwen3-17b-q6-gpu16k-nativeon-full12-uncapped.json) | Output limit | ? | ? |

Qwen4's capped reply passed all tested partitions for eight inputs and
failed every partition on four. It failed a trailing LF, a blank LF, two
CRLF-terminated records, and a record with both a quoted CRLF and an
escaped quote. The isolated failures are reproducible across the tested
partitions, including a single chunk.

Coder 14B passed a single chunk and failed at least one alternate
partition on four inputs. These were a basic final record, a trailing LF,
a quoted comma followed by CRLF, and a doubled quote. It passed all ten
partitions for two CRLF-terminated records, a case Qwen4 missed.
Phi-4-mini also lost a passing result when chunks changed on three inputs.

All three 0/120 deployments raised a TypeError on every check because
they tried to take the length of a list iterator. The task promises an
iterable. Every graded deployment missed a blank LF record and the
combined quoted CRLF and escaped-quote case across all partitions.

Keep these three checks separate in the next coding comparison. First
check the raw source contract, then verify every required input and
chunk boundary, and report output-limit runs as incomplete. The existing
120-check suite covers single chunks, per-character chunks, empty
padding and every two-chunk split. Further held-out tests can add several
uneven chunks and empty chunks in the middle.
[Archive review utility](../scripts/review_csv_chunk_checks.py)
