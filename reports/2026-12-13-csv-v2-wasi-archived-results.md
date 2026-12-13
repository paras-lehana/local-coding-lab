# Streaming CSV · twelve archived answers on eight multi-boundary cases

All twelve complete implementations ran the same 32 supplemental checks.
The checks combine four partitions per input, including several boundaries
and empty chunks inside a stream. All three incomplete replies remained
unscored. The original 120-check outcomes are shown separately.

| Model and setting | Frozen /120 | Single /8 | Targeted /8 | Uneven /8 | Internal empty /8 | Supplemental /32 |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4 35B Q4, high with 512-token reasoning cap | 75 | 3 | 3 | 3 | 3 | 12 |
| Qwen2.5-Coder 14B Q4 | 44 | 1 | 0 | 0 | 0 | 1 |
| Qwen2.5-Coder 7B Q4 | 17 | 0 | 0 | 0 | 0 | 0 |
| Phi-4-mini Q6 | 16 | 0 | 0 | 0 | 0 | 0 |
| Qwen3.5 2B Q6 | 6 | 0 | 0 | 0 | 0 | 0 |
| Qwen3 1.7B Q6, thinking off | 4 | 0 | 0 | 0 | 0 | 0 |
| Qwen3 1.7B Q6, thinking cap 512 | 4 | 0 | 0 | 0 | 0 | 0 |
| Qwen3 4B Instruct 2507 Q6 | 4 | 0 | 0 | 0 | 0 | 0 |
| Gemma 3 4B QAT Q4_0 | 4 | 0 | 0 | 0 | 0 | 0 |
| LFM2.5 1.2B Q6 | 0 | 0 | 0 | 0 | 0 | 0 |
| Dhir 2B Q4, publisher no-repack | 0 | 0 | 0 | 0 | 0 | 0 |
| Dhir 2B Q4, stock repack | 0 | 0 | 0 | 0 | 0 | 0 |

Qwen4 passed all partitions of three inputs and failed all partitions
of the other five, including their single-chunk controls. Its successful
inputs combine quoted newlines, a trailing delimiter, or interior
empty chunks. Coder 14B passed the single-chunk control for the combined
CRLF and escaped-quote case and failed all three partitions of that
same input. Phi-4-mini raised `NameError` in nine checks. LFM2.5 and both
Dhir settings raised `TypeError` on all 32. The two Qwen3 1.7B settings
scored zero with different failure patterns. Thinking off returned the
wrong output type in 28 checks. The capped reply returned wrong rows
in all 32.

Qwen4 high uncapped, Qwen3.5 0.8B Q8 and Qwen3 1.7B Q6 uncapped had
ended at their original output limits. No code was completed or repaired
for these three. There were zero new model requests.

The mount-free Python 3.12 WASI guest ran the exact fixture, selected
source and evaluator. It received no host directories or network access.
The unchanged check loop reproduced all three authored control summaries
and partition counts. The CSV reference scored 32/32, the chunk-by-chunk
implementation 8/32, and the sized-iterator assumption 0/32. Each candidate
ran in a fresh guest. Candidate process wall times totaled **40.307 s**,
with a **296.2 MiB** maximum sampled working set. The lowest sampled
available RAM during those guest runs was **3.91 GiB**. The earlier Linux
queue ended before starting a candidate when it rejected a prerequisite's
terminal receipt. This run records the WASI route.

[Exact inputs, cases and receipts](2026-12-13-csv-v2-wasi-archived-results.json)
· [Prior frozen grades](2026-12-13-archived-csv-chunk-comparison.json)
· [Canonical matrix adoption](2026-12-13-csv-v2-wasi-matrix-adoption.json)
