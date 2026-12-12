# Recover E: allocation from published benchmark tables

Compressed **768 already published CSV and Markdown table pages** in place
using NTFS. The scope selected only regular, single-link files whose bytes
matched the Git blob at published commit
`a28416affc19ddb33bc2f9879fa8aa25e1f3e4bc`. For each file, the same exclusive
handle verified the before and after bytes. The process stopped at its
768-page bound and the tracked working tree still matched Git.

| Measured quantity | Bytes |
|---|---:|
| Free on E: immediately before | 13,461,155,840 |
| Free on E: immediately after | 13,722,267,648 |
| Observed increase in volume free space | 261,111,808 |
| Sum of allocation removed from the 768 pages | 259,730,324 |
| Reserve used by the queued compact coding and file Jobs | 13,455,327,232 |
| Margin above that reserve after compaction | 266,940,416 |

The volume gained **249.02 MiB** during the operation. The per-file
allocation check attributes **247.70 MiB** to the selected pages. These
are disk measurements. The operation submitted zero model requests.
It left the benchmark evidence in its existing paths so later queue
and report hash checks still work. The per-file receipt SHA-256 is
`dbc417ca6de246c64bf68005d80984ee1c8d56d739a183252478d6cbcbbb6191`.

[Existing compact coding budget](2026-12-13-qwen35-0p8b-matched-frozen-coding-queue.md) ·
[Projector and prior storage reading](2026-12-13-qwen35-0p8b-vision-projector-and-queue.md)

## Live handoff after the first RAM window

The two-hour admission observer closed with zero launches. Its **900 samples**
peaked at **3.2842 GiB available RAM**, below all four launch thresholds.
The Qwen4 editor, Qwen3 Q4 history, LFM3 QAD history and isolated worker-pool
checks all remain open. The Qwen3.5-0.8B Q6 observer verified the predecessor
receipt and started its own admission sampling at 05:14:47 IST. Its first
sample had **2.49 GiB** available against the existing **6 GiB** floor. The
Q8, coding, file and screenshot observers remain behind it.

The leading receipt SHA-256
`d18514f213d40918c66c34e06209ba548522f1f44c81aaf0579c07ec1b3b3903`
matches the receipt acknowledged by the Q6 observer. There are zero new
inference results from the handoff.
